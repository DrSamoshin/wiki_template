---
name: new-script
type: framework
description: Create new automation script (bash or python) from templates with documentation
---

# New Script

## Purpose
Standardize automation scripts: structure, documentation and safety checks.

## Usage
```
/new-script script-name
```

## How It Works

### Step 1: Propose the script
Agent asks:
1. What problem does it solve, when is it used?
2. Inputs, outputs, dependencies?

Language:
- **Bash** — file operations, running commands, simple automation
- **Python** — complex logic, data processing, cross-platform

### Step 2: Create structure
```bash
bash .claude/skills/new-script/create-script.sh script-name bash|python "One-line description"
```
Creates from [templates](../../../rules/templates/_index.md):
- `scripts/script-name/script.sh` or `script.py`
- `scripts/script-name/README.md`

### Step 3: Implement and document
- Usage comment at top, English comments only
- Error handling, non-zero exit codes on failure
- Confirmation before destructive actions
- Paths relative to the repository root or arguments, never personal absolute paths
- README: Usage, Arguments, Examples, Output, Requirements, Notes

### Step 4: Register and commit
1. Add the script to `scripts/_index.md`
2. Test manually
3. After approval: `infrastructure: scripts - add [script-name] script`

## Result
- Script with README in `scripts/script-name/`, listed in `scripts/_index.md`

## Notes
- For reusable automation only, not one-off tasks
