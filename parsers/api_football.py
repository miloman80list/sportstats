import requests
from typing import List, Any
from .base import BaseParser
from models import MatchStats

class APIFootballParser(BaseParser):
    def parse(self, data: Any, date: str, source_name: str, no_details: bool = False) -> List[MatchStats]:
        matches_data = data.get("response", [])
        results = []
        
        for item in matches_data:
            fixture = item.get("fixture", {})
            teams = item.get("teams", {})
            goals = item.get("goals", {})
            
            match = MatchStats(
                date=date,
                kickoff_time=fixture.get("date", "").replace("T", " "),
                league=fixture.get("league", {}).get("name"),
                country=fixture.get("league", {}).get("country"),
                home_team=teams.get("home", {}).get("name", "Unknown"),
                away_team=teams.get("away", {}).get("name", "Unknown"),
                status=fixture.get("status", {}).get("short", "Unknown"),
                home_goals=goals.get("home"),
                away_goals=goals.get("away"),
                source=source_name
            )
            results.append(match)
        return results
