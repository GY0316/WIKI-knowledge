---
title: Skills管理策略
type: synthesis
date: 2026-12-12
tags: [Skills, 技能管理, Claude Code, Codex, Orca, manifest, 工作流]
sources:
  - 本仓库 skills/README.md 与 skills/manifest.json
  - 2026-12-05 与 2026-12-11 Skills 原件快照
  - 用户在 Skills 管理讨论中的结论
---

# Skills管理策略

> 一句话：**一份技能只能有一个 owner；清单只做决策，不保存副本；项目内的技能靠拖拽进入，系统级的技能由 AI 按清单安装。**

## 问题

本地同时使用 Claude Code、Codex、Orca、cc-switch 和多个插件市场，技能散落在五六个目录里：

- 同一个技能在插件目录、`~/.agents/skills`、`~/.claude/skills` 各有一份，升级后静默漂移。
- 清单里的路径指向另一台机器，体检时大量“canonical 不存在”。
- 不知道某个技能是谁装的、从哪来、能不能删、删了会不会影响别的宿主。

所以先不讨论“收哪些技能”，先回答四个问题：**从哪来、谁在管、装在哪、怎么回滚。**

## 结论

用四层结构管原件与部署，用五种 owner 划清工具边界，用两条安装通道区分“项目专用”和“系统通用”。

## 四层结构

| 层 | 位置 | 职责 | 谁维护 |
|---|---|---|---|
| 原件层 | `raw/01-articles/skills-snapshots/<日期>/publishers/<发布方>/<仓库>/` | 上游源码的只读快照，带 commit、版本、许可证 | 抓取 / 解包流程 |
| 编目层 | `skills/catalog.json` | 唯一 id、路径、哈希、版本、许可证 | `scripts/skills_catalog.py` |
| 清单层 | `skills/manifest.json` | 启用/候选/停用、宿主、归属、机器范围 | 人工决策 + AI 维护 |
| 部署层 | `~/.claude/skills`、`~/.codex/skills`、`~/.agents/skills`、项目 `.claude/skills` | 由清单生成的链接，可随时重建 | `scripts/skills_sync.py` |

技能正文永远只存一份：要么在快照里，要么在它自己的真源里。宿主目录只放链接，所以删掉宿主目录不会丢技能。

## 五种 owner

| `managed_by` | 谁维护 | 清单里的行为 |
|---|---|---|
| `manifest` | 你，通过清单决策 | `skills_sync.py` 建链接 |
| `project` | 项目仓库 | 随仓库走，不重复部署 |
| `local` | 本机手工 | 只登记，不移动 |
| `orca` / `skills-cli` / `cc-switch` | 对应工具 | 只登记，不部署、不覆盖 |
| `plugin:<name>` | 插件市场 | 只读，不复制 |

只有 `state: enabled`、`deploy: true`、`managed_by: manifest` 三条同时满足，`skills_sync.py` 才会动手。

## 两条安装通道

### 通道 A：项目专用 —— 你拖拽，AI 登记

适合只在一个仓库里用、不该出现在其他项目的技能。

1. 你把技能目录拖进 `<repo>/.claude/skills/<name>/`（或该项目的 `.agents/skills/`）。
2. 告诉 AI“这个技能是项目专用的”。
3. AI 在 `skills/manifest.json` 登记：

```json
{
  "name": "<name>",
  "state": "enabled",
  "scope": "project",
  "hosts": ["<project-host>"],
  "canonical": "$REPO/.claude/skills/<name>",
  "managed_by": "project",
  "deploy": false,
  "source_kind": "project",
  "origin_url": ""
}
```

4. 跑 `skills_doctor.py`。它只检查目录、`SKILL.md` 和 frontmatter `name` 是否一致，不会把项目技能复制到别处。

`deploy: false` 是关键：项目技能已经在目标位置，sync 不需要再建链接，也不该把它部署到用户级目录。

### 通道 B：系统通用 —— 你调用 AI 安装

适合多个项目都要用、需要链接到多个宿主的技能。

1. 你给出仓库、zip 或“装一下这个技能”。
2. AI 把源码做成稀疏快照，放进 `raw/.../skills-snapshots/<日期>/`，并在该日期的 `manifest.md` 记录来源、commit（拿不到就写 `unknown`）、版本、许可证。
3. AI 跑 `skills_catalog.py` 编目。
4. AI 在 `skills/manifest.json` 加条目：`state: candidate` 先评审，通过后改 `enabled`，`deploy: true`，并指定宿主（如 `claude-user`）。
5. AI 跑 `skills_sync.py --plan` 给你看动作，确认后 `--apply`。
6. AI 跑 `skills_doctor.py`，问题数归零才算完成。

