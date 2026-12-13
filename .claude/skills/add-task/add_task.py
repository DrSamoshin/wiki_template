#!/usr/bin/env python3
"""
Create a task file from rules/templates/task.md and link it from the folder's _index.md.
Usage: python3 .claude/skills/add-task/add_task.py <folder> "<title>" "<description>"
  folder — path under docs/wiki/topics/, e.g. onboarding/tasks
"""

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TOPICS = ROOT / "docs" / "wiki" / "topics"
TEMPLATES = ROOT / "rules" / "templates"


def to_kebab_case(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[-\s_]+", "-", text).strip("-")


def render(template: str, values: dict) -> str:
    content = (TEMPLATES / template).read_text(encoding="utf-8")
    for key, value in values.items():
        content = content.replace("{{" + key + "}}", value)
    return content


def update_index(index_path: Path, folder: Path, filename: str, title: str) -> None:
    if not index_path.exists():
        # The folder is new: every directory needs an _index.md
        index_path.write_text(render("directory-index.md", {
            "title": folder.name,
            "tags": ", ".join(folder.relative_to(TOPICS).parts),
            "date": date.today().isoformat(),
        }).replace("- [File or folder name](path/) — brief description\n", ""), encoding="utf-8")

    content = index_path.read_text(encoding="utf-8")
    link = f"- [{title}]({filename})"
    if "\n## Tasks\n" in content:
        content = content.replace("\n## Tasks\n", f"\n## Tasks\n\n{link}", 1)
    else:
        content = content.rstrip("\n") + f"\n\n## Tasks\n\n{link}\n"
    index_path.write_text(content, encoding="utf-8")


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__.strip())
        return 1

    folder_arg, title, description = (arg.strip() for arg in sys.argv[1:])
    if not title or not description:
        print("Error: title and description must not be empty")
        return 1

    folder = (TOPICS / folder_arg).resolve()
    if TOPICS.resolve() not in folder.parents:
        print(f"Error: folder must be inside docs/wiki/topics/: {folder_arg}")
        return 1

    topic_dir = TOPICS / folder.relative_to(TOPICS.resolve()).parts[0]
    if not topic_dir.is_dir():
        print(f"Error: topic does not exist: {topic_dir.relative_to(ROOT)}")
        return 1

    filename = to_kebab_case(title) + ".md"
    file_path = folder / filename
    if file_path.exists():
        print(f"Error: task already exists: {file_path.relative_to(ROOT)}")
        return 1

    folder.mkdir(parents=True, exist_ok=True)
    tags = ["task"] + [to_kebab_case(p) for p in folder.relative_to(TOPICS.resolve()).parts]
    file_path.write_text(render("task.md", {
        "title": title,
        "description": description,
        "tags": ", ".join(dict.fromkeys(tags)),
        "date": date.today().isoformat(),
    }), encoding="utf-8")
    print(f"Created: {file_path.relative_to(ROOT)}")

    index_path = folder / "_index.md"
    update_index(index_path, folder, filename, title)
    print(f"Linked from: {index_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
