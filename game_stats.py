"""游戏统计信息和最高分保存。"""

import json
from pathlib import Path


class GameStats:
    """跟踪分数、生命、等级和最高分。"""

    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.high_score_path = Path(__file__).with_name("high_score.json")
        self.high_score = self.load_high_score()
        self.reset_stats()

    def reset_stats(self):
        """初始化新游戏会变化的数据。"""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def load_high_score(self):
        """从本地 JSON 文件读取最高分。"""
        if not self.high_score_path.exists():
            return 0

        try:
            data = json.loads(self.high_score_path.read_text(encoding="utf-8"))
            return int(data.get("high_score", 0))
        except (json.JSONDecodeError, OSError, ValueError):
            return 0

    def save_high_score(self):
        """把最高分保存到本地 high_score.json。"""
        data = {"high_score": int(self.high_score)}
        self.high_score_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )
