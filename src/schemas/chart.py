"""
chart.py —— 「一张命盘」在程序里长什么样

为什么要专门定义？
    因为排盘 Agent 的输出，要被后面 5 个 Agent 反复读取。
    大家约定好同一个格式，就不会出现「我以为你给的是 A，结果是 B」。
"""

from dataclasses import dataclass, field


@dataclass
class Palace:
    """十二宫中的一宫。"""
    name: str                    # 宫名：命宫 / 兄弟 / 夫妻 / 子女 ...
    branch: str                  # 地支：子丑寅卯 ...
    palace_gan: str = ""         # 宫干（飞星派要用）
    main_stars: list[str] = field(default_factory=list)    # 主星
    minor_stars: list[str] = field(default_factory=list)   # 辅星、煞星、杂曜
    sihua: dict[str, str] = field(default_factory=dict)    # {"禄": "廉贞", ...}


@dataclass
class Chart:
    """一张完整的紫微命盘。"""
    gender: str = ""
    ganzhi: dict[str, str] = field(default_factory=dict)   # 四柱干支
    wuxing_ju: str = ""                                    # 五行局，如「水二局」
    ming_palace: str = ""                                  # 命宫地支
    shen_palace: str = ""                                  # 身宫地支
    palaces: list[Palace] = field(default_factory=list)    # 十二宫
    da_xian: list[dict] = field(default_factory=list)      # 大限
    meta: dict = field(default_factory=dict)               # 出生信息等原始资料
