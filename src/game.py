"""
Oyunun ana dongusu.
Durumlar: menu -> playing -> win / lose
HEDEF sayisina ulasmak = seytanin canini sifirlamak (WIN).
SIFIRLA kapisina her carpista bir can gider (LOSE tetikleyebilir).
"""
import sys
import time
from pathlib import Path

import pygame

from src.config_loader import load_config
from src.player import Player
from src.obstacles import random_gate

BASE_DIR = Path(__file__).resolve().parent.parent

STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_WIN = "win"
STATE_LOSE = "lose"


class Game:
    def __init__(self):
        pygame.init()
        self.config = load_config(BASE_DIR)
        self.width = self.config["screen_width"]
        self.height = self.config["screen_height"]
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption(self.config["title"])
        self.clock = pygame.time.Clock()
        self.fps = self.config["fps"]

        self.font_big = pygame.font.SysFont(None, 64)
        self.font_med = pygame.font.SysFont(None, 40)
        self.font_small = pygame.font.SysFont(None, 26)

        self.lane_count = self.config["lane_count"]
        self.lane_width = self.width // self.lane_count
        self.lane_x = [int(self.lane_width * (i + 0.5)) for i in range(self.lane_count)]

        self.target_score = self.config["target_score"]
        self.state = STATE_MENU
        self.running = True

        self.reset_run()

    def reset_run(self) -> None:
        self.player = Player(self.lane_count)
        self.player.lives = self.config["lives"]
        self.gates = []
        self.speed = self.config["start_speed"]
        self.spawn_timer = 0.0
        self.spawn_interval = 1.1
        self.combo_popup = None
        self.combo_popup_timer = 0.0

    # ---------------- Events ----------------
    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    self.on_swipe_left()
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.on_swipe_right()
                elif event.key == pygame.K_SPACE:
                    self.on_tap()
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.on_touch(event.pos)

    def on_touch(self, pos) -> None:
        if self.state == STATE_MENU:
            self.state = STATE_PLAYING
            return
        if self.state in (STATE_WIN, STATE_LOSE):
            self.reset_run()
            self.state = STATE_MENU
            return
        if self.state == STATE_PLAYING:
            x, _ = pos
            if x < self.width // 2:
                self.on_swipe_left()
            else:
                self.on_swipe_right()

    def on_swipe_left(self) -> None:
        if self.state == STATE_PLAYING:
            self.player.move_left()

    def on_swipe_right(self) -> None:
        if self.state == STATE_PLAYING:
            self.player.move_right()

    def on_tap(self) -> None:
        if self.state == STATE_MENU:
            self.state = STATE_PLAYING
        elif self.state in (STATE_WIN, STATE_LOSE):
            self.reset_run()
            self.state = STATE_MENU

    # ---------------- Update ----------------
    def update(self, dt: float, now: float) -> None:
        if self.state != STATE_PLAYING:
            return

        if not self.player.is_jailed(now):
            self.spawn_timer += dt
            if self.spawn_timer >= self.spawn_interval:
                self.spawn_timer = 0.0
                self.gates.append(random_gate(self.lane_count, -80))

            for gate in self.gates:
                gate.update(self.speed)

            player_y = self.height - 160
            for gate in self.gates:
                if gate.active and abs(gate.y - player_y) < 30 and gate.lane == self.player.lane:
                    gate.active = False
                    before = self.player.count
                    self.player.apply_gate(gate.effect, now, self.config["jail_seconds"])
                    diff = self.player.count - before
                    if diff != 0:
                        self.combo_popup = f"{diff:+d}"
                        self.combo_popup_timer = 0.7
                    if gate.effect["type"] == "reset":
                        self.player.lives -= 1
                        if self.player.lives <= 0:
                            self.state = STATE_LOSE

            self.gates = [g for g in self.gates if g.active and g.y < self.height + 80]
            self.speed = min(
                self.config["max_speed"],
                self.speed + self.config["speed_increase_per_gate"] * dt,
            )

        if self.combo_popup_timer > 0:
            self.combo_popup_timer -= dt
            if self.combo_popup_timer <= 0:
                self.combo_popup = None

        if self.player.count >= self.target_score:
            self.state = STATE_WIN

    # ---------------- Draw ----------------
    def draw_background(self) -> None:
        top_color = (110, 130, 220)
        bottom_color = (255, 200, 190)
        for y in range(self.height):
            t = y / self.height
            r = int(top_color[0] * (1 - t) + bottom_color[0] * t)
            g = int(top_color[1] * (1 - t) + bottom_color[1] * t)
            b = int(top_color[2] * (1 - t) + bottom_color[2] * t)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (self.width, y))

    def draw_menu(self) -> None:
        self.draw_background()
        title = self.font_big.render(self.config["title"], True, (255, 255, 255))
        self.screen.blit(title, title.get_rect(center=(self.width // 2, self.height // 3)))
        hint = self.font_med.render("Baslamak icin dokun", True, (255, 255, 255))
        self.screen.blit(hint, hint.get_rect(center=(self.width // 2, self.height // 3 + 80)))
        target = self.font_small.render(f"HEDEF: {self.target_score}", True, (20, 20, 20))
        self.screen.blit(target, target.get_rect(center=(self.width // 2, self.height - 60)))

    def draw_track(self) -> None:
        self.draw_background()
        for i in range(1, self.lane_count):
            x = self.lane_width * i
            pygame.draw.line(self.screen, (0, 0, 0), (x, 0), (x, self.height), 2)

        for gate in self.gates:
            rect = gate.rect(self.lane_x, self.lane_width - 20)
            pygame.draw.rect(self.screen, gate.effect["color"], rect, border_radius=10)
            label = self.font_small.render(gate.effect["label"], True, (255, 255, 255))
            lx, ly, lw, lh = rect
            self.screen.blit(label, label.get_rect(center=(lx + lw // 2, ly + lh // 2)))

        player_y = self.height - 160
        px = self.lane_x[self.player.lane]
        jailed = self.player.is_jailed(time.time())
        color = (120, 120, 120) if jailed else (255, 210, 0)
        pygame.draw.circle(self.screen, color, (px, player_y), 26)
        pygame.draw.rect(self.screen, (60, 90, 200), (px - 18, player_y + 10, 36, 40), border_radius=6)

        if self.combo_popup:
            popup = self.font_big.render(self.combo_popup, True, (60, 220, 130))
            self.screen.blit(popup, popup.get_rect(center=(px, player_y - 60)))

        self.draw_hud()

    def draw_hud(self) -> None:
        lives_text = self.font_small.render(f"CAN: {self.player.lives}", True, (255, 255, 255))
        self.screen.blit(lives_text, (10, 10))

        win_text = self.font_small.render("WIN", True, (255, 255, 255))
        self.screen.blit(win_text, (self.width - 60, 10))

        hp_text = f"{self.player.count} / {self.target_score}"
        hp_surf = self.font_med.render(hp_text, True, (255, 255, 255))
        box = pygame.Rect(0, 0, hp_surf.get_width() + 40, 50)
        box.center = (self.width // 2, 60)
        pygame.draw.rect(self.screen, (30, 190, 230), box, border_radius=14)
        self.screen.blit(hp_surf, hp_surf.get_rect(center=box.center))

        target_surf = self.font_small.render(f"HEDEF: {self.target_score}", True, (255, 255, 255))
        tbox = pygame.Rect(0, 0, target_surf.get_width() + 30, 36)
        tbox.center = (self.width // 2, self.height - 40)
        pygame.draw.rect(self.screen, (40, 40, 40), tbox, border_radius=10)
        self.screen.blit(target_surf, target_surf.get_rect(center=tbox.center))

        progress = max(0.0, min(1.0, self.player.count / self.target_score))
        bar_rect = pygame.Rect(20, self.height - 20, self.width - 40, 12)
        pygame.draw.rect(self.screen, (60, 60, 60), bar_rect, border_radius=6)
        fill_rect = pygame.Rect(bar_rect.x, bar_rect.y, int(bar_rect.width * progress), bar_rect.height)
        pygame.draw.rect(self.screen, (255, 120, 180), fill_rect, border_radius=6)

    def draw_end(self, won: bool) -> None:
        self.draw_background()
        msg = "KAZANDIN!" if won else "KAYBETTIN"
        color = (30, 200, 80) if won else (220, 40, 40)
        surf = self.font_big.render(msg, True, color)
        self.screen.blit(surf, surf.get_rect(center=(self.width // 2, self.height // 2 - 40)))
        score_surf = self.font_med.render(f"Skor: {self.player.count}", True, (20, 20, 20))
        self.screen.blit(score_surf, score_surf.get_rect(center=(self.width // 2, self.height // 2 + 20)))
        hint = self.font_small.render("Tekrar denemek icin dokun", True, (20, 20, 20))
        self.screen.blit(hint, hint.get_rect(center=(self.width // 2, self.height // 2 + 70)))

    def draw(self) -> None:
        if self.state == STATE_MENU:
            self.draw_menu()
        elif self.state == STATE_PLAYING:
            self.draw_track()
        elif self.state == STATE_WIN:
            self.draw_end(True)
        elif self.state == STATE_LOSE:
            self.draw_end(False)
        pygame.display.flip()

    # ---------------- Main loop ----------------
    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(self.fps) / 1000.0
            now = time.time()
            self.handle_events()
            self.update(dt, now)
            self.draw()
        pygame.quit()
        sys.exit(0)
