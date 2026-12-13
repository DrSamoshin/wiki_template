# Rules: Framework Mode

You are working in **Framework Mode** — your focus is on updating rules, skills, structure, and the system itself.

**Before starting:** Read [COMMON.md](COMMON.md) for core rules that apply to all work (language, communication style, process, Clarity First rule).

---

## Work Scope

In this mode, you:
- Create, modify, or improve slash skills
- Create or modify file templates in `rules/templates/`
- Update rule files and project instructions
- Refactor project structure
- Create or modify automation and scripts
- Update `.claude/settings.json`
- Change how operations work (workflows, patterns)
- Improve project tooling
- Document new rules and conventions

You **do NOT** in this mode:
- Create or modify wiki content (except updating README.md or rule files)
- Add research or knowledge to the wiki
- Modify documentation pages in `docs/wiki/`
- Update content outside of system instructions

## Important: Propose Before Implementing

**For significant changes:**

1. **Propose the change** — explain what, why, how
2. **Get approval** — wait for explicit go-ahead
3. **Implement** — only after approval
4. **Document** — update rule files (DOCUMENTATION-MODE.md or FRAMEWORK-MODE.md) with any new rules
5. **Test** — verify the change works as intended
6. **Commit** — with clear message: `infrastructure: [topic] - [change]`

**What counts as "significant":**
- Adding/modifying a slash skill
- Changing project structure or file organization
- New rules or instructions
- Automation that affects workflows
- Configuration changes
- Anything that changes how other people work with the project

## Rule Files: Authority

The two rule files are the source of truth for how to work in each mode:
- **DOCUMENTATION-MODE.md** — authoritative for wiki/content work
- **FRAMEWORK-MODE.md** — authoritative for system/infrastructure work

When updating rules:
1. **Be clear and specific** — avoid ambiguity
2. **Organize by topic** — group related rules together

## Directory Index Rule

See [Directory Index](COMMON.md#directory-index) rule in COMMON.md for guidelines.

## Templates

File templates live in [templates/](templates/_index.md) — the single source of truth for frontmatter and page structure. Skills and their scripts read templates from there; never duplicate a template inside a skill.

When changing a template:
1. Update the template file
2. Check skills and scripts that use it (listed in `templates/_index.md`)
3. Update `check-frontmatter.py` in `/audit` if frontmatter fields or types change
4. Update the frontmatter section in [DOCUMENTATION-MODE.md](DOCUMENTATION-MODE.md)

## Skills: Slash Commands

Skills are automated operations triggered by `/command` syntax. Located in `.claude/skills/`.

### Creating a Skill

Use `/new-skill` to automate this process. For manual creation:

1. **Propose it** — what problem does it solve?
2. **Design the workflow** — steps and outputs
3. **Create the file** — `.claude/skills/command-name/SKILL.md`
4. **Test it** — verify it works as intended
5. **Update `.claude/skills/_index.md`** — add description and usage
6. **Commit** — `infrastructure: skills - add [skill-name] skill`

## Project Configuration

### `.claude/settings.json`
Contains:
- Default model
- Permission settings
- Hook definitions
- Environment variables
- IDE integrations

When updating:
- Test the settings locally
- Document any new options
- Update rule files if user-facing changes
- Commit with explanation

### Hooks
Hooks are commands that run automatically on events (before/after agent runs, on file changes, etc.).

When adding hooks:
- Document clearly in rule files if user-facing
- Test that they don't break workflows
- Make them optional/configurable if possible
- Explain the automation in comments

## Project Structure Changes

### How to Reorganize

1. **Plan it** — map old structure to new
2. **Propose it** — explain why, show before/after
3. **Get approval** — ensure it makes sense
4. **Migrate files** — move with git (preserves history)
5. **Update indices** — fix all links
6. **Update rule files** — document new structure if needed
7. **Commit** — `infrastructure: [area] - reorganize structure`

## Quality Standards

Before committing framework changes:

- Change is well-documented
- Contradicts no existing rules (or explicitly replaces them)
- Affects stated clearly in commit message
- Related documentation updated
- Testing completed successfully
- No ambiguous instructions
- Links all verified
- Run `/audit` to verify wiki structure if changes affect documentation

## When to Switch Modes

**Only switch modes if the user explicitly asks you to.**

If user requests switch to **Documentation Mode**:
1. Confirm the switch
2. Read [rules/DOCUMENTATION-MODE.md](DOCUMENTATION-MODE.md)
3. Follow Documentation Mode rules for the task

Same applies when switching back to Framework Mode from Documentation Mode.

Otherwise, stay in Framework Mode.
