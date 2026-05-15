# Alien Invasion

一个使用 Python + pygame 编写的经典小游戏《外星人入侵》。玩家控制底部飞船，发射子弹击落不断下降的外星人舰队。

## 项目结构

```text
alien_invasion/
├── alien_invasion.py
├── settings.py
├── ship.py
├── bullet.py
├── alien.py
├── game_stats.py
├── scoreboard.py
├── button.py
├── requirements.txt
└── README.md
```

## 环境要求

- Python 3.10+
- pygame 2.x

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行游戏

```bash
python alien_invasion.py
```

## 打包成 Windows 软件

先进入安装了 pygame 的 conda 环境，例如：

```bash
conda activate kw
cd D:\python\外星人入侵\alien_invasion
```

安装 PyInstaller：

```bash
pip install pyinstaller
```

执行打包脚本：

```bash
build_exe.bat
```

打包完成后，可执行程序位于：

```text
dist\AlienInvasion\AlienInvasion.exe
```

把整个 `dist\AlienInvasion` 文件夹复制到没有安装 Python 的 Windows 电脑上，即可双击 `AlienInvasion.exe` 运行。

## 操作方式

- `←` / `→` 或 `A` / `D`：控制飞船左右移动
- `Space`：发射子弹
- `P` / `Enter` / 点击按钮：开始游戏或重新开始
- `Esc`：退出游戏

## 玩法说明

- 击中外星人会获得分数。
- 清空一波外星人后进入下一关，外星人移动速度和下降速度会提升。
- 外星人碰到飞船或到达屏幕底部时，玩家损失一条生命。
- 生命耗尽后游戏结束，可以按 `P` 重新开始。
- 最高分会保存到本地 `high_score.json` 文件中。
