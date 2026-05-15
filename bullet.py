"""子弹类。"""

import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """飞船发射的子弹。"""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        self.rect = pygame.Rect(
            0, 0, self.settings.bullet_width, self.settings.bullet_height
        )
        self.rect.midtop = ai_game.ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self):
        """让子弹向上移动。"""
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw_bullet(self):
        """绘制带一点发光感的子弹。"""
        glow_rect = self.rect.inflate(5, 8)
        pygame.draw.ellipse(self.screen, (20, 95, 135), glow_rect)
        pygame.draw.rect(self.screen, self.color, self.rect, border_radius=3)
