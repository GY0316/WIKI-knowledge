---
title: 操作日志
type: log
---

# 操作日志

> 只追加、不修改的时间线。记录每次 ingest / query / lint。
> 固定前缀便于 grep：`grep "^## \[" log.md | tail -5` 查看最近 5 条。
> 格式：`## [YYYY-MM-DD] 操作类型 | 标题`

## [2026-11-12] init | 知识库初始化

建立三层结构（raw / wiki / schema），配置 ingest、query、lint 三个工作流。等待第一份资料导入。

## [2026-11-12] ingest | 示例-Attention Is All You Need

示例导入，演示完整链路。生成 1 篇来源摘要（[[示例-Attention Is All You Need]]）、1 个概念页（[[注意力机制]]）、1 个实体页（[[Google Brain]]），更新 index。熟悉流程后可删除所有「示例-」前缀的文件。

## [2026-11-14] ingest | GitHub 星标仓库总览

用 GitHub 公开 API 抓取账号 `GY0316` 的 95 个公开星标仓库，生成数据快照 `raw/01-articles/github-stars-2026-11-14.json`、来源页 [[GitHub 星标快照 2026-11]]、综合页 [[GitHub 星标仓库总览]]（14 个主题组 / 9 种形态标签）。生成脚本 `scripts/github_stars_to_wiki.py`，分类映射人工维护，可重跑刷新。快照保留在原位、未移入 `09-archive`，以便下次抓取做版本对比。

## [2026-11-15] ingest | 星标新增 ddns-go，快照刷新至 96

用户新星标 `jeessy2/ddns-go`（Go 写的 DDNS 客户端，17.5k★）。重抓生成 `raw/01-articles/github-stars-2026-11-15.json`（96 条，与上一版差异仅 +1），新增主题组 G15「网络与自托管运维」并把 `oblien/openship` 移入该组；[[GitHub 星标快照 2026-11]] 与 [[GitHub 星标仓库总览]] 同步重算（15 组 / 96 个）。上一份 11-14 快照保留作对比基线。

## [2026-11-16] synthesize | 跨平台开发工具选型

将跨平台开发工具比较整理为 [[跨平台开发工具选型]]，核对官方平台支持、渲染方式与分发差异，并补充按场景初筛和原型实测的方法。

## [2026-11-16] synthesize | 国内校招与社招筛选逻辑

依据用户提供的视频文字稿摘要整理 [[招聘重点筛选逻辑]]，结合公开公告说明招聘门槛、能力侧重点与投递策略。

## [2026-11-17] ingest | 抖音图文「不枉青春的体验清单」

用户给了抖音图文链接（作者顾栀，8 张图，页面标注“内容由 AI 生成”）。`extract_video` 与正文抓取都只返回了文案，最终用浏览器打开笔记、取到 8 张图地址后逐张识读，转写全文存 `raw/03-transcripts/抖音-顾栀-不枉青春-2026-11-17.md`，原图存 `raw/assets/抖音-不枉青春-2026-11-17/`。生成来源页「抖音-顾栀-不枉青春（2026-11）」与综合页「不枉青春的体验清单」（17 条按 5 维度重排，附成本视角与可信度提示）。两页后由用户主动删除。
## [2026-11-22] ingest | DDD模块边界与数据协作

- 将已确认的开发经验整理为综合页：DDD与MVC的关系、模块化单体、主数据所有权、application层调用、服务事件传播及外部系统集成边界。
- 更新知识库索引。

## [2026-11-23] synthesize | DDD模块边界与数据协作方案汇报

- 扩充既有综合页，整合 SSO 与业务授权、审批/通知边界、React 多团队管理台、微前端触发条件及 MCP 与 OpenAPI/事件的分工。
- 增加 Mermaid 架构图、渐进演进结论和方案汇报提纲，更新索引。

## [2026-11-23] synthesize | 测试业务DDD上下文划分

- 将 [[DDD模块边界与数据协作]] 的方法论落到具体测试业务：零部件试验、动力总成试验、整车道路试验、实验室设备管理。
- 新增子域分类、上下文映射、四个场景时序、订阅投递、公因式提取决策与前后端结构共 10 张 Mermaid 图，并给出数据权威矩阵和演进路线。
- 更新索引，建立与母页的双向引用。

## [2026-11-24] synthesize | API交互面与契约治理

- 新增综合页，梳理 MCP、无 OpenAPI 的原生 HTTP、FastAPI 微服务三类接口的契约与治理方式。
- 给出 FastAPI openapi.json 的完整结构、自动生成边界，以及 MCP 从 initialize、tools/list、tools/call 到错误语义的 JSON-RPC 报文示例。
- 按用户澄清定义“双通道”为双向读写，提出字段所有权 + 命令/事件 + 版本冲突检测的建模方式；补齐版本轴与兼容规则。
- 更新索引，与 [[DDD模块边界与数据协作]]、[[测试业务DDD上下文划分]] 建立双向引用。

## [2026-11-24] expand | Outbox 与 ACL 防腐层

- 在 [[API交互面与契约治理]] 中新增 Outbox、投递通道、ACL 三章：区分事件语义、可靠性机制与投递通道三个维度。
- 补 Outbox 表结构、轮询/CDC 两种 relay、事件信封、at-least-once 语义与死信重放；对比消息中间件与 Webhook 的适用边界。
- 用端口-适配器-翻译器结构和 Python 示例解释 ACL，补契约守护与反模式；更新索引与日志。

## [2026-11-24] expand | 阶段二独立服务架构图

- 将 [[DDD模块边界与数据协作]] 的“后端业务边界与部署演进”拆成阶段一与阶段二五张图：部署拓扑、同步调用（HTTP/OpenAPI）、异步事件（Outbox/Webhook）、数据所有权、契约流转。
- 阶段二按整车试验、零部件试验、道路试验、车辆维护、软件维护五条业务线绘制，补关键接口表与事件表。
- 在 [[测试业务DDD上下文划分]] 标注两页业务线口径差异，更新索引与日志。

## [2026-11-24] expand | DDD 分层中的 MVC 目录示例

- 在 [[DDD模块边界与数据协作]] 增加《项目目录：DDD 分层中的 MVC》，用 FastAPI 模块化单体的目录树说明“外层按上下文分包、内层按 DDD 分层”。
- 补 MVC 角色到目录的对应表，澄清 MVC 的 Model 在 DDD 中拆成领域模型、持久化模型、视图模型；补请求链路图、依赖方向和常见反模式。
- 更新日志。

