#!/usr/bin/env python3
"""周报生成示例"""

import sys
sys.path.insert(0, '..')

from ascii_report import ReportGenerator


def main():
    gen = ReportGenerator()
    
    # 示例1：简单周报
    print("=" * 40)
    print("示例1：项目周报")
    print("=" * 40)
    report1 = gen.weekly(
        title="项目周报",
        week="W10",
        items=[
            "完成用户管理模块开发",
            "修复登录页面的3个bug",
            "编写API文档"
        ]
    )
    print(report1)
    print()
    
    # 示例2：个人周报
    print("=" * 40)
    print("示例2：个人周报")
    print("=" * 40)
    report2 = gen.weekly(
        title="个人周报",
        week="第12周",
        items=[
            "学习Python asyncio",
            "完成算法练习20题",
            "阅读《Clean Code》第3章"
        ]
    )
    print(report2)
    print()
    
    # 示例3：团队周报
    print("=" * 40)
    print("示例3：团队周报")
    print("=" * 40)
    report3 = gen.weekly(
        title="前端组周报",
        week="2025-W08",
        items=[
            "完成首页重构，性能提升30%",
            "封装了5个通用组件",
            "Code Review 15个PR"
        ]
    )
    print(report3)


if __name__ == '__main__':
    main()
