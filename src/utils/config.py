"""Loads project configuration from config/config.yaml."""
from pathlib import Path
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config" / "config.yaml"

def load_config() -> dict:
    """Read config/config.yaml and return its contents as a dictionary.
    Returns:
        The full configuration as a nested dictionary.
    """
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)
    
    