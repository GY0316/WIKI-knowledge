---
title: 可复用Skills与MCP汇总
type: synthesis
date: 2026-12-05
tags: [Skills, MCP, Agent, 工具, 能力包, 清单]
sources:
  - 2026-12-05 的 Agent 工具管理与本地配置讨论
---

# 可复用Skills与MCP汇总

> 用于收集网上发现的 Skills、MCP Server、CLI 工具和相关能力包，支持快速讨论、评审和导入其他项目。本文只保存可公开、可分享的技术信息；账号、令牌、个人数据和私有服务地址不得写入本页。

## 使用方式

1. 发现候选项目后，先判断它属于「Skills 清单」「MCP 清单」还是「CLI 清单」，再填写最小记录。
2. 记录来源仓库、官方文档和适配的 Agent/Harness；不确定的能力先标为待验证，不要当作结论。
3. 导入项目前检查安装方式、权限、网络出口、依赖、版本和许可证。
4. 本地试运行通过后，在「验收记录」补充证据，再把状态改成「可复用」。
5. 项目迁移时复制 Skill 的 `SKILL.md`/脚本或 MCP 的配置与 Server，并按目标项目的目录约定重新安装。

## Skills 清单

### 候选记录格式

复制以下模板新增一条，建议每条围绕一个明确工作流，不把“模型提示词集合”误称为 Skill。

| 名称 | 用途 / 触发场景 | 形态与入口 | 依赖与权限 | 来源 | 适配 Agent | 状态 | 备注 |
|---|---|---|---|---|---|---|---|
| 待填写 | 做什么、何时触发 | `SKILL.md`、脚本、模板、插件 | 运行时、网络、文件/命令权限 | 仓库或文档 | Claude Code / Codex / OpenCode / Orca 等 | 待研究 | 证据、许可证、版本 |

### 已发现候选

| 名称 | 用途 / 触发场景 | 形态与入口 | 依赖与权限 | 来源 | 适配 Agent | 状态 | 备注 |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

### 2026-12-05 热榜快照

以下条目来自用户提供的 Skills 热榜摘录，**累计值、周增量和排名尚未独立核验**。这里先保存发现线索和用途判断，不把榜单热度等同于安全、质量或真实安装量。

| 名称 | 发布方 | 用途 / 触发场景 | 形态与入口 | 权限与风险 | 榜单信号 | 状态 |
|---|---|---|---|---|---|---|
| find-skills | vercel-labs | 不知道装什么 Skill 时，根据任务描述搜索并推荐 Skill | Skill 发现 / 检索入口 | 依赖检索源和第三方 Skill 目录；需检查结果来源 | 累计榜第 1，累计值 440 万 | 待核验 |
| hyperframes-cli | HeyGen | 进入可编辑 AI 视频工作流，命令行创建、修改、导出视频项目 | CLI / 子进程 | 可能读写媒体文件、调用云服务；需检查账号、费用和文件范围 | 累计榜第 2，累计值 160 万 | 待核验 |
| agent-browser | Vercel | 让 AI 自己开浏览器填表、抓数、巡检 | Browser Use / 浏览器自动化 | 可操作网页、提交表单、读取敏感页面；需隔离浏览器和审批写操作 | 累计榜第 3，累计值 160 万 | 待核验 |
| hyperframes | HeyGen | 对 AI 生成视频进行逐帧、可编辑修改，生成可继续工作的视频项目 | 视频编辑工作流 / 项目文件 | 处理大文件、云端资源和媒体版权；需检查导出格式与隐私 | 累计榜第 4，累计值 160 万 | 待核验 |
| grill-me | mattpocock | 像面试官一样追问方案，暴露遗漏、风险和未定义边界 | 研究 / 评审型 Skill | 主要是提示词流程；仍需防止把质疑结果当作事实 | 累计榜第 5，累计值 160 万 | 待核验 |
| design-mobile-apps | designed-by-ai | 从一句话生成手机 App 设计稿或原型 | 设计生成 / 代码或图片输出 | 可能生成图片、HTML、设计文件；需检查版权、品牌和可访问性 | 累计榜第 6，累计值 150 万 | 待核验 |
| media-use | HeyGen | 处理视频、图片、音频等媒体素材 | 媒体工具封装 | 可能调用 ffmpeg、文件转换和云存储；需检查大文件、格式和敏感素材 | 累计榜第 7，累计值 150 万 | 待核验 |
| reddit-automation | flowkit-labs | 自动化 Reddit 调研、发布或运营 | 社媒自动化 / API / 浏览器 | 可能违反平台规则或触发账号限制；必须单独做合规审批 | 累计榜第 8，累计值 150 万 | 风险待审 |
| hyperframes-registry | HeyGen | 管理 HeyGen 视频相关 Skills 或组件的注册表 | 注册表 / 能力索引 | 依赖第三方包、版本和供应链；需核验发布方与更新机制 | 累计榜第 9，累计值 140 万 | 待核验 |
| grill-with-docs | mattpocock | 把 AI 与人的讨论过程沉淀成文档 | 文档生成 / 文件写入 | 会写入项目文件；需确认目录、脱敏和版本管理 | 累计榜第 10，累计值 130 万 | 待核验 |

