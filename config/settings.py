"""
settings.py —— 全局设置（模型、开关、路径）

把「会变的东西」集中放一个地方，是工程上很重要的习惯。
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 模型
MODEL = os.getenv("MODEL", "claude-sonnet-4-5")
API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# 路径
SKILLS_DIR = ROOT / "skills"
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"

# 默认启用的流派
DEFAULT_SCHOOLS = ["三合派", "飞星派", "钦天四化", "中州派"]

# 是否并行跑流派 Agent
PARALLEL = True
