"""config.json okuyucu. Dosya bozuksa/eksikse guvenli varsayilanlara doner."""
import json
from pathlib import Path

DEFAULT_CONFIG = {
    "screen_width": 480,
    "screen_height": 800,
    "fps": 60,
    "target_score": 1000,
    "lane_count": 3,
    "start_speed": 6.0,
    "max_speed": 14.0,
    "speed_increase_per_gate": 0.05,
    "lives": 2,
    "jail_seconds": 2.0,
    "title": "NumberHunt: Devil Tower",
}


def load_config(base_dir: Path) -> dict:
    config_path = base_dir / "config.json"
    if not config_path.exists():
        return DEFAULT_CONFIG.copy()
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        merged = DEFAULT_CONFIG.copy()
        merged.update(data)
        return merged
    except (json.JSONDecodeError, OSError):
        return DEFAULT_CONFIG.copy()
