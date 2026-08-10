"""Configuration loader for Agent Companion Desktop."""

import os
from pathlib import Path
from typing import List, Dict, Any
import yaml
from pydantic import BaseModel, Field


class ServerConfig(BaseModel):
    url: str = "http://localhost:8000"
    ws_url: str = "ws://localhost:8000/api/v1/ws"
    secret_key: str = "default-secret-change-me"
    retry_interval: int = 5
    max_retries: int = 3


class MonitoringConfig(BaseModel):
    poll_interval: int = 2
    active_plugins: List[str] = Field(default_factory=lambda: ["antigravity", "claude_code", "cursor"])


class Config(BaseModel):
    server: ServerConfig = Field(default_factory=ServerConfig)
    monitoring: MonitoringConfig = Field(default_factory=MonitoringConfig)
    plugin_settings: Dict[str, Any] = Field(default_factory=dict)

    @classmethod
    def load_from_file(cls, filepath: str | Path) -> "Config":
        path = Path(filepath)
        if not path.exists():
            return cls()
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return cls(**data)
