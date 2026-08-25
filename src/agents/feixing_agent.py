"""
飞星派 Agent

看盘角度：重「四化飞星」。
以生年四化为起点，宫干自化、飞入飞出，讲的是「人事之间的因果流动」。
"""

from src.core.base_agent import BaseAgent, AgentResult


class FeixingAgent(BaseAgent):
    name = "飞星派Agent"
    skill_path = "skills/feixing_method/SKILL.md"

    def run(self, payload: dict) -> AgentResult:
        # TODO: 计算飞化路径 → 解读
        raise NotImplementedError
