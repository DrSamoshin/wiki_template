#!/bin/bash

# Create a script directory with script file and README from rules/templates
# Usage: bash .claude/skills/new-script/create-script.sh script-name [bash|python] ["One-line description"]

set -euo pipefail

SCRIPT_NAME="${1:-}"
LANGUAGE="${2:-bash}"
DESCRIPTION="${3:-Brief description of what this script does}"
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
TEMPLATES="$ROOT/rules/templates"

if [ -z "$SCRIPT_NAME" ]; then
  echo "Usage: bash .claude/skills/new-script/create-script.sh script-name [bash|python] [\"description\"]"
  exit 1
fi

if ! [[ "$SCRIPT_NAME" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  echo "Error: script name must be kebab-case: $SCRIPT_NAME"
  exit 1
fi

case "$LANGUAGE" in
  bash) TEMPLATE="$TEMPLATES/script.sh"; FILE="script.sh" ;;
  python) TEMPLATE="$TEMPLATES/script.py"; FILE="script.py" ;;
  *) echo "Error: language must be 'bash' or 'python', got: $LANGUAGE"; exit 1 ;;
esac

SCRIPT_DIR="$ROOT/scripts/$SCRIPT_NAME"

if [ -d "$SCRIPT_DIR" ]; then
  echo "Error: script directory already exists: scripts/$SCRIPT_NAME"
  exit 1
fi

# Escape sed replacement specials in free-text description
DESC_ESCAPED=$(printf '%s' "$DESCRIPTION" | sed -e 's/[&|\\]/\\&/g')

render() {
  sed -e "s|{{name}}|$SCRIPT_NAME|g" -e "s|{{description}}|$DESC_ESCAPED|g" "$1"
}

mkdir -p "$SCRIPT_DIR"
render "$TEMPLATE" > "$SCRIPT_DIR/$FILE"
chmod +x "$SCRIPT_DIR/$FILE"
render "$TEMPLATES/script-readme.md" > "$SCRIPT_DIR/README.md"

echo "Created: scripts/$SCRIPT_NAME/$FILE"
echo "Created: scripts/$SCRIPT_NAME/README.md"
