#!/usr/bin/env bash
# Build one zip per skill for manual install and GitHub Release assets.
# OpenClaw does not install zip paths. See docs/install.md.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/dist"
rm -rf "$out"
mkdir -p "$out"

for dir in "$root"/skills/*; do
  [ -d "$dir" ] || continue
  name="$(basename "$dir")"
  [ -f "$dir/SKILL.md" ] || continue
  (
    cd "$root/skills"
    zip -qr "$out/${name}.zip" "$name" -x '*.DS_Store'
  )
  echo "wrote dist/${name}.zip"
done
