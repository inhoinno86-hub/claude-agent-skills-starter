#!/usr/bin/env bash
# claude-agent-skills-starter installer (free skills: commit-message, bug-report)
# Copies SKILLS/* into the target skills directory (default: ~/.claude/skills).
# Existing differing files are backed up as <file>.bak. Identical files are skipped.
set -euo pipefail

DRY_RUN=0
TARGET="${HOME}/.claude/skills"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="${SCRIPT_DIR}/SKILLS"

usage() {
  echo "Usage: $0 [--dry-run] [--target DIR | DIR]"
  echo "  --dry-run    print planned actions without changing anything"
  echo "  --target DIR install into DIR (default: ~/.claude/skills)"
}

while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY_RUN=1; shift ;;
    --target) TARGET="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) TARGET="$1"; shift ;;
  esac
done

if [ ! -d "$SRC" ]; then
  echo "error: SKILLS directory not found next to install.sh: $SRC" >&2
  exit 1
fi

echo "source: $SRC"
echo "target: $TARGET"
[ "$DRY_RUN" -eq 1 ] && echo "mode: dry-run (no changes)"

installed=0; updated=0; unchanged=0; backed_up=0

while IFS= read -r -d '' src_file; do
  rel="${src_file#"$SRC"/}"
  dest="${TARGET}/${rel}"
  if [ -f "$dest" ] && cmp -s "$src_file" "$dest"; then
    echo "unchanged: $rel"
    unchanged=$((unchanged + 1))
    continue
  fi
  if [ -f "$dest" ]; then
    backup="${dest}.bak"
    n=1
    while [ -e "$backup" ]; do backup="${dest}.bak.${n}"; n=$((n + 1)); done
    echo "backup:    $rel -> ${backup#"$TARGET"/}"
    [ "$DRY_RUN" -eq 0 ] && cp -a "$dest" "$backup"
    backed_up=$((backed_up + 1))
    echo "update:    $rel"
    updated=$((updated + 1))
  else
    echo "install:   $rel"
    installed=$((installed + 1))
  fi
  if [ "$DRY_RUN" -eq 0 ]; then
    mkdir -p "$(dirname "$dest")"
    cp -a "$src_file" "$dest"
  fi
done < <(find "$SRC" -type f ! -name '*.bak' ! -name '*.bak.*' -print0 | sort -z)

echo "summary: installed=$installed updated=$updated unchanged=$unchanged backed_up=$backed_up"
