"""飞船类。"""

import pygame
from pygame.sprite import Sprite


class Ship(Sprite):
    """玩家控制的飞船。"""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # 使用透明 Surface 绘制飞船，避免依赖图片素材
        self.image = pygame.Surface((76, 58), pygame.SRCALPHA)
        self._draw_ship_image()
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect.y -= 18

        self.x = float(self.rect.x)
        self.moving_right = False
        self.moving_left = False

    def _draw_ship_image(self):
        """绘制简洁的三角飞船。"""
        body_color = (80, 185, 255)
        wing_color = (38, 95, 190)
        flame_color = (255, 135, 55)
        outline_color = (220, 245, 255)

        pygame.draw.polygon(self.image, wing_color, [(8, 50), (38, 8), (68, 50)])
        pygame.draw.polygon(self.image, body_color, [(22, 48), (38, 4), (54, 48)])
        pygame.draw.polygon(self.image, flame_color, [(30, 50), (38, 58), (46, 50)])
        pygame.draw.line(self.image, outline_color, (38, 4), (8, 50), 2)
        pygame.draw.line(self.image, outline_color, (38, 4), (68, 50), 2)
        pygame.draw.circle(self.image, (230, 250, 255), (38, 31), 6)

    def update(self):
        """根据移动标志更新飞船位置。"""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x

    def blitme(self):
        """在屏幕上绘制飞船。"""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """把飞船放回屏幕底部中央。"""
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect.y -= 18
        self.x = float(self.rect.x)
