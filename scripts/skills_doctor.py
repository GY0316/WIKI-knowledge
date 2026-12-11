#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""skills doctor：只读体检 Skills 清单与本地实际状态。

用法：
    python scripts/skills_doctor.py
    python scripts/skills_doctor.py --json

不修改任何文件。发现问题的退出码为 1。
"""

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "skills" / "manifest.json"

REPARSE_POINT = 0x400


def home_dir():
    """HOME 可能被 Git 环境改到别处，优先用 USERPROFILE。"""
    profile = os.environ.get("USERPROFILE")
    if profile and os.path.isdir(profile):
        return Path(profile)
    return Path(os.path.expanduser("~"))


def expand(path_value):
    """展开 ~ 和 %USERPROFILE% 等环境变量。"""
    text = os.path.expandvars(str(path_value))
    if text.startswith("~"):
        text = str(home_dir()) + text[1:]
    return Path(text)


def is_link(path):
    try:
        attrs = os.lstat(str(path)).st_file_attributes
    except (AttributeError, OSError):
        return False
    return bool(attrs & REPARSE_POINT)


def read_frontmatter_name(skill_dir):
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return None
    try:
        lines = md.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    for line in lines[:20]:
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return None


def scan_host(root):
    """返回 {技能名: 元信息}。"""
    found = {}
    if not root.is_dir():
        return found
    for child in sorted(root.iterdir()):
        if not child.is_dir() or child.name.startswith("."):
            continue
        found[child.name] = {
            "path": str(child),
            "link": is_link(child),
            "frontmatter_name": read_frontmatter_name(child),
        }
    return found


def scan_vendor():
    """扫描插件缓存里自带的技能，仅用于提示同名冲突。"""
    bases = [
        home_dir() / ".codex" / "plugins" / "cache",
        home_dir() / ".claude" / "plugins",
    ]
    names = set()
    for base in bases:
        if not base.is_dir():
            continue
        for path in base.rglob("skills"):
            if not path.is_dir():
                continue
            try:
                for child in path.iterdir():
                    if child.is_dir() and child.name not in (".system", "node_modules"):
                        names.add(child.name)
            except OSError:
                continue
    return names


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    if not MANIFEST.is_file():
        print("找不到清单：%s" % MANIFEST)
        return 1
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))

    hosts = {k: expand(v) for k, v in data.get("hosts", {}).items()}
    actual = {name: scan_host(root) for name, root in hosts.items()}
    vendor = scan_vendor()

    entries = data.get("skills", [])
    by_name = {}
    issues = []

    for entry in entries:
        name = entry.get("name")
        by_name.setdefault(name, []).append(entry)

    enabled = [e for e in entries if e.get("state") == "enabled"]
    budget = data.get("budget", {}).get("max_enabled", 20)

    # 1. 同一名字出现多次
    for name, group in by_name.items():
        if len(group) > 1:
            issues.append("重复登记：%s 出现 %d 次" % (name, len(group)))

    # 2. 启用项：canonical 是否存在、是否在声明的 host 里、frontmatter 是否一致
    for entry in enabled:
        name = entry.get("name")
        canonical = expand(entry.get("canonical", ""))
        if not canonical.is_dir():
            issues.append("canonical 不存在：%s -> %s" % (name, canonical))
        fm = read_frontmatter_name(canonical)
        if fm and fm != name:
            issues.append("frontmatter 名称不一致：%s 里写的是 %s" % (name, fm))
        for host_name in entry.get("hosts", []):
            if host_name not in hosts:
                issues.append("未定义宿主：%s -> %s" % (name, host_name))
                continue
            if name not in actual[host_name]:
                issues.append("已启用但未部署：%s 缺少于 %s" % (name, host_name))
        if entry.get("source_kind") == "local" and not entry.get("origin_url"):
            issues.append("来源未知：%s（source_kind=local 且无 origin_url）" % name)

    # 3. 实际有、清单没登记
    registered = {(e.get("name"), h) for e in entries for h in e.get("hosts", [])}
    for host_name, skills in actual.items():
        for name in skills:
            if (name, host_name) not in registered:
                issues.append("未登记：%s 出现在 %s" % (name, host_name))

    # 4. 同名出现在多个宿主
    seen = {}
    for host_name, skills in actual.items():
        for name in skills:
            seen.setdefault(name, []).append(host_name)
    for name, host_list in sorted(seen.items()):
        if len(host_list) > 1:
            issues.append("多宿主同名：%s 同时存在于 %s" % (name, ", ".join(host_list)))

    # 5. 与插件自带技能重名
    for name in sorted(set(seen) & vendor):
        issues.append("与插件技能重名：%s（可能被重复触发）" % name)

    # 6. 预算
    if len(enabled) > budget:
        issues.append("超出预算：启用 %d 个，上限 %d" % (len(enabled), budget))
    elif len(enabled) >= int(budget * data.get("budget", {}).get("warn_ratio", 0.8)):
        issues.append("接近预算：启用 %d 个，上限 %d" % (len(enabled), budget))

    report = {
        "manifest": str(MANIFEST),
        "enabled": len(enabled),
        "budget": budget,
        "hosts": {k: sorted(v) for k, v in actual.items()},
        "vendor_skills": sorted(vendor),
        "issues": issues,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1 if issues else 0

    print("清单：%s" % MANIFEST)
    print("启用 %d 个 / 预算 %d" % (len(enabled), budget))
    print("")
    for host_name in hosts:
        items = actual.get(host_name, {})
        print("[%s] %s  (%d)" % (host_name, hosts[host_name], len(items)))
        for name, info in items.items():
            mark = "链接" if info["link"] else "实体"
            print("    %-24s %s" % (name, mark))
        if not items:
            print("    （空）")
    print("")
    print("插件自带技能 %d 个：%s" % (len(vendor), ", ".join(sorted(vendor)) or "无"))
    print("")
    if issues:
        print("发现 %d 个问题：" % len(issues))
        for item in issues:
            print("  - %s" % item)
        return 1

    print("没有问题。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
