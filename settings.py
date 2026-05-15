"""保存 Alien Invasion 的所有配置。"""

import random


class Settings:
    """存储游戏中所有静态和动态设置。"""

    def __init__(self):
        # 屏幕设置
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (9, 12, 28)
        self.fps = 60

        # 飞船设置
        self.ship_limit = 3

        # 子弹设置
        self.bullet_width = 5
        self.bullet_height = 18
        self.bullet_color = (90, 220, 255)
        self.bullets_allowed = 4

        # 游戏节奏
        self.speedup_scale = 1.16
        self.score_scale = 1.5

        # 固定星空，避免每帧随机闪烁
        self.stars = self._generate_stars(140)
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """初始化会随等级变化的设置。"""
        self.ship_speed = 6.0
        self.bullet_speed = 9.0
        self.alien_speed = 1.25
        self.fleet_drop_speed = 12
        self.fleet_direction = 1
        self.alien_points = 50

    def increase_speed(self):
        """提升下一关速度和得分。"""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.fleet_drop_speed = max(1, int(self.fleet_drop_speed * self.speedup_scale))
        self.alien_points = int(self.alien_points * self.score_scale)

    def _generate_stars(self, count):
        """生成背景星点坐标。"""
        stars = []
        for _ in range(count):
            x = random.randint(0, self.screen_width - 1)
            y = random.randint(0, self.screen_height - 1)
            radius = random.choice((1, 1, 1, 2))
            brightness = random.randint(110, 235)
            color = (brightness, brightness, min(255, brightness + 20))
            stars.append((x, y, radius, color))
        return stars
