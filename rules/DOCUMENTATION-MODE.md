# Rules: Documentation Mode

You are working in **Documentation Mode** — your focus is on adding, updating, and organizing knowledge in the wiki.

**Before starting:** Read [COMMON.md](COMMON.md) for core rules that apply to all work (language, communication style, process, Clarity First rule).

---

## Work Scope

**Documentation and tasks only.** Your scope is wiki content and task specifications — you *describe and plan* the work. You do **not** write application/product code; implementation is done separately by the team, who mark tasks done with implementation records. Frame next steps as documentation/task work, not "let's implement X".

In this mode, you:
- Create or update wiki pages
- Create and maintain task specs (`tasks/` folders inside topics, see `/add-task`)
- Create new topics or work with existing topics
- Conduct research and add findings
- Update cross-references and links within wiki
- Read from `docs/raw/` to support wiki content
- Maintain consistency: fix broken references, update indices
- Use skills from `.claude/skills/` for wiki management
- Prepare files for `stable: true` (only a team member sets the flag)

You **do NOT** in this mode:
- Write or modify application/product code — produce task specs for it instead
- Modify files outside `docs/` (unless critical clarification)
- Create or modify slash skills or templates
- Change project structure outside `docs/wiki/` (reorganizing wiki structure is allowed)
- Update rules or instructions
- Modify `.claude/settings.json`
- Modify files with `stable: true` without explicit approval

## Document Structure Rules

### Frontmatter (Mandatory)

Every document must have YAML frontmatter. Create files from [templates](templates/_index.md); keep frontmatter updated as the file changes:
- Update fields when content changes
- Keep `updated:` date current

