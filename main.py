"""
main.py —— 程序入口（从这里开始跑）

用法：
    python main.py
"""

from src.orchestrator import Orchestrator


def main():
    # 1) 准备输入：出生信息 + 想问的问题
    birth_info = {
        "calendar": "solar",     # solar=公历, lunar=农历
        "date": "1999-08-15",
        "hour": 14,              # 24 小时制，用于定时辰
        "gender": "女",
        "birthplace": "香港",     # 用于真太阳时校正（可选）
    }
    question = "我今年的事业运势如何？"

    # 2) 交给总指挥
    orchestrator = Orchestrator()
    result = orchestrator.run(birth_info, question)

    # 3) 打印/保存报告
    print(result)


if __name__ == "__main__":
    main()
