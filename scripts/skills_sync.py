#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按 manifest.json 把技能部署到各宿主目录。

默认只打印计划；加 --apply 才执行。

用法：
    python3 scripts/skills_sync.py --plan
    python3 scripts/skills_sync.py --apply
    python3 scripts/skills_sync.py --prune --apply
    python3 scripts/skills_sync.py --copy --apply

安全约束：
- 只处理 state=enabled、deploy!=false、managed_by 为 manifest 的技能。
- 目标已存在且不是链接时，只报告，不覆盖。
- --prune 只删除清单未登记的链接，不碰实体目录，也不碰外部托管的链接。
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "skills" / "manifest.json"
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


def same_target(link, source):
    target = link_target(link)
    if target is not None:
        try:
            if target.resolve() == source.resolve():
                return True
        except OSError:
            pass
    try:
        return os.path.samefile(str(link), str(source))
    except OSError:
        return False


def make_link(link_path, target_path):
    if os.name != "nt":
        os.symlink(str(target_path), str(link_path), target_is_directory=True)
        return
    try:
        os.symlink(str(target_path), str(link_path), target_is_directory=True)
        return
    except OSError:
        pass
    cmd = 'mklink /J "%s" "%s"' % (link_path, target_path)
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())


def remove_link(path):
    if os.path.islink(str(path)):
        os.unlink(str(path))
    else:
        os.rmdir(str(path))


def copy_tree(source, target):
    shutil.copytree(str(source), str(target))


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


def applies(entry):
    machines = entry.get("machines")
    return not machines or PLATFORM in machines or MACHINE_ID in machines


def load_hosts(data):
    hosts = {key: expand(value) for key, value in data.get("hosts", {}).items()}
    if LOCAL_HOSTS.is_file():
        local = json.loads(LOCAL_HOSTS.read_text(encoding="utf-8"))
        hosts.update(
            {key: expand(value) for key, value in local.get("hosts", {}).items()}
        )
    return hosts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", action="store_true", help="只打印计划（默认行为）")
    parser.add_argument("--apply", action="store_true", help="执行计划")
    parser.add_argument("--copy", action="store_true", help="复制而不是建链接")
    parser.add_argument("--prune", action="store_true", help="清理清单外的目录链接")
    args = parser.parse_args()

    if not MANIFEST.is_file():
        print("找不到清单：%s" % MANIFEST)
        return 1
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    hosts = load_hosts(data)
    policies = data.get("host_policy", {})

    entries = [
        entry
        for entry in data.get("skills", [])
        if entry.get("state") == "enabled"
        and applies(entry)
        and entry.get("deploy", True) is not False
        and entry.get("managed_by", "manifest") in (None, "manifest")
    ]

    actions = []
    problems = []
    wanted = set()

    for entry in entries:
        name = entry.get("name")
        source = expand(entry.get("canonical", ""))
        if not (source / "SKILL.md").is_file():
            problems.append(
                "跳过 %s：canonical 缺少 SKILL.md（%s）" % (name, source)
            )
            continue
        for host_name in entry.get("hosts", []):
            if host_name not in hosts:
                problems.append("跳过 %s：未定义宿主 %s" % (name, host_name))
                continue
            target = hosts[host_name] / name
            wanted.add((host_name, name))
            if os.path.lexists(str(target)):
                if is_link(target):
                    if same_target(target, source):
                        continue
                    actions.append(("重新链接", target, source))
                else:
                    problems.append(
                        "跳过 %s：目标已存在且是实体目录（%s）" % (name, target)
                    )
                continue
            actions.append(("复制" if args.copy else "建链接", target, source))

    protected = set()
    for entry in data.get("skills", []):
        if entry.get("state") == "deprecated":
            continue
        for host_name in entry.get("hosts", []):
            protected.add((host_name, entry.get("name")))

    if args.prune:
        for host_name, root in hosts.items():
            if not policies.get(host_name, {}).get("prune", False):
                continue
            if not root.is_dir():
                continue
            for child in root.iterdir():
                if not child.is_dir() or child.name.startswith("."):
                    continue
                if (host_name, child.name) in protected:
                    continue
                if is_link(child):
                    actions.append(("删除链接", child, None))

    for action, target, source in actions:
        if source is None:
            print("%s  %s" % (action, target))
        else:
            print("%s  %s -> %s" % (action, target, source))
    for problem in problems:
        print("提示  " + problem)

    if not actions:
        print("没有需要执行的操作。")
        return 0
    if not args.apply:
        print("")
        print("以上为计划，加 --apply 执行。")
        return 0

    failed = 0
    for action, target, source in actions:
        try:
            if action == "删除链接":
                remove_link(target)
                continue
            if action == "重新链接":
                remove_link(target)
            target.parent.mkdir(parents=True, exist_ok=True)
            if action == "复制":
                copy_tree(source, target)
            else:
                make_link(target, source)
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print("失败  %s：%s" % (target, exc))

    print("")
    print("完成 %d 个，失败 %d 个。" % (len(actions) - failed, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