#### 周增量黑马

| 名称 | 观察信号 | 初步用途判断 | 状态 |
|---|---|---|---|
| ui-taste | 一周增加约 24 万；榜单第 17 | 给 AI 注入审美、界面判断或设计评审规则 | 待定位具体 Skill |
| ai-video-generation | 一周增加约 24 万；榜单第 20 | AI 视频生成或视频制作工作流 | 待定位具体 Skill |

#### 榜单解读

- HeyGen 的 `hyperframes-cli`、`hyperframes`、`media-use`、`hyperframes-registry` 形成“视频入口—编辑—素材—注册表”矩阵，值得单独研究，但不能因为榜单热度就默认其质量、安全或成本合适。
- `find-skills` 解决“找 Skill”的元问题；如果它返回第三方目录，应把结果当作候选，不把推荐结果当作官方认证。
- `agent-browser` 与 Browser Use、Computer Use、网页抓取工具属于相邻能力，导入时重点检查浏览器操作权限和写入确认。
- `reddit-automation` 这类社媒自动化涉及平台规则、账号封禁和数据合规，建议单独设置红线。

### 2026-12-06 视频里的 7 个 Skill 候选

以下内容来自用户整理的视频说明。视频没有公开仓库地址、代码或可安装版本，因此本节只保存**按出场顺序的 Skill 名称、用途和识别线索**，状态统一为“来源待核验”，不能当作可直接安装的 Skill 原件。

| 出场 | 名称 | 用途 / 触发场景 | 风格或输出线索 | 依赖与风险 | 来源 | 状态 |
|---:|---|---|---|---|---|---|
| 1 | `video-shotcraft` | 把网页或前端项目做成宣传片 | 打开真实页面、截图和按钮交互；配 3D 运镜；自带 124 张镜头配方卡 | 需要浏览器截图/点击和页面权限；注意操作范围、敏感页面与素材版权 | 视频说明 | 来源待核验 |
| 2 | `xilo-opus-video` | 给想法、文章或参考视频先出方案，再生成成片 | 先生成 3 套不同画风/讲法的预览，选定后成片 | 可能调用视频生成服务、上传参考视频；需核对费用、版权和导出格式 | 视频说明 | 来源待核验 |
| 3 | `lemo-opuscar` | 按影片风格制作视频 | 43 种影片风格图册；风格名触发；每种风格有纯代码样片 | 需要视频渲染/代码生成链路；风格样片不等于可商用版权 | 视频说明 | 来源待核验 |
| 4 | `mg-styles-15` | 制作 MG 动画片头、转场、产品小动画 | 15 种风格；每支约 10 秒；提供提示词和源码；配乐也由代码生成 | 需要动画渲染、音频和代码执行；要检查生成内容的许可证 | 视频说明 | 来源待核验 |
| 5 | `huashu-art-motion` | 让艺术风格动起来，适合科普知识类内容 | 35 种以上艺术风格；另含 9 种解说动画讲法；覆盖岩画、梵高、像素风、扁平插画 | 可能涉及风格模仿、图像生成和知识内容配音；需检查艺术风格/素材版权 | 视频说明 | 来源待核验 |
| 6 | `dashi-animationstyle` | 给口播配音生成同步画面和字幕 | 说到哪个词画面就出现哪个词；7 套画风；自带字幕；可导出到剪映 | 需要语音识别、配音和视频导出；检查敏感语音与剪映兼容性 | 视频说明 | 来源待核验 |
| 7 | `wtt code animation studio` | 从剧本、分镜、配音配乐做到带声音成片 | 源码可改；支持沙画、粉笔、水彩 | 全流程可能写入项目文件、调用配音/渲染工具；需检查脚本执行、素材和声音版权 | 视频说明 | 来源待核验 |

