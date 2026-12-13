#!/bin/bash

# Create a topic directory with _index.md and _todo.md from rules/templates
# Usage: bash .claude/skills/new-topic/create-topic.sh topic-name

set -euo pipefail

TOPIC_NAME="${1:-}"
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
TEMPLATES="$ROOT/rules/templates"

if [ -z "$TOPIC_NAME" ]; then
  echo "Usage: bash .claude/skills/new-topic/create-topic.sh topic-name"
  exit 1
fi

if ! [[ "$TOPIC_NAME" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  echo "Error: topic name must be kebab-case: $TOPIC_NAME"
  exit 1
fi

TOPIC_DIR="$ROOT/docs/wiki/topics/$TOPIC_NAME"

if [ -d "$TOPIC_DIR" ]; then
  echo "Error: topic directory already exists: docs/wiki/topics/$TOPIC_NAME"
  exit 1
fi

DATE=$(date +%Y-%m-%d)

render() {
  sed -e "s|{{title}}|$TOPIC_NAME|g" -e "s|{{date}}|$DATE|g" -e "s|{{tags}}|$TOPIC_NAME|g" "$1"
}

mkdir -p "$TOPIC_DIR"
render "$TEMPLATES/topic-index.md" > "$TOPIC_DIR/_index.md"
render "$TEMPLATES/topic-todo.md" > "$TOPIC_DIR/_todo.md"

echo "Created: docs/wiki/topics/$TOPIC_NAME/_index.md"
echo "Created: docs/wiki/topics/$TOPIC_NAME/_todo.md"
