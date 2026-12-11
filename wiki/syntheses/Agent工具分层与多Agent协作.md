---
title: Agent工具分层与多Agent协作
type: synthesis
date: 2026-12-05
tags: [Agent, Harness, Orca, ACP, MCP, Skills, 编排, 多智能体]
sources:
  - 用户在 Agent 编排与工具管理讨论中的结论
---

# Agent工具分层与多Agent协作

> 把模型、Agent 引擎、控制面、工作区、工具协议、模型网关和角色包分开，避免把所有 AI 产品都理解成“会聊天的 Agent”。

## 一句话结论

Orca 一类工具的价值不是替模型变得更聪明，而是把不同 Harness、项目、任务、权限和远程会话组织成可观察、可恢复的工作流。Agent 编排既可能通过 ACP 连接不同引擎，也可能通过 CLI、进程或专用接口控制；ACP 是接入协议，不是编排本身。

## 八层分层

| 层 | 核心问题 | 典型对象 |
|---|---|---|
| 模型层 | 谁提供推理能力 | Claude、GPT、DeepSeek、本地权重 |
| Harness 层 | 谁执行 Agent Loop | Claude Code、Codex、OpenCode、DeepSeek Harness |
| Host 层 | 人在哪个界面操作 | Warp、IDE、网页、手机、聊天软件 |
| 编排层 | 谁拆任务并调度多个 Agent | Orca、T3 Code、开发中的 agent orchestrator |
| 工具层 | Agent 能改变什么环境 | 文件、Shell、浏览器、Office、CAD、数据库 |
| 知识层 | Agent 依据什么事实回答 | RAG、知识库、历史案例、设计规则 |
| 通行层 | 不同软件如何交换任务与结果 | MCP、ACP、CLI、API、进程协议 |
| 模型接入层 | 请求如何路由到模型账户 | cc-switch、Magpie、OmniRoute |

这一区分与 [[Agent引擎与宿主分层]] 一致：Harness 是执行引擎，Host 是人类工作台；编排工具位于二者之间或作为更大的控制面，不是另一个模型大脑。

## Agent 编排与 ACP

### 编排负责什么

编排工具负责任务生命周期，而不只是“把 Agent 调起来”：

1. 把需求拆成有独立输入和输出的任务包。
2. 根据角色能力选择 Harness 或 Agent 实例。
3. 创建独立工作区、worktree 或沙箱。
4. 指定允许使用的工具、权限和人工确认点。
5. 监控进度、错误、费用和证据。
6. 收集结果，安排测试、审查与合并。
7. 失败后回退、重试或转人工。

### ACP 负责什么

Agent Client Protocol（ACP）回答的是“两个软件怎样用统一格式交换 Agent 会话”，包括启动、输入、流式输出、工具结果、暂停和取消。它是适配多个 Harness 的标准接口之一，不是所有编排工具的唯一实现方式。

```text
Orca / T3 Code
    ↓ ACP
Claude Code Adapter
Codex Adapter
DeepSeek Harness Adapter
OpenCode Adapter
```

不支持 ACP 的工具仍可通过 CLI、stdin/stdout、REST API 或专用插件接入。因此正确关系是：

> 编排定义“谁做、做什么、怎么验收”；ACP 定义“客户端与 Agent 怎么通信”；Harness 定义“Agent 怎么执行”。

## Harness、Orca、T3 Code 的关系

| 工具 | 通俗定位 | 主要职责 | 不应期待它做的事 |
|---|---|---|---|
| DeepSeek Harness / Claude Code / Codex / OpenCode | 厨师 | 模型调用、工具循环、上下文、权限、输出 | 跨产品管理所有会话 |
| Orca | 餐厅经理 | 远程接入、任务与会话、项目、工作区、委派、恢复 | 提供模型能力或替代 Harness |
| T3 Code | 遥控器 | 从手机、网页或远程设备控制本机 Agent 和 provider | 自己执行完整 Agent Loop |
| Warp | 工作台 | 终端、CLI Agent 会话、通知与代码审查体验 | 跨 Harness 统一编排 |

Orca 支持远程会话和手机沟通后，它更接近“Agent 控制面/协作台”。如果它已经覆盖远程查看、暂停恢复、任务跟踪和会话转发，T3 Code 可以降级为备用工具。Warp 仍有价值，但主要价值是本地终端体验，而不是编排能力。

## 为什么不应固定绑定厂商能力

“Codex 写文档、Claude 写代码、Antigravity 做 UI”只能作为实验假设，不能作为产品能力标签。文档、代码和 UI 的质量主要由以下因素共同决定：

