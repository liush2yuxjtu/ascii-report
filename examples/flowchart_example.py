#!/usr/bin/env python3
"""流程图生成示例"""

import sys
sys.path.insert(0, '..')

from ascii_report import ReportGenerator


def main():
    gen = ReportGenerator()
    
    # 示例1：审批流程
    print("=" * 40)
    print("示例1：请假审批流程")
    print("=" * 40)
    flow1 = gen.flowchart(
        title="请假审批流程",
        steps=["提交", "部门审核", "HR审批", "完成"]
    )
    print(flow1)
    print()
    
    # 示例2：开发流程
    print("=" * 40)
    print("示例2：开发流程")
    print("=" * 40)
    flow2 = gen.flowchart(
        title="敏捷开发流程",
        steps=["需求", "开发", "测试", "部署"]
    )
    print(flow2)
    print()
    
    # 示例3：长流程
    print("=" * 40)
    print("示例3：项目立项流程")
    print("=" * 40)
    flow3 = gen.flowchart(
        title="项目立项流程",
        steps=["提案", "评审", "预算", "审批", "启动", "执行"]
    )
    print(flow3)


if __name__ == '__main__':
    main()
