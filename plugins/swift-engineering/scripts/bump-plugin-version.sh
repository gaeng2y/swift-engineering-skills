#!/bin/bash
set -euo pipefail

# Find the plugin.json files
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_FILE="$SCRIPT_DIR/../.claude-plugin/plugin.json"
CODEX_PLUGIN_FILE="$SCRIPT_DIR/../.codex-plugin/plugin.json"

BUMP_TYPE=${1:-patch}  # patch, minor, major

# Get current version
CURRENT_VERSION=$(jq -r '.version' "$PLUGIN_FILE")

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
    echo "Usage: $0 [patch|minor|major]" >&2
    exit 1
    ;;
esac

NEW_VERSION="$MAJOR.$MINOR.$PATCH"

# Update plugin manifests
for FILE in "$PLUGIN_FILE" "$CODEX_PLUGIN_FILE"; do
  jq --arg version "$NEW_VERSION" '.version = $version' "$FILE" > "$FILE.tmp"
  mv "$FILE.tmp" "$FILE"
done

# Update Claude Code marketplace
MARKETPLACE_FILE="$SCRIPT_DIR/../../../.claude-plugin/marketplace.json"
jq --arg version "$NEW_VERSION" '(.plugins[] | select(.name == "swift-engineering").version) = $version' "$MARKETPLACE_FILE" > "$MARKETPLACE_FILE.tmp"
mv "$MARKETPLACE_FILE.tmp" "$MARKETPLACE_FILE"

# Update plugin README with new version
PLUGIN_README="$SCRIPT_DIR/../README.md"

if [ -f "$PLUGIN_README" ]; then
  sed -i.bak -E "s/\*\*Version:\*\* [0-9]+\.[0-9]+\.[0-9]+/**Version:** ${NEW_VERSION}/g" "$PLUGIN_README"
  rm -f "$PLUGIN_README.bak"
  echo "Updated plugin README to version $NEW_VERSION"
fi

echo "Bumped version from $CURRENT_VERSION to $NEW_VERSION"
exit 0
