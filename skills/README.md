# Skills 运维层

本目录是 Skills 的**启用清单**，不是技能正文存放地。技能原件放在
`raw/01-articles/skills-snapshots/`，索引见 `wiki/syntheses/可复用Skills与MCP汇总.md`。

本仓库是公开库，因此这里只放名称、来源、路径等元数据，**不放任何私有技能正文**。

## 三层结构

| 层 | 位置 | 职责 |
|---|---|---|
| 原件层 | `raw/01-articles/skills-snapshots/<date>/` | 上游公开技能的只读快照，带 commit SHA |
| 清单层 | `skills/manifest.json` | 决定哪些技能启用、装到哪台软件、来源是什么 |
| 部署层 | `~/.codex/skills`、`~/.agents/skills`、`~/.claude/skills`、项目 `.agents/skills` | 由清单生成的链接，可随时重建 |

部署层里不保存唯一副本。需要修改技能时，改清单指向的 `canonical` 目录，再跑同步。

## 状态机

- `candidate`：看过但未评估，不部署
- `enabled`：已启用，按 `hosts` 部署
- `deprecated`：停用，不部署；保留记录便于回溯

只有 `enabled` 会被 `skills_sync.py` 处理。

## 字段说明

| 字段 | 含义 |
|---|---|
| `name` | 唯一名，必须与目录名、`SKILL.md` 的 `name` 一致 |
| `scope` | `user`（跨项目）或 `project`（单项目） |
| `hosts` | 部署到哪些宿主，取值见 `hosts` 段 |
| `canonical` | 真实文件所在目录，支持 `~` 和 `%USERPROFILE%` |
| `source_kind` | `upstream`、`local`、`host-bundled`、`project` |
| `origin_url` | 上游地址；本地技能留空，由体检脚本标为「来源未知」 |
| `replaces` | 若是为覆盖插件技能而 fork，填被覆盖的技能名 |

## 分层规则

1. 两个以上项目要用 → `scope: user`，放 `~/.agents/skills` 或 `~/.codex/skills`。
2. 只有一个项目用 → `scope: project`，放该仓库的 `.agents/skills` 或 `.claude/skills`。
3. 插件自带的技能只读，不复制；要改就 fork 进清单并填 `replaces`。
4. 自定义技能总数控制在 `budget.max_enabled` 以内，超出时先降级旧技能。

## 日常命令

```powershell
python scripts/skills_doctor.py      # 只读体检：清单 vs 实际、重复、孤儿、来源缺失
python scripts/skills_sync.py --plan # 只打印将要做的链接操作
python scripts/skills_sync.py --apply
python scripts/skills_sync.py --prune --apply  # 清理不在清单里的旧链接
```

## 更新流程

1. 重抓快照（见 `wikiknowledge-skills-publisher-snapshots` 技能），只有 commit 变化才更新。
2. 对比新旧 `SKILL.md`，把结论写进 `wiki/syntheses/可复用Skills与MCP汇总.md`。
3. 评审通过后改 `manifest.json` 的 `canonical` 与 `origin_url`。
4. 跑 `skills_sync.py --plan` 确认动作，再 `--apply`。
5. 回滚时把 `canonical` 指回上一个日期目录，重新同步。
