#!/usr/bin/env python3
"""Write the Codex and Grok Build catalogs from .claude-plugin/marketplace.json.

The Claude Code catalog is the source of truth. Run with --check in CI to fail
when the generated files are missing or out of date.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".claude-plugin" / "marketplace.json"
CODEX = ROOT / ".agents" / "plugins" / "marketplace.json"
GROK = ROOT / ".cursor-plugin" / "marketplace.json"

# Codex requires a category per plugin.
CATEGORIES = {
    "author": "Writing",
    "medical-imaging": "Healthcare",
    "regulated-software": "Compliance",
    "training": "Education",
    "dev-tools": "Coding",
    "clinical": "Healthcare",
    "creative": "Design",
}


def build():
    src = json.loads(SOURCE.read_text())
    codex = {
        "name": src["name"],
        "interface": {"displayName": "KostLabs Skills"},
        "plugins": [
            {
                "name": p["name"],
                "source": {"source": "local", "path": p["source"]},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": CATEGORIES.get(p["name"], "Productivity"),
            }
            for p in src["plugins"]
        ],
    }
    grok = {
        "name": src["name"],
        "owner": src["owner"],
        "metadata": {"description": src["metadata"]["description"]},
        "plugins": [
            {"name": p["name"], "source": p["source"], "description": p["description"]}
            for p in src["plugins"]
        ],
    }
    return {CODEX: codex, GROK: grok}


def main():
    check = "--check" in sys.argv
    stale = []
    for path, data in build().items():
        text = json.dumps(data, indent=2) + "\n"
        if check:
            if not path.exists() or path.read_text() != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        print("out of date, run scripts/build_catalogs.py: " + ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
