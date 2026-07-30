"""Oyuncu durumu: seritteki konum, toplanan sayi, can, hapis suresi."""
import random


class Player:
    def __init__(self, lane_count: int, start_count: int = 0):
        self.lane_count = lane_count
        self.lane = lane_count // 2
        self.count = start_count
        self.lives = 2
        self.jailed_until = 0.0

    def move_left(self) -> None:
        if self.lane > 0:
            self.lane -= 1

    def move_right(self) -> None:
        if self.lane < self.lane_count - 1:
            self.lane += 1

    def is_jailed(self, now: float) -> bool:
        return now < self.jailed_until

    def apply_gate(self, effect: dict, now: float, jail_seconds: float) -> None:
        kind = effect["type"]
        if kind == "add":
            self.count += effect["value"]
        elif kind == "sub":
            self.count -= effect["value"]
        elif kind == "reset":
            self.count = 0
        elif kind == "jail":
            self.jailed_until = now + jail_seconds
        elif kind == "random_small":
            self.count += random.choice([2, -2])
        if self.count < 0:
            self.count = 0
