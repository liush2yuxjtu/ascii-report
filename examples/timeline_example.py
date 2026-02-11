#!/usr/bin/env python3
"""时间线生成示例"""

import sys
sys.path.insert(0, '..')

from ascii_report import ReportGenerator


def main():
    gen = ReportGenerator()
    
    # 示例1：项目里程碑
    print("=" * 40)
    print("示例1：项目里程碑")
    print("=" * 40)
    timeline1 = gen.timeline(
        title="Q1项目里程碑",
        events=[
            ("1月", "项目启动"),
            ("2月", "需求评审"),
            ("3月", "V1.0上线")
        ]
    )
    print(timeline1)
    print()
    
    # 示例2：个人成长
    print("=" * 40)
    print("示例2：个人成长路线")
    print("=" * 40)
    timeline2 = gen.timeline(
        title="2025学习计划",
        events=[
            ("Q1", "Python进阶"),
            ("Q2", "系统设计"),
            ("Q3", "云原生技术"),
            ("Q4", "AI应用开发")
        ]
    )
    print(timeline2)
    print()
    
    # 示例3：产品迭代
    print("=" * 40)
    print("示例3：产品迭代计划")
    print("=" * 40)
    timeline3 = gen.timeline(
        title="产品迭代计划",
        events=[
            ("v1.0", "基础功能"),
            ("v1.1", "性能优化"),
            ("v1.2", "新增模块"),
            ("v2.0", "重大升级")
        ]
    )
    print(timeline3)


if __name__ == '__main__':
    main()
