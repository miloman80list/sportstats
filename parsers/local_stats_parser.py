from bs4 import BeautifulSoup
import re
from typing import List, Any, Dict
from .base import BaseParser
from models import MatchStats

class LocalStatsParser(BaseParser):
    def parse(self, data: Any, date: str, source_name: str, no_details: bool = False) -> List[MatchStats]:
        if isinstance(data, tuple):
            html_content, config = data
            soup = BeautifulSoup(html_content, 'lxml')
        else:
            return []

        rows = soup.select(".row--LjEL-G")
        
        # match_key -> MatchStats object
        matches: Dict[str, MatchStats] = {}

        for row in rows:
            try:
                # Extract date/time
                date_time_el = row.select_one(".colDate--LjEL-G")
                if not date_time_el:
                    continue
                date_time_str = date_time_el.text.strip() # "27.12.2026 в 22:00"
                
                # Extract league
                league_el = row.select_one(".competition--LjEL-G span")
                league = league_el.text.strip() if league_el else "Unknown"
                
                # Extract teams and stat name
                name_el = row.select_one(".colName--LjEL-G")
                if not name_el:
                    continue
                name_text = name_el.text.strip() # "Кристал Пэлас (успешные отборы) - Арсенал (успешные отборы)"
                
                if " - " not in name_text:
                    continue
                
                parts = name_text.split(" - ")
                home_part = parts[0]
                away_part = parts[1]
                
                # Extract team name by removing everything from '('
                home_team = home_part.split(" (")[0].strip()
                away_team = away_part.split(" (")[0].strip()
                
                # Extract stat name
                stat_match = re.search(r"\((.*?)\)", home_part)
                stat_name = stat_match.group(1) if stat_match else ""
                
                # Extract score
                score_el = row.select_one(".colScore--LjEL-G span")
                if not score_el or not score_el.text.strip():
                    continue
                score_text = score_el.text.strip() # "15:13"
                
                if ":" not in score_text:
                    continue
                    
                home_val, away_val = map(int, score_text.split(":"))
                
                # Create a unique key for the match (date, time, home, away)
                match_key = f"{date_time_str}_{home_team}_{away_team}"
                
                if match_key not in matches:
                    matches[match_key] = MatchStats(
                        date=date,
                        kickoff_time=date_time_str.split(" в ")[1] if " в " in date_time_str else None,
                        league=league,
                        home_team=home_team,
                        away_team=away_team,
                        status="FT",
                        source=source_name
                    )
                
                match = matches[match_key]
                
                if "специальные ставки" in stat_name:
                    match.home_goals = home_val
                    match.away_goals = away_val
                elif "угловые" in stat_name:
                    match.home_corners = home_val
                    match.away_corners = away_val
                elif "желтые карточки" in stat_name:
                    match.home_yellow = home_val
                    match.away_yellow = away_val
                    
            except (AttributeError, ValueError, IndexError):
                continue
                
        return list(matches.values())
