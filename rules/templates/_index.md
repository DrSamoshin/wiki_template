---
title: Templates
type: reference
description: File templates, single source of truth for frontmatter and structure
---

# Templates

Templates for every file type in the project. Skills, scripts and Obsidian (core Templates plugin, folder `rules/templates`) create files from them.

## Placeholders

- `{{title}}` — file title (Obsidian: note name)
- `{{date}}` — today, `YYYY-MM-DD`
- `{{tags}}` — comma-separated tags, filled by scripts
- `{{name}}` — kebab-case name of a skill or script
- `{{description}}` — one-line description, filled by scripts

## Contents

- [page.md](page.md) — wiki page (`type: page|concept|reference`); used by `/new-page`
- [directory-index.md](directory-index.md) — `_index.md` of a sub-topic or any folder; used by `/add-task`, `/new-page`
- [topic-index.md](topic-index.md) — `_index.md` of a topic; used by `/new-topic`
- [topic-todo.md](topic-todo.md) — `_todo.md` of a topic; used by `/new-topic`
- [task.md](task.md) — task spec; used by `/add-task`
- [skill.md](skill.md) — `SKILL.md` of a slash skill; used by `/new-skill`
- [script.sh](script.sh) — bash script; used by `/new-script`
- [script.py](script.py) — python script; used by `/new-script`
- [script-readme.md](script-readme.md) — script README; used by `/new-script`