这条通道里，安装动作由 AI 执行，但“装不装、装到哪台机器、要不要启用”仍由你决定。

## 选择哪条通道

| 使用范围 | 放哪 | `scope` | `managed_by` | `deploy` |
|---|---|---|---|---|
| 只有一个项目用 | 项目 `.claude/skills` | `project` | `project` | `false` |
| 多个项目、自己维护 | 快照或 `~/.agents/skills` | `user` | `manifest` | `true` |
| 插件市场已有 | 插件目录 | `user` | `plugin:<name>` | `false` |
| cc-switch / Orca / skills CLI 已管 | 各自目录 | `user` | `orca` / `cc-switch` / `skills-cli` | `false` |

判断顺序：**插件已有 → 不复制；外部工具已管 → 只登记；两者都没有 → 再看是项目专用还是系统通用。**

## 唯一键与命名

- `catalog.json` 的 id 统一用 `<发布方>/<仓库>/<技能名>`，同名不同源不会互相覆盖。
- `manifest.json` 的 `name` 必须与目录名、`SKILL.md` 的 frontmatter `name` 一致，否则 doctor 直接报错。
- 自建技能避开 `pdf`、`research`、`review` 这类通名，避免和插件技能抢触发。
- 上游技能在 `manifest` 里用 `snapshot_id` 指回 catalog，保留可追溯性。

## 状态机与预算

- `candidate`：看过但未评估，不部署。
- `enabled`：已启用，按 `hosts` 部署。
- `deprecated`：停用，不部署；保留记录便于回滚。

`budget.max_enabled: 20` 只统计**本机、`managed_by: manifest` 的 enabled 技能**。插件和外部工具不占预算，所以不会因为插件市场很大就把自己的预算撑爆。

删除先降级，观察一段时间再真正移除；回滚时把 `canonical` 指回上一个快照日期即可。

## 多机

- 清单里的路径用 `~` 和 `$REPO`，不写死 `~/Documents/Code` 这类机器专属路径。
- 某台机器路径不同时，建 `skills/hosts.local.json` 覆盖（已 gitignore），只写差异项。
- 只在某台机器安装的技能用 `machines: ["windows"]` 标记；其他机器体检时自动跳过，不误报、不占预算。

`host_policy` 再控制每个宿主的行为：

- `check_unregistered: false`：该宿主由外部工具管理，不报“未登记”。
- `prune: false`：`--prune` 不清理该宿主，避免误删外部链接。

## 日常命令

```bash
python3 scripts/skills_catalog.py --check   # 编目与快照是否一致
python3 scripts/skills_doctor.py            # 体检：清单、编目、宿主、重复、来源、预算
python3 scripts/skills_sync.py --plan       # 只看要做什么
python3 scripts/skills_sync.py --apply      # 执行链接
```

`skills_doctor.py` 退出码为 1 表示有问题；问题数不归零，就不应该新增技能。

## 当前落地状态

- 原件：**92 个技能 / 9 个来源 / 2 个快照日期**（2026-12-05、2026-12-11）。
- 清单：**20 enabled / 2 deprecated**，其中本机 13 个、Windows 7 个。
- 本机自管：2 个（`archify`、`archify-pr`），预算 20。
- 体检：**0 问题**；`sync --plan` 无待执行动作。
- 外部托管：`pdf`（cc-switch）、`orca-cli`（Orca）、`find-skills`（skills CLI）、`diagram-design`（Claude 插件）。

## 刻意不做

- 不引入第五个管理器；cc-switch、Orca、插件、skills CLI 各自管边界内的东西。
- 不把插件技能复制进 `~/.agents/skills` 后手改，升级时会静默漂移。
- 不用技能名做全局唯一键，统一用 `发布方/仓库/技能名`。
- 不做向量检索；当前规模用 catalog + grep + 读文件更可靠。

## AI 的职责边界

AI 负责：查 catalog 找技能、生成快照、维护 manifest、跑 sync 和 doctor、按 `skills`/`wiki`/`data` 分组提交。

人负责：决定装不装、装到哪台机器、是否启用；项目专用技能由人拖拽进入；系统级安装由人发起，AI 执行。

## 与已有页面的关系

- [[可复用Skills与MCP汇总]] — 候选池、原件快照索引与评审模板。
- [[Agent工具分层与多Agent协作]] — Claude Code、Codex、Orca、cc-switch 等工具的边界。
- [[Agent引擎与宿主分层]] — 引擎与宿主的职责划分，解释为什么技能要按宿主部署。
- [[Agent开发工程师技能树]] — 从能力视角看哪些技能值得长期保留。

## 维护方式

操作说明以 `skills/README.md` 为准；本页负责解释“为什么这样管”。两者冲突时，先改 README 和脚本，再回来同步本页。
