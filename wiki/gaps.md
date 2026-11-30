---
title: 学习缺口
type: gaps
updated: 2026-11-27
---

# 学习缺口

> 知识库的「待办学习清单」。query、lint、evolve、ingest 发现库里缺什么，就登记在这里；被资料回答后移到「已解决」。
> 格式：`- [ ] 问题 — 产生原因 — 建议资料类型`

## 待学习

- [ ] 位置编码如何让注意力感知顺序？ — 由 [[注意力机制]] 的「相关概念」引出 — 论文 / 技术文章
- [ ] 多头注意力各头学到什么不同关系？ — 由 [[注意力机制]] 引出 — 论文 / 可视化分析文章
- [ ] 星标里 12 个 `#agent-skills` 哪些真正可用？ — 星数不能代表质量 — 实跑 3 个后写评测页
- [ ] 用户自己的 star 列表（Lists）分组要不要纳入？ — API 不返回该数据 — 网页端导出清单
- [ ] 前端状态管理怎么选（Redux/Zustand/Jotai/Pinia）？ — 视频只提了一句“状态管理”，无细节 — 对比文章 + 各库文档
- [ ] CSS 方案演进（Tailwind 原子化 / CSS Modules / CSS-in-JS）？ — 视频转写“把类继承格式写成纯字母串”，含义不清 — 专题文章
- [ ] Vite+ 的定位、能力与收费模式？ — 视频只提到“想统一包管理器和 lint/format/test 配置” — 官方文档
- [ ] Element 2 / Element Plus / Element3 的版本与维护关系？ — 视频说法需要一手核实 — Element Plus 官方仓库与文档
- [ ] REST / SOAP / gRPC / GraphQL / WebSocket / WebRTC 的系统对比与选型判据 — 2026-11-24 query 发现库内只有 HTTP/OpenAPI/MCP 与 Webhook 片段，没有独立协议页 — 各协议官方规范 + 工程实践文章，产出 syntheses
- [ ] SSE、JSON-RPC、MQTT、AMQP/Kafka、tRPC、WebTransport 等补充协议的定位 — 同上，七种协议之外还有常用通道 — 官方文档与选型对比
- [ ] WebRTC 的 STUN/TURN 部署与 SFU/MCU 选型 — 同上，库内完全空白 — 工程实践与运维文档
- [ ] 虾测（LobstestAI）与 workbody（按 CodeBuddy 理解）的产品边界 — 2026-11-24 整理稿基于名称与描述推断，未核实 — 产品文档 / 实际试用
- [ ] Agent 落地案例的工程细节（测试平台集成、PCB DRC/ERC 引擎、triage harness） — 2026-11-24 案例只到架构层，未展开实现 — 项目实践 / 行业文档 / 实际搭建
- [ ] 制造业 ERP / MES / WMS / QMS 的限界上下文划分与销售订单全生命周期协作 — 2026-11-25 讨论只能基于库内测试业务案例外推，库中无制造业核心系统资料 — ISA-95 标准、O2C（订单到收款）流程文档、MES/WMS/QMS 厂商实施案例、APS 排程资料
- [ ] 企业集成模式（EIP）、Saga 流程编排与 CDC 的工程做法 — 2026-11-25 系统间集成讨论：库内已有事件信封/Outbox/Webhook 片段，缺集成模式、补偿事务与变更数据捕获的系统资料 — Hohpe《Enterprise Integration Patterns》、Debezium 文档、Saga 模式资料
- [ ] 制造测试业务的数据库建模案例（委托单、样件、检测项、报告的主外键/索引/冗余取舍） — [[后端技能树总纲]] 的数据库设计一节只能给通用原则 — 实际表结构 + 查询模式 + 数据量
- [ ] Python 微服务治理方案选型（熔断、限流、配置中心、注册发现的成熟库与边界） — [[后端技能树总纲]] 指出 Python 缺 Spring Cloud 等价全家桶，只能靠 K8s 与网关补 — pybreaker/tenacity/slowapi 实践、Kong/APISIX 文档
- [ ] [[后端技能树总纲]] 22 个模块页的自测题参考答案与判据细化 — 目前只有问题，没有可对照的答案 — 随各模块页逐篇补
- [ ] 状态机建模的系统方法（状态划分、非法迁移、与命令/幂等/事件的关系） — 2026-11-25 query 发现库内只有 [[API交互面与契约治理]] 的「状态机分层」片段和各页零散的状态描述，没有独立概念页 — 状态机模式专著、订单/工单/设备建模案例、Temporal 等流程引擎文档
- [ ] 业务流程建模：泳道图、活动图与事件风暴 — 2026-11-25 query 发现「泳道」「事件风暴」在库内零命中，[[后端技能树总纲]] 只在 UML 子集里列了活动图一行 — BPMN 2.0 规范、事件风暴工作坊资料、真实流程建模案例
- [ ] UML / C4 逐图示例与工具链（Mermaid 之外的 PlantUML、Structurizr、Excalidraw） — 库内只有图表清单与画图约定，缺可对照的完整示例；[[后端技能树总纲]] 已把「架构建模：UML 与 C4」列为待写模块 14 — c4model.com、Structurizr/PlantUML 文档、真实系统架构文档
- [ ] Nginx 限流与缓冲区的**参数基准**——限流算法与灰度切流的做法已由 [[Nginx的架构定位与落地]] 补齐（漏桶 burst/nodelay、dry-run、ingress canary），[[Nginx最小配置骨架]] 也已给出路径拼接、长连接与排障对照，但仍缺"这台机器该调成多少"的压测依据 — 生产压测数据 + 官方 tuning 文档
- [ ] 入口层选型：Nginx / Caddy / Traefik / Kong / APISIX 的取舍与迁移成本 — 视频只提到 Nginx，库内没有横向对比 — 各项目官方文档 + 基准测试
- [ ] "master 共享监听 fd" 与 `reuseport` 两种模式的连接分布均匀性、惊群效应与实测差异 — [[Nginx的需求与实现原理]] 只指出两种做法，没给取舍依据 — 内核 `SO_REUSEPORT` 文档 + nginx 官方说明 + 压测
- [ ] 国内 Desktop harness（Kimi Code、DeepSeekHarness、豆包工作、WorkBuddy）的实测对照与七维打分 — [[Agent引擎与宿主分层]] 的判断来自模型既有认知，当次检索被 403 拒绝，未核实 — 各产品官方文档 + 同一任务的跨产品实测
- [ ] 引擎↔宿主的“事件流”接口规范，以及跨会话约定层换 harness 的迁移成本 — [[Agent引擎与宿主分层]] 只做了行为观察 — Claude Agent SDK 文档、各宿主实现、一次真实迁移记录
- [ ] 网页端“专家 agent”类产品的形态与工程细节（GPTs / Coze / Dify：知识库分块、混合检索、引用与拒答、平台预制引擎的可配置边界） — 2026-11-27 query 发现库内只有 RAG 的零散提及，缺独立页面，无法判断“专家 agent 到底是不是 agent” — 各平台产品文档 + RAG 工程实践文章 + 一次上手实测
- [ ] OpenClaw 的安全模型与长期运行表现（CVE 详情、沙箱与权限边界、Memory 可靠性、多 agent 路由、token 成本） — [[OpenClaw]] 只有官方描述与二手报道 — 安全审计报告、CVE 详情、真实部署记录与成本数据
- [ ] Kimi Claw 与豆包移动端的“手机—桌面”联动机制（执行端在哪、能否碰本机文件、权限与数据边界） — 2026-11-27 query 只有 HN 讨论与产品标题，Kimi 官网页面内容为空、豆包缺一手资料 — 官方文档/发布会 + 实际试用
- [ ] LLM 中转站 / 模型网关的工程细节：prompt caching 透传、tool calling 保真（thinking block、tool_use id、stop_reason、并行调用）、上下文静默截断、配额感知回退与计费加价 — 2026-11-27 query 只从 [[GitHub 星标仓库总览]] 的 G3 组（cc-switch、OmniRoute）与 [[反向代理与统一入口层]] 的通用网关框架外推，无一手资料 — OmniRoute / LiteLLM / one-api 源码与文档 + 同一 agent 任务在直连与中转下的对照实测
- [ ] 模型厂商三种商品形态的边界：官方 API、订阅产品（Claude Pro/Max、ChatGPT Plus、Kimi 套餐）、开放权重自托管——各自的 ToS 限制、计费口径与单 token 成本 — 2026-11-27 query 发现 [[Agent引擎与宿主分层]] 只说“可换 API/BYOK/本地权重”，未展开三者差异 — 各家定价页与 ToS + orca 这类“订阅跑 agent 集群”工具的合规说明
- [ ] 模型身份的验证方法：如何用固定 eval set 判断一个端点背后真的是宣称的模型（而非降级、混用或截断版本） — 2026-11-27 query 发现“模型名是声明不是事实”，库内无可操作判据 — 可复现的 agent 评测任务集 + 多端点跑分记录

## 已解决

- [x] Agent 开发岗位的能力模型、简历表述与面试考察点 — 由 [[Agent开发工程师技能树]] 回答（2026-11-25）：给出岗位边界、四层能力、四级成长与跃迁信号、项目阶梯、简历写法与面试考点；市场 JD 与薪资数据仍缺，已作为缺口写在该页末尾。
