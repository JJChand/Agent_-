"""
综合 Agent —— 整个系统的最后一棒

职责：拿到四个流派各自的解读，做三件事
  1. 找出「四派都同意」的部分 → 这是最可信的结论
  2. 找出「互相打架」的部分 → 如实呈现分歧，不强行和稀泥
  3. 用普通人听得懂的话，写成一份最终报告

教学要点：这就是多 Agent 系统里最典型的 "aggregator / judge" 角色。
"""

from src.core.base_agent import BaseAgent, AgentResult


class SynthesisAgent(BaseAgent):
    name = "综合Agent"
    skill_path = "skills/report_writing/SKILL.md"

    def run(self, payload: dict) -> AgentResult:
        # payload = {"chart": <Chart>, "question": str, "school_results": [AgentResult, ...]}
        # TODO: 求同 → 存异 → 成文
        raise NotImplementedError
