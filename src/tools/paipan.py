"""
paipan.py —— 排盘计算工具（纯计算，不含 AI）

这是整个系统里唯一「不会胡说八道」的部分：
给定同样的出生信息，它每次算出来的盘必须一模一样。

教学要点：
    凡是能算准的事，就不要交给 AI 猜。
    AI 负责「解读」，代码负责「计算」—— 这叫 Tool（工具）。
"""


def solar_to_lunar(date: str) -> dict:
    """公历 → 农历。返回 {"year":..,"month":..,"day":..,"is_leap":..}"""
    # TODO: 可用 lunar-python / sxtwl 之类的库
    raise NotImplementedError


def get_ganzhi(lunar: dict, hour: int) -> dict:
    """求四柱干支。返回 {"year":"己卯","month":..,"day":..,"hour":..}"""
    # TODO
    raise NotImplementedError


def locate_ming_shen(lunar_month: int, hour_branch: str) -> tuple[str, str]:
    """定命宫、身宫，返回 (命宫地支, 身宫地支)。"""
    # TODO
    raise NotImplementedError


def place_main_stars(wuxing_ju: str, lunar_day: int) -> dict:
    """安十四主星（紫微、天机、太阳……），返回 {宫位地支: [星名, ...]}。"""
    # TODO
    raise NotImplementedError


def place_minor_stars(ganzhi: dict) -> dict:
    """安辅星、煞星、杂曜（左辅右弼、火铃羊陀、禄存天马……）。"""
    # TODO
    raise NotImplementedError


def apply_sihua(year_gan: str) -> dict:
    """生年四化：化禄、化权、化科、化忌各落在哪颗星上。"""
    # TODO
    raise NotImplementedError


def build_chart(birth_info: dict) -> dict:
    """
    对外只暴露这一个函数：出生信息 → 完整命盘。
    内部按顺序调用上面各步。返回结构见 src/schemas/chart.py
    """
    # TODO: 串起上面所有步骤
    raise NotImplementedError
