---
title: Google Stitch
type: entity
category: 工具
tags: [AI设计, UI生成, Google Labs, 原型]
sources: ["[[抖音-产品AI工作流（2026-11）]]"]
---

# Google Stitch

## 简介

Google Labs 推出的 AI UI 设计工具：用自然语言描述界面，直接生成可交互的 UI 页面与设计说明。定位在"从 0 到 1 的界面方向探索"，不是替代 Figma 的专业设计画布。

它是 [[抖音-产品AI工作流（2026-11）]] 里"AI 设计生成高保真原型"链路的代表工具之一（视频字幕误写为 "Google Stich"）。

## 关键事实

- 2025-05-20 在 Google I/O 发布，前身是 2025 年初被 Google 收购的 Galileo AI；基于 Gemini 模型。
- 输入文字或图片 → 输出 1–5 个 UI 方案，可指定设计模式与"创意幅度"。
- 产物有两部分：浏览器里可点的 UI 预览，以及纯文本的 `Design.md`（列出组件、颜色 token、字体、布局逻辑与交互说明）。
- 导出能力：可导出到 Figma，也能出 HTML / Tailwind 代码；`Design.md` 还能通过 MCP、CLI、Agent Skills 传给编码 agent 当上下文。
- 2026-03 的 Stitch 2.0：无限画布多屏生成、语音输入、更强的代码导出；2025-12 起支持把多个屏幕连成可预览的流程。
- 免费额度（截至 2026 年中的二手报道）：每月约 350 次标准生成（Gemini 2.5 Flash）+ 200 次实验生成（Gemini 2.5 Pro）；Figma 导出仅对标准模型开放。
- 明显边界：不支持 React Native / SwiftUI、后端逻辑与真实 API 调用；没有插件生态、实时协作与可访问性校验（WCAG/ARIA）。

## 同类工具

- **Figma Make**：prompt → 代码支撑的可交互原型/应用，可引用 Figma 设计、组件、Make kits 与 MCP 连接器；偏向"能测行为的原型"。
- **open design / open image r**：视频里提到但无法对应确切产品，存疑（见来源页勘误）。
- v0、Claude Design 等同类方向：从描述直接产出界面与代码。

## 保真度提醒

Stitch 能保证"导航保真"和部分"行为保真"，但不保证"生产保真"——权限、持久化、错误恢复、部署条件都不在它的能力范围内。用它生成的页面必须先转成本地 HTML/代码再进仓库，否则会和真实实现脱节。

## 相关实体与概念

- [[高保真可交互HTML原型]]
- [[需求确认前置]]

## 出现的来源

- [[抖音-产品AI工作流（2026-11）]]
