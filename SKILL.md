# ASCII Report Skill

用于生成38字符行宽的ASCII art汇报流程图。

## 描述

本技能提供一组简单易用的模板和工具，用于生成规范化的ASCII艺术风格汇报图表。适用于周报、项目流程图、时间线等场景，输出结果可直接用于终端显示、代码注释或文档中。

## 何时使用此技能

- 需要快速生成ASCII风格的周报摘要
- 创建项目流程图用于文档或演示
- 生成时间线图表
- 需要纯文本格式的可视化输出（无需图形界面）
- 在代码注释中嵌入流程图
- 终端环境下的可视化展示

## 如何使用

### 基本用法

```python
from skills.ascii_report.templates.weekly_report import WeeklyReport

# 创建周报
report = WeeklyReport()
report.add_section("本周完成", ["功能A开发完成", "Bug修复3个"])
report.add_section("下周计划", ["功能B开始开发", "代码审查"])
print(report.render())
```

### 项目流程图

```python
from skills.ascii_report.templates.project_flow import ProjectFlow

flow = ProjectFlow()
flow.add_step("需求分析", status="done")
flow.add_step("设计", status="done")
flow.add_step("开发", status="active")
flow.add_step("测试", status="pending")
flow.add_step("上线", status="pending")
print(flow.render())
```

### 时间线

```python
from skills.ascii_report.templates.project_flow import Timeline

timeline = Timeline()
timeline.add_event("2024-01-01", "项目启动")
timeline.add_event("2024-01-15", "需求评审")
timeline.add_event("2024-02-01", "开发完成")
print(timeline.render())
```

## 支持的模板类型

| 模板 | 文件路径 | 用途 |
|------|----------|------|
| 周报 | `templates/weekly_report.py` | 生成周度工作总结报告 |
| 项目流程 | `templates/project_flow.py` | 生成项目阶段流程图 |
| 时间线 | `templates/project_flow.py` | 生成时间线图表（与流程图共用模块） |

## ASCII Art设计规范

### 行宽规范
- **默认行宽**: 38字符
- **最大行宽**: 38字符（含边框）
- **内容区宽度**: 34字符（含内边距）

### 字符集
- 使用纯ASCII字符
- 边框字符: `+`, `-`, `|`, `=`, `#`
- 连接线: `|`, `-`, `>`, `/`, `\`
- 状态标记: `[x]`, `[ ]`, `[*]`, `[-]`

### 对齐规则

#### 水平对齐
- 标题: 居中对齐
- 章节标题: 左对齐，缩进2字符
- 列表项: 左对齐，缩进4字符
- 流程步骤: 居中对齐

#### 垂直对齐
- 章节间: 空1行
- 列表项间: 紧凑排列
- 流程步骤间: 连接线分隔

### 中文处理
- 中文字符按2个字符宽度计算
- 中英混排时自动对齐
- 超长中文自动截断并添加`...`

### 颜色支持（可选）
```python
# ANSI颜色代码
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"
```

### 示例输出格式

```
+------------------------------------+
|         周报 2024-W02              |
+------------------------------------+
|  本周完成                          |
|      [x] 功能A开发完成             |
|      [x] Bug修复3个                |
|                                    |
|  下周计划                          |
|      [ ] 功能B开始开发             |
|      [ ] 代码审查                  |
+------------------------------------+
```

```
+------------------------------------+
|         项目流程图                 |
+------------------------------------+
|  +------------+                    |
|  | 需求分析   | [x]                |
|  +------------+                    |
|       |                            |
|       v                            |
|  +------------+                    |
|  | 设计       | [x]                |
|  +------------+                    |
|       |                            |
|       v                            |
|  +------------+                    |
|  | 开发       | [*]                |
|  +------------+                    |
+------------------------------------+
```
