---
name: new-page
type: documentation
description: Create new wiki page from the page template
---

# New Page

## Purpose
Create wiki pages with the standard frontmatter and structure.

## Usage
```
/new-page path/to/page.md
```
Example: `/new-page docs/wiki/topics/onboarding/first-week.md`

## How It Works

### Step 1: Validate the path
- Inside `docs/wiki/`, extension `.md`, kebab-case file name
- File does not exist yet

### Step 2: Create the file
Copy [page.md](../../../rules/templates/page.md) and fill placeholders:
- `{{title}}` — from file name (kebab-case to Title Case) or the user's title
- `{{tags}}` — topic and sub-topic names from the path
- `{{date}}` — today
- Set `type` (`page`, `concept`, `reference`) by content

### Step 3: Connect
- Add the page to the folder's `_index.md`
- Fill `related:` and update connected pages (bidirectional)

## Result
- New page with complete frontmatter, linked from its `_index.md`

## Notes
- New pages always start with `stable: false`
- In Obsidian the same template is available via the core Templates plugin