## [2026-11-24] query | 通讯协议对比与选型

- 回答 REST、SOAP、gRPC、GraphQL、Webhook、WebSocket、WebRTC 的定位、通讯格式、代码案例与使用注意点，按“接口范式 / 推送模式 / 全双工通道 / 实时媒体”分层。
- 补齐遗漏的 SSE、JSON-RPC、MQTT、AMQP、Kafka、STOMP、tRPC、WebTransport、HTTP/2-3 与长轮询，给出选型矩阵与跨协议共性问题。
- 新建 [[通讯协议对比与选型]]，与 [[API交互面与契约治理]]、[[DDD模块边界与数据协作]] 建立引用；更新索引，并在 gaps.md 登记协议基准测试、WebRTC 部署、消息中间件对比三个缺口。

## [2026-11-24] query | AI 术语分层与 Agent 产品形态

- 将整理稿归纳为模型层、能力层、产品层、岗位层：模型层是零件，能力层回答“从会说到会做”，产品层按“谁在驾驶”排序，岗位层区分应用工程与 Agent 工程。
- 保留 Agent 判定三条件（LLM 决策、工具改变环境、循环与状态）、Workflow/Agent 边界、多 Agent 的三类适用场景、泛用性三来源，以及网页版/CLI/Desktop 的三轴对比与防忽悠三问。
- 新建 [[AI术语分层与Agent产品形态]]，与 [[API交互面与契约治理]]、[[通讯协议对比与选型]] 互链；更新索引，gaps.md 登记虾测与 CodeBuddy 的产品边界待核实。

## [2026-11-24] query | Agent 落地场景拆解（测试链路 / PCB / 多智能体）

- 把整理稿拆成四页：两篇 concept（[[Agent适用性判据]]、[[多智能体适用边界]]）与两篇案例 synthesis（[[测试业务链的Agent落点]]、[[PCB检查的Agent架构]]）。
- 核心框架：用“路径可枚举 + 可验证反馈”决定 workflow/agent/确定性工具；能力分参数、上下文、工具三层；确定性算法优先于 LLM。
- 案例结论：测试链的执行段才天然属于 agent，形态是流程内嵌而非对话框；PCB 检查是“算法检查 → agent 调度分诊 → LLM 解释”，并保留三条铁律（LLM 无否决权、可复现、可辩护）。
- 更新索引，gaps.md 登记测试平台集成、PCB DRC/ERC 引擎与 triage harness 三个工程细节缺口。

## [2026-11-25] expand | 后端技能树总纲

- 把视频摘要重构为「四层一轴」：硬基础 → 工程素养 → 进阶 → 暂缓，外加 Python/FastAPI 纵向主轴；先校正原文的三个隐含前提（Java 求职视角、按面试可知筛选、阶段一只到能找工作）。
- 补齐原文缺失的工程素养层：软件工程与交付、测试策略、数据库系统设计（建模/键/索引/事务/分库分表/迁移/NoSQL）、UML 与 C4 建模、设计模式与企业模式、API 安全与鉴权。
- Python 横展落到每块：类型系统、asyncio 与 GIL、SQLAlchemy 2.0 async、Alembic、Pydantic v2、uv 工具链、FastAPI 依赖注入与生命周期，并给出 Java↔Python 生态对照表与项目骨架。
- 建立「五档掌握度」与每模块自测题、三阶段毕业信号、项目阶梯，以及 22 个模块页的生长索引；新建 [[后端技能树总纲]]，更新索引，gaps.md 登记三个缺口。

## [2026-11-25] ingest | AI时代从需求到开发的统一建模方法

- 根据用户指定的 ChatGPT 对话整理需求、用例、流程、状态、数据、类、时序、原型和验收的协同建模方法。
- 补充非流程性小功能建模、功能编号追踪、Markdown/Mermaid/Git 文档归档及 Agent 协作建议，更新索引。

## [2026-11-25] query | Agent 开发工程师技能树

- 以 [[后端技能树总纲]] 的方法论为骨架，新建 Agent 方向的技能树：四层（底座 / Agent 核心 / 工程化 / 业务判断）+ 一轴（Python-FastAPI-模型 API-MCP）。
- 先划岗位边界（应用 / Agent / 平台 / Infra / 算法 / 产品），再给权重重排后的后端底座、工具设计与上下文工程、评测与护栏、成本与长任务，最后落到四级成长路径、跃迁信号、项目阶梯与面试考点。
- 与 [[AI术语分层与Agent产品形态]]、[[Agent适用性判据]]、[[多智能体适用边界]] 保持一致口径，复用 [[测试业务链的Agent落点]]、[[PCB检查的Agent架构]] 两个案例页。
- 更新索引与后端总纲的互链；gaps.md 把「Agent 岗位能力模型」缺口移入已解决，遗留市场数据缺口。

## [2026-11-25] expand | 前端技能树与技术栈学习地图

- 新建 [[前端技能树]]：四层（HTML/CSS/JS 地基 → 组件/状态/数据 → 构建/测试/性能/安全 → 设计系统与中后台），补测试、可访问性、CSP/XSS、Core Web Vitals，并标注「后端兼做管理台」的最短路径。
- 新建 [[技术栈学习地图]] 作为学习路线总入口：总目录（后端 / Agent / 前端 / 六个规划方向）、三份报告的章节目录、共用方法论（四层一轴、五档掌握度、验收四问）、新增技术栈的五步扩容规则与命名约定。
- 三份报告与地图互相链接，地图置顶于索引的综合区；规划方向只占表格行、不建空页面，避免死链。

## [2026-11-25] ingest | 抖音「前端技术栈科普-高级篇」