### 视频候选的使用边界

- 视频作者称提示词和文档“需要留言索取”，评论区没有公开代码或仓库地址；本库不虚构安装命令、版本号或来源链接。
- 在拿到作者提供的原始文档后，先补 `来源`、许可证、依赖、权限、输入/输出样例和验收记录，再决定是否备份为 `raw/` 原件。
- 其中 `xilo-opus-video`、`dashi-animationstyle`、`wtt code animation studio` 可能涉及云端生成或外部媒体服务，应优先确认数据出境、账号凭据和费用边界。

### Skill 评审问题

- 它是完整工作流，还是只有一段提示词？
- 触发条件、输入、输出、验收标准和异常处理是否明确？
- 是否依赖某个模型、Harness、平台或未公开服务？
- 是否执行 Shell、读写文件、调用网络或访问业务数据？权限是否最小化？
- 是否有版本、测试、截图/日志等可复现实据？
- 移到另一个项目时，哪些文件必须一起带走？
- 许可证是否允许复制、修改和商业使用？

## MCP 清单

### 候选记录格式

MCP 记录关注“接入了什么外部工具或数据源”，不要只记一个聊天插件名称。

| 名称 | Server 类型 | 提供的工具 / 资源 | 启动与配置 | 权限与数据边界 | 来源 | 适配 Agent | 状态 | 备注 |
|---|---|---|---|---|---|---|---|---|
| 待填写 | 本地 stdio / SSE / 远程 HTTP / 容器 | tools、resources、prompts | 命令、URL、环境变量、配置示例 | 只读/写入、网络出口、凭据方式 | 仓库或文档 | Claude Code / Codex / OpenCode / Orca 等 | 待研究 | 版本、许可证、安全记录 |

### 已发现候选

| 名称 | Server 类型 | 提供的工具 / 资源 | 启动与配置 | 权限与数据边界 | 来源 | 适配 Agent | 状态 | 备注 |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |

### MCP 评审问题

- Server 是本地进程、包、容器还是远程服务？数据最终在哪里处理？
- 配置中是否需要 API key、OAuth 或个人账户？凭据只放环境变量/系统凭据库，不写入知识库。
- 工具是只读、写入、执行命令还是联网？默认能否关闭危险操作？
- 工具参数、返回结构、错误语义和版本兼容是否清楚？
- 依赖包、镜像和供应链来源是否可信？许可证是否允许目标项目使用？
- 与 Skill 的关系是什么：Skill 负责流程，MCP 负责连接外部能力，二者不要重复登记。

## CLI 清单

### 候选记录格式

CLI 记录关注“装了什么命令、能读写什么、是否需要联网或凭据”，不要把普通脚本或一次性命令当成可复用 CLI。

