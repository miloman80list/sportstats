import os
import yaml
import logging
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)

class SourceConfig(BaseModel):
    name: str
    type: str
    enabled: bool
    url_template: str
    date_format: str = "%Y-%m-%d"
    headers: Dict[str, str] = Field(default_factory=dict)
    params: Dict[str, Any] = Field(default_factory=dict)
    api_key: Optional[str] = None
    timeout: int = 10
    retries: int = 3
    parser: str
    selectors: Dict[str, str] = Field(default_factory=dict)

class AppConfig(BaseModel):
    sources: List[SourceConfig]

def resolve_env_vars(text: str) -> str:
    if not isinstance(text, str):
        return text
    import re
    pattern = r'\$\{(\w+)\}'
    return re.sub(pattern, lambda m: os.environ.get(m.group(1), m.group(0)), text)

def load_config(path: str) -> AppConfig:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            raw_yaml = f.read()
            data = yaml.safe_load(raw_yaml)
            
            def walk_and_resolve(node):
                if isinstance(node, dict):
                    return {k: walk_and_resolve(v) for k, v in node.items()}
                elif isinstance(node, list):
                    return [walk_and_resolve(i) for i in node]
                elif isinstance(node, str):
                    return resolve_env_vars(node)
                return node

            resolved_data = walk_and_resolve(data)
            return AppConfig(**resolved_data)
    except Exception as e:
        logger.error(f"Error loading config from {path}: {e}")
        raise