- 视频无独立视频接口（`extract_video` 判定为非视频资源），改用页面抓取拿到自动字幕全文，存 `raw/03-transcripts/抖音-前端技术栈科普-2026-11-25.md`，处理后归档至 `raw/09-archive/03-transcripts/`。
- 新建来源页 [[抖音-前端技术栈科普（2026-11）]]：核心观点、分层摘要、26 条同音错字勘误表、三条时效性事实核对（Bun 被 Anthropic 收购、Vite 8 用 Rolldown、Deno 团队并入 Cloudflare）。
- 新建综合页 [[前端技术栈全景]]：把内容重排为端/语言/框架/组件库/质量工具/运行时/构建/跨端七层地图，附三档落地建议与未覆盖主题。
- 新建概念页 [[前端构建工具演进]]、[[跨端开发]]、[[前端工程化工具链]]；实体页 [[Node.js]]、[[Vite]]、[[TypeScript]]、[[React]]、[[Vue]]、[[Bun]]，全部双链互连。
- 更新索引；gaps.md 登记状态管理、CSS 方案、Vite+ 定位、Element 版本关系四个缺口。
- 远程合并：与云端新增的 [[前端技能树]]、[[技术栈学习地图]] 并存，索引与日志按「两边都保留」原则合并。

## [2026-11-25] sync | 合并云端技能树，登记 AI 全栈全景图

- 拉取 `origin/main`（3 个提交：Agent 开发工程师技能树、前端技能树、技术栈学习地图），先提交本地 ingest 再合并；`index.md`、`log.md` 冲突按「两边都保留」解决，`gaps.md` 自动合并。
- 确认 [[技术栈学习地图]] 与昨天新建的 [[前端技术栈全景]] 不合并：前者回答「学什么、按什么顺序」，后者回答「当下用什么、版本现状」；在地图前端章节登记为配套速查页，三页（地图 / 前端技能树 / 全景）互链。
- 新增来源页 [[抖音-现代AI全栈技术全景图（2026-11）]]：配图存 `raw/assets/现代AI全栈技术全景图/`，正文按 12 层列出组件清单，并标注「只做分类、不做选型」的边界。
- 更新索引与 gaps 时间戳。

## [2026-11-25] ingest | 抖音「后端能直连，为什么还要放 Nginx」

- 86 秒短视频，主题是"入口层要不要加、什么时候可以不加"。ASR 原文存 `raw/09-archive/03-transcripts/抖音-Nginx为什么还要放前面-2026-11-25.md`。
- 新建来源页 [[抖音-Nginx控制入口层（2026-11）]]：三个使用场景（统一 HTTPS / TLS 终止、静态与 API 按路径分流、多实例负载分发）、"何时可直连"的判据，以及 `proxypass`→`proxy_pass`、轮询策略、内网明文三条核对。
- 新建概念页 [[反向代理与统一入口层]]：把"要不要加"上升为判断标准——横切职责是否在被重复承担；并补视频没讲的两块：四类入口层（反向代理 / API 网关 / BFF / 服务网格）的方向与分工，以及加层后必然多出的代价（多一跳、三层超时叠加、代理头透传、配置漂移、空闲连接被掐）。
- 新建实体页 [[Nginx]]：配置与平滑重启、TLS 终止的成本、静态直出与缓存、负载策略，以及"单实例小流量不必引入"的边界。
- [[后端技能树总纲]] 2.3 的"架构侧"一行挂上概念页链接；gaps.md 登记「Nginx 配置层细节」与「入口层选型横向对比」两个缺口；更新索引。

## [2026-11-25] ingest | 抖音「Nginx 为什么快」与需求合成

- 用户提供第二条视频的带时间轴文字稿，存 `raw/09-archive/03-transcripts/抖音-Nginx为什么快-2026-11-25.md`（素材为人工整理稿，非自动 ASR）。
- 新建来源页 [[抖音-Nginx为什么快（2026-11）]]：C10K 的提法、慢连接把"进程占用时间"钉死的问题模型、12 核 Linux 上的四组对照实测（Apache 256 / Apache 1 万进程 / Nginx / Caddy）、select→epoll→非阻塞的技术路径、master/worker 与端口共享、reload 不断连接、gunicorn 必须前置代理。
- 新建综合页 [[Nginx的需求与实现原理]]：把两条视频合成为一份需求结论——**容量需求刚性、部署需求渐进、两者都不成立才可直连**；给出 11 条需求（R1–R11）到实现手段与验收信号的映射表，并补两条视频都没讲的缓存与可观测。
- 回写 [[Nginx]] 增加"并发模型"一节（epoll、一核一 worker、reuseport、优雅退出、实测量级）；[[反向代理与统一入口层]] 增补"容量而非收敛"这一刚性理由，并把判据升级为"先看后端并发模型，再看部署触发条件"。
- 视频中的内存与份额数字统一降级为"量级证据"；gaps.md 增登 reuseport 与共享 fd 的连接分布差异一个缺口，更新索引。

## [2026-11-25] expand | Nginx 最小配置骨架

- 新建 [[Nginx最小配置骨架]]：把 [[Nginx的需求与实现原理]] 的 R1–R11 压成一套可改可验的配置——主配置（worker、入口超时、日志字段、gzip、缓存区）+ 站点配置（upstream keepalive、TLS 终止、静态直出、`/api/` 缓冲转发、只读接口缓存、WebSocket/SSE 长连接）。
- 单列"`proxy_pass` 斜杠规则"一节：带 URI 则替换、不带则原样转发，并给出三种写法的转发结果对照——这是该层最高频的静默事故。
- 补校验与生效流程（`nginx -t` → `-s reload` → 确认旧 worker 排空）、R1–R11 的验收方法表、七类故障现象与定位位置对照，以及三条禁令（不要在 `if` 里 `proxy_pass`、fd 上限要够、入口不做业务鉴权）。
- ⚠️ 页面底部明确标注：结构与指令来自需求推导与工程实践，**未经生产验证**，参数须按机器与流量重算。
- gaps.md 把"Nginx 配置层工程细节"收窄为「限流/缓冲区参数基准 + 灰度切流」；综合页的缺口同步指向本页；更新索引。

## [2026-11-26] query | Nginx 的架构定位与项目落地

- 起因：两条视频把 Nginx 讲成“扛慢连接”，对 FastAPI 这类异步后端是片面结论。新增 [[Nginx的架构定位与落地]]，按 nginx.org 官方文档、FastAPI 代理部署文档与 ingress-nginx 文档补齐视频未讲的五类职责：请求整形、边界防护、内容缓存、鉴权委托、可观测。
- 给出七类职责能力地图与“何时升级为 API 网关 / K8s Ingress / 服务网格”的边界；指出本项目的容量论证不成立，Nginx 的主因是入口收敛与请求整形。
- 落到 [[DDD模块边界与数据协作]] 的实际形态：保留 `/api` 前缀（免 `root_path`）、SPA 兜底、大文件上传流式、下载走 `X-Accel-Redirect`、SSE/MCP 关缓冲，附完整 `conf.d` 配置、FastAPI 侧三项配合、上线顺序与 11 项验收对照。
- gaps.md 把“Nginx 限流与灰度”收窄为纯参数基准；索引、[[Nginx的需求与实现原理]]、[[反向代理与统一入口层]] 补互链。

