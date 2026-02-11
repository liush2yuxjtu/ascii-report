"""
项目流程图和时间线模板 - ASCII Art Project Flow & Timeline

默认行宽: 38字符
"""

from typing import List, Tuple, Optional
from enum import Enum


class StepStatus(Enum):
    """步骤状态枚举"""
    DONE = "done"       # 已完成
    ACTIVE = "active"   # 进行中
    PENDING = "pending" # 待开始
    BLOCKED = "blocked" # 阻塞


class ProjectFlow:
    """ASCII艺术项目流程图生成器"""
    
    WIDTH = 38
    CONTENT_WIDTH = 34
    BOX_WIDTH = 14  # 流程框宽度
    
    # 状态标记
    STATUS_MARKS = {
        StepStatus.DONE: "[x]",
        StepStatus.ACTIVE: "[*]",
        StepStatus.PENDING: "[ ]",
        StepStatus.BLOCKED: "[!]"
    }
    
    # 状态符号（流程图中使用）
    STATUS_SYMBOLS = {
        StepStatus.DONE: "O",
        StepStatus.ACTIVE: "@",
        StepStatus.PENDING: "o",
        StepStatus.BLOCKED: "X"
    }
    
    def __init__(self, title: str = "项目流程"):
        """
        初始化流程图
        
        Args:
            title: 流程图标题
        """
        self.title = title
        self.steps: List[Tuple[str, StepStatus, Optional[str]]] = []
    
    def _calc_text_width(self, text: str) -> int:
        """计算文本显示宽度（中文算2字符）"""
        width = 0
        for char in text:
            if ord(char) > 127:
                width += 2
            else:
                width += 1
        return width
    
    def _pad_text(self, text: str, width: int, align: str = "left") -> str:
        """填充文本到指定宽度"""
        text_width = self._calc_text_width(text)
        
        if text_width > width:
            result = ""
            current_width = 0
            for char in text:
                char_width = 2 if ord(char) > 127 else 1
                if current_width + char_width + 3 > width:
                    result += "..."
                    break
                result += char
                current_width += char_width
            return result
        
        padding = width - text_width
        
        if align == "center":
            left_pad = padding // 2
            right_pad = padding - left_pad
            return " " * left_pad + text + " " * right_pad
        elif align == "right":
            return " " * padding + text
        else:
            return text + " " * padding
    
    def add_step(self, name: str, status: str = "pending", note: Optional[str] = None):
        """
        添加流程步骤
        
        Args:
            name: 步骤名称
            status: 状态 (done/active/pending/blocked)
            note: 备注信息
        """
        status_enum = StepStatus(status.lower())
        self.steps.append((name, status_enum, note))
    
    def _render_border(self, char: str = "-") -> str:
        """渲染边框线"""
        return "+" + char * (self.WIDTH - 2) + "+"
    
    def _render_title(self) -> List[str]:
        """渲染标题"""
        return [
            self._render_border(),
            "|" + self._pad_text(self.title, self.WIDTH - 2, "center") + "|",
            self._render_border("=")
        ]
    
    def _render_box(self, text: str, symbol: str) -> List[str]:
        """
        渲染流程框
        
        Args:
            text: 框内文字
            symbol: 状态符号
            
        Returns:
            框的各行
        """
        lines = []
        # 顶部边框
        lines.append("+" + "-" * self.BOX_WIDTH + "+")
        # 内容行
        padded_text = self._pad_text(text, self.BOX_WIDTH - 2, "center")
        lines.append("| " + padded_text + " | " + symbol)
        # 底部边框
        lines.append("+" + "-" * self.BOX_WIDTH + "+")
        return lines
    
    def _render_connector(self) -> str:
        """渲染连接线"""
        return " " * (self.BOX_WIDTH // 2) + "|"
    
    def _render_arrow_down(self) -> str:
        """渲染向下箭头"""
        return " " * (self.BOX_WIDTH // 2) + "v"
    
    def render(self) -> str:
        """
        渲染完整流程图
        
        Returns:
            ASCII艺术流程图字符串
        """
        lines = []
        
        # 标题
        lines.extend(self._render_title())
        
        # 流程步骤
        for i, (name, status, note) in enumerate(self.steps):
            symbol = self.STATUS_SYMBOLS[status]
            
            # 渲染流程框
            box_lines = self._render_box(name, symbol)
            for box_line in box_lines:
                lines.append("| " + self._pad_text(box_line, self.WIDTH - 4) + " |")
            
            # 如果不是最后一步，添加连接线
            if i < len(self.steps) - 1:
                lines.append("| " + self._pad_text(self._render_connector(), self.WIDTH - 4) + " |")
                lines.append("| " + self._pad_text(self._render_arrow_down(), self.WIDTH - 4) + " |")
            
            # 备注信息
            if note:
                note_text = f"  ({note})"
                lines.append("| " + self._pad_text(note_text, self.WIDTH - 4) + " |")
        
        # 底部边框
        lines.append(self._render_border())
        
        return "\n".join(lines)
    
    def render_horizontal(self) -> str:
        """
        渲染横向流程图（紧凑版）
        
        Returns:
            ASCII艺术横向流程图字符串
        """
        lines = []
        
        # 标题
        lines.extend(self._render_title())
        
        # 横向布局：符号 + 名称 + 箭头
        flow_line = "|  "
        for i, (name, status, _) in enumerate(self.steps):
            symbol = self.STATUS_SYMBOLS[status]
            flow_line += f"{symbol} {name}"
            if i < len(self.steps) - 1:
                flow_line += " -> "
        flow_line = flow_line[:self.WIDTH - 1]
        flow_line += " " * (self.WIDTH - len(flow_line) - 1) + "|"
        lines.append(flow_line)
        
        # 图例
        lines.append("|" + " " * (self.WIDTH - 2) + "|")
        legend = "|  图例: O完成 @进行中 o待办 X阻塞"
        legend = legend[:self.WIDTH - 1] + "|"
        lines.append(legend)
        
        # 底部边框
        lines.append(self._render_border())
        
        return "\n".join(lines)
    
    def __str__(self) -> str:
        return self.render()


class Timeline:
    """ASCII艺术时间线生成器"""
    
    WIDTH = 38
    
    def __init__(self, title: str = "时间线"):
        """
        初始化时间线
        
        Args:
            title: 时间线标题
        """
        self.title = title
        self.events: List[Tuple[str, str, Optional[str]]] = []
    
    def _calc_text_width(self, text: str) -> int:
        """计算文本显示宽度"""
        width = 0
        for char in text:
            if ord(char) > 127:
                width += 2
            else:
                width += 1
        return width
    
    def _pad_text(self, text: str, width: int, align: str = "left") -> str:
        """填充文本到指定宽度"""
        text_width = self._calc_text_width(text)
        
        if text_width > width:
            result = ""
            current_width = 0
            for char in text:
                char_width = 2 if ord(char) > 127 else 1
                if current_width + char_width + 3 > width:
                    result += "..."
                    break
                result += char
                current_width += char_width
            return result
        
        padding = width - text_width
        
        if align == "center":
            left_pad = padding // 2
            right_pad = padding - left_pad
            return " " * left_pad + text + " " * right_pad
        elif align == "right":
            return " " * padding + text
        else:
            return text + " " * padding
    
    def add_event(self, date: str, event: str, detail: Optional[str] = None):
        """
        添加时间线事件
        
        Args:
            date: 日期字符串
            event: 事件描述
            detail: 详细信息（可选）
        """
        self.events.append((date, event, detail))
    
    def _render_border(self, char: str = "-") -> str:
        """渲染边框线"""
        return "+" + char * (self.WIDTH - 2) + "+"
    
    def _render_title(self) -> List[str]:
        """渲染标题"""
        return [
            self._render_border(),
            "|" + self._pad_text(self.title, self.WIDTH - 2, "center") + "|",
            self._render_border("=")
        ]
    
    def render(self) -> str:
        """
        渲染完整时间线
        
        Returns:
            ASCII艺术时间线字符串
        """
        lines = []
        
        # 标题
        lines.extend(self._render_title())
        
        # 时间线主体
        for i, (date, event, detail) in enumerate(self.events):
            # 日期行
            date_line = f"  [{date}]"
            lines.append("|" + self._pad_text(date_line, self.WIDTH - 2) + "|")
            
            # 事件行
            event_line = f"    > {event}"
            lines.append("|" + self._pad_text(event_line, self.WIDTH - 2) + "|")
            
            # 详细信息
            if detail:
                detail_line = f"      ({detail})"
                lines.append("|" + self._pad_text(detail_line, self.WIDTH - 2) + "|")
            
            # 事件间分隔（非最后一个事件）
            if i < len(self.events) - 1:
                lines.append("|" + self._pad_text("      |", self.WIDTH - 2) + "|")
        
        # 底部边框
        lines.append(self._render_border())
        
        return "\n".join(lines)
    
    def render_compact(self) -> str:
        """
        渲染紧凑版时间线
        
        Returns:
            紧凑版ASCII艺术时间线字符串
        """
        lines = []
        
        # 标题
        lines.extend(self._render_title())
        
        # 紧凑时间线
        for date, event, _ in self.events:
            line = f"  {date}: {event}"
            lines.append("|" + self._pad_text(line, self.WIDTH - 2) + "|")
        
        # 底部边框
        lines.append(self._render_border())
        
        return "\n".join(lines)
    
    def __str__(self) -> str:
        return self.render()


# 便捷函数
def quick_flow(steps: List[Tuple[str, str]], title: str = "项目流程") -> str:
    """
    快速生成流程图
    
    Args:
        steps: [(步骤名, 状态)] 列表
        title: 流程图标题
        
    Returns:
        渲染后的流程图字符串
        
    Example:
        >>> flow = quick_flow([
        ...     ("需求", "done"),
        ...     ("设计", "done"),
        ...     ("开发", "active"),
        ...     ("测试", "pending"),
        ... ])
        >>> print(flow)
    """
    flow = ProjectFlow(title)
    for name, status in steps:
        flow.add_step(name, status)
    return flow.render()


def quick_timeline(events: List[Tuple[str, str]], title: str = "时间线") -> str:
    """
    快速生成时间线
    
    Args:
        events: [(日期, 事件)] 列表
        title: 时间线标题
        
    Returns:
        渲染后的时间线字符串
        
    Example:
        >>> timeline = quick_timeline([
        ...     ("1/1", "项目启动"),
        ...     ("1/15", "需求评审"),
        ...     ("2/1", "开发完成"),
        ... ])
        >>> print(timeline)
    """
    tl = Timeline(title)
    for date, event in events:
        tl.add_event(date, event)
    return tl.render()


# 示例用法
if __name__ == "__main__":
    # 示例1：纵向项目流程图
    print("=" * 40)
    print("示例1：纵向项目流程图")
    print("=" * 40)
    flow = ProjectFlow("项目开发流程")
    flow.add_step("需求分析", "done")
    flow.add_step("系统设计", "done", "架构评审通过")
    flow.add_step("编码开发", "active")
    flow.add_step("测试验收", "pending")
    flow.add_step("上线发布", "pending")
    print(flow.render())
    
    # 示例2：横向项目流程图
    print("\n" + "=" * 40)
    print("示例2：横向项目流程图")
    print("=" * 40)
    print(flow.render_horizontal())
    
    # 示例3：时间线
    print("\n" + "=" * 40)
    print("示例3：时间线")
    print("=" * 40)
    timeline = Timeline("项目里程碑")
    timeline.add_event("2024-01-01", "项目启动", "团队组建完成")
    timeline.add_event("2024-01-15", "需求评审", "需求文档确认")
    timeline.add_event("2024-02-01", "开发完成", "进入测试阶段")
    timeline.add_event("2024-02-15", "版本发布", "v1.0正式上线")
    print(timeline.render())
    
    # 示例4：紧凑时间线
    print("\n" + "=" * 40)
    print("示例4：紧凑时间线")
    print("=" * 40)
    print(timeline.render_compact())
    
    # 示例5：快速生成
    print("\n" + "=" * 40)
    print("示例5：快速生成")
    print("=" * 40)
    quick = quick_flow([
        ("策划", "done"),
        ("开发", "active"),
        ("测试", "pending"),
        ("上线", "pending")
    ], "快速流程")
    print(quick)
