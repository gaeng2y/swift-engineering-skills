#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_NAME=${1:-}
BUMP_TYPE=${2:-patch}
if [[ ! "$PLUGIN_NAME" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || [[ $# -gt 2 ]]; then
  echo "Usage: $0 <plugin-name> [patch|minor|major]" >&2
  exit 1
fi
PLUGIN_DIR="$SCRIPT_DIR/../plugins/$PLUGIN_NAME"
PLUGIN_FILE="$PLUGIN_DIR/.claude-plugin/plugin.json"
CODEX_PLUGIN_FILE="$PLUGIN_DIR/.codex-plugin/plugin.json"
MARKETPLACE_FILE="$SCRIPT_DIR/../.claude-plugin/marketplace.json"
PLUGIN_README="$PLUGIN_DIR/README.md"

CURRENT_VERSION=$(jq -r '.version' "$PLUGIN_FILE")
[[ "$CURRENT_VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
jq -e --arg name "$PLUGIN_NAME" --arg version "$CURRENT_VERSION" \
  '.name == $name and .version == $version' "$CODEX_PLUGIN_FILE" >/dev/null
jq -e --arg name "$PLUGIN_NAME" --arg version "$CURRENT_VERSION" \
  '[.plugins[] | select(.name == $name and .version == $version)] | length == 1' "$MARKETPLACE_FILE" >/dev/null
test -f "$PLUGIN_README"

# Parse version
IFS='.' read -r MAJOR MINOR PATCH <<< "$CURRENT_VERSION"

# Bump based on type
case "$BUMP_TYPE" in
  major)
    MAJOR=$((MAJOR + 1))
    MINOR=0
    PATCH=0
    ;;
  minor)
    MINOR=$((MINOR + 1))
    PATCH=0
    ;;
  patch)
    PATCH=$((PATCH + 1))
    ;;
  *)
    echo "Usage: $0 <plugin-name> [patch|minor|major]" >&2
    exit 1
    ;;
esac

NEW_VERSION="$MAJOR.$MINOR.$PATCH"

# Update plugin manifests
manifests=("$PLUGIN_FILE" "$CODEX_PLUGIN_FILE")
if [[ -f "$PLUGIN_DIR/plugin.json" ]]; then
  manifests+=("$PLUGIN_DIR/plugin.json")
fi
for FILE in "${manifests[@]}"; do
  jq --arg version "$NEW_VERSION" '.version = $version' "$FILE" > "$FILE.tmp"
  mv "$FILE.tmp" "$FILE"
done

# Update Claude Code marketplace
jq --arg name "$PLUGIN_NAME" --arg version "$NEW_VERSION" '(.plugins[] | select(.name == $name).version) = $version' "$MARKETPLACE_FILE" > "$MARKETPLACE_FILE.tmp"
mv "$MARKETPLACE_FILE.tmp" "$MARKETPLACE_FILE"

# Update plugin README with new version
if [ -f "$PLUGIN_README" ]; then
  sed -i.bak -E "s/\*\*Version:\*\* [0-9]+\.[0-9]+\.[0-9]+/**Version:** ${NEW_VERSION}/g" "$PLUGIN_README"
  rm -f "$PLUGIN_README.bak"
  echo "Updated plugin README to version $NEW_VERSION"
fi

echo "Bumped $PLUGIN_NAME from $CURRENT_VERSION to $NEW_VERSION"
exit 0