## [2026-11-26] lint | 补缺失来源页、修死链与孤儿页

- 恢复 [[抖音-Nginx控制入口层（2026-11）]]：该页在 git 中存在、工作区却缺失，导致索引与 5 个页面出现 6 处死链；恢复后补与 [[Nginx的需求与实现原理]]、[[Nginx最小配置骨架]]、[[Nginx的架构定位与落地]] 的互链。
- `规划清单` 更名为「不枉青春的体验清单」：文件名与索引、来源页、日志里的双链名不一致，导致死链与「索引缺失」同时出现；标题与正文标题同步更新，历史保留（git mv）。该综合页后由用户主动删除，不再恢复。
- `scripts/lint.py` 跳过 `![[x.webp]]` 一类附件嵌入，避免把图片误判为死链。
- 孤儿页补入链：[[招聘重点筛选逻辑]] ← [[Agent开发工程师技能树]]；[[抖音-现代AI全栈技术全景图（2026-11）]] ← [[技术栈学习地图]]。
- 复跑 lint：死链、孤儿页、索引缺失全部归零。
- 归档 `raw/03-transcripts/抖音-顾栀-不枉青春-2026-11-17.md` 到 `raw/09-archive/03-transcripts/`；来源页 frontmatter 路径、标题与 H1 同步为「不枉青春」（原为「青春账单」，与文件名和双链不一致）。raw 中仍剩 3 份已处理文件（两份星标 JSON、示例论文）未归档。

## [2026-11-27] query | Agent 引擎与宿主分层

- 起因：用户在「述职PPT第七页排版」会话里连问四轮 Agent 框架问题——harness 与 CLI 的区别、Desktop 与 CLI 的损耗、市面 harness 选型、Trae/Kiro 是否属于中间态、三层模型是否成立。整理为综合页 [[Agent引擎与宿主分层]]。
- 核心框架：模型（大脑）→ 引擎（harness：循环/工具/上下文/权限）→ 宿主（事件流渲染器），外加跨会话约定层（`CLAUDE.md`、memory、skills、repo 约定）；两条接口分别是工具调用协议与事件流。
- 订正两条常见说法：① 品类是**趋同演化**而非 CLI 单点演化（Copilot 2021 早于 Claude Code 2025）；② “受限”要落到锁定点与扩展口——模型层可换 API/BYOK/本地权重，引擎层可用 MCP/hooks/skills/子 agent/`CLAUDE.md` 改行为，宿主层只能选。
- 补充 IDE 型宿主的定位（Trae/Kiro 与 CLI、Desktop 并列而非中间态）、Desktop 与 CLI 的三个真实差异（worktree 落点、配置继承、自动化）、harness 七维评测与半小时测法。
- 与 [[AI术语分层与Agent产品形态]] 建立互链，并标注口径差异：该页 harness 为宽定义，本页收窄为引擎层。gaps.md 登记国内 harness 实测与七维打分、事件流接口规范两个缺口；更新索引。
- ⚠️ 国内几家产品的判断基于模型既有认知，当次检索被 403 拒绝，**未经一手资料或实测验证**，页面内已标注证据强弱。

## [2026-11-27] query | 网页端“专家 agent”是不是预制知识库+skills+MCP 的综合 agent

- 结论：方向对，但三处要拧准——多数“专家”是 RAG 应用而非 agent；泛用性来自能力包宽度而非自主性；“云端”描述引擎与工具的执行位置，不决定它是不是 agent。
- 按 [[AI术语分层与Agent产品形态]] 的三条件判：多数网页专家只满足“LLM 决策”，检索属于上下文注入而非改变环境，且缺少多步循环与状态，落在“RAG 问答 / 单步工具问答”一档。
- 专业性来源拆成四层：参数里的领域常识、上下文里的检索知识、工具里的权威数据与计算、系统提示限定的口径与拒答边界；知识库只是其中一层。
- 放到 [[Agent引擎与宿主分层]] 的三层里：模型锁定、引擎预制（用户只能在知识库与指令这类扩展口填内容）、宿主为网页、跨会话约定层近乎为零——这是它与本地 coding agent 最大的差别。
- gaps.md 登记网页端专家产品与 RAG 工程细节缺口；本轮回答已并入 [[Agent引擎与宿主分层]] 第七节「网页端“专家型”产品的位置」。

## [2026-11-27] query | OpenClaw

- 起因：用户问 2026 年初爆火的 OpenClaw 是什么。核对官网、GitHub、官方文档与 HN 检索后新建实体页 [[OpenClaw]]，登记 category: 项目。
- 定位：自托管的个人 AI 助手，常驻 Gateway 把 WhatsApp / Telegram / Slack / iMessage 等 29 个渠道接成宿主，背后可挂 Claude、GPT 或本地模型，能读写文件、跑 shell、收发消息；卖的是行动而非回答。
- 架构：Gateway（本地控制面，默认 `127.0.0.1:18789`）+ Channels + 自带 agent runtime（也支持 Claude Code/Codex 当引擎）+ Skills + Memory + cron/hooks；安全模型为可信 Gateway / 不可信执行，入站消息视为不可信。
- 时间线：2026-01 中下旬以 Clawdbot 爆火 → 01-27 改名 Moltbot → 01-30 定为 OpenClaw → 02-15 作者加入 OpenAI → 03-02 星数超过 React → 04 披露 CVE-2026-33579 与 Anthropic 订阅限制（04-21 放开）。
- 放回三层模型：它是“聊天软件当宿主”的直接例证；Memory + Skills + 工作区正是跨会话约定层被产品化。三条件全满足，属真 agent，风险也最高。
- 与 [[Agent引擎与宿主分层]]、[[AI术语分层与Agent产品形态]]、[[Agent适用性判据]]、[[Agent开发工程师技能树]] 建互链；gaps.md 登记安全与长期运行表现缺口；更新索引。
- 补四端对比（Codex 移动端 / Kimi Claw / 豆包移动端）：按执行端、入口、权限边界、主动性与产物区分“同一运行时遥控 / 云端托管 / 纯同步”三种联动模式；Codex 移动端的行为以 OpenAI 2026-05-14 官方说明为准，Kimi Claw 与豆包标注为弱证据。
- ⚠️ 安全事件、成本与平台限制来自 HN 二手报道，未读一手安全审计与 CVE 详情；页面已标注证据强弱。

