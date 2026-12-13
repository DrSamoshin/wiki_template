---
name: new-skill
type: framework
description: Create new skill from the skill template and add it to the skills index
---

# New Skill

## Purpose
Establish a new slash command skill with the standard structure and register it in the skills index.

## Usage
```
/new-skill skill-name
```

## Skill Structure

```
.claude/skills/
├── skill-name/
│   ├── SKILL.md      (required, from rules/templates/skill.md)
│   └── script.*      (optional implementation script)
└── _index.md         (index of all skills)
```

- Directory: kebab-case; command: `/skill-name`; main file always `SKILL.md`
- `type`: `documentation` or `framework` — the mode the skill belongs to

## How It Works

### Step 1: Propose and discuss
Agent asks:
1. What problem does the skill solve?
2. When is it used, step by step what does it do?
3. What does it produce, any constraints?

### Step 2: Create structure
```bash
bash .claude/skills/new-skill/create-skill.sh skill-name "One-line description"
```
Renders [skill.md](../../../rules/templates/skill.md) into `.claude/skills/skill-name/SKILL.md`.

### Step 3: Fill in the template
Purpose, Usage, How It Works, Result, Notes. Templates for files the skill creates go to `rules/templates/`, never inline in the skill.

### Step 4: Verify
- `name` matches directory; `type` valid; `description` one line
- Instructions clear, no contradictions with rules or other skills
- No duplication: link to rules and templates instead of copying
- Scripts use paths relative to the repository root, no personal paths
- Tested manually

### Step 5: Register and commit
1. Add the skill to `.claude/skills/_index.md`
2. If it uses a template, list it in `rules/templates/_index.md`
3. After approval: `infrastructure: skills - add [skill-name] skill`

## Result
- Documented, tested skill listed in the skills index
