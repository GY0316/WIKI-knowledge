# Skills 系列原件快照清单（2026-12-11 增补）

快照日期：`2026-12-11`

来源：用户从 GitHub 下载的源码压缩包（`archify-main.zip`、`archify.zip`、`diagram-design-main.zip`），压缩包不含 `.git`，commit 无法确定。

保存范围：只保留 Skill 运行所需的目录（`SKILL.md`、`references`、`scripts`、`assets`、`renderers`、`modules` 等）与许可证；不保存仓库文档、CI、示例站点等无关文件。

## 快照来源

| 发布方 / 仓库 | 来源 | 抓取 commit | 抓取时间 | 保存范围 | 文件数 | Skill 数 | 状态 |
|---|---|---|---|---|---:|---:|---|
| `tt-a1i/archify` | [GitHub](https://github.com/tt-a1i/archify) | `unknown` | 2026-12-11 | `archify/` + `archify-pr/` 稀疏快照 | 517 | 2 | 已备份 |
| `cathrynlavery/diagram-design` | [GitHub](https://github.com/cathrynlavery/diagram-design) | `unknown` | 2026-12-11 | `skills/diagram-design/` 稀疏快照 | 341 | 1 | 已备份 |

## 版本与依赖

- `archify`：`package.json` 版本 `3.3.5`，`SKILL.md` metadata 版本 `3.3`；要求 Node >= 18；核心 CLI 为 `bin/archify.mjs`；`archify-pr` 依赖核心 `archify`。
- `diagram-design`：`SKILL.md` metadata 版本 `2.6`；已安装的 Claude 插件版本为 `2.6.74`（commit `7a2e221`），本快照来自 2026-12-11 的 `main` 源码，可能与插件版本存在差异。

## 许可证

- `tt-a1i/archify`：Apache-2.0（`LICENSE` + `NOTICE`）。
- `cathrynlavery/diagram-design`：MIT（`LICENSE`）。

## 复现方式

压缩包不含 `.git`，无法用 commit 精确复现；如需锁定版本，重新从上述 GitHub 仓库获取对应版本。版本号以 `SKILL.md` / `package.json` 为准。
