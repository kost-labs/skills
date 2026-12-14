#!/usr/bin/env python3
"""Check every skill and plugin against the Agent Skills spec and this repo's rules.

Needs PyYAML. Exits 1 with one line per problem.
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Host-only syntax allowed only when compatibility names that host.
HOST_ONLY = [(re.compile(r"(?<!`)\$ARGUMENTS"), "claude code")]
PRODUCT_WORDING = re.compile(r"\bClaude (has|is|will|should|can|cannot|can't)\b")


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    return None if end < 0 else yaml.safe_load(text[4:end])


def main():
    problems = []
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    entries = {p["name"]: p for p in market["plugins"]}
    seen = {}
    for plugin_dir in sorted((ROOT / "plugins").iterdir()):
        name = plugin_dir.name
        if name not in entries:
            problems.append(f"plugins/{name}: no entry in .claude-plugin/marketplace.json")
        elif entries[name]["source"] != f"./plugins/{name}":
            problems.append(f"marketplace entry {name}: source should be ./plugins/{name}")
        manifest = plugin_dir / "plugin.json"
        if not manifest.exists():
            problems.append(f"plugins/{name}: missing plugin.json")
        else:
            m = json.loads(manifest.read_text())
            if m.get("name") != name:
                problems.append(f"plugins/{name}/plugin.json: name should be {name}")
            if "version" in m:
                problems.append(f"plugins/{name}/plugin.json: leave version out (installs track commits)")
        for skill_md in sorted((plugin_dir / "skills").glob("*/SKILL.md")):
            rel = skill_md.relative_to(ROOT)
            skill = skill_md.parent.name
            if skill in seen:
                problems.append(f"{rel}: skill name also used in {seen[skill]}")
            seen[skill] = rel
            text = skill_md.read_text()
            fm = frontmatter(text)
            if not isinstance(fm, dict):
                problems.append(f"{rel}: missing or unreadable frontmatter")
                continue
            extra = set(fm) - ALLOWED
            if extra:
                problems.append(f"{rel}: non-spec keys {sorted(extra)} (put them under metadata)")
            if fm.get("name") != skill:
                problems.append(f"{rel}: name must equal folder name {skill}")
            if not NAME.match(str(fm.get("name", ""))) or len(str(fm.get("name", ""))) > 64:
                problems.append(f"{rel}: name must be 1-64 lowercase letters, digits and hyphens")
            desc = fm.get("description") or ""
            if not desc or len(desc) > 1024:
                problems.append(f"{rel}: description must be 1-1024 characters (is {len(desc)})")
            compat = str(fm.get("compatibility") or "")
            if len(compat) > 500:
                problems.append(f"{rel}: compatibility over 500 characters")
            meta = fm.get("metadata") or {}
            if not isinstance(meta, dict) or any(not isinstance(v, str) for v in meta.values()):
                problems.append(f"{rel}: metadata values must be strings")
            if text.count("\n") >= 500:
                problems.append(f"{rel}: SKILL.md is 500 lines or more; move material to references/")
            for pattern, host in HOST_ONLY:
                if pattern.search(text) and host not in compat.lower():
                    problems.append(f"{rel}: uses {pattern.pattern} but compatibility doesn't name {host}")
            body = text.split("\n---\n", 1)[-1]
            if PRODUCT_WORDING.search(body) and "claude" not in compat.lower():
                problems.append(f"{rel}: says 'Claude ...' about the agent; use 'the agent'")
            for ref in re.findall(r"\]\(((?:references|assets|scripts|templates)/[^)#\s]+)\)", text):
                if not (skill_md.parent / ref).exists():
                    problems.append(f"{rel}: link to missing file {ref}")
    for name in entries:
        if not (ROOT / "plugins" / name).is_dir():
            problems.append(f"marketplace entry {name}: no plugins/{name} folder")
    for p in problems:
        print(p)
    print(f"{len(seen)} skills in {len(entries)} plugins, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