```text
专业角色 = Harness + Role Profile + Skills + Tools + Context + Acceptance Tests
```

例如：

```yaml
role: ui-prototype
harness: antigravity
skills:
  - product-design
  - image-to-code
tools:
  - browser
  - playwright
outputs:
  - runnable-html
  - screenshots
acceptance:
  - responsive
  - no-text-overlap
  - visual-review
```

```yaml
role: code-implementation
harness: claude-code
skills:
  - repo-conventions
  - test-first
outputs:
  - patch
  - tests
  - evidence
acceptance:
  - tests-pass
  - typecheck-pass
  - review-required
```

真正值得委派的是角色，而不是品牌：

| 角色 | 核心输入 | 核心输出 | 验收证据 |
|---|---|---|---|
| UI Agent | PRD、设计参考、组件规范 | HTML/React 原型 | 截图、响应式、可访问性 |
| 文档 Agent | 资料、数据、品牌规范 | DOCX/PPT/HTML | 渲染页、图表、引用、校验 |
| 代码 Agent | 需求、仓库、测试规则 | Patch | 测试、类型检查、变更范围 |
| 测试 Agent | 需求基线、代码、环境 | 测试报告 | 通过/失败、日志、截图 |
| 审查 Agent | 前序产物、独立验收标准 | 问题清单 | 证据定位、严重级别 |

选型要用同一套固定任务测试质量、成本、时间和人工干预次数，不能只凭厂商印象。

## Skill 与 MCP

Skill 是可复用的标准作业流程，包含触发条件、输入、步骤、工具命令、输出模板、验收规则和异常处理。它不是只有一段提示词。MCP 是外部工具和数据源的接入协议，MCP 配置登记服务器名称、启动命令、URL、端口、环境变量和权限；服务器本身可能是本地进程、包或远程服务。

PCB 检测示例展示了 Skill 的正确边界：

1. Skill 规定输入完整性检查、DRC/ERC 调用、分诊和报告格式。
2. 确定性 DRC/ERC 引擎计算间距、短路、线宽等事实。
3. Agent 选择规则、聚类误报、关联上下文并生成整改建议。
4. LLM 只解释和表达，不替代几何检查。
5. 严重问题转人工复核。

这与 [[PCB检查的Agent架构]] 的原则一致：确定性引擎做检查，Agent 做调度和分诊，LLM 做解释和表达。

## 避免淹没在工具中

推荐组合不是越多越好：

- **Orca**：远程接入、任务、会话、工作区与委派。
- **一个主力 Harness**：承载日常执行；第二个 Harness 用于对比或特定任务。
- **cc-switch**：集中管理 provider、模型、Skills、MCP 与 Agent 配置。
- **Magpie 或 OmniRoute 二选一**：订阅池化、模型选择、额度和请求路由。
- **Warp**：仅在本地终端体验确实有价值时保留。
- **T3 Code**：若没有 Orca 不能替代的功能，移出常用列表。

新工具加入前先分类：

1. 能否执行 Agent Loop？→ Harness。
2. 人类从哪里操作？→ Host。
3. 是否管理多个 Agent？→ 编排层。
4. 是否只切换模型和账户？→ 模型接入层。
5. 是否提供外部服务？→ MCP。
6. 是否封装工作流程？→ Skill。
7. 是否只是 UI？→ 不必增加独立“大脑”。

## 与已有知识的联系

- [[可复用Skills与MCP汇总]]：网上发现的 Skills、MCP Server 与能力包，统一登记、评审和跨项目导入。
- [[AI术语分层与Agent产品形态]]：Agent 的判定三条件与产品形态分层。
- [[Agent引擎与宿主分层]]：Harness 与 Host 的锁定点、扩展口和评测方法。
- [[多智能体适用边界]]：多 Agent 的正当理由、成本与接缝失效。
- [[Agent开发工程师技能树]]：角色包需要具备的工具、上下文、评测和护栏能力。
- [[测试业务链的Agent落点]]：主 Agent、实现、测试和审查角色如何接进业务流程。
- [[PCB检查的Agent架构]]：Skill、确定性工具与 LLM 的责任边界。

## 尚存的缺口

- Orca、T3 Code、DeepSeek Harness 的远程能力、ACP 支持范围和权限边界仍需按官方文档与实测更新。
- “Codex / Claude / Antigravity 各自擅长什么”尚无固定评测集，结论应以同一任务实测为准。
- ACP 与 MCP 的正式规范、版本兼容和安全模型仍待单独整理。