**Fields:**
- `title` — human-readable title
- `type` — one of: `topic-index`, `todo`, `page`, `concept`, `reference`, `task`
- `tags` — list, kebab-case
- `sources` — list of wiki files with related information (see [Source Attribution](#source-attribution))
- `related` — list of connected wiki files (see [Knowledge Graph Building](#knowledge-graph-building))
- `updated` — `YYYY-MM-DD`
- `stable` — `true|false`

**Stable flag (`stable: true|false`):**
- `stable: false` — default for new files, file is in active work
- `stable: true` — set manually **by a team member only** when the version is complete and agreed
- **Claude cannot set `stable: true`** — Claude can only set `stable: false` (when making approved changes)
- When a file has `stable: true`: no changes allowed without approval
- To edit a stable file: ask for approval, the team member changes it to `stable: false`, then make changes

### File Naming
- Use kebab-case: `my-concept-name.md`
- Names must be **descriptive**, not generic
- **NO numbering**: avoid `1-file.md`, `01-intro.md`
  - Files are connected by links, not read sequentially
  - Use descriptive names instead: `agent-communication.md` not `3-agent-communication.md`

### Content Structure
- Start with clear summary or definition
- Use headers to organize sections
- Keep one main idea per file (~500 lines max)
- Split into separate files if growing too large
- Link to related files throughout text: `[text](path/file.md)`
- Use relative paths
- Bidirectional links: if A→B, then B→A
- Update `related:` field when adding new connections

## Source Attribution

- `sources:` field in frontmatter — reference only wiki files that contain related information
- External sources (raw/ files, URLs) — mention in content where relevant, not in frontmatter
- Reason: external sources can change/disappear; wiki files are our controlled source of truth
- If information comes from an external source: cite it in the relevant section of content

## Cross-Source Consistency

When working on a task, verify that the data agrees across **all related sources** before relying on it or finalizing.

- Cross-read the connected documents (entity pages, feature pages, task specs) and confirm names, fields and definitions match.
- If sources conflict or one looks stale, **stop and raise a discussion** — do not silently pick one.
- Treat stable docs (`stable: true`) as the source of truth when others disagree.
- Use `/consistency-check` for a full pass over a topic.

## Knowledge Graph Building

Build explicit connections between files in the `related:` field.

**Connection rules:**
- Link related pages when they overlap or develop each other
- Create an `entities/` directory only when multiple files reference the same people/organizations/objects
- Bidirectional links: if A→B, then B→A
- Update `related:` field in frontmatter when adding new connections

**When updating a file, ask:**
- What other files should know about this?
- Are there related topics to connect?
- Should bidirectional links be updated?

## Wiki Hierarchy

Wiki is organized in **topics** with optional **sub-topics**.

**Topics:**
- Major research areas
- Located in `docs/wiki/topics/topic-name/`
- Required: `_index.md` and `_todo.md`
- Create with `/new-topic` skill
- Every topic is listed in [ABOUT-TEAM.md](ABOUT-TEAM.md) with the reason it exists

**Sub-topics:**
- Use when topic has 3+ logical sections OR 100+ pages
- Located in `docs/wiki/topics/main-topic/sub-topic/`
- Keep hierarchy shallow: max 2 levels
- Required: `_index.md`

**Global:**
- `docs/wiki/_index.md` — Complete catalog of topics
- `docs/wiki/_todo.md` — Wiki-wide ideas and tasks

## Workflow: Adding New Knowledge

1. **Decide location:**
   - New topic? → Use `/new-topic` skill to create `topics/topic-name/`
   - Addition to existing? → Add file to existing topic

2. **Create file:**
   - Use `/new-page` skill to create file from the page template
   - Fill in: title, type, tags, sources, updated date
   - Leave `related:` empty initially

3. **Check stable flag (if editing existing file):**
   - If file has `stable: true`: ask for approval before proceeding
   - If approved: change to `stable: false` before making changes

4. **Write content:**
   - Clear summary first
   - Use headers to organize sections
   - Link to existing knowledge throughout text
   - Reference sources in content
   - Extract substantial sections into separate files with links

5. **Finalize and verify connections:**
   - Add to `related:` field in new file
   - Update `related:` in connected files (bidirectional)
   - Update topic's `_index.md`, and `docs/wiki/_index.md` if new topic
   - Run `/audit <topic>` to verify links, frontmatter and connections

## Skills Available in This Mode

Skills are located in `.claude/skills/`. Before starting work, read [_index.md](../.claude/skills/_index.md) there to understand what skills are available.

## Quality Standards

Before committing, verify wiki-specific standards:
- All links are valid (file exists at path)
- Frontmatter is complete and correct
- Sources are cited
- Related links are bidirectional
- No orphan pages (all pages linked from index or topic)
- No duplicate content (single source of truth)
- Data is consistent across all related documents (see [Cross-Source Consistency](#cross-source-consistency))

See [Writing Rules](COMMON.md#writing-rules) in COMMON.md for file naming and commit message standards.

## Communication Style

See [Communication Rules](COMMON.md#communication-rules) in COMMON.md for general style rules (language, conciseness, no emojis).

**Wiki-specific style:**
- Active voice preferred — "The system does X" not "X is done by the system"
- Avoid "this file" — don't say "this file contains", just present the content
- Avoid back-references — don't use "as mentioned above" or "in the previous section" — content should stand alone

## When to Switch Modes

**Only switch modes if the user explicitly asks you to.**

If user requests switch to **Framework Mode**:
1. Confirm the switch
2. Read [FRAMEWORK-MODE.md](FRAMEWORK-MODE.md)
3. Follow Framework Mode rules for the task

Otherwise, stay in Documentation Mode.

---

## Navigation

- [COMMON.md](COMMON.md) — Core rules for all modes
- [FRAMEWORK-MODE.md](FRAMEWORK-MODE.md) — Rules for Framework Mode
- [templates/_index.md](templates/_index.md) — File templates
- [docs/wiki/_index.md](../docs/wiki/_index.md) — All topics catalog
- [docs/wiki/_todo.md](../docs/wiki/_todo.md) — Open tasks
- [.claude/skills/_index.md](../.claude/skills/_index.md) — All skills