## [2026-11-30] ingest | 抖音-产品AI工作流

- 起因：用户给出抖音视频链接（modal_id 7700990918169773241，作者「旅人。」，时长 254.8 秒）并附去掉时间线的完整文字稿，要求解析后存入知识库。视频解析只返回 meta，正文以用户文字稿为准。
- 核心结构：AI Coding 让编码提速（作者称 3–10 倍），但团队交付提升不到 10%，瓶颈从下游平移到需求输出；"开发两小时、需求一星期"的时间账（PRD 1 周 + 改 2 天、UI 1 周 + 三稿、前端还原 1 周 ≈ 一个月）。
- 关键因果：需求完整性在 AI Coding 时代从"可容忍"变成"硬约束"——模型用默认假设填缺口，且改需求要回退重做。
- 解法与交付物：把确认前置；产品交付高保真可交互 HTML 原型（布局/状态/交互/文案/异常态/权限态），兼作评审载体与前端代码起点；配套三条链路（完整 PRD 含需求压测、竞品参考生成、AI 工具生成后统一收敛为本地 HTML）。
- 新建 [[抖音-产品AI工作流（2026-11）]]、[[需求确认前置]]、[[高保真可交互HTML原型]]、[[Google Stitch]]；把原型一步与 [[AI时代从需求到开发的统一建模方法]] 建立升级关系，并按 [[Agent适用性判据]] 判定三条链路属 workflow。
- 勘误与核对：字幕「Google Stich」应为 Google Stitch（Google Labs，2025-05-20 I/O 发布，2026-03 的 2.0 支持多屏/语音/更强导出）；「open design」「open image r」无法对应确切产品，按原样保留并存疑；两个百分比缺口径，页面内已降级为"方向提示、不可引用"。
- 源文件归档至 raw/09-archive/03-transcripts/；更新索引；gaps.md 登记"需求压测具体做法与三条链路提示词"缺口。

## [2026-11-30] ingest | 抖音-AI时代测试卡点

- 起因：用户给出第二条抖音链接（modal_id 7686489035321498555，同一作者「旅人。」/ 自称 Java 架构师明队，时长 284.1 秒），只说"这个也总结一下"，按上一期的入库口径继续处理。工具仅返回 meta + ASR，ASR 未人工校对，原样保存。
- 核心结构：与上一期同一诊断的测试端——个人编码提效 3–10 倍、团队交付不到 10%，压力顺着接力链全压到测试；测试在给整条链路兜底，上游踩油门、下游推车。
- 解法两步：把 bug 发现前置——① 改角色，全栈工程师 → 交付工程师（对自己交付的代码负责、自测再交）；② 给工具，QA Agent 开发与测试共用（定范围与必验点 + 自动跑单测/集成/E2E）。
- 工具形态：1 个顶层路由器 + 8 个 skill 调度 7 个专职阶段，唯一人工确认点在用例设计（定义质量标准），末端三道门禁（执行证据、独立审查、就绪）。
- 新建 [[抖音-AI时代测试卡点（2026-11）]]、[[缺陷发现前置]]、[[交付工程师]]、[[QA Agent]]；新建综合页 [[AI产研流程的两个卡点]]，把需求端与测试端做镜像对照并给出前置化六步公式；回填 [[需求确认前置]] 的相关概念。
- 勘误：全站→全栈、用力→用例、深沉→生成、提校→提效、不踩线→不采信；阶段列举"审查报告、深沉"疑有重复，阶段数与 skill 数不一致，已在来源页标注存疑。
- 归档至 raw/09-archive/03-transcripts/；更新索引与 gaps。

## [2026-12-01] query | AR 眼镜实现鲸鱼娘 3D 角色与现实物体交互的可行性

- 结论分层：角色呈现与用户交互——AR 眼镜已可做；角色对现实物品的「感知—反应」——需头显或云端 AI 补；角色「物理操纵」现实物品——不可行，虚拟物体无法施力。
- 拆四层能力（显示 / 锚定渲染 / 用户交互 / 场景理解）与角色↔现实物体的 L1–L4（感知存在、空间关系、语义反应、物理操纵），指出场景理解与遮挡是眼镜端的真瓶颈。
- 硬件选型：验证用 Quest 3 / Vision Pro；眼镜形态看 Snap Spectacles、Xreal、RayNeo、Rokid；企业场景理解看 Magic Leap 2。工程取舍：VRM + toon shader、标记物降级识别、端云混合、只做视觉一致的物理交互。
- 新建综合页 [[AR眼镜与3D数字人交互可行性]]；与 [[跨端开发]] 的「先定端再定栈」互链；gaps.md 登记 AR 硬件规格与实测缺口；更新索引。
- ⚠️ 库内无 AR/XR 资料，本页为库外补充，硬件状态基于模型既有认知（截止 2026-05），未经一手规格与实测验证。

## [2026-12-04] sync | GitHub 星标与关注列表

- 抓取 GitHub 公开 API：`GET /users/GY0316/starred`（两页合并，135 个星标仓库）与 `GET /users/GY0316/following`（4 个关注账号）。
- 与 [[GitHub 星标快照 2026-11]] 对比：新增 39 个公开星标，移除 0 个；新增方向集中在 AI coding、spec-driven、Agent/MCP、数据库、3D/视频/语音和系统工具。
- 更新 [[GitHub 星标仓库总览]]：135 个星标按 15 个主题、9 种形态重新生成分类和统计，补充 Following 小节。
- 新建 [[GitHub 星标快照 2026-12]]，保存最新星标与关注列表的字段、获取方式、版本差异和数据边界；更新 `wiki/index.md`。
- 快照文件保留在 `raw/01-articles/`，不归档到 `raw/09-archive/`，便于后续重抓对比。

## [2026-12-05] query | Agent 工具分层与多 Agent 协作

