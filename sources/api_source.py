import requests
import logging
import datetime
from typing import List
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from .base import BaseSource
from models import MatchStats
from parsers.registry import ParserRegistry

logger = logging.getLogger(__name__)

class APISource(BaseSource):
    def fetch(self, date: str, no_details: bool = False) -> List[MatchStats]:
        try:
            dt = datetime.datetime.strptime(date, "%Y-%m-%d")
            url = self.config.url_template.format(date=dt.strftime(self.config.date_format))
        except Exception as e:
            logger.error(f"Date formatting error: {e}")
            return []

        session = requests.Session()
        retries = Retry(
            total=self.config.retries,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504]
        )
        session.mount("https://", HTTPAdapter(max_retries=retries))

        try:
            response = session.get(
                url, 
                headers=self.config.headers, 
                params=self.config.params, 
                timeout=self.config.timeout
            )
            response.raise_for_status()
            data = response.json()
            
            parser = ParserRegistry.get_parser(self.config.parser)
            return parser.parse(data, date, self.config.name, no_details)
            
        except Exception as e:
            logger.warning(f"Source {self.config.name} failed: {e}")
            return []
