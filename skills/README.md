# Skills 运维层

本目录是 Skills 的**控制面**，不是技能正文存放地。技能原件放在
`raw/01-articles/skills-snapshots/`，索引见 `wiki/syntheses/可复用Skills与MCP汇总.md`。

本仓库是公开库，因此这里只放名称、来源、路径等元数据，**不放任何私有技能正文**。

## 四层结构

| 层 | 位置 | 职责 | 谁维护 |
|---|---|---|---|
| 原件层 | `raw/01-articles/skills-snapshots/<date>/` | 上游公开技能的只读快照，带 commit SHA | 抓取流程 |
| 编目层 | `skills/catalog.json` | 每个原件的唯一 id、路径、哈希、许可证 | `skills_catalog.py` 生成 |
| 清单层 | `skills/manifest.json` | 哪些技能启用/候选/停用、装到哪台软件、谁负责 | 人工决策 |
| 部署层 | `~/.codex/skills`、`~/.agents/skills`、`~/.claude/skills`、项目 `.claude/skills` | 由清单生成的链接，可随时重建 | `skills_sync.py` |

部署层里不保存唯一副本。需要修改技能时，改清单指向的 `canonical` 目录，再跑同步。
插件、cc-switch、Orca、skills CLI 各自管理的技能**不复制**进本清单，只在 manifest 里登记 `managed_by`。

## 状态机

- `candidate`：看过但未评估，不部署
- `enabled`：已启用，按 `hosts` 部署
- `deprecated`：停用，不部署；保留记录便于回溯

只有 `enabled` 且 `deploy != false`、`managed_by` 为 `manifest` 的条目会被 `skills_sync.py` 处理。

## 字段说明

| 字段 | 含义 |
|---|---|
| `name` | 唯一名，必须与目录名、`SKILL.md` 的 `name` 一致 |
| `state` | `candidate` / `enabled` / `deprecated` |
| `scope` | `user`（跨项目）或 `project`（单项目） |
| `machines` | 可选，操作系统名（`mac`/`windows`/`linux`）或具体机器 ID；不写表示所有机器 |
| `hosts` | 部署到哪些宿主，取值见 `hosts` 段 |
| `canonical` | 真实文件所在目录，支持 `~`、`$REPO` |
| `managed_by` | `manifest` / `project` / `local` / `orca` / `skills-cli` / `cc-switch` / `plugin:<name>` |
| `deploy` | 是否由 `skills_sync.py` 建链接；外部托管设 `false` |
| `source_kind` | `upstream`、`local`、`host-bundled`、`project` |
| `origin_url` | 上游地址；本地技能留空 |
| `snapshot_id` | 对应 `skills/catalog.json` 里的原件 id |
| `replaces` | 若是为覆盖插件技能而 fork，填被覆盖的技能名 |

`hosts` 里的路径支持 `~` 和 `$REPO`（当前仓库根）。`host_policy` 控制每个宿主是否检查未登记项、是否允许 `--prune`：

- `check_unregistered: false`：该宿主由外部工具管理，不报“未登记”（如 `~/.agents/skills`）。
- `prune: false`：`--prune` 不清理该宿主（外部托管的链接不会被误删）。

## 分层规则

1. 插件市场已有的技能不复制、不 fork；要改才 fork 并填 `replaces`。
2. 两个以上项目要用 → `scope: user`，放 `~/.agents/skills`。
3. 只有一个项目用 → `scope: project`，放该仓库的 `.claude/skills`。
4. cc-switch、Orca、skills CLI 管的技能只登记 `managed_by`，`deploy: false`，不重复安装。
5. 本机自管技能总数控制在 `budget.max_enabled` 以内，超出时先降级旧技能。

## 多机

同一个仓库会被多台电脑共用，因此要区分**共享清单**和**本机状态**：

- `skills/manifest.json`、`skills/catalog.json`、`raw/` 快照：共享，提交进 Git。
- `skills/machine.local.json`：本机身份，已 gitignore；每台电脑不同。
- `skills/hosts.local.json`：本机路径覆盖，已 gitignore；每台电脑不同。

第一次在新电脑使用时，复制模板：

```bash
cp skills/machine.local.example.json skills/machine.local.json
```

把 `id` 改成稳定、唯一、无隐私的机器名，例如 `windows-office`、`windows-home`、`macbook-air`。`machines` 同时接受操作系统名和机器 ID：

```json
{ "name": "some-skill", "machines": ["windows-office"] }
```

这样两台都是 Windows 的电脑也不会互相误判。只写 `["windows"]` 表示所有 Windows 机器都适用。

`hosts` 里的路径默认按 `~` 和 `$REPO` 解析，Mac/Windows 都可直接用。某台机器的路径不同时，
在**本机**建 `skills/hosts.local.json`，只覆盖需要改的键：

```json
{
  "hosts": {
    "wikilife-project": "~/Documents/Code/WIKI-life/.agents/skills"
  }
}
```

只在某台机器安装的技能用具体机器 ID 标记；其他机器体检时会自动跳过，不计入预算。`skills_doctor.py` 会在开头打印本机 ID 和平台，便于核对。

### 记录归属

- 共享内容：`wiki/` 页面、`raw/` 快照、`skills/manifest.json`、`skills/catalog.json`，提交进 Git。
- 本机内容：`skills/machine.local.json`、`skills/hosts.local.json`、`.obsidian/workspace*.json`，不提交。
- 日志里涉及“本机装了什么、路径是什么、哪台机器执行”的记录，写明机器 ID；纯内容/编目变更不要写机器 ID，避免把共享记录切成多份。

## 日常命令

```bash
python3 scripts/skills_catalog.py          # 从快照重新生成 catalog.json
python3 scripts/skills_catalog.py --check  # 校验 catalog 与快照一致
python3 scripts/skills_doctor.py           # 只读体检：清单、编目、宿主、重复、来源、预算
python3 scripts/skills_sync.py --plan      # 只打印将要做的链接操作
python3 scripts/skills_sync.py --apply
python3 scripts/skills_sync.py --prune --apply  # 清理清单外的旧链接
```

`skills_doctor.py` 退出码为 1 表示有问题；问题数归零才能新增或启用技能。

## 更新流程

1. 重抓快照（见 `wikiknowledge-skills-publisher-snapshots` 技能），只有 commit 变化才更新。
2. 跑 `skills_catalog.py` 重新编目，再用 `--check` 确认 catalog 与快照一致。
3. 对比新旧 `SKILL.md`，把结论写进 `wiki/syntheses/可复用Skills与MCP汇总.md`。
4. 评审通过后改 `manifest.json` 的 `canonical`、`snapshot_id` 与 `managed_by`。
5. 跑 `skills_sync.py --plan` 确认动作，再 `--apply`。
6. 跑 `skills_doctor.py`；问题数归零才算完成。
7. 回滚时把 `canonical` 指回上一个日期目录，重新同步。
