#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""skills doctor：只读体检 Skills 清单、原件目录与本地实际状态。

用法：
    python3 scripts/skills_doctor.py
    python3 scripts/skills_doctor.py --json

不修改任何文件。发现问题的退出码为 1。
"""

import argparse
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "skills" / "manifest.json"
CATALOG = ROOT / "skills" / "catalog.json"
LOCAL_HOSTS = ROOT / "skills" / "hosts.local.json"
LOCAL_MACHINE = ROOT / "skills" / "machine.local.json"
REPARSE_POINT = 0x400
PLATFORM = {"darwin": "mac", "win32": "windows"}.get(sys.platform, "linux")


def home_dir():
    """HOME 可能被 Git 环境改到别处，优先用 USERPROFILE。"""
    profile = os.environ.get("USERPROFILE")
    if profile and os.path.isdir(profile):
        return Path(profile)
    return Path(os.path.expanduser("~"))


def expand(path_value):
    """展开 $REPO、~ 和 %USERPROFILE% 等占位符。"""
    text = str(path_value)
    text = text.replace("$REPO", str(ROOT)).replace("%REPO%", str(ROOT))
    text = os.path.expandvars(text)
    if text.startswith("~"):
        text = str(home_dir()) + text[1:]
    return Path(text)


def is_link(path):
    try:
        if os.path.islink(str(path)):
            return True
    except OSError:
        pass
    try:
        if os.path.isjunction(str(path)):
            return True
    except (AttributeError, OSError):
        pass
    try:
        attrs = os.lstat(str(path)).st_file_attributes
    except (AttributeError, OSError):
        return False
    return bool(attrs & REPARSE_POINT)


def link_target(path):
    try:
        raw = os.readlink(str(path))
    except OSError:
        return None
    target = Path(raw)
    if not target.is_absolute():
        target = path.parent / target
    try:
        return target.resolve()
    except OSError:
        return target


def read_frontmatter_name(skill_dir):
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return None
    try:
        lines = md.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    for line in lines[:20]:
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return None


def skill_hash(skill_dir):
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return None
    try:
        return hashlib.sha256(md.read_bytes()).hexdigest()
    except OSError:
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
            "target": str(link_target(child)) if is_link(child) else None,
            "hash": skill_hash(child),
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


def applies(entry):
    machines = entry.get("machines")
    return not machines or PLATFORM in machines or MACHINE_ID in machines


def machine_id():
    """返回本机稳定 ID；没有本地身份文件时退回操作系统名。"""
    if not LOCAL_MACHINE.is_file():
        return PLATFORM
    try:
        data = json.loads(LOCAL_MACHINE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return PLATFORM
    return str(data.get("id") or PLATFORM).strip() or PLATFORM


MACHINE_ID = machine_id()


def load_hosts(data):
    hosts = {key: expand(value) for key, value in data.get("hosts", {}).items()}
    if LOCAL_HOSTS.is_file():
        local = json.loads(LOCAL_HOSTS.read_text(encoding="utf-8"))
        hosts.update(
            {key: expand(value) for key, value in local.get("hosts", {}).items()}
        )
    return hosts


def check_catalog(issues):
    """校验 catalog.json 与快照是否一致。"""
    if not CATALOG.is_file():
        issues.append("找不到 catalog.json：先运行 scripts/skills_catalog.py")
        return {"skills": 0, "sources": 0}

    try:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        issues.append("catalog.json 不是合法 JSON：%s" % exc)
        return {"skills": 0, "sources": 0}

    skills = catalog.get("skills", [])
    ids = [item.get("id") for item in skills]
    for item_id, count in Counter(ids).items():
        if count > 1:
            issues.append("catalog 重复 id：%s 出现 %d 次" % (item_id, count))

    catalog_md = set()
    for item in skills:
        skill_md = ROOT / item.get("skill_md", "")
        if not skill_md.is_file():
            issues.append("catalog 路径失效：%s" % item.get("skill_md"))
            continue
        catalog_md.add(item["skill_md"])
        for duplicate in item.get("duplicates", []):
            duplicate_md = ROOT / duplicate / "SKILL.md"
            if not duplicate_md.is_file():
                issues.append("catalog 重复路径失效：%s" % duplicate)
            else:
                catalog_md.add(duplicate_md.relative_to(ROOT).as_posix())
        digest = hashlib.sha256(skill_md.read_bytes()).hexdigest()
        if digest != item.get("sha256"):
            issues.append("catalog 哈希不一致：%s" % item.get("id"))

    excluded_dirs = set()
    for item in catalog.get("excluded", []):
        path = ROOT / item.get("path", "")
        if not path.is_dir():
            issues.append("catalog 排除项路径失效：%s" % item.get("path"))
        else:
            excluded_dirs.add(item["path"])

    snapshots = catalog.get("snapshots") or [catalog.get("snapshot", "")]
    for snapshot_value in snapshots:
        snapshot = ROOT / snapshot_value
        if not snapshot.is_dir():
            issues.append("catalog 快照路径失效：%s" % snapshot_value)
            continue
        for md in snapshot.rglob("SKILL.md"):
            rel = md.relative_to(ROOT).as_posix()
            parent = md.parent.relative_to(ROOT).as_posix()
            if rel not in catalog_md and parent not in excluded_dirs:
                issues.append("快照中有未编目技能：%s" % rel)

    for source in catalog.get("sources", []):
        source_dir = ROOT / source.get("path", "")
        if not source_dir.is_dir():
            issues.append("catalog 来源路径失效：%s" % source.get("source"))
            continue
        files = sum(1 for item in source_dir.rglob("*") if item.is_file())
        if files != source.get("file_count"):
            issues.append(
                "catalog 文件数过期：%s 记录 %s，实际 %d"
                % (source.get("source"), source.get("file_count"), files)
            )
        md_count = sum(1 for _ in source_dir.rglob("SKILL.md"))
        if md_count != source.get("skill_md_count"):
            issues.append(
                "catalog SKILL.md 数过期：%s 记录 %s，实际 %d"
                % (source.get("source"), source.get("skill_md_count"), md_count)
            )

    return {"skills": len(skills), "sources": len(catalog.get("sources", []))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    if not MANIFEST.is_file():
        print("找不到清单：%s" % MANIFEST)
        return 1
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))

    hosts = load_hosts(data)
    policies = data.get("host_policy", {})
    actual = {name: scan_host(root) for name, root in hosts.items()}
    vendor = scan_vendor()

    entries = data.get("skills", [])
    issues = []

    by_name = defaultdict(list)
    for entry in entries:
        by_name[entry.get("name")].append(entry)
    for name, group in by_name.items():
        if len(group) > 1:
            issues.append("重复登记：%s 出现 %d 次" % (name, len(group)))

    enabled = [entry for entry in entries if entry.get("state") == "enabled"]
    applied = [entry for entry in enabled if applies(entry)]
    offmachine = [entry for entry in enabled if not applies(entry)]
    managed = [
        entry
        for entry in applied
        if entry.get("managed_by", "manifest") in (None, "manifest")
    ]

    for entry in applied:
        name = entry.get("name")
        canonical = expand(entry.get("canonical", ""))
        if not canonical.is_dir():
            issues.append("canonical 不存在：%s -> %s" % (name, canonical))
            continue
        fm = read_frontmatter_name(canonical)
        if fm and fm != name:
            issues.append("frontmatter 名称不一致：%s 里写的是 %s" % (name, fm))
        for host_name in entry.get("hosts", []):
            if host_name not in hosts:
                issues.append("未定义宿主：%s -> %s" % (name, host_name))
                continue
            target = hosts[host_name] / name
            if not os.path.lexists(str(target)):
                issues.append("登记了宿主但实际不存在：%s 缺少于 %s" % (name, host_name))
        if (
            entry.get("managed_by", "manifest") in (None, "manifest")
            and entry.get("source_kind") == "local"
            and not entry.get("origin_url")
        ):
            issues.append("来源未知：%s（source_kind=local 且无 origin_url）" % name)

    registered = defaultdict(set)
    for entry in entries:
        if entry.get("state") == "deprecated":
            continue
        for host_name in entry.get("hosts", []):
            registered[host_name].add(entry.get("name"))

    for host_name, skills in actual.items():
        policy = policies.get(host_name, {})
        if policy.get("check_unregistered", True) is False:
            continue
        for name in skills:
            if name not in registered[host_name]:
                issues.append("未登记：%s 出现在 %s" % (name, host_name))

    seen = defaultdict(list)
    for host_name, skills in actual.items():
        for name, info in skills.items():
            seen[name].append((host_name, info))
    for name, items in sorted(seen.items()):
        if len(items) < 2:
            continue
        resolved = set()
        for _, info in items:
            resolved.add(
                info["target"]
                if info["target"]
                else str(Path(info["path"]).resolve())
            )
        hashes = {info["hash"] for _, info in items}
        same_content = None not in hashes and len(hashes) == 1
        if len(resolved) == 1 or same_content:
            continue
        issues.append(
            "多宿主同名且内容不同：%s 同时存在于 %s"
            % (name, ", ".join(host for host, _ in items))
        )

    managed_names = {
        entry.get("name") for entry in managed if entry.get("deploy", True)
    }
    for name in sorted(managed_names & vendor):
        issues.append("与插件技能重名：%s（可能被重复触发）" % name)

    budget = data.get("budget", {}).get("max_enabled", 20)
    warn_ratio = data.get("budget", {}).get("warn_ratio", 0.8)
    if len(managed) > budget:
        issues.append("超出预算：本机自管启用 %d 个，上限 %d" % (len(managed), budget))
    elif len(managed) >= int(budget * warn_ratio):
        issues.append(
            "接近预算：本机自管启用 %d 个，上限 %d" % (len(managed), budget)
        )

    catalog_info = check_catalog(issues)

    report = {
        "manifest": str(MANIFEST),
        "platform": PLATFORM,
        "machine": MACHINE_ID,
        "enabled": len(enabled),
        "enabled_here": len(applied),
        "enabled_other_machines": len(offmachine),
        "managed_here": len(managed),
        "budget": budget,
        "hosts": {key: sorted(value) for key, value in actual.items()},
        "catalog": catalog_info,
        "vendor_skills": sorted(vendor),
        "issues": issues,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1 if issues else 0

    print("清单：%s" % MANIFEST)
    print("本机：%s (%s)" % (MACHINE_ID, PLATFORM))
    print(
        "启用 %d 个（本机 %d，其他机器 %d）；本机自管 %d / 预算 %d"
        % (len(enabled), len(applied), len(offmachine), len(managed), budget)
    )
    print("")
    for host_name in hosts:
        items = actual.get(host_name, {})
        policy = policies.get(host_name, {})
        owner = policy.get("owner", "manifest")
        print(
            "[%s] %s  (%d, owner=%s)"
            % (host_name, hosts[host_name], len(items), owner)
        )
        for name, info in items.items():
            mark = "链接" if info["link"] else "实体"
            print("    %-24s %s" % (name, mark))
        if not items:
            print("    （空）")
    print("")
    print(
        "原件目录：%d 个技能 / %d 个来源"
        % (catalog_info.get("skills", 0), catalog_info.get("sources", 0))
    )
    print("插件自带技能 %d 个" % len(vendor))
    if offmachine:
        names = ", ".join(
            entry.get("name", "?") for entry in offmachine
        )
        print("其他机器启用：%s" % names)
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
