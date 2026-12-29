import requests
import logging
import datetime
from typing import List
from .base import BaseSource
from models import MatchStats
from parsers.registry import ParserRegistry

logger = logging.getLogger(__name__)

class HTMLSource(BaseSource):
    def fetch(self, date: str, no_details: bool = False) -> List[MatchStats]:
        try:
            dt = datetime.datetime.strptime(date, "%Y-%m-%d")
            url = self.config.url_template.format(date=dt.strftime(self.config.date_format))
        except Exception as e:
            logger.error(f"Date formatting error: {e}")
            return []

        try:
            response = requests.get(
                url, 
                headers=self.config.headers, 
                timeout=self.config.timeout
            )
            response.raise_for_status()
            
            parser = ParserRegistry.get_parser(self.config.parser)
            return parser.parse((response.text, self.config), date, self.config.name, no_details)
            
        except Exception as e:
            logger.exception(f"Source {self.config.name} failed during fetch/parse: {e}")
            return []
