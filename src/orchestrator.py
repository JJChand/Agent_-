"""
orchestrator.py —— 总指挥（Orchestrator）

这是整个多 Agent 系统的「大脑」，本身不解盘，只负责安排谁先谁后。

流程（三步走）：
    第一步  串行：排盘 Agent 先把命盘算出来（后面所有人都要用它）
    第二步  并行：四个流派 Agent 拿同一张盘，各自独立解读，互不干扰
    第三步  串行：综合 Agent 收齐四份意见，求同存异，写成最终报告

为什么第二步要「并行」且「互不干扰」？
    因为如果让它们互相看对方的答案，就会互相抄，四派意见会变成一派。
    保持独立，才能保留流派差异 —— 这正是我们用多 Agent 的意义。
"""

from src.agents.paipan_agent import PaipanAgent
from src.agents.sanhe_agent import SanheAgent
from src.agents.feixing_agent import FeixingAgent
from src.agents.qintian_agent import QintianAgent
from src.agents.zhongzhou_agent import ZhongzhouAgent
from src.agents.synthesis_agent import SynthesisAgent


class Orchestrator:
    def __init__(self, schools: list[str] | None = None):
        self.paipan = PaipanAgent()
        # 想加/减流派，只改这个字典 —— 其他代码一行都不用动
        self.school_registry = {
            "三合派": SanheAgent(),
            "飞星派": FeixingAgent(),
            "钦天四化": QintianAgent(),
            "中州派": ZhongzhouAgent(),
        }
        self.schools = schools or list(self.school_registry.keys())
        self.synthesis = SynthesisAgent()

    def run(self, birth_info: dict, question: str) -> dict:
        """跑完整条流水线，返回最终报告。"""
        # 第一步：排盘
        # chart_result = self.paipan.run(birth_info)

        # 第二步：四派并行解读
        # school_results = [self.school_registry[s].run({...}) for s in self.schools]
        #   TODO: 用 asyncio.gather / 线程池 改成真正的并行

        # 第三步：综合成文
        # final = self.synthesis.run({...})

        # TODO: 返回 {"chart": ..., "schools": [...], "report": ...}
        raise NotImplementedError
