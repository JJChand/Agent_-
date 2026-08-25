"""report.py —— 最终交给用户的报告格式。"""

from dataclasses import dataclass, field


@dataclass
class SchoolOpinion:
    """某一个流派的意见。"""
    school: str
    conclusion: str
    evidence: list[str] = field(default_factory=list)
    confidence: float = 0.0


@dataclass
class Report:
    question: str = ""
    consensus: list[str] = field(default_factory=list)     # 各派一致的结论
    divergence: list[str] = field(default_factory=list)    # 各派分歧之处
    opinions: list[SchoolOpinion] = field(default_factory=list)
    summary: str = ""                                      # 白话总结
    disclaimer: str = "本报告为传统命理文化的推演，仅供参考，不构成任何医疗、法律或投资建议。"
