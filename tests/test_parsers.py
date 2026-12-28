import pytest
from parsers.api_football import APIFootballParser
from parsers.football_data import FootballDataParser
from models import MatchStats

def test_api_football_parser():
    parser = APIFootballParser()
    mock_data = {
        "response": [
            {
                "fixture": {"id": 1, "date": "2024-01-01T15:00:00", "status": {"short": "FT"}, 
                            "league": {"name": "PL", "country": "England"}},
                "teams": {"home": {"name": "Team A"}, "away": {"name": "Team B"}},
                "goals": {"home": 2, "away": 1}
            }
        ]
    }
    results = parser.parse(mock_data, "2024-01-01", "api_football")
    assert len(results) == 1
    assert results[0].home_team == "Team A"
    assert results[0].total_goals == 3

def test_football_data_parser():
    parser = FootballDataParser()
    mock_data = {
        "matches": [
            {
                "utcDate": "2024-01-01T15:00:00Z",
                "competition": {"name": "La Liga"},
                "homeTeam": {"name": "Team C"},
                "awayTeam": {"name": "Team D"},
                "status": "FINISHED",
                "score": {"fullTime": {"home": 1, "away": 1}}
            }
        ]
    }
    results = parser.parse(mock_data, "2024-01-01", "football_data")
    assert len(results) == 1
    assert results[0].total_goals == 2
