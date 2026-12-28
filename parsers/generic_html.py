from bs4 import BeautifulSoup
from typing import List, Any
from .base import BaseParser
from models import MatchStats

class GenericHTMLParser(BaseParser):
    def parse(self, data: Any, date: str, source_name: str, no_details: bool = False) -> List[MatchStats]:
        if isinstance(data, tuple):
            html_content, config = data
            soup = BeautifulSoup(html_content, 'lxml')
        else:
            return []

        selectors = config.get("selectors", {})
        match_rows = soup.select(selectors.get("match_row", ""))
        
        results = []
        for row in match_rows:
            try:
                home_goals = row.select_one(selectors.get("home_score", ""))
                away_goals = row.select_one(selectors.get("away_score", ""))
                
                results.append(MatchStats(
                    date=date,
                    home_team=row.select_one(selectors.get("home_team", "")).text.strip(),
                    away_team=row.select_one(selectors.get("away_team", "")).text.strip(),
                    league=row.select_one(selectors.get("league", "")).text.strip() if row.select_one(selectors.get("league", "")) else None,
                    status="FT",
                    home_goals=int(home_goals.text.strip()) if home_goals else None,
                    away_goals=int(away_goals.text.strip()) if away_goals else None,
                    source=source_name
                ))
            except (AttributeError, ValueError):
                continue
        return results
