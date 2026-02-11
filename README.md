# ascii-report

用于生成 38 字符行宽 ASCII art 汇报流程图的 Python 工具。

## 简介

ascii-report 是一个轻量级的 Python 工具，专为生成规范的 ASCII 艺术风格汇报流程图而设计。它遵循 38 字符行宽限制，确保在各类终端和文档中都能完美显示。

## 特性

- 📏 **38字符行宽**：严格遵循设计规范
- 🎨 **多种图表类型**：支持周报、流程图、时间线
- 🐍 **纯 Python**：无需额外依赖
- 📦 **即装即用**：简单的命令行接口

## 安装

### 从源码安装

```bash
git clone https://gitee.com/liushiyumath/ascii-report.git
cd ascii-report
pip install -e .
```

### 直接使用

```bash
python ascii_report.py [命令] [选项]
```

## 使用示例

### 1. 生成周报

```bash
python ascii_report.py weekly --title "项目周报" --week "W10" --content "完成核心模块开发"
```

输出示例：
```
+--------------------------------------+
|          项目周报 - W10              |
+--------------------------------------+
| 本周完成：                           |
| ✓ 完成核心模块开发                   |
+--------------------------------------+
```

### 2. 生成流程图

```bash
python ascii_report.py flowchart --title "审批流程" --steps "提交->审核->批准->完成"
```

输出示例：
```
+--------------------------------------+
|              审批流程                |
+--------------------------------------+
|                                      |
|    [提交] --> [审核] --> [批准]      |
|                      |               |
|                      v               |
|                   [完成]             |
|                                      |
+--------------------------------------+
```

### 3. 生成时间线

```bash
python ascii_report.py timeline --title "项目里程碑" --events "立项:1月,开发:3月,上线:6月"
```

输出示例：
```
+--------------------------------------+
|            项目里程碑                |
+--------------------------------------+
|                                      |
|  1月 ──────● 立项                    |
|       |                              |
|  3月 ───● 开发                       |
|       |                              |
|  6月 ─● 上线                         |
|                                      |
+--------------------------------------+
```

## 设计规范

### 行宽限制

- **总宽度**：38 个字符（包含边框）
- **内容宽度**：36 个字符（去除左右边框）

### 字符集

- 边框：`+` `-` `|`
- 连接：`→` `←` `↑` `↓` `│` `─`
- 节点：`[` `]` `(` `)` `●` `○`

### 布局规则

1. 标题居中对齐
2. 内容左对齐
3. 保持 1 行留白
4. 关键信息突出显示

## API 使用

```python
from ascii_report import ReportGenerator

# 创建生成器
gen = ReportGenerator(width=38)

# 生成周报
report = gen.weekly(title="周报", week="W1", items=[
    "完成任务 A",
    "开始任务 B"
])
print(report)

# 生成流程图
flow = gen.flowchart(title="流程", steps=["A", "B", "C"])
print(flow)

# 生成时间线
timeline = gen.timeline(title="时间线", events=[
    ("1月", "启动"),
    ("3月", "完成")
])
print(timeline)
```

## 项目结构

```
ascii-report/
├── ascii_report.py    # 核心模块
├── examples/          # 示例文件
│   ├── weekly_example.py
│   ├── flowchart_example.py
│   └── timeline_example.py
├── tests/             # 测试文件
├── README.md          # 项目说明
├── LICENSE            # MIT 许可证
└── .gitignore         # Git 忽略规则
```

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件。