| 名称 | 用途 / 触发场景 | 安装方式 | 依赖与权限 | 输入 / 输出 | 来源 | 适配 Agent | 状态 | 备注 |
|---|---|---|---|---|---|---|---|---|
| 待填写 | 做什么、何时触发 | 二进制 / npm / pip / brew / 容器 | 运行时、网络、文件/命令权限 | 文件格式、JSON/文本、是否写盘 | 仓库或文档 | Codex / Claude Code / OpenCode / Orca 等 | 待研究 | 版本、许可证、安全记录 |

### 已发现候选

| 名称 | 用途 / 触发场景 | 安装方式 | 依赖与权限 | 输入 / 输出 | 来源 | 适配 Agent | 状态 | 备注 |
|---|---|---|---|---|---|---|---|---|
| OfficeCLI | 让 agent 创建、读取、修改、校验 Word / Excel / PowerPoint；适合报告、PPT、表格流水线 | Windows：官方 PowerShell 脚本 / Scoop / npm；macOS/Linux：脚本 / Homebrew / npm | 单文件二进制，内置 .NET；无需 Office；会读写本地文档，默认联网检查更新 | `.docx` / `.xlsx` / `.pptx`；支持 JSON、HTML、PNG 预览与批量命令 | [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) | 通用 CLI；内置 MCP 与 Skill，可接 Claude Code、Cursor、VS Code、LM Studio、OpenCode 等 | 待安装验证 | Apache-2.0；v1.0.164；约 33.6 MB（Windows x64）；能力边界见 [[OfficeCLI]] |

### CLI 评审问题

- 它是独立二进制、包管理器安装，还是必须依附某个桌面软件？
- 是否把数据发往云端？能否离线运行？默认是否自动更新？
- 命令会读哪些目录、写哪些文件、是否需要管理员权限？
- 输出是否稳定支持 JSON？错误码和退出码是否可编排？
- 与 Skill、MCP 的关系是什么：CLI 是执行层，Skill 是流程说明，MCP 是协议适配，不要重复登记成三条独立能力。
- 许可证是否允许在公司内部使用、修改和再分发？

## 导入到其他项目的检查单

### Skill 导入

- [ ] 确认目标项目的 Harness 和 Skill 目录约定。
- [ ] 复制 `SKILL.md`、`scripts/`、`templates/` 和必要示例。
- [ ] 把路径、命令、输出目录改成目标项目可执行的相对路径。
- [ ] 检查提示词中的敏感信息、私有仓库地址和个人习惯。
- [ ] 用最小真实任务跑一遍，并保存输入、命令、输出和验收证据。
- [ ] 在项目 README 或 Agent 配置中登记触发方式和版本来源。

### MCP 导入

- [ ] 确认目标 Agent 的 MCP 配置文件位置和协议版本。
- [ ] 只复制 Server 名称、启动命令/URL 和非敏感默认值。
- [ ] 将 token、密码、OAuth 客户端信息放入环境变量或系统凭据库。
- [ ] 默认采用只读权限；写入、执行和联网能力单独审批。
- [ ] 验证 `initialize`、工具发现、调用、错误处理和连接超时。
- [ ] 记录 Server 版本、数据处理位置、许可证和撤销/禁用方法。

## 本地配置入口参考

不同 Harness 的配置目录、命令名和文件格式可能随版本变化，迁移时以目标工具的当前官方文档和本机 `--help` 为准。本文不把 Windows 桌面安装等同于 CLI/MCP 可被发现。

- Skill 通常需要放入 Harness 的 Skill 目录，或作为插件/能力包安装；先确认 `SKILL.md` 的入口和触发规则。
- MCP 通常登记在 Harness 的 MCP 配置中，分为本地 `stdio` 命令或远程 HTTP/SSE Server；配置只描述如何连接，Server 本身可能另行安装。
- Orca 管理的是 Agent/会话/工作区；Skill 和 MCP 应分别在其目标 Harness 中验证，再看 Orca 是否需要适配器或代理。

## 发现与讨论记录

