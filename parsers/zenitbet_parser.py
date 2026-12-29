from typing import List, Any
from bs4 import BeautifulSoup
from .base import BaseParser
from models import MatchStats
import logging

logger = logging.getLogger(__name__)

class ZenitbetParser(BaseParser):
    def parse(self, data: Any, date: str, source_name: str, no_details: bool = False) -> List[MatchStats]:
        if isinstance(data, tuple):
            html_content, config = data
            soup = BeautifulSoup(html_content, 'lxml')
        else:
            return []

        matches = []
        # Find all match rows
        match_rows = soup.find_all('tr', class_='g-tr')
        
        if not match_rows:
            logger.info(f"No match rows found with class 'g-tr'. Total trs: {len(soup.find_all('tr'))}")
            return []
        
        for row in match_rows:
            try:
                # Extract teams
                team_el = row.find('b', class_='g-d')
                if not team_el:
                    continue
                
                team_text = team_el.text.strip()
                if " - " not in team_text:
                    continue
                
                # Filter out corners and yellow cards
                if any(keyword in team_text.lower() for keyword in [" угл", " ж/к"]):
                    continue
                    
                teams = team_text.split(" - ")
                home_team = teams[0].strip()
                away_team = teams[1].strip()
                
                # Extract score
                score_el = row.find('td', class_='g-d-score')
                if not score_el:
                    continue
                
                score_text = score_el.text.strip()
                # Handle "Матч отменен"
                if "отменен" in score_text.lower():
                    continue
                
                # Score format: "2:4 (2:1)" -> we want "2:4"
                final_score = score_text.split(' (')[0].strip()
                
                if ":" not in final_score:
                    continue
                
                goals = final_score.split(':')
                home_goals = int(goals[0]) if goals[0].isdigit() else None
                away_goals = int(goals[1]) if len(goals) > 1 and goals[1].isdigit() else None
                
                # Extract time
                time_el = row.find('div', class_='g-date')
                kickoff_time = time_el.text.strip() if time_el else None
                
                matches.append(MatchStats(
                    date=date,
                    kickoff_time=kickoff_time,
                    home_team=home_team,
                    away_team=away_team,
                    status="FT",
                    home_goals=home_goals,
                    away_goals=away_goals,
                    source=source_name
                ))
            except Exception as e:
                logger.error(f"Error parsing match row: {e}", exc_info=True)

        if not matches:
            logger.warning(f"Parser {source_name} found 0 matches in the provided HTML.")
            
        return matches
