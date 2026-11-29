"""Configuration loading for Clip."""
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

CONFIG_PATH = Path.home() / ".config" / "clip" / "config.toml"
DEFAULT_DB = Path.home() / ".local" / "share" / "clip" / "history.db"


@dataclass
class Config:
    max_entries: int = 500
    poll_interval_ms: int = 250
    storage_path: str = str(DEFAULT_DB)
    ignore_apps: list[str] = field(default_factory=list)
    redact_patterns: list[str] = field(default_factory=list)


def load_config(path: Path = CONFIG_PATH) -> Config:
    if not path.exists():
        return Config()
    with path.open("rb") as f:
        data = tomllib.load(f)
    known = Config.__dataclass_fields__
    return Config(**{k: v for k, v in data.items() if k in known})