| 日期 | 来源 | 发现内容 | 价值判断 | 下一步 |
|---|---|---|---|---|
| 2026-12-05 | 本页建立 | 建立 Skills、MCP 的独立汇总入口，先支持候选登记和迁移检查 | 可复用资产清单 | 发现首个候选后按模板补齐 |
| 2026-12-05 | 用户提供的 Skills 热榜摘录 | 登记 `find-skills`、HeyGen HyperFrames 系列、`agent-browser`、`grill-me`、`design-mobile-apps`、`media-use`、`reddit-automation` 等候选，并记录 `ui-taste`、`ai-video-generation` 两个周增量黑马 | 高价值发现线索，热度不等于能力证明 | 逐条核验仓库、安装方式、权限、许可证和真实运行效果 |
| 2026-12-05 | GitHub Skills 系列原件抓取 | 按发布方聚合保存 `anthropics/skills`、`designed-by-ai/skills`、`flowkit-labs/skills`、`heygen-com/hyperframes`、`mattpocock/skills`、`vercel-labs/agent-browser`、`vercel-labs/skills` 的公开原始快照 | 可追溯、可比较的原件库 | 以 manifest 的 commit SHA 复现，待补齐 `ui-taste`、`ai-video-generation`、`grill-with-docs` 的唯一原始来源 |

## Skills 原件快照索引

原件保存在 `raw/01-articles/skills-snapshots/2026-12-05/publishers/<发布方>/<仓库>/`。目录按发布方聚合，仓库内容保留原文件名；快照只包含公开仓库文件，不含 `.git`、缓存、账号凭据或个人数据。每次新增或更新快照时，同步更新 `raw/01-articles/skills-snapshots/2026-12-05/manifest.md`。

