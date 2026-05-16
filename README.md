# reportagent

在 Linux 服务器上可运行的 **MVP**：根据一句话「客户需求 / 调研主题」做公开网页检索，生成 **HTML 报告**；可选再导出 **Word（.docx）**。

## 功能说明

- **调研**：使用 [ddgs](https://pypi.org/project/ddgs/) 聚合若干条 DuckDuckGo 文本结果（无需搜索 API Key）。
- **报告**：Jinja2 渲染 `report.html`，含摘要、查询词、逐条来源与链接。
- **Word**：用 `python-docx` 从同一套结构化数据生成 `.docx`（不依赖本机安装 Microsoft Word）。

摘要当前为「检索摘要的自动拼接」，便于快速验证链路；后续可接大模型做重写与章节规划。

## 环境要求

- Python 3.10+
- 能访问公网（检索依赖外网）

## 安装

```bash
cd /path/to/reportagent
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## 使用

```bash
# 仅 HTML（默认写到 output/report.html）
reportagent "2024 欧盟电池法规要点"

# 指定 HTML 路径，并同时导出 Word
reportagent "固态电池商业化进展" -o output/ssb.html --docx output/ssb.docx

# 若控制台找不到 reportagent 命令（例如脚本目录未在 PATH）
python3 -m reportagent "2024 欧盟电池法规要点" -o output/report.html
```

## 限制（MVP）

- 检索结果质量与可用性取决于 DuckDuckGo 与网络环境。
- 未内置网页正文深度抓取与引用校验；定稿前请人工核对来源。

## 许可证

若未另行约定，以仓库根目录许可证文件为准（当前仓库未强制指定时可由项目维护者补充）。
