# Skills 系列原件快照清单

快照日期：`2026-12-05`

## 保存范围

- 原件根目录：`raw/01-articles/skills-snapshots/2026-12-05/publishers/`
- 聚合规则：先按 GitHub 发布方，再按仓库名保存；同一发布方的 Skill 系列放在一个仓库目录内。
- 保存内容：公开仓库中的 `README`、`LICENSE`、`SKILL.md`、脚本、模板、配置和示例。
- 排除内容：`.git`、依赖缓存、构建产物、下载文件、账号凭据、Cookie、API key、个人数据。
- HeyGen HyperFrames 使用 `skills/` 稀疏快照，避免把大型视频编辑器的无关代码和资产全部复制入库。

## 快照来源

| 发布方 / 仓库 | 来源 | 抓取 commit | 抓取时间 | 保存范围 | 文件数 | Skill 数 | 状态 |
|---|---|---|---|---|---:|---:|---|
| `anthropics/skills` | [GitHub](https://github.com/anthropics/skills) | `c82f95bc9d46711013adb11f692bcd915f559ce0` | 2026-12-05 | 公开仓库文件 | 469 | 20 | 已备份 |
| `designed-by-ai/skills` | [GitHub](https://github.com/designed-by-ai/skills) | `f47b51b1bccec1eb6394709edd0230db0c32863f` | 2026-12-05 | 公开仓库文件 | 10 | 1 | 已备份 |
| `flowkit-labs/skills` | [GitHub](https://github.com/flowkit-labs/skills) | `90c852bee7aaf90a914b0ac066264a12690ed8ac` | 2026-12-05 | 公开仓库文件 | 6 | 3 | 已备份 |
| `heygen-com/hyperframes` | [GitHub](https://github.com/heygen-com/hyperframes) | `49b1df378a268fd2187d4c5513a8406db31e1cf1` | 2026-12-05 | `skills/` 稀疏快照 | 375 | 9 | 已备份 |
| `mattpocock/skills` | [GitHub](https://github.com/mattpocock/skills) | `f72828b1963140a33111a18bb3c4c64ebac305bc` | 2026-12-05 | 公开仓库文件 | 221 | 40 | 已备份 |
| `vercel-labs/agent-browser` | [GitHub](https://github.com/vercel-labs/agent-browser) | `0d418bb0eb2a9b581670bd6ac69f1d0d5e237554` | 2026-12-05 | 公开仓库文件 | 746 | 14 | 已备份 |
| `vercel-labs/skills` | [GitHub](https://github.com/vercel-labs/skills) | `71e158fd4abf3aa2f1c9d51d06e83d74a1cfa862` | 2026-12-05 | 公开仓库文件 | 253 | 5 | 已备份 |

## 已备份系列的定位

- `anthropics/skills`：Claude API、Managed Agents、文档/Office、MCP、Skill 创建和工程化参考。
- `designed-by-ai/skills`：移动 App 设计和 Sleek API 工作流。
- `flowkit-labs/skills`：DoAny/网站构建和 Reddit 人工审阅型自动化。
- `heygen-com/hyperframes`：可编辑 AI 视频、CLI、素材处理、Slideshow、注册表和视频工作流。
- `mattpocock/skills`：工程化、实现规范、评审、文档、知识沉淀和多 Agent 协作。
- `vercel-labs/agent-browser`：浏览器自动化、Browser Use、WebMCP、浏览器安全与 Personal Agent Protocol。
- `vercel-labs/skills`：Skill 发现、安装和开放 Skills 生态运行时。

## 待核验来源

以下条目来自用户提供的 Skills 热榜摘录，不计入已备份原件：`ui-taste`、`ai-video-generation`、`grill-with-docs`。这些名称在搜索结果中存在多个同名或复制品，必须先锁定唯一发布方、仓库路径和 commit，再作为原件备份。

## 复现方式

需要复现某个系列时，按表中的 GitHub URL 和 commit SHA 获取同一版本；如果原仓库已删除或改名，以本目录快照作为原件依据，并在知识页中保留来源链接和快照边界。
