import argparse
import sys
from datetime import datetime

def parse_args():
    parser = argparse.ArgumentParser(description="SportStats: Football statistics collector")
    parser.add_argument("--date", type=str, help="Date in YYYY-MM-DD format")
    parser.add_argument("--config", type=str, help="Path to config.yaml")
    parser.add_argument("--output", type=str, help="Path to output CSV file")
    parser.add_argument("--source", type=str, help="Specific source to use for updating")
    parser.add_argument("--generate-html", action="store_true", help="Generate results.html from collected stats")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose logging")
    parser.add_argument("--no-details", action="store_true", help="Skip detailed stats requests")
    
    args = parser.parse_args()
    
    date_val = args.date
    if date_val:
        try:
            datetime.strptime(date_val, "%Y-%m-%d")
        except ValueError:
            print(f"Error: Invalid date format '{date_val}'. Use YYYY-MM-DD.", file=sys.stderr)
            sys.exit(2)
    else:
        date_val = datetime.now().strftime("%Y-%m-%d")
        
    return args, date_val
