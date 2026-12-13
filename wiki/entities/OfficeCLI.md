---
title: OfficeCLI
type: entity
category: 工具
tags: [Office, CLI, MCP, Skill, 文档自动化, PPT, Word, Excel]
sources:
  - https://github.com/iOfficeAI/OfficeCLI
  - https://officecli.ai
date: 2026-12-12
---

# OfficeCLI

## 简介

OfficeCLI 是面向 AI agent 的 Office 文档命令行工具，用一条命令创建、读取、修改和校验 `.docx`、`.xlsx`、`.pptx`。它的关键定位不是“替代 Microsoft Office”，而是把 Word、Excel、PowerPoint 的文件结构变成 agent 可寻址、可批量操作、可渲染检查的对象。

## 关键事实

- 仓库：`iOfficeAI/OfficeCLI`，Apache-2.0，C# 实现；2026-12-12 核验约 3.4 万 star、2,334 fork。
- 最新版本：`v1.0.164`（2026-12-07）；仓库仍在活跃更新。
- 单文件自包含二进制，内置 .NET 运行时；**不需要安装 Microsoft Office，也不需要额外运行时**。
- 支持 Windows / macOS / Linux，x64 与 ARM64；Windows x64 二进制约 33.6 MB。
- 三种操作层次：L1 语义视图（`view`）、L2 DOM 操作（`get`/`query`/`set`/`add`/`remove`/`move`/`swap`）、L3 原生 XML（`raw`/`raw-set`/`add-part`/`validate`）。
- 内置 HTML/PNG 渲染引擎，可把文档渲染成 HTML、逐页截图或 `watch` 实时预览，让 agent 形成“生成 → 查看 → 修正”的闭环。
- Excel 侧内置 350+ 公式函数、透视表、图表、条件格式等能力；PPT 侧支持幻灯片、形状、图表、动画、转场、3D 模型、Mermaid 转原生形状等。
- 支持模板合并：用 `{{key}}` 占位符 + JSON 批量填充，适合“设计一次、生成 N 份”的报告流水线。
- 内置 MCP server 与 Skill 文件：`officecli mcp <client>` 可注册到 Claude Code、Cursor、VS Code、LM Studio、OpenCode 等；`officecli install` 会安装二进制并把 Skill 装到检测到的 AI 编码工具。
- 默认会后台检查更新；可用 `officecli config autoUpdate false` 或 `OFFICECLI_SKIP_UPDATE=1` 关闭。

## 安装判断

**需要安装，但只需要装 OfficeCLI 自己。** 它不是纯 MCP 配置或纯提示词 Skill，MCP 和 Skill 都依附于本地 `officecli` 二进制。

Windows 可选：

```powershell
# 官方脚本
irm https://raw.githubusercontent.com/iOfficeAI/OfficeCLI/main/install.ps1 | iex

# 或 Scoop
scoop install officecli

# 或 npm（会拉取对应平台的原生二进制）
npm install -g @officecli/officecli
```

安装后执行 `officecli --version` 验证；再按需执行 `officecli install` 或 `officecli mcp <client>` 注册 Skill/MCP。

## 能力边界

- 主要处理 Office Open XML 格式 `.docx` / `.xlsx` / `.pptx`；旧版 `.doc` / `.xls` / `.ppt` 需要插件或先转换。
- 会直接改写二进制文档，批量操作前应保留原件和版本控制；重要交付物要跑 `validate` 与 `view issues`。
- 渲染预览降低“盲写”风险，但不等同于 Microsoft Office 的最终排版结果，复杂字体、嵌入对象和打印布局仍需人工复核。
- 默认自动更新与联网检查版本，企业环境应明确关闭或走内部镜像。
- 官方仓库与二进制下载链路可用，但下载后应核对 Release 的 `SHA256SUMS`。

## 与 Skills / MCP 的关系

| 形态 | 入口 | 作用 |
|---|---|---|
| CLI | `officecli` | 直接执行文档创建、查询、修改、校验、渲染 |
| Skill | 内置 `SKILL.md`，可 `load_skill` | 教 agent 选择命令、路径语法和修复流程 |
| MCP | `officecli mcp` | 把文档操作暴露为 JSON-RPC 工具，适合不便执行 Shell 的宿主 |

## 相关实体与概念

- [[可复用Skills与MCP汇总]]
- [[Agent工具分层与多Agent协作]]

## 出现的来源

- [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI)（2026-12-12 核验）
- [OfficeCLI 官网](https://officecli.ai)
