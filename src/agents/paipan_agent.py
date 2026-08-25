"""
排盘 Agent —— 整个系统的第一棒

职责：把「出生信息」变成「一张紫微斗数命盘」。
特点：这一步几乎不需要 AI 发挥，它是**算**出来的，不是**猜**出来的，
      所以它主要是去调用 tools/paipan.py 这个计算工具。
"""

from src.core.base_agent import BaseAgent, AgentResult


class PaipanAgent(BaseAgent):
    name = "排盘Agent"
    skill_path = "skills/paipan_rules/SKILL.md"

    def run(self, payload: dict) -> AgentResult:
        """
        输入 payload 形如：
            {"solar_date": "1999-08-15", "hour": 14, "gender": "女", "calendar": "solar"}
        输出 AgentResult.raw 里放一张 Chart（见 src/schemas/chart.py）
        """
        # TODO: 1) 调用 src/tools/paipan.py 的 build_chart()
        # TODO: 2) 做一次自检（十二宫是否齐全、主星是否落宫）
        # TODO: 3) 包成 AgentResult 返回
        raise NotImplementedError
