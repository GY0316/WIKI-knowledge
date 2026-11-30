---
title: OpenClaw
type: entity
category: 项目
date: 2026-11-27
tags: [Agent, 个人助手, 自托管, Gateway, 聊天软件, 开源]
sources:
  - "用户在 Claude Desktop 会话中的提问（2026-11-27）"
  - "openclaw.ai 官网、GitHub 仓库与 docs.openclaw.ai（2026-11 访问）"
---

# OpenClaw

## 简介

自托管的个人 AI 助手，2026 年初以 **Clawdbot** 的名字爆火。它在自己的机器上跑一个常驻 Gateway，把 WhatsApp、Telegram、Slack、iMessage 等聊天软件接成 agent 的宿主，背后可挂 Claude、GPT 或本地模型，让 agent 用你的账号、文件和 shell 做事。与网页端“专家 agent”的根本区别是：**它不卖回答，卖行动**。

## 关键事实

- **不是问答产品**：收发消息、处理邮件、日历、填网页表单、浏览网页、读写文件、跑 shell 命令；官方称 29 个聊天渠道，另有语音、聊天内 Canvas/小组件。
- **可换模型**：Claude、GPT、订阅制服务、本地模型都是插件；无付费版、无托管服务、无代币。
- **归属**：Peter Steinberger（@steipete）创建，现已加入 OpenAI；OpenAI 是资助方之一，但不拥有、不控制项目；项目由独立的 OpenClaw Foundation（美国 501(c)(3)）运营，MIT 许可。
- **规模**：约 39.5 万星、8.3 万 fork（2026-11 抓取）；2026-03-02 星数超过 React，成为 GitHub 星数第一的软件项目。
- **技术栈**：pnpm workspace，TypeScript 为主、少量 Rust 与 Node.js 应用；运行时要求 Node 24 / 26。
- **部署形态**：单机自用或团队共享同一个 Gateway（“multiplayer claw”），区别只在配置；客户端有 Web Control UI、CLI、TUI 与 macOS / iOS / Android / Windows / Linux 应用。

## 架构

| 组件 | 作用 |
|---|---|
| Gateway | 本地控制面，管会话、路由、渠道连接、工具与事件；默认 `127.0.0.1:18789`，配置在 `~/.openclaw/openclaw.json` |
| Channels | 聊天平台适配器：Discord、Google Chat、iMessage、Matrix、Teams、Signal、Slack、Telegram、WhatsApp、Zalo、WebChat 等，插件可扩展 |
| Agent runtime | 默认用内置 runtime，也支持把 Claude Code / Codex 这类当引擎；私聊共用一个主会话，每个群聊独立会话；支持按 agent / 工作区 / 发送者隔离的多 agent 路由 |
| Skills | 按需加载的可重复流程；工具、插件与 ClawHub 市场 |
| Memory | 跨会话持久；官方与社区都承认可靠性有限 |
| Automation | cron、hooks、webhooks |
| Surfaces | Web Control UI、CLI、TUI、桌面与移动端节点 |

**安全模型**：可信 Gateway / 不可信执行分离，策略写在代码里；入站消息一律视为不可信；未知发送者的私聊需配对批准；工具默认在宿主机执行，除非另配沙箱。

## 在 Agent 三层模型里的位置

- **模型**：可换，不锁定；
- **引擎**：自带 runtime，或复用 Claude Code 这类；
- **宿主**：聊天软件——把每天已经在用的聊天窗口变成 agent 的事件流入口；
- **跨会话约定层**：Memory + Skills + 工作区文件，正是 [[Agent引擎与宿主分层]] 所说的“最可移植资产”，它把这层做成了产品。

按 [[AI术语分层与Agent产品形态]] 的三条件——LLM 决策、工具改变环境、循环与状态——全部满足，是**真 agent**；代价是风险等级最高：它同时拿到账号、文件系统和 shell。

## 与 Codex 移动端、Kimi Claw、豆包移动端的区别

