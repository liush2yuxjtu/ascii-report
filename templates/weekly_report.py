"""
周报模板 - ASCII Art Weekly Report Generator

默认行宽: 38字符
"""

from typing import List, Tuple, Optional
from datetime import datetime


class WeeklyReport:
    """ASCII艺术周报生成器"""
    
    # 常量定义
    WIDTH = 38
    CONTENT_WIDTH = 34  # 内容区宽度（不含边框）
    
    def __init__(self, title: Optional[str] = None):
        """
        初始化周报
        
        Args:
            title: 周报标题，默认为"周报 YYYY-MM-DD"
        """
        self.title = title or f"周报 {datetime.now().strftime('%Y-%m-%d')}"
        self.sections: List[Tuple[str, List[str]]] = []
    
    def _calc_text_width(self, text: str) -> int:
        """
        计算文本显示宽度（中文算2字符）
        
        Args:
            text: 输入文本
            
        Returns:
            显示宽度
        """
        width = 0
        for char in text:
            if ord(char) > 127:  # 中文字符
                width += 2
            else:
                width += 1
        return width
    
    def _pad_text(self, text: str, width: int, align: str = "left") -> str:
        """
        填充文本到指定宽度
        
        Args:
            text: 原始文本
            width: 目标宽度
            align: 对齐方式 (left, center, right)
            
        Returns:
            填充后的文本
        """
        text_width = self._calc_text_width(text)
        
        if text_width > width:
            # 超长文本截断
            result = ""
            current_width = 0
            for char in text:
                char_width = 2 if ord(char) > 127 else 1
                if current_width + char_width + 3 > width:  # 预留3字符给"..."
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
        else:  # left
            return text + " " * padding
    
    def add_section(self, title: str, items: List[str], status: Optional[List[bool]] = None):
        """
        添加章节
        
        Args:
            title: 章节标题
            items: 条目列表
            status: 完成状态列表（可选），True表示已完成
        """
        if status is None:
            status = [None] * len(items)
        
        self.sections.append((title, list(zip(items, status))))
    
    def _render_border(self, char: str = "-") -> str:
        """渲染边框线"""
        return "+" + char * (self.WIDTH - 2) + "+"
    
    def _render_title(self) -> List[str]:
        """渲染标题"""
        lines = [
            self._render_border(),
            "|" + self._pad_text(self.title, self.WIDTH - 2, "center") + "|",
            self._render_border("=")
        ]
        return lines
    
    def _render_section(self, title: str, items: List[Tuple[str, Optional[bool]]]) -> List[str]:
        """
        渲染单个章节
        
        Args:
            title: 章节标题
            items: (内容, 状态) 列表
            
        Returns:
            渲染后的行列表
        """
        lines = []
        
        # 章节标题（缩进2字符）
        lines.append("|" + self._pad_text("  " + title, self.WIDTH - 2, "left") + "|")
        
        # 条目列表（缩进4字符）
        for item, status in items:
            # 状态标记
            if status is True:
                prefix = "    [x] "
            elif status is False:
                prefix = "    [ ] "
            else:
                prefix = "    [-] "
            
            # 计算可用宽度
            available_width = self.WIDTH - 2 - self._calc_text_width(prefix)
            
            # 处理超长文本
            padded_item = self._pad_text(prefix + item, self.WIDTH - 2, "left")
            lines.append("|" + padded_item + "|")
        
        return lines
    
    def render(self) -> str:
        """
        渲染完整周报
        
        Returns:
            ASCII艺术周报字符串
        """
        lines = []
        
        # 标题
        lines.extend(self._render_title())
        
        # 各个章节
        for i, (title, items) in enumerate(self.sections):
            lines.extend(self._render_section(title, items))
            # 章节间空行（最后一个章节后不加）
            if i < len(self.sections) - 1:
                lines.append("|" + " " * (self.WIDTH - 2) + "|")
        
        # 底部边框
        lines.append(self._render_border())
        
        return "\n".join(lines)
    
    def __str__(self) -> str:
        """字符串表示"""
        return self.render()


# 便捷函数
def quick_report(title: str, sections: dict) -> str:
    """
    快速生成周报
    
    Args:
        title: 周报标题
        sections: {章节名: [条目列表]} 字典
        
    Returns:
        渲染后的周报字符串
        
    Example:
        >>> report = quick_report("周报", {
        ...     "本周完成": ["任务1", "任务2"],
        ...     "下周计划": ["任务3"]
        ... })
        >>> print(report)
    """
    report = WeeklyReport(title)
    for section_title, items in sections.items():
        report.add_section(section_title, items)
    return report.render()


# 示例用法
if __name__ == "__main__":
    # 示例1：基础用法
    report = WeeklyReport("周报 2024-W02")
    report.add_section(
        "本周完成",
        ["功能A开发完成", "Bug修复3个", "文档更新"],
        status=[True, True, True]
    )
    report.add_section(
        "下周计划",
        ["功能B开始开发", "代码审查", "性能优化"],
        status=[False, False, False]
    )
    report.add_section(
        "遇到的问题",
        ["第三方库兼容性问题待解决"]
    )
    
    print("=" * 40)
    print("示例1：基础周报")
    print("=" * 40)
    print(report.render())
    
    # 示例2：快速生成
    print("\n" + "=" * 40)
    print("示例2：快速生成")
    print("=" * 40)
    quick = quick_report("周报 2024-W03", {
        "本周完成": ["API接口开发", "数据库设计"],
        "下周计划": ["前端页面开发", "接口联调"],
        "风险项": ["进度可能延迟1天"]
    })
    print(quick)
