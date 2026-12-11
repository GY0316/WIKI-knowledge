#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 skills-snapshots 生成 skills/catalog.json。

用法：
    python3 scripts/skills_catalog.py          # 重新生成
    python3 scripts/skills_catalog.py --check  # 只校验，不写文件

catalog 是原件层的机器可读索引：每个上游 Skill 的唯一 id、来源、commit、
路径、许可证与内容哈希。它不记录“是否启用”，启用决策在 manifest.json。
"""

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT_ROOT = ROOT / "raw/01-articles/skills-snapshots"
OUT = ROOT / "skills" / "catalog.json"


def parse_manifest(manifest_md):
    """从某个日期目录的 manifest.md 表格读取来源、URL、commit。"""
    sources = {}
    for line in manifest_md.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("| `"):
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) < 7:
            continue
        name = cols[0].strip("`").strip()
        if "/" not in name:
            continue
        link = re.search(r"\[GitHub\]\(([^)]+)\)", cols[1])
        commit = cols[2].strip("`").strip()
        if not link or not re.fullmatch(r"(?:[0-9a-f]{7,40}|unknown)", commit):
            continue
        publisher, repo = name.split("/", 1)
        sources[name] = {
            "source": name,
            "publisher": publisher,
            "repo": repo,
            "origin_url": link.group(1),
            "commit": commit,
            "snapshot": manifest_md.parent.name,
            "snapshot_path": manifest_md.parent.relative_to(ROOT).as_posix(),
            "path": (
                manifest_md.parent / "publishers" / name
            ).relative_to(ROOT).as_posix(),
        }
    return sources


def parse_sources():
    """合并所有日期目录的 manifest.md；同一来源保留最新快照。"""
    found = {}
    manifests = sorted(SNAPSHOT_ROOT.glob("*/manifest.md"))
    if not manifests:
        raise SystemExit("找不到 %s/*/manifest.md" % SNAPSHOT_ROOT)
    for manifest_md in manifests:
        for source, meta in parse_manifest(manifest_md).items():
            if source not in found:
                found[source] = meta
                continue
            older = found[source]
            if meta["snapshot"] > older["snapshot"]:
                meta["previous_snapshots"] = [older["snapshot"]] + older.get(
                    "previous_snapshots", []
                )
                found[source] = meta
            else:
                older.setdefault("previous_snapshots", []).append(meta["snapshot"])
    return found


def frontmatter_name(md):
    try:
        text = md.read_text(encoding="utf-8", errors="replace")[:5000]
    except OSError:
        return None
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return None
    for line in match.group(1).splitlines():
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return None


def frontmatter_version(md):
    try:
        text = md.read_text(encoding="utf-8", errors="replace")[:5000]
    except OSError:
        return None
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return None
    for line in match.group(1).splitlines():
        stripped = line.strip()
        if stripped.startswith("version:"):
            return stripped.split(":", 1)[1].strip().strip("\"'")
    return None


def detect_license(source_dir, source):
    for filename in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"):
        path = source_dir / filename
        if not path.is_file():
            continue
        try:
            head = path.read_text(encoding="utf-8", errors="replace")[:3000]
        except OSError:
            return "see %s" % filename
        for needle, label in (
            ("Apache License", "Apache-2.0"),
            ("MIT License", "MIT"),
            ("GNU GENERAL PUBLIC LICENSE", "GPL (see LICENSE)"),
            ("BSD", "BSD (see LICENSE)"),
        ):
            if needle in head:
                return label
        return "see %s" % filename
    if source == "anthropics/skills":
        readme = source_dir / "README.md"
        if readme.is_file():
            text = readme.read_text(encoding="utf-8", errors="replace")
            if "Apache 2.0" in text:
                return "Apache-2.0 (README; no LICENSE file)"
    return "未知"


def file_count(path):
    return sum(1 for item in path.rglob("*") if item.is_file())


def build():
    sources = parse_sources()
    skills = []
    excluded = []

    for source, meta in sorted(sources.items()):
        source_dir = ROOT / meta["path"]
        if not source_dir.is_dir():
            raise SystemExit("快照目录不存在：%s" % source_dir)
        meta["file_count"] = file_count(source_dir)
        meta["license"] = detect_license(source_dir, source)

        source_skills = 0
        for md in sorted(source_dir.rglob("SKILL.md")):
            source_skills += 1
            rel = md.parent.relative_to(ROOT).as_posix()
            name = frontmatter_name(md)
            if not name:
                excluded.append(
                    {
                        "path": rel,
                        "snapshot": meta["snapshot"],
                        "reason": "缺少 frontmatter name",
                    }
                )
                continue
            rel_to_source = md.parent.relative_to(source_dir).as_posix()
            if rel_to_source == "template" and name == "template-skill":
                excluded.append(
                    {
                        "path": rel,
                        "name": name,
                        "snapshot": meta["snapshot"],
                        "reason": "模板，不是可启用技能",
                    }
                )
                continue
            skills.append(
                {
                    "name": name,
                    "source": source,
                    "publisher": meta["publisher"],
                    "repo": meta["repo"],
                    "version": frontmatter_version(md),
                    "snapshot": meta["snapshot"],
                    "path": rel,
                    "skill_md": md.relative_to(ROOT).as_posix(),
                    "sha256": hashlib.sha256(md.read_bytes()).hexdigest(),
                    "duplicates": [],
                }
            )
        meta["skill_md_count"] = source_skills

    # 同一来源内的同名技能：内容相同的合并，内容不同的用短哈希区分。
    grouped = defaultdict(list)
    for skill in skills:
        grouped[(skill["source"], skill["name"])].append(skill)

    unique = []
    for (source, name), items in sorted(grouped.items()):
        hashes = {item["sha256"] for item in items}
        if len(items) > 1 and len(hashes) == 1:
            keep = min(items, key=lambda item: (len(item["path"]), item["path"]))
            keep["duplicates"] = sorted(
                item["path"] for item in items if item is not keep
            )
            unique.append(keep)
        elif len(items) > 1:
            for item in items:
                item["id"] = "%s/%s@%s" % (source, name, item["sha256"][:8])
                unique.append(item)
        else:
            items[0]["id"] = "%s/%s" % (source, name)
            unique.append(items[0])

    for skill in unique:
        skill.setdefault("id", "%s/%s" % (skill["source"], skill["name"]))
    unique.sort(key=lambda item: (item["source"], item["name"], item["path"]))

    by_source = defaultdict(int)
    for skill in unique:
        by_source[skill["source"]] += 1
    for source, meta in sources.items():
        meta["skill_count"] = by_source[source]

    snapshot_paths = sorted(
        item.parent.relative_to(ROOT).as_posix()
        for item in SNAPSHOT_ROOT.glob("*/manifest.md")
    )

    return {
        "schema_version": 1,
        "generated": "2026-12-11",
        "snapshot": snapshot_paths[-1] if snapshot_paths else "",
        "snapshots": snapshot_paths,
        "sources": [sources[key] for key in sorted(sources)],
        "skills": unique,
        "excluded": excluded,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="只校验，不写文件")
    args = parser.parse_args()

    data = build()
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    if args.check:
        if not OUT.is_file() or OUT.read_text(encoding="utf-8") != text:
            print("catalog.json 与快照不一致，请重新生成。")
            return 1
        print(
            "catalog.json 与快照一致：%d 个技能，%d 个来源。"
            % (len(data["skills"]), len(data["sources"]))
        )
        return 0

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(
        "已生成 %s：%d 个技能，%d 个来源，%d 个排除项。"
        % (
            OUT.relative_to(ROOT),
            len(data["skills"]),
            len(data["sources"]),
            len(data["excluded"]),
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