四者都能“手机—电脑联动”，但不是同一类产品。差别在四个位置：执行端在哪、入口是谁、权限边界谁管、agent 是常驻还是任务制。

| 维度 | OpenClaw | Codex 移动端 | Kimi Claw | 豆包移动端 |
|---|---|---|---|---|
| 执行端 | **你的机器**（本地 Gateway） | **你连接的机器**（Mac 或托管远程环境），不在手机、也不默认在 OpenAI 云 | Kimi 托管环境（云），官方未说明细节 | 厂商云 + 端侧能力 |
| 手机角色 | 聊天软件本身就是入口 | 官方 ChatGPT App，遥控 + 审阅 | Kimi App / 网页 | 豆包 App，账号同步 |
| 入口 | WhatsApp、Telegram、Slack、iMessage 等 29 个渠道 | 官方 App + Codex 桌面端 | 官方入口 | 官方 App |
| 能碰到什么 | 本机文件、shell、账号、浏览器、内网 | 本机仓库、终端、测试；凭证与权限留在那台机器 | 云端沙箱与文档，碰不到本机 | 文档、办公、搜索；手机 agent 可操作手机 |
| 连接方式 | 自建 Gateway，内网穿透/Tailscale 自己解决 | 官方 secure relay，不暴露公网 | 账号登录 | 账号登录 |
| 信任边界 | 入站消息视为不可信，配对 + 白名单 + 可选沙箱，自己负责 | 只认登录账号 + 审批流，厂商管中继 | 厂商托管 | 厂商托管 |
| 主动性 | 常驻，cron / hooks / 心跳可主动做事 | 任务制：你发起、审批、收通知 | 常驻（托管） | 按需 |
| 模型 | 任意（Claude / GPT / 本地） | 仅 OpenAI 模型 | Kimi 模型 | 豆包/字节模型 |
| 产物 | 任何事：消息、邮件、文件、代码 | 代码 diff、测试结果、PR | 对话与云端任务结果 | 文档、办公产物 |

**三种联动模式**：

1. **同一运行时，多端只是窗口**：执行和状态在电脑，手机是遥控器/审阅器。OpenClaw 与 Codex 移动端同属此类；区别只在入口和权限由谁管。
2. **云端托管，多端只是账号**：执行在厂商云，手机和电脑都是客户端。Kimi Claw、豆包属此类；能力止于云端能碰到的东西。
3. **纯同步**：只同步聊天与文件，没有远程执行。多数消费级 App 在这一档。

**两两要点**：

- **OpenClaw vs Codex 移动端**：前者是通用宿主，也能把 Claude Code / Codex 装进去当引擎；后者是专用宿主，只做 coding。OpenClaw 用已有聊天软件当入口但网络可达性自担，Codex 用官方 App + secure relay 开箱即用但仅 macOS（发布时 Windows 未支持，preview 阶段）。OpenClaw 的输入来自任何人发来的消息，必须自设配对/白名单/沙箱；Codex 只认登录账号，审批由产品做，凭证不离开执行机器。一句话：**Codex 移动端是“专用宿主”，OpenClaw 是“通用宿主，可以把 Codex 装进去”**。
- **Kimi Claw**：2026-02-15 上线（`kimi.com/bot`），按 HN 讨论是托管版 claw——聊天入口 + agent 循环，Gateway 与工具在 Kimi 云上，模型用 Kimi，套餐可一键装。不用运维，但碰不到本机文件、账号与内网。
- **豆包移动端**：更像同一账号的多端应用，对话、文件、办公任务在手机与桌面间同步；手机 agent 可操作手机，桌面端偏文档与办公（2026-08 还发布办公向的“豆包 Work”）。联动是账号级连续性，不是遥控本机的通用 shell agent。

**怎么选**：要碰你的机器、账号、内网且愿意自管安全 → OpenClaw；只改代码、审 diff、跑测试且想省心 → Codex 移动端；只要问答、文档、研究且不想运维 → Kimi Claw / 豆包；要手机操作手机 → 豆包这类手机 agent。

