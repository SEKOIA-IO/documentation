#!/usr/bin/env bash
# GitBook does not follow symlinks: replace them with real copies.
# Each copy is recorded in migration/materialized.tsv (copy -> source) so that
# sync_from_branch.sh can port later changes made on main into it.
# Usage: scripts/materialize_symlinks.sh docs [excluded_dir ...]
set -euo pipefail
ROOT="${1:-docs}"; shift || true
TOP="$(git rev-parse --show-toplevel)"
mkdir -p migration
find "$ROOT" -type l | sort | while read -r link; do
  for ex in "$@"; do [[ "$link" == "$ROOT/$ex/"* ]] && continue 2; done
  target="$(readlink -f "$link")"
  echo "copy: $link  <-  $target"
  rm "$link"
  printf '%s\t%s\n' "$link" "${target#"$TOP"/}" >> migration/materialized.tsv
  cp -RL "$target" "$link"   # -L: also follows nested symlinks
done
