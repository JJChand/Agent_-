"""历法与时辰的小工具：真太阳时校正、时辰换算、闰月处理等。"""


def hour_to_branch(hour: int) -> str:
    """24 小时制的小时 → 十二时辰地支（23-1 点为子时……）。"""
    # TODO
    raise NotImplementedError


def true_solar_time(dt: str, longitude: float) -> str:
    """根据经度做真太阳时校正（跨时辰时会影响整张盘）。"""
    # TODO
    raise NotImplementedError
