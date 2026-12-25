#!/usr/bin/env bash
# Install dogvoice into ~/.claude. Asks before overwriting anything.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${CLAUDE_HOME:-$HOME/.claude}"

copy() {
  if [ -e "$2" ]; then
    read -r -p "  $3 exists. Overwrite? [y/N] " a
    [[ "$a" =~ ^[Yy]$ ]] || { echo "  skipped $3"; return; }
  fi
  mkdir -p "$(dirname "$2")"
  cp -R "$1" "$2"
  echo "  installed $3"
}

echo "agents -> $DEST/agents/"
for f in "$SRC"/agents/*.md; do copy "$f" "$DEST/agents/$(basename "$f")" "$(basename "$f")"; done

echo "skills -> $DEST/skills/"
mkdir -p "$DEST/skills/voice-panel" "$DEST/skills/my-voice/references"
copy "$SRC/skills/voice-panel/SKILL.md" "$DEST/skills/voice-panel/SKILL.md" "voice-panel"
copy "$SRC/skills/voice-panel/scripts" "$DEST/skills/voice-panel/scripts" "voice-panel scripts"
copy "$SRC/skills/my-voice/SKILL.md" "$DEST/skills/my-voice/SKILL.md" "my-voice"
for f in "$SRC"/skills/my-voice/references/*.TEMPLATE.md; do copy "$f" "$DEST/skills/my-voice/references/$(basename "$f")" "$(basename "$f")"; done

echo
echo "two skills by other people, both MIT, fetched from their own repos:"
if [ -d "$DEST/skills/unslop-text" ]; then
  echo "  unslop-text already installed"
else
  TMP="$(mktemp -d)"
  git clone -q --depth 1 https://github.com/JCarterJohnson/vibecoded-design-tells "$TMP/src"
  cp -R "$TMP/src/unslop-ai-text/skill" "$DEST/skills/unslop-text"
  echo "  installed unslop-text (Carter Johnson)"
fi
if [ -d "$DEST/skills/avoid-ai-writing" ]; then
  echo "  avoid-ai-writing already installed"
else
  echo "  avoid-ai-writing is missing, get it from https://github.com/conorbronsdon/avoid-ai-writing"
fi

REF="$DEST/skills/my-voice/references"
if [ ! -f "$REF/voice-profile.md" ] || [ ! -f "$REF/samples.md" ]; then
  echo
  echo "next: copy the two templates in $REF, drop .TEMPLATE from the names, and fill them in"
fi
echo "then restart Claude Code, it only loads skills and agents at startup"
