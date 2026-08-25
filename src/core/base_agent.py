"""
base_agent.py —— 所有 Agent 的「共同祖先」

一句话：这里定义了「一个 Agent 长什么样」。
后面每一个具体的 Agent（排盘、三合、飞星……）都继承这个类，
只需要填自己的三样东西：名字、要读哪个 skill、拿到输入后做什么。
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AgentResult:
    """一个 Agent 干完活之后交出来的东西（统一格式，方便下游接手）。"""
    agent_name: str          # 谁做的
    content: str             # 主要输出（自然语言解读）
    evidence: list[str] = field(default_factory=list)   # 依据了盘面的哪些点
    confidence: float = 0.0  # 自评把握度 0~1
    raw: dict[str, Any] = field(default_factory=dict)   # 备用的结构化数据


class BaseAgent:
    """所有 Agent 的基类。"""

    name: str = "base"          # Agent 的名字
    skill_path: str = ""        # 这个 Agent 要加载的技能卡路径（skills/xxx/SKILL.md）

    def __init__(self, model: str | None = None):
        self.model = model
        # TODO: 在这里初始化 Agent SDK 的 client

    def load_skill(self) -> str:
        """把 skills/ 下的技能卡读进来，拼进 system prompt。"""
        # TODO: 读取 self.skill_path 的文本并返回
        raise NotImplementedError

    def build_prompt(self, payload: dict) -> str:
        """把输入（盘面 + 问题）组装成给模型看的 prompt。"""
        # TODO
        raise NotImplementedError

    def run(self, payload: dict) -> AgentResult:
        """执行一次任务，返回统一格式的结果。"""
        # TODO: 调用模型 → 解析输出 → 包成 AgentResult
        raise NotImplementedError
