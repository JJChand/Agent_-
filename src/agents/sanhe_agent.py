"""
三合派 Agent

看盘角度：重「星曜庙旺 + 三方四正 + 格局」。
先看命宫主星，再把三方四正（对宫、财帛、官禄）一起看，判断格局成败。
"""

from src.core.base_agent import BaseAgent, AgentResult


class SanheAgent(BaseAgent):
    name = "三合派Agent"
    skill_path = "skills/sanhe_method/SKILL.md"

    def run(self, payload: dict) -> AgentResult:
        # payload = {"chart": <Chart>, "question": "今年事业如何？"}
        # TODO: 按三合派方法解读，输出结论 + 依据
        raise NotImplementedError
