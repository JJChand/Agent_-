"""
钦天四化 Agent

看盘角度：用钦天门的四化口诀体系，重「象、义、事」的层层推演。
"""

from src.core.base_agent import BaseAgent, AgentResult


class QintianAgent(BaseAgent):
    name = "钦天四化Agent"
    skill_path = "skills/qintian_method/SKILL.md"

    def run(self, payload: dict) -> AgentResult:
        # TODO
        raise NotImplementedError
