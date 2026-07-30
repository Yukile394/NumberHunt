"""Pistte kayan kapilar: 50 geri / 50 ileri / hapis / sifirla / +2-2."""
import random

GATE_TYPES = [
    {"label": "50 GERI", "type": "sub", "value": 50, "color": (139, 94, 60)},
    {"label": "50 ILERI", "type": "add", "value": 50, "color": (200, 40, 40)},
    {"label": "HAPIS 2SN", "type": "jail", "value": 0, "color": (90, 90, 90)},
    {"label": "SIFIRLA", "type": "reset", "value": 0, "color": (255, 200, 40)},
    {"label": "+2/-2", "type": "random_small", "value": 0, "color": (255, 105, 180)},
]


class Gate:
    def __init__(self, lane: int, y: float, effect: dict):
        self.lane = lane
        self.y = y
        self.effect = effect
        self.active = True

    def update(self, speed: float) -> None:
        self.y += speed

    def rect(self, lane_x: list, width: int, height: int = 60):
        x = lane_x[self.lane] - width // 2
        return (x, int(self.y), width, height)


def random_gate(lane_count: int, y: float) -> Gate:
    lane = random.randrange(lane_count)
    effect = random.choice(GATE_TYPES)
    return Gate(lane, y, effect)