- 把模型、Harness、Host、编排层、工具、知识、ACP/MCP 与模型接入层拆开，修正“供应商是大脑”和“CLI/IDE 是工具”的常见混淆。
- 明确 Agent 编排负责任务生命周期、工作区、权限、测试和合并；ACP 是客户端与 Agent 之间的通信协议，不是编排本身。
- 对照 DeepSeek Harness、Orca、T3 Code、Warp：Harness 执行任务，Orca 远程调度和协作，T3 Code 远程控制，Warp 提供本地终端体验。
- 指出“Codex 写文档、Claude 写代码、Antigravity 做 UI”只能作为实验假设；专业 Agent 应由 Role Profile + Skills + Tools + Context + Acceptance Tests 定义。
- 用 PCB 检测案例说明 Skill 与确定性 DRC/ERC 的边界，并给出 cc-switch、Magpie、OmniRoute 的配置和路由分工。
- 新建 [[Agent工具分层与多Agent协作]]，与 [[Agent引擎与宿主分层]]、[[多智能体适用边界]]、[[Agent开发工程师技能树]]、[[PCB检查的Agent架构]] 建立互链；更新索引。
- 记录缺口：Orca/T3 Code/DeepSeek Harness 的远程与 ACP 实测、厂商能力固定评测集、ACP/MCP 正式规范与安全边界。

## [2026-12-05] create | 可复用 Skills 与 MCP 汇总

- 新建 [[可复用Skills与MCP汇总]]，作为后续从网上发现的 Skills、MCP Server 与能力包的统一登记入口。
- 分开记录 Skill 的工作流/入口/依赖/验收和 MCP 的 Server 类型/工具/配置/权限，避免把提示词、插件和外部工具混为一类。
- 加入候选模板、评审问题、跨项目导入检查单、本地配置入口参考、讨论记录与缺口清单；更新索引，暂不写入任何私密凭据或个人项目数据。

## [2026-12-05] ingest | Skills 热榜候选

- 将用户提供的 Skills 热榜摘录登记到 [[可复用Skills与MCP汇总]]：`find-skills`、`hyperframes-cli`、`agent-browser`、`hyperframes`、`grill-me`、`design-mobile-apps`、`media-use`、`reddit-automation`、`hyperframes-registry`、`grill-with-docs`，以及周增量黑马 `ui-taste`、`ai-video-generation`。
- 保留榜单的累计值、周增量和排名作为“发现信号”，统一标注为待核验，不把热度等同于质量、安全、真实安装量或官方认证。
- 按 Skill 工作流、浏览器/媒体权限、平台合规、供应链、文件写入和许可证问题补充初审提示；下一步逐条核验仓库和实际运行效果。

## [2026-12-05] ingest | Skills 系列原件备份

- 按发布方聚合抓取公开 Skills 仓库原件：`anthropics/skills`、`designed-by-ai/skills`、`flowkit-labs/skills`、`heygen-com/hyperframes`、`mattpocock/skills`、`vercel-labs/agent-browser`、`vercel-labs/skills`。
- 原件保存到 `raw/01-articles/skills-snapshots/2026-12-05/publishers/`，保留 `SKILL.md`、脚本、模板、许可证和仓库说明；去掉 `.git`，不含账号凭据或个人数据。
- HeyGen 仓库采用 `skills/` 稀疏快照，避免把大型视频编辑器代码库和无关构建产物全部塞入知识库；其余系列保存公开仓库原件。
- 在 [[可复用Skills与MCP汇总]] 补充快照索引、来源链接、Skill 数量、文件规模和待核验项；新增 `raw/01-articles/skills-snapshots/2026-12-05/manifest.md` 记录 commit SHA 和抓取边界。
- `ui-taste`、`ai-video-generation`、`grill-with-docs` 存在同名或复制品，暂不冒充唯一原件，待后续锁定原始发布方。

## [2026-12-06] ingest | 视频里的 7 个 Skill 候选

- 将用户按出场顺序整理的 7 个视频 Skill 候选登记到 [[可复用Skills与MCP汇总]]：`video-shotcraft`、`xilo-opus-video`、`lemo-opuscar`、`mg-styles-15`、`huashu-art-motion`、`dashi-animationstyle`、`wtt code animation studio`。
- 保留每个 Skill 的用途、风格/输出线索和依赖风险；统一标记“来源待核验”，不把视频说明当成可安装原件。
- 视频没有公开仓库地址或代码，作者称提示词和文档需要在评论区留言索取；待拿到原始材料后，再补来源、许可证、版本、权限和验收记录。

## [2026-12-06] ingest | RK3588 端侧 AI 方案（两条抖音视频）

- 用户给出两条抖音收藏：`modal_id=7696351379698322715`（RK3588 本地部署千问 3.5-2B，5 分 11 秒）与 `modal_id=7714893239068773668`（吴工开源 12 层 PCB 的 RK3588 方案，2 分 40 秒）。用 `extract_video` 取 ASR，转写存 `raw/03-transcripts/`，处理后归档至 `raw/09-archive/03-transcripts/`。
- 新建来源页 2 篇：[[抖音-RK3588本地部署千问3.5-2B（2026-12）]]、[[抖音-RK3588开源硬件方案（2026-12）]]。均含事实核对表与同音错字勘误；把"图形处理器 Cortex-A76+A55"标为口误，"千问 3.5 2B"标为未独立核实。
- 新建概念 2 篇：[[端侧大模型部署]]（三段延迟 / 五步流程 / 三类报错 / 三个预算）、[[视觉编码器与语言模型分工]]（`.rknn` + `.rkllm` 两文件与图像首字差值的因果）。
- 新建实体 4 篇：[[RK3588]]、[[RKLLM Toolkit]]、[[RKNN Toolkit]]、[[泰山派4M开发板]]。
- 新建综合 1 篇：[[RK3588端侧AI方案]]，把硬件与软件两条视频合成一个方案——骨架图、规格取舍、延迟预算、场景匹配、demo 到产品的六项差距、复现清单。
- 事实基线用瑞芯微官方规格与 Radxa/Firefly 的 RKLLM 部署文档对齐：视觉编码 ≈3.76 s、LLM 加载 ≈3.05 s 与视频 3.8 s / 5 s 量级吻合；补记 2026-03 RKNN3 SDK 对 LLM/VLM 改用 W4A16 G32 的时效性偏差。
- 更新 `index.md`；在 [[gaps]] 登记功耗散热、连续稳定性、量化精度对照、视频流帧率等待补项。

## [2026-12-11] lint | Skills 控制面闭环：编目、清单与体检

