from abc import ABC, abstractmethod
from typing import List, Any
from models import MatchStats

class BaseParser(ABC):
    @abstractmethod
    def parse(self, data: Any, date: str, source_name: str, no_details: bool = False) -> List[MatchStats]:
        pass
