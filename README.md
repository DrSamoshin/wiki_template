# wiki_template

Template for a team knowledge base: markdown pages linked into a graph, maintained together with Claude Code and viewed in Obsidian.

## What's Inside

```
CLAUDE.md                  Entry point for Claude Code: start procedure and navigation
rules/
  COMMON.md                Core rules: language, communication, process, git
  ABOUT-TEAM.md            Team profile, goals, why each topic exists (fill in first)
  DOCUMENTATION-MODE.md    Rules for wiki work
  FRAMEWORK-MODE.md        Rules for changing rules, skills, templates
  templates/               File templates (pages, indexes, topics, tasks, skills, scripts)
.claude/
  settings.json            Shared Claude Code settings
  skills/                  Slash skills: /new-topic, /new-page, /add-task, /audit, ...
docs/
  wiki/                    The knowledge graph: _index.md, _todo.md, topics/
  raw/                     Source materials (local only, not tracked)
scripts/                   Automation scripts
.obsidian/                 Shared Obsidian vault settings (graph, templates)
```

## Getting Started

1. Create a repository from this template (GitHub: "Use this template") and clone it.
2. Fill in `rules/ABOUT-TEAM.md`: who the team is, goals, current focus.
3. Open the repository folder as a vault in Obsidian to see the graph.
4. Start Claude Code in the repository root and say which mode you work in:
   - Documentation Mode — wiki content: `/new-topic`, `/new-page`, `/add-task`, `/audit`
   - Framework Mode — rules, skills, templates: `/new-skill`, `/new-script`
5. Create the first topic: `/new-topic topic-name`.

## Requirements

- [Claude Code](https://claude.com/claude-code)
- Python 3.9+ (standard library only)
- [Obsidian](https://obsidian.md) (optional, for the graph view)

## Key Conventions

- Every directory has an `_index.md`; every page has YAML frontmatter from `rules/templates/`.
- Pages are linked through `related:` in both directions; links use relative paths.
- `stable: true` marks an agreed version; only a team member sets it.
- Commit format: `[type]: [topic] - [description]` (see `rules/COMMON.md`).
