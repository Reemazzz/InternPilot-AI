"""Load and validate local project configuration."""
import json
from pathlib import Path
from datetime import date

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"

def load_config():
    if not CONFIG_FILE.exists():
        raise FileNotFoundError("config.json is missing. Copy config.example.json to config.json and edit it.")
    with CONFIG_FILE.open(encoding="utf-8") as f:
        cfg = json.load(f)
    internship = cfg.get("internship", {})
    start = date.fromisoformat(internship["start_date"])
    end = date.fromisoformat(internship["end_date"])
    if end < start:
        raise ValueError("internship.end_date must not be earlier than start_date")
    if not cfg.get("activities"):
        raise ValueError("Add at least one activity in config.json")
    return cfg
