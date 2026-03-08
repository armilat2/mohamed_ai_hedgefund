import json
from pathlib import Path
from typing import Any, Dict


BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = BASE_DIR / "config"


def load_json(filename: str) -> Dict[str, Any]:
    file_path = CONFIG_DIR / filename
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)