- 新增 `scripts/skills_catalog.py` 与 `skills/catalog.json`：从 2026-12-05 快照编目 89 个唯一技能、7 个来源，记录 commit、路径、哈希与许可证；排除 `anthropics/skills/template`。
- 重写 `skills_doctor.py` 与 `skills_sync.py`：修复 macOS 链接识别，支持 `$REPO` 与 `hosts.local.json`、`machines` 多机过滤、`managed_by`/`deploy` 归属；体检同时校验 catalog 与快照一致性。
- 将 `skills/manifest.json` 对齐到本机：14 条失效路径清零；7 个视频技能标记为仅 Windows；cc-switch、Orca、skills CLI 管理的技能改为只登记不部署；项目技能改用 `$REPO`。
- 修正 [[可复用Skills与MCP汇总]] 的文件数（`heygen` 368、`agent-browser` 742），并注明原始 `manifest.md` 是抓取前计数。
- 体检结果：0 问题；`skills_sync.py --plan` 无待执行动作。

## [2026-12-11] ingest | 工程绘图 Skills：archify 与 diagram-design

- 用户提供三个 GitHub 源码包（`archify-main.zip`、`archify.zip`、`diagram-design-main.zip`），在临时目录解包检查，确认来源为 `tt-a1i/archify`（Apache-2.0，v3.3.5）与 `cathrynlavery/diagram-design`（MIT，v2.6）。
- 新建 2026-12-11 稀疏快照：`archify/` + `archify-pr/`（517 files）与 `skills/diagram-design/`（341 files）；不保存文档站点、CI 与示例站；`manifest.md` 记录版本、许可证与“无 `.git`、commit unknown”的边界。
- `catalog.json` 扩为多快照：92 个技能 / 9 个来源；`manifest.json` 新增 `archify`、`archify-pr`、`diagram-design` 三条，其中 archify 两条已链接到 `~/.claude/skills`，`diagram-design` 由 Claude 插件托管。
- 在 [[可复用Skills与MCP汇总]] 补充两个绘图 Skill 的能力边界与选型建议；体检 0 问题。

## [2026-12-12] query | Skills 管理策略

- 新建 [[Skills管理策略]]，把四层结构、五种 owner、项目拖拽与系统安装两条通道、状态机、多机与宿主策略固化为策略页。
- 明确 AI 与人的职责边界：人决定装不装、装在哪台机器、是否启用；AI 负责编目、维护清单、同步、体检与分组提交。
- 与 [[可复用Skills与MCP汇总]] 互链，并在 `index.md` 增加入口；当前 92 个原件 / 9 个来源 / 20 条启用，体检 0 问题。

## [2026-12-12] sync | GitHub 星标与关注列表

- 抓取 GitHub 公开 API：GET /users/GY0316/starred（149 个星标）与 GET /users/GY0316/following（4 个关注账号）。
- 与 2026-12-04 快照对比：新增 24 个、移除 10 个，总数 135 → 149；关注列表不变。
- 新增方向集中在 FFmpeg 视频工具链、本地推理引擎、设计评审/人格化 skills、设计资源清单与 3D 建模引擎。
- 更新 [[GitHub 星标仓库总览]] 与 [[GitHub 星标快照 2026-12]]，并同步 wiki/index.md 的条数。

## [2026-12-12] ingest | OfficeCLI：面向 agent 的 Office 命令行

- 新建工具实体页 [[OfficeCLI]]：核验 `iOfficeAI/OfficeCLI` 仓库、Apache-2.0 许可证、`v1.0.164`（2026-12-07）与单文件二进制安装方式。
- 明确回答“是否需要安装”：需要装 `officecli` 二进制；不需要装 Microsoft Office，也不需要额外 .NET 运行时。MCP 与 Skill 都依附于该二进制。
- 在 [[可复用Skills与MCP汇总]] 新增「CLI 清单」记录格式与首条候选，把 OfficeCLI 同时登记为 CLI、内置 MCP server 和内置 Skill，避免重复建三条能力。
- 记录关键边界：会直接改写 `.docx` / `.xlsx` / `.pptx`，批量操作前保留原件并跑 `validate`；默认联网检查更新，企业环境应关闭自动更新或走内部镜像。
- 状态标为「待安装验证」：本机当前未安装 `officecli`，尚未做真实 PPT/Word 生成与 MCP 注册验收。

## [2026-12-12] sync | 星标清理：149 → 140

- 重新抓取 GitHub 公开 API，当前星标 140 个、关注 4 个；新快照存 `raw/01-articles/github-stars-2026-12-12-2.json` 与 `github-following-2026-12-12-2.json`。
- 相对同日早间 149 个：新增 1 个（`unslothai/unsloth`），取消 10 个（`free-claude-code`、`FFmpegFreeUI`、`OpenCut`、`ffmpeg-kit`、`ddns-go`、`Concat`、`UniXNU`、`nvdriver`、`t3code`、`Awesome-FL`）。
- 按用户要求，已取消项不再出现在 [[GitHub 星标仓库总览]] 的分类清单中，只在 [[GitHub 星标快照 2026-12]] 与本日志保留差异记录。
- 分类由 15 组扩为 16 组，新增「模型训练、微调与本地推理」，收纳 `unsloth`、`basalt`、`splash`、`Strata`。
- 重新生成总览：140 个仓库 / 16 组 / 9 种形态；当前仍有 1 个已归档仓库 `lipangit/JiaoZiVideoPlayer`。

## [2026-12-13] sync | 星标清理：140 → 128

- 重新抓取 GitHub 公开 API，当前星标 128 个、关注 4 个；新快照存 `raw/01-articles/github-stars-2026-12-13.json` 与 `github-following-2026-12-13.json`。
- 相对 12-12 晚间 140 个：无新增，取消 12 个（`FFmpeg/FFmpeg`、`Federated-Learning-with-Differential-Privacy`、`aily-blockly`、`claude-code-templates`、`pi`、`Academic_Smart_Contract_Papers`、`naive-ui-admin`、`vue-manage-system`、`andrej-karpathy-skills`、`deep-gradient-compression`、`60s`、`vue-naive-admin`）。
- 已取消项继续从 [[GitHub 星标仓库总览]] 分类清单中移除，只在 [[GitHub 星标快照 2026-12]] 与本日志保留记录。
- 重新生成总览：128 个仓库 / 16 组 / 9 种形态；`JiaoZiVideoPlayer` 仍为唯一已归档星标。

