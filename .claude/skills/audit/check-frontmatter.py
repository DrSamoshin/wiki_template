#!/usr/bin/env python3
"""
Check frontmatter of wiki files against the rules in rules/DOCUMENTATION-MODE.md.
Usage: python3 .claude/skills/audit/check-frontmatter.py [topic-name]
"""

import re
import sys
from pathlib import Path

from frontmatter_lite import load

WIKI_ROOT = Path(__file__).resolve().parents[3] / "docs" / "wiki"

REQUIRED_FIELDS = ["title", "type", "tags", "sources", "related", "updated", "stable"]
LIST_FIELDS = ["tags", "sources", "related"]
VALID_TYPES = ["topic-index", "todo", "page", "concept", "reference", "task"]
VALID_STATUSES = ["todo", "in-progress", "done"]
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def check(metadata: dict) -> list:
    issues = [f"missing: {field}" for field in REQUIRED_FIELDS if field not in metadata]

    title = metadata.get("title")
    if "title" in metadata and (not isinstance(title, str) or not title.strip()):
        issues.append("title: empty")
    if "type" in metadata and metadata["type"] not in VALID_TYPES:
        issues.append(f"type: invalid value '{metadata['type']}'")
    for field in LIST_FIELDS:
        if metadata.get(field) is not None and not isinstance(metadata[field], list):
            issues.append(f"{field}: not a list")
    if "stable" in metadata and not isinstance(metadata["stable"], bool):
        issues.append("stable: not true/false")
    if "updated" in metadata and not DATE_RE.match(str(metadata["updated"])):
        issues.append("updated: not YYYY-MM-DD")
    if metadata.get("type") == "task" and metadata.get("status") not in VALID_STATUSES:
        issues.append(f"status: must be one of {', '.join(VALID_STATUSES)}")
    return issues


def scan(topic: str = None) -> dict:
    scan_path = WIKI_ROOT / "topics" / topic if topic else WIKI_ROOT
    if not scan_path.is_dir():
        print(f"Error: not found: {scan_path.relative_to(WIKI_ROOT.parents[1])}")
        sys.exit(2)

    report = {}
    for md_file in sorted(scan_path.rglob("*.md")):
        rel = str(md_file.relative_to(WIKI_ROOT))
        try:
            metadata, _ = load(md_file)
            issues = ["no frontmatter"] if metadata is None else check(metadata)
        except (ValueError, UnicodeDecodeError) as error:
            issues = [f"parse error: {error}"]
        if issues:
            report[rel] = issues
    return report


def main() -> int:
    report = scan(sys.argv[1] if len(sys.argv) > 1 else None)
    if not report:
        print("All frontmatter valid.")
        return 0
    print(f"{len(report)} files with issues:\n")
    for path, issues in report.items():
        print(path)
        for issue in issues:
            print(f"  - {issue}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
