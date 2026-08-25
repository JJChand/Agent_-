"""
中州派 Agent

看盘角度：王亭之中州派体系，重「星系组合 + 大限流年的推移」。
"""

from src.core.base_agent import BaseAgent, AgentResult


class ZhongzhouAgent(BaseAgent):
    name = "中州派Agent"
    skill_path = "skills/zhongzhou_method/SKILL.md"

    def run(self, payload: dict) -> AgentResult:
        # TODO
        raise NotImplementedError
