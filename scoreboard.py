"""分数板和居中文字显示。"""

import pygame


class Scoreboard:
    """显示分数、最高分、等级和生命。"""

    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        self.text_color = (230, 240, 255)
        self.dim_color = (140, 165, 200)
        self.font = pygame.font.SysFont("arial", 28)
        self.big_font = pygame.font.SysFont("arial", 76, bold=True)

        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        """把当前分数渲染成图片。"""
        rounded_score = round(self.stats.score, -1)
        score_str = f"Score: {rounded_score:,}"
        self.score_image = self.font.render(score_str, True, self.text_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 24
        self.score_rect.top = 18

    def prep_high_score(self):
        """把最高分渲染成图片。"""
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"High Score: {high_score:,}"
        self.high_score_image = self.font.render(
            high_score_str, True, self.dim_color
        )
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = 18

    def prep_level(self):
        """把等级渲染成图片。"""
        level_str = f"Level: {self.stats.level}"
        self.level_image = self.font.render(level_str, True, self.text_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_ships(self):
        """准备生命显示文本。"""
        ships_str = f"Lives: {self.stats.ships_left}"
        self.ships_image = self.font.render(ships_str, True, self.text_color)
        self.ships_rect = self.ships_image.get_rect()
        self.ships_rect.left = 24
        self.ships_rect.top = 18

    def show_score(self):
        """绘制所有状态信息。"""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.ships_image, self.ships_rect)

    def show_center_message(self, title, button):
        """绘制开始或结束界面的居中提示。"""
        title_image = self.big_font.render(title, True, self.text_color)
        title_rect = title_image.get_rect()
        title_rect.centerx = self.screen_rect.centerx
        title_rect.centery = self.screen_rect.centery - 75
        self.screen.blit(title_image, title_rect)
        button.draw_button()
