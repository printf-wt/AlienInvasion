"""Alien Invasion 游戏主入口。"""

import sys
from time import sleep

import pygame

from alien import Alien
from bullet import Bullet
from button import Button
from game_stats import GameStats
from scoreboard import Scoreboard
from settings import Settings
from ship import Ship


class AlienInvasion:
    """管理游戏资源和主循环。"""

    def __init__(self):
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion")
        self.clock = pygame.time.Clock()

        self.stats = GameStats(self)
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self.scoreboard = Scoreboard(self)
        self.play_button = Button(self, "Press P to Play")
        self.restart_button = Button(self, "Press P to Restart")

        self.game_active = False
        self.game_over = False
        self._create_fleet()

    def run_game(self):
        """运行游戏主循环。"""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen()
            self.clock.tick(self.settings.fps)

    def _check_events(self):
        """响应键盘、鼠标和退出事件。"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit_game()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_mouse_button(event.pos)

    def _check_keydown_events(self, event):
        """处理按键按下。"""
        key_text = getattr(event, "unicode", "").lower()
        if event.key in (pygame.K_RIGHT, pygame.K_d):
            self.ship.moving_right = True
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key in (pygame.K_p, pygame.K_RETURN, pygame.K_KP_ENTER) or key_text == "p":
            self._start_game()
        elif event.key == pygame.K_ESCAPE:
            self._quit_game()

    def _check_keyup_events(self, event):
        """处理按键松开。"""
        if event.key in (pygame.K_RIGHT, pygame.K_d):
            self.ship.moving_right = False
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.ship.moving_left = False

    def _check_mouse_button(self, mouse_pos):
        """允许点击提示按钮开始或重新开始游戏。"""
        if self.game_active:
            return

        active_button = self.restart_button if self.game_over else self.play_button
        if active_button.rect.collidepoint(mouse_pos):
            self._start_game()

    def _start_game(self):
        """开始新游戏或在结束后重新开始。"""
        if self.game_active:
            return

        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.scoreboard.prep_score()
        self.scoreboard.prep_high_score()
        self.scoreboard.prep_level()
        self.scoreboard.prep_ships()

        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship.center_ship()

        pygame.mouse.set_visible(False)
        self.game_active = True
        self.game_over = False

    def _fire_bullet(self):
        """创建一颗新子弹。"""
        if not self.game_active:
            return
        if len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self))

    def _update_bullets(self):
        """更新子弹位置，并删除飞出屏幕的子弹。"""
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        """检测子弹和外星人的碰撞。"""
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )

        if collisions:
            aliens_destroyed = sum(len(aliens) for aliens in collisions.values())
            self.stats.score += self.settings.alien_points * aliens_destroyed
            self.scoreboard.prep_score()

            if self.stats.score > self.stats.high_score:
                self.stats.high_score = self.stats.score
                self.stats.save_high_score()
                self.scoreboard.prep_high_score()

        if not self.aliens:
            self._start_next_level()

    def _start_next_level(self):
        """清空一波外星人后进入下一关。"""
        self.bullets.empty()
        self.settings.increase_speed()
        self.stats.level += 1
        self.scoreboard.prep_level()
        self._create_fleet()

    def _create_fleet(self):
        """创建多行外星人舰队。"""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        available_x = self.settings.screen_width - (2 * alien_width)
        number_aliens_x = available_x // (2 * alien_width)

        ship_height = self.ship.rect.height
        available_y = self.settings.screen_height - (4 * alien_height) - ship_height
        number_rows = available_y // (2 * alien_height)

        for row_number in range(number_rows):
            for alien_number in range(number_aliens_x):
                self._create_alien(alien_number, row_number)

    def _create_alien(self, alien_number, row_number):
        """在指定行列创建一个外星人。"""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        alien.x = alien_width + 2 * alien_width * alien_number
        alien.rect.x = alien.x
        alien.rect.y = alien_height + 2 * alien_height * row_number
        self.aliens.add(alien)

    def _update_aliens(self):
        """更新外星人舰队位置。"""
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        self._check_aliens_bottom()

    def _check_fleet_edges(self):
        """外星人碰到屏幕边缘时，整队下降并转向。"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """让整队外星人下降并改变横向移动方向。"""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _check_aliens_bottom(self):
        """检测是否有外星人到达屏幕底部。"""
        screen_rect = self.screen.get_rect()
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit()
                break

    def _ship_hit(self):
        """飞船被撞或外星人到底时，扣除一条生命。"""
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.scoreboard.prep_ships()

            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False
            self.game_over = True
            pygame.mouse.set_visible(True)
            self.stats.save_high_score()

    def _draw_star_field(self):
        """绘制简单的深色太空背景和星点。"""
        self.screen.fill(self.settings.bg_color)
        for x, y, radius, color in self.settings.stars:
            pygame.draw.circle(self.screen, color, (x, y), radius)

    def _update_screen(self):
        """刷新屏幕上的所有元素。"""
        self._draw_star_field()
        self.ship.blitme()

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)
        self.scoreboard.show_score()

        if not self.game_active:
            if self.game_over:
                self.scoreboard.show_center_message("Game Over", self.restart_button)
            else:
                self.scoreboard.show_center_message("Alien Invasion", self.play_button)

        pygame.display.flip()

    def _quit_game(self):
        """保存最高分并退出。"""
        self.stats.save_high_score()
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()
