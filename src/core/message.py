"""
message.py —— Agent 之间传话用的「信封」格式

多 Agent 系统里最容易乱的就是「谁把什么给了谁」。
统一用这个结构，就永远不会乱。
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Message:
    sender: str                                  # 发送方 Agent 名字
    receiver: str                                # 接收方 Agent 名字
    topic: str                                   # 这条消息在说什么，例如 "chart_ready"
    payload: dict[str, Any] = field(default_factory=dict)   # 真正的内容
