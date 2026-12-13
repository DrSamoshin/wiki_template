#!/usr/bin/env python3
"""
Add missing frontmatter fields with defaults; existing values and formatting stay untouched.
Usage: python3 .claude/skills/audit/fix-frontmatter.py [topic-name] [--dry-run]
"""

import sys
from datetime import date
from pathlib import Path

from frontmatter_lite import load, split

WIKI_ROOT = Path(__file__).resolve().parents[3] / "docs" / "wiki"


def defaults(path: Path) -> dict:
    return {
        "title": path.stem.replace("-", " ").replace("_", " ").strip().title(),
        "type": "page",
        "tags": "[]",
        "sources": "[]",
        "related": "[]",
        "updated": date.today().isoformat(),
        "stable": "false",
    }


def fix(path: Path, dry_run: bool) -> list:
    text = path.read_text(encoding="utf-8")
    metadata, _ = load(path)
    if metadata is None:
        missing = defaults(path)
        block, body = "", text
    else:
        missing = {k: v for k, v in defaults(path).items() if k not in metadata}
        block, body = split(text)
    if not missing:
        return []
    lines = [block] if block else []
    lines += [f"{key}: {value}" for key, value in missing.items()]
    if not dry_run:
        path.write_text("---\n" + "\n".join(lines) + "\n---\n" + body, encoding="utf-8")
    return list(missing)


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry_run = "--dry-run" in sys.argv
    scan_path = WIKI_ROOT / "topics" / args[0] if args else WIKI_ROOT
    if not scan_path.is_dir():
        print(f"Error: not found: {scan_path}")
        return 2

    fixed = 0
    for md_file in sorted(scan_path.rglob("*.md")):
        try:
            added = fix(md_file, dry_run)
        except ValueError as error:
            print(f"Skipped {md_file.relative_to(WIKI_ROOT)}: {error}")
            continue
        if added:
            fixed += 1
            print(f"{'Would fix' if dry_run else 'Fixed'}: {md_file.relative_to(WIKI_ROOT)} (+{', '.join(added)})")
    print(f"\n{fixed} files {'to fix' if dry_run else 'fixed'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
