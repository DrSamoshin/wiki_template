#!/bin/bash

# Create a skill directory with SKILL.md from rules/templates/skill.md
# Usage: bash .claude/skills/new-skill/create-skill.sh skill-name "One-line description"

set -euo pipefail

SKILL_NAME="${1:-}"
DESCRIPTION="${2:-One-line description of what it does}"
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"

if [ -z "$SKILL_NAME" ]; then
  echo "Usage: bash .claude/skills/new-skill/create-skill.sh skill-name \"One-line description\""
  exit 1
fi

if ! [[ "$SKILL_NAME" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  echo "Error: skill name must be kebab-case: $SKILL_NAME"
  exit 1
fi

SKILL_DIR="$ROOT/.claude/skills/$SKILL_NAME"

if [ -d "$SKILL_DIR" ]; then
  echo "Error: skill directory already exists: .claude/skills/$SKILL_NAME"
  exit 1
fi

# Escape sed replacement specials in free-text description
DESC_ESCAPED=$(printf '%s' "$DESCRIPTION" | sed -e 's/[&|\\]/\\&/g')

mkdir -p "$SKILL_DIR"
sed -e "s|{{name}}|$SKILL_NAME|g" \
    -e "s|{{title}}|$SKILL_NAME|g" \
    -e "s|{{description}}|$DESC_ESCAPED|g" \
    "$ROOT/rules/templates/skill.md" > "$SKILL_DIR/SKILL.md"

echo "Created: .claude/skills/$SKILL_NAME/SKILL.md"
