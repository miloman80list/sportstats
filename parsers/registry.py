from typing import Dict, Type
from .base import BaseParser
from .api_football import APIFootballParser
from .football_data import FootballDataParser
from .generic_html import GenericHTMLParser

class ParserRegistry:
    _parsers: Dict[str, Type[BaseParser]] = {
        "api_football": APIFootballParser,
        "football_data": FootballDataParser,
        "generic_html": GenericHTMLParser,
    }

    @classmethod
    def get_parser(cls, name: str) -> BaseParser:
        parser_cls = cls._parsers.get(name)
        if not parser_cls:
            raise ValueError(f"Parser '{name}' not found in registry")
        return parser_cls()
