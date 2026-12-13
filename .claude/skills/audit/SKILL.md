---
name: audit
type: documentation
description: Audit wiki for quality, consistency, and update indexes
---

# Audit Skill

## Purpose
Maintain wiki health by checking frontmatter, links and graph connections, and updating index files.

## Usage
```
/audit                    # Audit entire wiki
/audit topic-name         # Audit specific topic (docs/wiki/topics/topic-name/)
```

## How It Works

### Step 1: Check frontmatter
```bash
python3 .claude/skills/audit/check-frontmatter.py [topic-name]
```
Reports missing fields and invalid values. Valid fields and types: [DOCUMENTATION-MODE.md](../../../rules/DOCUMENTATION-MODE.md#frontmatter-mandatory).

To add missing fields with defaults (preview with `--dry-run`, ask before the real run):
```bash
python3 .claude/skills/audit/fix-frontmatter.py [topic-name] [--dry-run]
```

### Step 2: Check links and graph
- Body links and `related:` entries point to existing files
- Bidirectional links (A→B and B→A)
- Missing connections between related files
- Orphan pages (no inbound links, not in any `_index.md`)
- Duplicated or redundant content

### Step 3: Update index files
- Whole wiki: `docs/wiki/_index.md` lists every topic
- Topic: its `_index.md` lists every page and sub-folder
- Ask before changing files with `stable: true`

### Step 4: Report findings
Issues by category with recommendations:
- Incomplete metadata
- Broken references
- Unidirectional links
- Orphan pages
- Duplicates

## Result
- Updated `_index.md` files
- Report of issues by category with recommendations

## Notes
- Scripts use the Python 3.9+ standard library only (`frontmatter_lite.py` parses the template frontmatter subset)
- Run after creating pages or topics, before major refactoring, and periodically
- Use the topic argument for faster checks of one area