## [2026-12-13] ingest | Taste Skill 快照入库

- 稀疏克隆 `Leonxlnx/taste-skill`（commit `952435f63acece7d2fcb4b4d3c1786c1c43603e0`），保存 `skills/taste-skill/`、`LICENSE`、`README.md`、`CHANGELOG.md` 到 `raw/01-articles/skills-snapshots/2026-12-13/publishers/Leonxlnx/taste-skill/`。
- 快照 1,634 files / 35.1MB；`SKILL.md` 版本 `tasteskill 2.5.1`；MIT；运行需 Node 22+ 与 Chrome/Edge/Chromium。
- 在 [[可复用Skills与MCP汇总]] 增加 2026-12-13 条目，并明确边界：适合官网/落地页，不是 React 组件库，不接管 Ant Design 后台。
- `skills/catalog.json` 重新生成：93 个技能 / 10 个来源；`skills/manifest.json` 增加 `design-taste-frontend` candidate，`deploy: false`，未部署到任何宿主。

## [2026-12-13] chore | Skills 多机身份区分

- 共享清单继续使用 `skills/manifest.json`；本机身份改由 `skills/machine.local.json` 提供，本机路径覆盖继续放 `skills/hosts.local.json`。
- `skills/*.local.json` 统一加入 `.gitignore`，避免不同电脑的本机路径和机器 ID 被提交到共享仓库。
- `machines` 现在同时接受操作系统名（`windows`/`mac`/`linux`）和具体机器 ID；两台同为 Windows 的电脑可用 `gy-desktop`、`windows-laptop` 区分。
- `skills_doctor.py` 开头会打印本机机器 ID 与平台，便于核对当前体检的是哪台电脑；本机已建立 `gy-desktop`，不进入 Git。

## [2026-12-13] sync | 星标清理：128 → 122

- 按用户新一批清理结果重新抓取 GitHub 公开 API，当前星标 122 个、关注 4 个；新快照存 `raw/01-articles/github-stars-2026-12-13-2.json` 与 `github-following-2026-12-13-2.json`。
- 相对同日第一轮 128 个：取消 7 个（`JiaoZiVideoPlayer`、`PlasticityMCP`、`supabase`、`create-t3-app`、`multica`、`moli`、`GitNexus`），新增 1 个（`motiondivision/motion`）。
- 已取消项从 [[GitHub 星标仓库总览]] 分类清单中移除，只在 [[GitHub 星标快照 2026-12]] 与本日志保留差异记录。
- 重新生成总览：122 个仓库 / 16 组 / 9 种形态；当前已无归档星标。

## [2026-12-13] ingest | 面试八股文系列（interview-guide）蒸馏

- 读取 `csguide-dabai/interview-guide`（commit `9821f6af0cfd5948f2f116b829e62778f842c7b5`，最后提交 2021-12-02）的 13 篇 Markdown，按“校招后端面试准备”主题重组为 14 个 wiki 页面。
- 新增来源页 [[面试八股文系列（interview-guide）]] 与总纲 [[校招后端面试准备路线]]；分科页覆盖 [[校招面试八股文]]、[[Java基础面试重点]]、[[Java并发面试重点]]、[[JVM面试重点]]、[[MySQL面试重点]]、[[Redis面试重点]]、[[操作系统面试重点]]、[[计算机网络面试重点]]、[[数据结构与算法面试重点]]。
- 新增实体页 [[JavaGuide]]、[[LeetCode]]、[[OI-wiki]]，用于承接原文反复引用的学习资源。
- 移除公众号、微信个人号、后台回复领取、点赞/三连、二维码与推广跳转；只保留书目、开源仓库和公开课程名。修正原文中的“TCP 三次握手和 UDP 四次挥手”等笔误。
- 仓库未声明 LICENSE，因此本库只做摘要、重组和评论，不复制原文；原文以 Java 8/Redis 6/MySQL 5.7-8.0 为主，版本细节需按当前环境复核。

## [2026-12-13] ingest | FDE 知识库总览

- 读取 `VanGong1999/FDE`（commit `e7cee03052825766bdd7e41ecf0f63d67ae5dc36`，最后推送 2026-12-03）的 1356 篇 Markdown（约 12.15 万行），蒸馏为单页 [[FDE知识库总览]]。
- 主线覆盖 FDE 角色边界、技术×客户×产品能力模型、Discover-Design-Deploy-Review、POC/Pilot/Production 门禁、AI 架构决策树、RAG/Agent、Eval/Guardrails、生产化与面试地图。
- 明确标注项目规模、star/fork、许可证边界与时效风险：`12`/`13` 为公众号存档，`11` 为课程笔记，`14` 为机器翻译，不能一律按 MIT 原创内容使用。
- 单页末尾给出 2 小时/1 天/1 周读法、三本手册用法（交付/方案/面试）与一页行动清单。

## [2026-12-20] sync | 星标更新：122 → 116

- 重新抓取 GitHub 公开 API，当前星标 116 个、关注 4 个；新快照存 `raw/01-articles/github-stars-2026-12-20.json` 与 `github-following-2026-12-20.json`。
- 相对 12-13 第二轮：取消 12 个、新增 6 个，净减 6 个；线上清理幅度比净数更大。
- 取消：`csguide-dabai/interview-guide`、`CursorTouch/Windows-MCP`、`deepseek-ai/deepseek-harness`、`moyuxianren01/mesh-avatar-studio-zh`、`op7418/guizang-ppt-skill`、`shinshin86/mesh-avatar-studio`、`stablyai/orca`、`TailAdmin/tailadmin-free-tailwind-dashboard-template`、`wbr664393425-lgtm/scaffold-master`、`wrong-nebula/sculta`、`xiaomabenten/system_architect`、`xufuji456/FFmpegAndroid`。
- 新增：`BaaRai/ARTEX`、`kingcharleslzy-ai/dsh-purge`、`Koimsurai/Arke`、`mermaid-js/mermaid`、`RuoJi6/ARTEX`、`SirilLM/siri-llm`。
- 更新 [[GitHub 星标仓库总览]] 为 116 个仓库 / 16 组 / 9 种形态，并补回 Following 小节；同步刷新 [[GitHub 星标快照 2026-12]]、`wiki/index.md` 与生成脚本。
