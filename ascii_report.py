#!/usr/bin/env python3
"""
ascii-report - 用于生成38字符行宽ASCII art汇报流程图的Python工具

作者: ascii-report Contributors
许可证: MIT
"""

import argparse
import textwrap
from typing import List, Tuple, Optional


class ReportGenerator:
    """ASCII 报告生成器"""
    
    def __init__(self, width: int = 38):
        """
        初始化生成器
        
        Args:
            width: 总宽度（包含边框），默认38
        """
        self.width = width
        self.content_width = width - 2  # 减去左右边框
    
    def _border_line(self, char: str = '-') -> str:
        """生成边框线"""
        return '+' + char * (self.width - 2) + '+'
    
    def _content_line(self, content: str, align: str = 'left') -> str:
        """
        生成内容行
        
        Args:
            content: 内容文本
            align: 对齐方式 ('left', 'center', 'right')
        """
        content = content[:self.content_width]  # 截断过长内容
        
        if align == 'center':
            padded = content.center(self.content_width)
        elif align == 'right':
            padded = content.rjust(self.content_width)
        else:
            padded = content.ljust(self.content_width)
        
        return '|' + padded + '|'
    
    def _empty_line(self) -> str:
        """生成空行"""
        return '|' + ' ' * (self.width - 2) + '|'
    
    def weekly(self, title: str, week: str, items: List[str]) -> str:
        """
        生成周报
        
        Args:
            title: 周报标题
            week: 周次（如 "W10"）
            items: 本周完成事项列表
        """
        lines = []
        lines.append(self._border_line())
        
        # 标题行
        header = f"{title} - {week}"
        lines.append(self._content_line(header, 'center'))
        lines.append(self._border_line('-'))
        
        # 内容
        lines.append(self._content_line("本周完成："))
        for item in items:
            # 处理长文本换行
            wrapped = textwrap.wrap(item, self.content_width - 4)
            for i, line in enumerate(wrapped):
                prefix = "✓ " if i == 0 else "  "
                lines.append(self._content_line(f"{prefix}{line}"))
        
        lines.append(self._border_line())
        return '\n'.join(lines)
    
    def flowchart(self, title: str, steps: List[str]) -> str:
        """
        生成流程图
        
        Args:
            title: 流程图标题
            steps: 流程步骤列表
        """
        lines = []
        lines.append(self._border_line())
        lines.append(self._content_line(title, 'center'))
        lines.append(self._border_line('-'))
        lines.append(self._empty_line())
        
        # 构建水平流程
        if len(steps) <= 4:
            # 短流程：水平排列
            step_boxes = [f"[{step}]" for step in steps]
            flow_line = " --> ".join(step_boxes)
            # 居中
            padding = (self.content_width - len(flow_line)) // 2
            centered_flow = " " * padding + flow_line
            lines.append(self._content_line(centered_flow))
        else:
            # 长流程：垂直排列
            for i, step in enumerate(steps):
                step_str = f"  [{i+1}] {step}"
                lines.append(self._content_line(step_str))
                if i < len(steps) - 1:
                    lines.append(self._content_line("      ↓"))
        
        lines.append(self._empty_line())
        lines.append(self._border_line())
        return '\n'.join(lines)
    
    def timeline(self, title: str, events: List[Tuple[str, str]]) -> str:
        """
        生成时间线
        
        Args:
            title: 时间线标题
            events: (时间, 事件) 元组列表
        """
        lines = []
        lines.append(self._border_line())
        lines.append(self._content_line(title, 'center'))
        lines.append(self._border_line('-'))
        lines.append(self._empty_line())
        
        for time, event in events:
            # 时间线格式: 时间 ──● 事件
            timeline_str = f"{time:>4} ──● {event}"
            lines.append(self._content_line(timeline_str))
            lines.append(self._content_line("     │"))
        
        # 移除最后一个连接符
        if lines[-1] == self._content_line("     │"):
            lines.pop()
        
        lines.append(self._empty_line())
        lines.append(self._border_line())
        return '\n'.join(lines)
    
    def box(self, title: str, content: List[str]) -> str:
        """
        生成通用信息框
        
        Args:
            title: 标题
            content: 内容行列表
        """
        lines = []
        lines.append(self._border_line())
        lines.append(self._content_line(title, 'center'))
        lines.append(self._border_line('-'))
        
        for item in content:
            # 处理换行
            wrapped = textwrap.wrap(item, self.content_width)
            for line in wrapped:
                lines.append(self._content_line(f"  {line}"))
        
        lines.append(self._border_line())
        return '\n'.join(lines)


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description='生成 ASCII art 汇报流程图',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s weekly -t "项目周报" -w "W10" -i "完成任务A" "开始任务B"
  %(prog)s flowchart -t "审批流程" -s "提交" "审核" "批准"
  %(prog)s timeline -t "里程碑" -e "1月:立项" "3月:开发" "6月:上线"
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # weekly 命令
    weekly_parser = subparsers.add_parser('weekly', help='生成周报')
    weekly_parser.add_argument('-t', '--title', default='周报', help='周报标题')
    weekly_parser.add_argument('-w', '--week', default='W1', help='周次')
    weekly_parser.add_argument('-i', '--items', nargs='+', required=True, help='本周完成事项')
    
    # flowchart 命令
    flow_parser = subparsers.add_parser('flowchart', help='生成流程图')
    flow_parser.add_argument('-t', '--title', default='流程图', help='流程图标题')
    flow_parser.add_argument('-s', '--steps', nargs='+', required=True, help='流程步骤')
    
    # timeline 命令
    timeline_parser = subparsers.add_parser('timeline', help='生成时间线')
    timeline_parser.add_argument('-t', '--title', default='时间线', help='时间线标题')
    timeline_parser.add_argument('-e', '--events', nargs='+', required=True, 
                                help='事件列表（格式：时间:事件）')
    
    # box 命令
    box_parser = subparsers.add_parser('box', help='生成信息框')
    box_parser.add_argument('-t', '--title', default='信息', help='标题')
    box_parser.add_argument('-c', '--content', nargs='+', required=True, help='内容')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    gen = ReportGenerator()
    
    if args.command == 'weekly':
        print(gen.weekly(args.title, args.week, args.items))
    elif args.command == 'flowchart':
        print(gen.flowchart(args.title, args.steps))
    elif args.command == 'timeline':
        events = []
        for event_str in args.events:
            if ':' in event_str:
                time, desc = event_str.split(':', 1)
                events.append((time, desc))
            else:
                events.append(('', event_str))
        print(gen.timeline(args.title, events))
    elif args.command == 'box':
        print(gen.box(args.title, args.content))


if __name__ == '__main__':
    main()
