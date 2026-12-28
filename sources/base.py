from abc import ABC, abstractmethod
from typing import List
from models import MatchStats
from config import SourceConfig

class BaseSource(ABC):
    def __init__(self, config: SourceConfig):
        self.config = config

    @abstractmethod
    def fetch(self, date: str, no_details: bool = False) -> List[MatchStats]:
        pass
