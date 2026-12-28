import pytest
from models import MatchStats

def test_match_stats_totals():
    match = MatchStats(
        date="2024-01-01",
        home_team="A",
        away_team="B",
        status="FT",
        home_goals=2,
        away_goals=1,
        home_corners=5,
        away_corners=3,
        home_yellow=2,
        away_yellow=1,
        source="test"
    )
    assert match.total_goals == 3
    assert match.total_corners == 8
    assert match.total_yellow == 3

def test_match_stats_empty_fields():
    match = MatchStats(
        date="2024-01-01",
        home_team="A",
        away_team="B",
        status="NS",
        source="test"
    )
    assert match.home_goals is None
    assert match.total_goals is None
