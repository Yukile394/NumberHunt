"""
NumberHunt: Devil Tower
Pydroid 3 uyumlu, pygame-ce tabanli sayi toplama kosu oyunu.

Calistirmak icin:
    pip install -r requirements.txt
    python main.py
"""
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from src.game import Game  # noqa: E402


def main() -> None:
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
