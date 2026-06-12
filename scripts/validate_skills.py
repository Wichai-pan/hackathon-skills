#!/usr/bin/env python3
"""Validate hackathon-skills consistency.

Checks per skill:
  - SKILL.md exists, has YAML frontmatter with name/description/allowed-tools
  - frontmatter name == directory name, prefixed 'hackathon-'
  - description reads as a routing rule (contains 'Use when')
  - <=500 lines
  - mandatory sections: '## Before Anything — Mandatory', '## Required Facts',
    '## Hard Constraints'
  - template placeholders are {{UPPER_SNAKE_CASE}} only
Repo-level:
  - taxonomy/skill-index.yaml entries match skills/ directories exactly
  - CLAUDE.md Skills Overview table lists every skill
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MANDATORY_SECTIONS = [
    "## Before Anything — Mandatory",
    "## Required Facts",
    "## Hard Constraints",
]
PLACEHOLDER_RE = re.compile(r"\{\{([^}]*)\}\}")
VALID_PLACEHOLDER = re.compile(r"^[A-Z0-9_]+$")

errors = []


def err(msg: str) -> None:
    errors.append(msg)


def parse_frontmatter(text: str, label: str) -> dict:
    if not text.startswith("---"):
        err(f"{label}: missing frontmatter")
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        err(f"{label}: unterminated frontmatter")
        return {}
    fm = {}
    key = None
    for line in text[3:end].strip().splitlines():
        if re.match(r"^[A-Za-z][\w-]*:", line):
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip()
        elif key:
            fm[key] = (fm[key] + " " + line.strip()).strip()
    return fm


def check_skill(skill_dir: Path) -> None:
    name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        err(f"{name}: SKILL.md missing")
        return
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 500:
        err(f"{name}: SKILL.md has {len(lines)} lines (>500)")
    fm = parse_frontmatter(text, name)
    if fm:
        if fm.get("name") != name:
            err(f"{name}: frontmatter name '{fm.get('name')}' != directory name")
        if not name.startswith("hackathon-"):
            err(f"{name}: directory not prefixed 'hackathon-'")
        desc = fm.get("description", "")
        if not desc:
            err(f"{name}: empty description")
        elif "Use when" not in desc:
            err(f"{name}: description is not a routing rule (no 'Use when')")
        if not fm.get("allowed-tools"):
            err(f"{name}: missing allowed-tools")
    for section in MANDATORY_SECTIONS:
        if section not in text:
            err(f"{name}: missing mandatory section '{section}'")
    # placeholders in skill templates
    for tpl in skill_dir.rglob("templates/*"):
        if tpl.is_file():
            for ph in PLACEHOLDER_RE.findall(tpl.read_text(encoding="utf-8")):
                if not VALID_PLACEHOLDER.match(ph):
                    err(f"{name}: template {tpl.name} has invalid placeholder "
                        f"'{{{{{ph}}}}}' (must be UPPER_SNAKE_CASE)")


def check_taxonomy(skill_names) -> None:
    index = ROOT / "taxonomy" / "skill-index.yaml"
    if not index.exists():
        err("taxonomy/skill-index.yaml missing")
        return
    text = index.read_text(encoding="utf-8")
    listed = set(re.findall(r"^  (hackathon-[\w-]+):", text, re.MULTILINE))
    for missing in sorted(skill_names - listed):
        err(f"skill-index.yaml: missing entry for {missing}")
    for stale in sorted(listed - skill_names):
        err(f"skill-index.yaml: stale entry {stale} (no such directory)")


def check_claude_md(skill_names) -> None:
    claude = ROOT / "CLAUDE.md"
    if not claude.exists():
        err("CLAUDE.md missing")
        return
    text = claude.read_text(encoding="utf-8")
    for name in sorted(skill_names):
        if f"`{name}`" not in text:
            err(f"CLAUDE.md: skill {name} not listed in Skills Overview")


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("FATAL: skills/ directory not found", file=sys.stderr)
        return 2
    skill_dirs = sorted(d for d in SKILLS_DIR.iterdir() if d.is_dir())
    for d in skill_dirs:
        check_skill(d)
    names = {d.name for d in skill_dirs}
    check_taxonomy(names)
    check_claude_md(names)
    if errors:
        print(f"FAIL: {len(errors)} error(s)")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(skill_dirs)} skills validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
