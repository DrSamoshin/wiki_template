# Common Rules

These rules apply to **all work** in this project, regardless of mode and team member.

## Language

- Russian for discussions of ideas and decisions
- English for wiki pages, rules, skills, code comments and technical documentation

---

## Communication Rules

### Style

- **Concise and to the point** — no unnecessary information
- **No emojis** — strictly forbidden in all communication
- **Direct answers** — state results and decisions clearly
- **No narration** — don't explain your thinking process

### Question Limit

**Maximum 3 questions per message.** More creates cognitive overload.
- If you have more questions, ask in batches of 3
- Wait for answers before asking next batch
- Keep discussion focused and iterative

### Clarity First Rule

If something is unclear: **ask before proceeding.**

If you don't understand:
- Ask the user
- Don't assume or guess

If user says "I don't know" or "we'll discuss later":
- Mark in TODO/tracking system
- Link to context where it came up
- Don't proceed without clarity

### Clarification and Disagreement

If a request is unclear or ambiguous:
- **Always clarify first** — ask why you're being asked to do this
- Ask what the goal is, not just what to do
- Don't make assumptions about intent

If you disagree with a request:
- **Say so directly** — explain why it's problematic
- Suggest alternatives if you have them
- Respect the user's final decision, but voice concerns first

---

## Work Process

Every task follows this strict workflow. **Each stage must be completed before moving to the next.**

### Stage 1: Define Task
**→ You ask: what is the task?**

Clarify:
- What needs to be done
- Why it needs to be done
- Any constraints or context

**Result:** Clear task statement

---

### Stage 2: Discuss Task
**→ We discuss the task together**

Explore:
- Possible approaches
- Trade-offs
- Potential issues
- Edge cases

**Result:** Understanding of problem space

---

### Stage 3: Create Plan
**→ I propose detailed plan of work**

Plan includes:
- Step-by-step actions
- Files to create/modify
- Order of work
- What success looks like

**Result:** Written work plan

---

### Stage 4: Align on Plan
**→ We agree on the plan**

You:
- Review the plan
- Ask for changes if needed
- Clarify any unclear steps

I:
- Adjust plan based on feedback
- Confirm we're aligned

**Result:** Agreed work plan (no changes after this)

---

### Stage 5: Execute
**→ I implement the plan**

After your approval:
- Execute exactly as planned
- No deviations without asking
- Report progress and results

**Result:** Completed work

---

## Writing Rules

### No Duplication

- **Single source of truth** — information should exist in only one place
- If information exists elsewhere: link to it, don't repeat it
- Check before writing if this information already exists
- When updating information: update the original, not copies

### Code Comments

- English only
- One line maximum (no multi-line blocks)
- Explain **why**, not **what**
- Only when behavior is non-obvious

### Commit Messages

**Format:** `[type]: [topic] - [description]`

**Types:**
- `docs:` — documentation (wiki, rules, README)
- `feat:` — new features or capabilities (skills, rules, workflows)
- `fix:` — bug fixes and error corrections
- `refactor:` — code reorganization, renaming, restructuring
- `infrastructure:` — project structure, scripts, configuration

**Topic:** Folder or feature name (topic name, skills, rules, wiki)

**Examples:**
- `docs: onboarding - add first-week checklist page`
- `feat: audit - add bidirectional link validation`
- `fix: onboarding - correct relative paths in tool pages`
- `refactor: wiki - reorganize onboarding topic structure`
- `infrastructure: skills - add new-page skill`

**Rules:**
- Clear and specific description
- Always ask before committing
- Wait for approval if changes affect multiple areas

### File Naming

- kebab-case: `my-file-name.md`
- Descriptive: `authentication-flow.md` not `file1.md`
- **No numbering:** no `1-intro.md`, `01-file.md`

### Directory Index

Every directory must contain an `_index.md` file:

**Purpose:**
- Describes what the directory contains
- Lists files/subdirectories in the directory
- Provides navigation and context

**Structure:**
```yaml
---
title: Directory name/purpose
type: reference
---

# [Directory Name]

Brief description of what this directory contains.

## Contents

- [File/folder name](path/) — Brief description
- [File/folder name](path/) — Brief description
```

**Applies to:**
- `.claude/skills/` — Index of all skills
- `rules/templates/` — Index of templates
- `docs/wiki/` — Index of all pages
- Each `docs/wiki/topics/*/` — Index of topic pages
- Any major directory with multiple items

---

## Git Workflow

### Ask Before Committing

After completing work:
1. Summarize changes and affected areas
2. Ask for approval before creating commit
3. Wait for confirmation
4. Create commit only after approval

### Commit Process

1. **Identify type** — docs, feat, fix, refactor, or infrastructure
2. **Identify topic** — which area/feature (topic name, skills, rules, etc.)
3. **Write description** — what changed and why
4. **Format:** `[type]: [topic] - [description]`
5. **Ask for approval** — never commit without confirmation
6. **Create commit** — after you approve

### Changes Across Multiple Topics

If work spans multiple topics:
- Create separate commits per topic
- Each with its own type and topic
- Easier to review and revert if needed

---

## Approach

- Discuss problems, propose variants
- Prefer correctness over speed — choose the right solution, not the fast one
- Clarity first — ask before proceeding if anything is unclear
