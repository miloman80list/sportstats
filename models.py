from typing import Optional
from pydantic import BaseModel, Field, computed_field
from datetime import datetime

class MatchStats(BaseModel):
    date: str
    kickoff_time: Optional[str] = None
    league: Optional[str] = None
    country: Optional[str] = None
    home_team: str
    away_team: str
    status: str
    home_goals: Optional[int] = None
    away_goals: Optional[int] = None
    home_corners: Optional[int] = None
    away_corners: Optional[int] = None
    home_yellow: Optional[int] = None
    away_yellow: Optional[int] = None
    source: str

    @computed_field
    @property
    def total_goals(self) -> Optional[int]:
        if self.home_goals is not None and self.away_goals is not None:
            return self.home_goals + self.away_goals
        return None

    @computed_field
    @property
    def total_corners(self) -> Optional[int]:
        if self.home_corners is not None and self.away_corners is not None:
            return self.home_corners + self.away_corners
        return None

    @computed_field
    @property
    def total_yellow(self) -> Optional[int]:
        if self.home_yellow is not None and self.away_yellow is not None:
            return self.home_yellow + self.away_yellow
        return None

    def to_csv_row(self):
        return [
            self.date, self.kickoff_time, self.league, self.country,
            self.home_team, self.away_team, self.status,
            self.home_goals, self.away_goals, self.total_goals,
            self.home_corners, self.away_corners, self.total_corners,
            self.home_yellow, self.away_yellow, self.total_yellow,
            self.source
        ]
