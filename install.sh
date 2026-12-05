#!/usr/bin/env bash
# Link one repository skill into Claude Code's personal skills directory.
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
if [[ $# -ne 1 ]]; then
  printf 'Usage: bash install.sh <skill-name>\nAvailable skills:\n' >&2
  for item in "$root"/skills/*/SKILL.md; do
    [[ -f "$item" ]] || continue
    basename "$(dirname "$item")" >&2
  done
  exit 2
fi
name=$1
if [[ ! "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  printf 'Invalid skill name: %s\n' "$name" >&2
  exit 2
fi
src="$root/skills/$name"
if [[ ! -f "$src/SKILL.md" ]]; then
  printf 'Skill not found: %s\n' "$name" >&2
  exit 1
fi
dest_dir="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
mkdir -p "$dest_dir"
dest="$dest_dir/$name"
if [[ -L "$dest" ]] && [[ "$(readlink "$dest")" == "$src" ]]; then
  printf 'Already linked: %s -> %s\n' "$dest" "$src"
  exit 0
fi
if [[ -e "$dest" || -L "$dest" ]]; then
  printf 'Not overwriting existing file, folder, or link: %s\nInspect and move it yourself if you wish to replace it.\n' "$dest" >&2
  exit 1
fi
ln -s "$src" "$dest"
printf 'Installed: %s -> %s\nIn Claude Code, use /%s\n' "$dest" "$src" "$name"
