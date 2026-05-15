"""外星人类。"""

import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """单个外星人。"""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.Surface((64, 44), pygame.SRCALPHA)
        self._draw_alien_image()
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def _draw_alien_image(self):
        """绘制飞碟风格外星人。"""
        hull = (95, 235, 155)
        dome = (170, 255, 210)
        dark = (25, 70, 58)
        light = (210, 255, 235)

        pygame.draw.ellipse(self.image, dome, (18, 2, 28, 22))
        pygame.draw.ellipse(self.image, hull, (5, 15, 54, 22))
        pygame.draw.ellipse(self.image, dark, (10, 25, 44, 10))
        pygame.draw.circle(self.image, light, (22, 25), 4)
        pygame.draw.circle(self.image, light, (42, 25), 4)
        pygame.draw.line(self.image, hull, (12, 34), (4, 42), 3)
        pygame.draw.line(self.image, hull, (52, 34), (60, 42), 3)

    def check_edges(self):
        """如果外星人碰到屏幕边缘，返回 True。"""
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def update(self):
        """按舰队方向左右移动。"""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
