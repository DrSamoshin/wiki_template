---
name: add-task
type: documentation
description: Create a task spec from the task template and link it from the folder's _index.md
---

# Add Task

## Purpose
Create task specs inside a topic with the standard frontmatter and structure, and keep the folder's `_index.md` in sync.

## Usage
```
/add-task <folder> [title]
```
`folder` — path under `docs/wiki/topics/`, for example `onboarding/tasks`.

## How It Works

### Step 1: Gather information
- Folder (ask if not given; suggest existing `tasks/` folders of the topic)
- Task title
- Task description — one or two sentences, what needs to be done and why

### Step 2: Create the file
```bash
python3 .claude/skills/add-task/add_task.py <folder> "<title>" "<description>"
```
The script:
- Renders [task.md](../../../rules/templates/task.md) into `docs/wiki/topics/<folder>/<kebab-title>.md`
- Fills `title`, `tags` (`task` + folder path), `updated`; `status: todo`, `stable: false`
- Adds a link under `## Tasks` in the folder's `_index.md`; creates `_index.md` from [directory-index.md](../../../rules/templates/directory-index.md) if missing
- Refuses folders outside `docs/wiki/topics/`, missing topics and existing task files

### Step 3: Fill in the spec
- Requirements, Acceptance Criteria, `priority`, `depends_on`, `related`
- Link the task from relevant pages and back (bidirectional)

## Result
- New task file in the topic
- Link in the folder's `_index.md`

## Notes
- `status`: `todo` → `in-progress` → `done`
- `Implementation Record` is filled by whoever completes the task
- Tasks are separate from `_todo.md` (ideas and research), which needs no file per item