> 证据强弱：Codex 移动端行为来自 OpenAI 2026-05-14 官方说明；Kimi Claw 的“托管”判断来自 HN 讨论与上线页，官网内容很薄；豆包的联动细节缺一手资料，属推断。

## 时间线

| 日期 | 事件 |
|---|---|
| 2026-01 中下旬 | 以 Clawdbot 爆火，Show HN 405 分，媒体跟进 |
| 2026-01-27 | 改名 Moltbot（仓库提交与官方账号同日确认） |
| 2026-01-30 | 再改名 OpenClaw，官方博客题为「Moltbot Renamed Again」 |
| 2026-02-15 | 作者加入 OpenAI，OpenAI 成为资助方之一 |
| 2026-03-02 | 星数超过 React，成为 GitHub 星数第一 |
| 2026-04-03 | Anthropic 一度禁止 Claude Code 订阅用于 OpenClaw 这类第三方 harness |
| 2026-04-21 | Anthropic 放开该限制 |
| 2026-04 | 披露权限提升漏洞 CVE-2026-33579 |
| 2026-08-31 | 官方博客「OpenClaw 2.0, Accidentally」 |

## 争议与风险

- **输入即攻击面**：别人发来的消息可以携带 prompt injection，直接变成工具调用。2026-01 已有 Control 面板可被远程利用的报道，2026-04 披露 CVE-2026-33579。
- **默认权限过大**：工具跑在宿主机，沙箱需另配；社区共识是不要装在日常电脑上，改用独立机器/VM、专用账号、配对白名单与最小权限。
- **平台博弈**：Anthropic 与 Google 都曾限制用订阅或 OAuth 凭据跑 OpenClaw，后部分放开。
- **成本与可靠性**：作者自曝 30 天 130 万美元 token 账单；社区反馈 Memory 不可靠。

## 相关实体与概念

- [[Agent引擎与宿主分层]]：宿主可以是聊天软件的直接例证；Gateway / runtime / skills / memory 与该页的分层一一对应。
- [[AI术语分层与Agent产品形态]]：Agent 三条件与产品形态谱系。
- [[Agent适用性判据]]：它落在“路径不可枚举 + 有可验证反馈”的 agent 象限。
- [[Agent开发工程师技能树]]：自托管 runtime、工具、权限与评测对应的工程能力。

## 出现的来源

- 暂无 `raw/` 资料；本页由 2026-11-27 query 依据官网、GitHub、官方文档与 HN 检索整理，安全与生态部分属二手报道。

## 外部参考

- [openclaw.ai](https://openclaw.ai)
- [GitHub: openclaw/openclaw](https://github.com/openclaw/openclaw)
- [OpenClaw 文档](https://docs.openclaw.ai/)
- [官方博客：Introducing OpenClaw（2026-01-30）](https://openclaw.ai/blog/introducing-openclaw)
- [Moltbot 改名提交（2026-01-27）](https://github.com/moltbot/moltbot/commit/6d16a658e5ebe6ce15856565a47090d5b9d5dfb6)
- [CVE-2026-33579](https://nvd.nist.gov/vuln/detail/CVE-2026-33579)
- [Star History：OpenClaw 超过 React](https://www.star-history.com/blog/openclaw-surpasses-react-most-starred-software)
- [OpenAI：Work with Codex from anywhere（2026-05-14）](https://openai.com/index/work-with-codex-from-anywhere/)
- [Kimi Claw 上线页](https://www.kimi.com/bot)
- [IT之家：字节发布 AI 办公产品 Doubao Work（2026-08-26）](https://www.ithome.com/0/993/865.htm)

## 尚存的缺口 / 待研究

- 安全模型只有官方描述与二手报道，未读一手安全审计或 CVE 详情。
- 长期运行成本、Memory 可靠性与多 agent 路由的实际表现缺实测。
- 与 NanoClaw、Nanobot 等轻量替代品的差异未做对照。
- 「OpenClaw 2.0」的实际改动未读。
