---
name: consistency-check
type: documentation
description: Check information consistency within a topic or folder, find and discuss semantic mismatches
---

# Consistency Check Skill

## Purpose
Verify that information is consistent across all files within a topic, sub-topic, or folder. Identify semantic mismatches, conflicting definitions, outdated information, and violations of the "single source of truth" principle.

## Usage
```
/consistency-check topic-name               # Check the topic and all sub-folders
/consistency-check topic-name/sub-topic     # Check only that sub-folder
```

## How It Works

### Step 1: Scan and Parse
- Recursively read all `.md` files in `docs/wiki/topics/<argument>`
- Parse frontmatter (title, type, tags, related, etc.)
- Extract content and identify key entities, definitions, relationships

### Step 2: Analyze for Inconsistencies
Search for:
- **Definition conflicts** — same entity defined differently in different files
- **Outdated information** — file marked stable vs. references to it in active files
- **Field mismatches** — entity structure differs (e.g., different status values)
- **Broken relationships** — `related:` links to non-existent files
- **Redundant content** — same information repeated (violates single source of truth)
- **Semantic drift** — descriptions of same concept that contradict
- **Stale references** — features mentioned in one file but missing from related file

### Step 3: Report Findings
Output findings grouped by severity:
- **CRITICAL** — Broken links, missing entities
- **CONFLICT** — Semantic mismatches, contradicting definitions
- **STALE** — Outdated information, forgotten mentions
- **REDUNDANT** — Duplicate information across files

Each finding includes:
- File paths involved
- Nature of inconsistency
- What was found vs. what was expected
- Recommendation for resolution

### Step 4: Discussion and Fix
- Review each finding with user step by step
- User decides what to do (consolidate, update, delete, clarify)
- When user says to fix: make the change immediately
- Continue to next finding after fix is applied

## Result
1. **Initial report** — Structured list of all inconsistencies
2. **Interactive discussion** — Step through each issue
3. **Applied fixes** — Changes made as user approves them
4. **Final state** — Wiki follows single source of truth principle

## Example Output
```
CONFLICT: Order status values differ
  Files:
    - shop/entities/order.md: "pending, processing, completed, cancelled"
    - shop/features/orders.md: "pending, processing, completed, failed"
  Source of truth: shop/entities/order.md (entity definition)

REDUNDANT: Subscription description appears in 2 places
  Files:
    - shop/features/subscription.md
    - shop/entities/subscription.md
  Action: keep in entities/subscription.md, link from the feature page
```

## Principles
- **Single source of truth** — each fact exists in one authoritative place
- **Related links are bidirectional** — if A mentions B, B should mention A
- **Entity definitions are authoritative** — entity files are truth source
- **Stable files are immutable** — only update if stale, then mark as not-stable
- **Active files can be stale** — files being actively worked on may temporarily conflict; resolve in discussion

## Notes
- Useful after major feature development to consolidate scattered knowledge
- Run before marking files as `stable: true`
- Helps maintain referential integrity of knowledge graph
- One-way tool: reports findings, then fixes as user directs
