import logging
import os
import datetime
from typing import List
from .base import BaseSource
from models import MatchStats
from parsers.registry import ParserRegistry

logger = logging.getLogger(__name__)

class LocalHTMLSource(BaseSource):
    def fetch(self, date: str, no_details: bool = False) -> List[MatchStats]:
        try:
            dt = datetime.datetime.strptime(date, "%Y-%m-%d")
            # Using url_template as a path template, e.g., "data/{date}.html"
            file_path = self.config.url_template.format(date=dt.strftime(self.config.date_format))
            
            if not os.path.exists(file_path):
                logger.warning(f"Local file not found: {file_path}")
                return []
                
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            parser = ParserRegistry.get_parser(self.config.parser)
            return parser.parse((content, self.config), date, self.config.name, no_details)
            
        except Exception as e:
            logger.warning(f"Local source {self.config.name} failed: {e}")
            return []
