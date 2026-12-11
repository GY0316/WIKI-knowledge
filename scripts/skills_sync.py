#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按 manifest.json 把技能部署到各宿主目录。

默认只打印计划；加 --apply 才执行。

用法：
    python scripts/skills_sync.py --plan
    python scripts/skills_sync.py --apply
    python scripts/skills_sync.py --prune --apply
    python scripts/skills_sync.py --copy --apply

安全约束：
- 目标已存在且不是链接时，只报告，不覆盖。
- --prune 只删除指向本清单外的目录链接（junction），不碰实体目录。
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

REPARSE_POINT = 0x400


def home_dir():
    """HOME 可能被 Git 环境改到别处，优先用 USERPROFILE。"""
    profile = os.environ.get("USERPROFILE")
    if profile and os.path.isdir(profile):
        return Path(profile)
    return Path(os.path.expanduser("~"))


def expand(path_value):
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


def make_junction(link_path, target_path):
    if os.name != "nt":
        os.symlink(str(target_path), str(link_path), target_is_directory=True)
        return
    cmd = 'mklink /J "%s" "%s"' % (link_path, target_path)
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())


def copy_tree(src, dst):
    shutil.copytree(str(src), str(dst))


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
    hosts = {k: expand(v) for k, v in data.get("hosts", {}).items()}
    entries = [e for e in data.get("skills", []) if e.get("state") == "enabled"]

    actions = []
    problems = []
    wanted = set()

    for entry in entries:
        name = entry["name"]
        src = expand(entry["canonical"])
        if not (src / "SKILL.md").is_file():
            problems.append("跳过 %s：canonical 缺少 SKILL.md（%s）" % (name, src))
            continue
        for host_name in entry.get("hosts", []):
            if host_name not in hosts:
                problems.append("跳过 %s：未定义宿主 %s" % (name, host_name))
                continue
            target = hosts[host_name] / name
            wanted.add((host_name, name))
            if target.exists() or is_link(target):
                if is_link(target):
                    same = False
                    try:
                        same = Path(os.readlink(str(target))).resolve() == src.resolve()
                    except Exception:  # Python 3.7 可能不支持读取 junction
                        try:
                            same = os.path.samefile(str(target), str(src))
                        except OSError:
                            same = False
                    if same:
                        continue
                    actions.append(("重新链接", target, src))
                else:
                    problems.append("跳过 %s：目标已存在且是实体目录（%s）" % (name, target))
                continue
            actions.append(("复制" if args.copy else "建链接", target, src))

    if args.prune:
        for host_name, root in hosts.items():
            if not root.is_dir():
                continue
            for child in root.iterdir():
                if not child.is_dir() or child.name.startswith("."):
                    continue
                if (host_name, child.name) in wanted:
                    continue
                if is_link(child):
                    actions.append(("删除链接", child, None))

    for action, target, src in actions:
        if src is None:
            print("%s  %s" % (action, target))
        else:
            print("%s  %s -> %s" % (action, target, src))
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
    for action, target, src in actions:
        try:
            if action == "删除链接":
                os.rmdir(str(target))
                continue
            if action == "重新链接":
                os.rmdir(str(target))
            target.parent.mkdir(parents=True, exist_ok=True)
            if action == "复制":
                copy_tree(src, target)
            else:
                make_junction(target, src)
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print("失败  %s：%s" % (target, exc))

    print("")
    print("完成 %d 个，失败 %d 个。" % (len(actions) - failed, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
