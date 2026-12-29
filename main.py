import os
import sys
import logging
from cli import parse_args
from config import load_config
from storage import save_to_csv
from generator import generate_results_html
from sources.api_source import APISource
from sources.html_source import HTMLSource
from sources.local_source import LocalHTMLSource

def setup_logging(verbose: bool):
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

def main():
    args, target_date = parse_args()
    setup_logging(args.verbose)
    logger = logging.getLogger("main")

    if args.generate_html and not (args.date or args.config or args.output):
        logger.info("Generating results.html...")
        generate_results_html()
        return

    script_dir = os.path.dirname(os.path.abspath(__file__))

    config_path = args.config or os.path.join(script_dir, "config.yaml")
    try:
        app_config = load_config(config_path)
    except Exception as e:
        logger.error(f"Configuration error: {e}")
        sys.exit(1)

    output_path = args.output or os.path.join(script_dir, "stats", f"stats_{target_date}.csv")

    all_matches = []
    for source_cfg in app_config.sources:
        if not source_cfg.enabled:
            continue
        
        if args.source and source_cfg.name != args.source:
            continue
            
        logger.info(f"Trying source: {source_cfg.name}...")
        
        source = None
        if source_cfg.type == "api":
            source = APISource(source_cfg)
        elif source_cfg.type == "html":
            source = HTMLSource(source_cfg)
        elif source_cfg.type == "local":
            source = LocalHTMLSource(source_cfg)
        
        if source:
            try:
                matches = source.fetch(target_date, args.no_details)
                if matches:
                    logger.info(f"Successfully retrieved {len(matches)} matches from {source_cfg.name}")
                    all_matches = matches
                    break
            except Exception as e:
                logger.error(f"Unexpected error with source {source_cfg.name}: {e}")

    if not all_matches:
        if args.source:
            logger.error(f"Source {args.source} failed to provide any data.")
        else:
            logger.error("All sources failed or returned no data.")
        sys.exit(1)

    try:
        save_to_csv(all_matches, output_path)
    except Exception as e:
        logger.error(f"Critical error saving data: {e}")
        sys.exit(1)

    if args.generate_html:
        logger.info("Generating results.html...")
        generate_results_html()

if __name__ == "__main__":
    main()
