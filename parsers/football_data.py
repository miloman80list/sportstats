from typing import List, Any
from .base import BaseParser
from models import MatchStats

class FootballDataParser(BaseParser):
    def parse(self, data: Any, date: str, source_name: str, no_details: bool = False) -> List[MatchStats]:
        matches_data = data.get("matches", [])
        results = []
        
        for item in matches_data:
            score = item.get("score", {})
            results.append(MatchStats(
                date=date,
                kickoff_time=item.get("utcDate", "").split("T")[-1].replace("Z", ""),
                league=item.get("competition", {}).get("name"),
                country=None,
                home_team=item.get("homeTeam", {}).get("name", "Unknown"),
                away_team=item.get("awayTeam", {}).get("name", "Unknown"),
                status=item.get("status", "Unknown"),
                home_goals=score.get("fullTime", {}).get("home"),
                away_goals=score.get("fullTime", {}).get("away"),
                source=source_name
            ))
        return results
