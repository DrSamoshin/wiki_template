---
name: new-topic
type: documentation
description: Create new topic directory with _index.md and _todo.md from templates
---

# New Topic Skill

## Purpose
Establish a new major area in the wiki with the standard structure.

## Usage
```
/new-topic topic-name
```

## How It Works

### Step 1: Propose the topic
Agent asks:
1. What is the topic about?
2. Why is it a distinct topic, which team goal does it serve?
3. What will it contain, which topics does it relate to?

### Step 2: Create structure
```bash
bash .claude/skills/new-topic/create-topic.sh topic-name
```
Creates from [topic-index.md](../../../rules/templates/topic-index.md) and [topic-todo.md](../../../rules/templates/topic-todo.md):
```
docs/wiki/topics/topic-name/
├── _index.md
└── _todo.md
```

### Step 3: Customize
- Title, description and overview in `_index.md`
- Initial ideas in `_todo.md`

### Step 4: Register the topic
- Add it to `docs/wiki/_index.md`
- Add it to "Topics and Why" in `rules/ABOUT-TEAM.md` (Framework change: ask first)

### Step 5: Commit
After approval: `docs: [topic-name] - add topic`

## Result
- New topic directory with `_index.md` and `_todo.md`, listed in the wiki index

## Notes
- Use for substantial areas, not single-concept pages
- Topic names are kebab-case