| 发布方 / 仓库 | 原始仓库 | Skill 数量 | 快照规模 | 覆盖重点 | 状态 |
|---|---|---:|---:|---|---|
| `anthropics/skills` | [anthropics/skills](https://github.com/anthropics/skills) | 20 | 469 files | `claude-api`、文档、PDF、PPTX、表格、MCP、Skill Creator 等 | 已备份 |
| `designed-by-ai/skills` | [designed-by-ai/skills](https://github.com/designed-by-ai/skills) | 1 | 10 files | `design-mobile-apps`，含 Sleek API 工作流 | 已备份 |
| `flowkit-labs/skills` | [flowkit-labs/skills](https://github.com/flowkit-labs/skills) | 3 | 6 files | `reddit-automation`、`website-builder`、`doany-website-builder` | 已备份 |
| `heygen-com/hyperframes` | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 9 | 368 files | `hyperframes-cli`、`hyperframes`、`media-use`、注册表、视频/Slideshow 系列 | 已备份，含 `skills/` 稀疏快照 |
| `mattpocock/skills` | [mattpocock/skills](https://github.com/mattpocock/skills) | 40 | 221 files | 工程化、评审、文档、多 Agent、实现规范等 | 已备份 |
| `vercel-labs/agent-browser` | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | 14 | 742 files | `agent-browser`、浏览器、WebMCP、Poppy 等 | 已备份 |
| `vercel-labs/skills` | [vercel-labs/skills](https://github.com/vercel-labs/skills) | 5 | 253 files | `find-skills` 与 Skill 生态运行时 | 已备份 |

文件数按实际入库复核（2026-12-11）：`heygen-com/hyperframes` 368、`vercel-labs/agent-browser` 742。`raw/01-articles/skills-snapshots/2026-12-05/manifest.md` 原表是抓取前计数（375 / 746），以 `skills/catalog.json` 为准。

### 2026-12-11 增补

| 发布方 / 仓库 | Skill | 版本 | 快照规模 | 许可证 | 用途 |
|---|---|---|---:|---|---|
| `tt-a1i/archify` | `archify`、`archify-pr` | 3.3.5 / 3.3 | 517 files / 24MB | Apache-2.0 | 架构、流程、时序、数据流、ERD、状态、树、时间线、瀑布图；独立 HTML，支持导出与故事视频 |
| `cathrynlavery/diagram-design` | `diagram-design` | 2.6 | 341 files / 6.7MB | MIT | 54 种工程/商业图表，编辑设计风格；自包含 HTML/SVG/PNG，支持 draw.io/Mermaid/Excalidraw/PlantUML 导入 |

### 2026-12-13 增补

| 发布方 / 仓库 | Skill | 版本 | 快照规模 | 许可证 | 用途 |
|---|---|---:|---:|---|---|
| `Leonxlnx/taste-skill` | `design-taste-frontend` | 2.5.1 | 1,634 files / 35.1MB | MIT | 公司官网与落地页的审美、排版、动效与浏览器验收；不是 React 组件库，也不接管 AntD 后台 |

- 快照 commit：`952435f63acece7d2fcb4b4d3c1786c1c43603e0`；保存 `skills/taste-skill/` 运行目录、`LICENSE`、`README.md`、`CHANGELOG.md`。
- 运行需要 Node 22+ 与 Chrome/Edge/Chromium；`ffmpeg` 可选，用于 WebP 与照片裁切；无需 API Key。
- 已编目为 candidate，未部署到任何宿主；当前 `skills/catalog.json` 为 93 个技能 / 10 个来源。
- 边界：适合首页、产品页、定价页、登录页；不适合表格、表单、权限等 Ant Design 管理台主体。

### 两个绘图 Skill 的边界

| 维度 | `archify` | `diagram-design` |
|---|---|---|
| 强项 | 代码仓库架构追踪、PR diff、时序与数据流、故事/视频 | 品牌化编辑设计、图表类型覆盖广、导入既有图 |
| 输出 | 独立 HTML（深/浅色、动效），SVG/PNG/WebM/MP4 | 自包含 HTML（内联 SVG），SVG/PNG |
| 依赖 | Node >= 18，`bin/archify.mjs` | 纯提示词 + 技能内脚本，无 Node 运行时依赖 |
| 部署 | 已链接到 `~/.claude/skills/archify`、`archify-pr` | 已由 Claude 插件提供（2.6.74） |
| 来源 | https://github.com/tt-a1i/archify | https://github.com/cathrynlavery/diagram-design |

选择建议：要看懂一个仓库、一次 PR 或一条调用链，用 `archify`；要做品牌化汇报图、覆盖桑基/热力/甘特/鱼骨等图表类型，用 `diagram-design`。两者都输出独立 HTML，适合直接分享；`archify` 的 Node 依赖需要在本机可用。

## 未完成的原件核验

- `ui-taste`：搜索到多个同名或近似实现，暂不能唯一确认原始发布方，未冒充保存为原件。
- `ai-video-generation`：搜索到多个 Skill 注册表副本，需先确定榜单对应的原始仓库和版本。
- `grill-with-docs`：搜索结果存在多个复制品，需确认榜单条目对应的原始 Skill。
- 以上三项只保留了热榜候选记录；待锁定唯一来源后，再按发布方聚合备份并补写 commit SHA。

## 尚存的缺口 / 待研究

- 已备份 10 个公开 Skills 系列原件；`ui-taste`、`ai-video-generation`、`grill-with-docs` 仍需唯一来源核验。
- `agent-browser` 快照中的 `cli/src/native/cookies.rs` 是公开源码实现文件，不是本库凭据或 Cookie；仍需在安装运行前按其数据边界审查。
- 每个原件系列仍需按项目实际目标补做许可证、依赖、权限、运行验证和 MCP 配置位置核验。
- 各 Harness 的 Skill 目录、MCP 配置文件位置和支持版本需要按当前版本实测整理。
- 需要为候选补充许可证、供应链安全、数据出境和撤销凭据的统一结论。

## 引用的页面

- [[Skills管理策略]] — 技能该不该装、装在哪、谁来管
- [[Agent工具分层与多Agent协作]]
- [[Agent引擎与宿主分层]]
- [[Agent开发工程师技能树]]
- [[API交互面与契约治理]]
- [[PCB检查的Agent架构]]
