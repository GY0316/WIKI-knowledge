# Skills 原件快照清单（2026-12-13）

快照日期：`2026-12-13`

来源：GitHub 公开仓库稀疏克隆，保留 `skills/taste-skill/` 运行所需目录与 `LICENSE`、`README.md`、`CHANGELOG.md`；不保存 `.git`、站点、示例图片库之外的仓库文档与 CI。

## 快照来源

| 发布方 / 仓库 | 来源 | 抓取 commit | 抓取时间 | 保存范围 | 文件数 | Skill 数 | 状态 |
|---|---|---|---|---:|---:|---|
| `Leonxlnx/taste-skill` | [GitHub](https://github.com/Leonxlnx/taste-skill) | `952435f63acece7d2fcb4b4d3c1786c1c43603e0` | 2026-12-13 | `skills/taste-skill/` 稀疏快照 + 许可证/README/CHANGELOG | 1634 | 1 | 已备份 |

## 版本与依赖

- `design-taste-frontend`：`SKILL.md` 标明 `tasteskill 2.5.1`。
- 运行脚本需要 Node 22+，以及 Chrome、Edge 或 Chromium；`ffmpeg` 可选，用于 WebP 与手机裁切。
- 无需 API Key；首次抓取额外照片或图标时需要网络。
- 这是一个面向落地页/公司官网的审美与浏览器验收 skill，不是 React 组件库，也不是动效框架。

## 许可证

- `Leonxlnx/taste-skill`：MIT（`LICENSE`）。

## 复现方式

```powershell
git clone --depth 1 --filter=blob:none --sparse https://github.com/Leonxlnx/taste-skill.git taste-skill
git -C taste-skill sparse-checkout set skills/taste-skill
git -C taste-skill rev-parse HEAD
```

期望 commit：`952435f63acece7d2fcb4b4d3c1786c1c43603e0`。
