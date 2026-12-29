from typing import List, Any
from bs4 import BeautifulSoup
from .base import BaseParser
from models import MatchStats
import logging

logger = logging.getLogger(__name__)

class LocalStatsParser(BaseParser):
    def parse(self, data: Any, date: str, source_name: str, no_details: bool = False) -> List[MatchStats]:
        if isinstance(data, tuple):
            html_content, config = data
            soup = BeautifulSoup(html_content, 'lxml')
        else:
            return []

        # Find all match containers
        match_rows = soup.find_all('div', class_='results-event--Me6XJ')
        
        if not match_rows:
            logger.info(f"No match rows found with class 'results-event--Me6XJ'. Total divs: {len(soup.find_all('div'))}")
            return []

        matches = []
        for row in match_rows:
            try:
                # Extract teams
                team_elements = row.find_all('div', class_='results-event-team__caption--Ra_Se')
                if len(team_elements) < 2:
                    continue
                
                home_team = team_elements[0].text.strip()
                away_team = team_elements[1].text.strip()
                
                # Extract summary score
                scores = row.select('.results-scoreBlock__score--XvlMM._summary--Sjt8Ej') # Wait, check the class name
                # In Fonbet it was .results-scoreBlock__score--XvlMM._summary--Jt8Ej
                # Let me re-verify the class name in the HTML.
                
                # Re-reading HTML... it was _summary--Jt8Ej.
                # I'll use the same selector as in FonbetParser.
                
                scores = row.select('.results-scoreBlock__score--XvlMM._summary--Jt8Ej')
                
                if len(scores) < 2:
                    logger.debug(f"Summary scores not found for {home_team} vs {away_team}")
                    continue

                home_goals = int(scores[0].text.strip()) if scores[0].text.strip().isdigit() else None
                away_goals = int(scores[1].text.strip()) if scores[1].text.strip().isdigit() else None
                
                # Extract time
                time_el = row.select_one('.results-event-time__description--vExXK')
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
                
        return matches
