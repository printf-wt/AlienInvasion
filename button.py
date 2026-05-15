"""提示按钮类。"""

import pygame


class Button:
    """用于开始和重新开始提示的按钮。"""

    def __init__(self, ai_game, msg):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        self.width = 300
        self.height = 64
        self.button_color = (30, 95, 170)
        self.hover_color = (45, 130, 215)
        self.text_color = (245, 250, 255)
        self.font = pygame.font.SysFont("arial", 30, bold=True)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center
        self.rect.y += 25
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """把按钮文字渲染成图片。"""
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """绘制按钮和文字。"""
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.button_color
        pygame.draw.rect(self.screen, color, self.rect, border_radius=8)
        pygame.draw.rect(self.screen, (160, 210, 255), self.rect, 2, border_radius=8)
        self.screen.blit(self.msg_image, self.msg_image_rect)
