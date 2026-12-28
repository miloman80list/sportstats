import csv
import os
import logging
from typing import List
from models import MatchStats

logger = logging.getLogger(__name__)

def save_to_csv(matches: List[MatchStats], output_path: str):
    if not matches:
        return

    try:
        with open(output_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow([
                "date", "kickoff_time", "league", "country", "home_team", "away_team", 
                "status", "home_goals", "away_goals", "total_goals", 
                "home_corners", "away_corners", "total_corners", 
                "home_yellow", "away_yellow", "total_yellow", "source"
            ])
            
            for match in matches:
                writer.writerow(match.to_csv_row())
        logger.info(f"Successfully saved {len(matches)} matches to {output_path}")
    except Exception as e:
        logger.error(f"Failed to write CSV: {e}")
        raise
