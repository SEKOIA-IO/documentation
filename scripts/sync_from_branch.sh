#!/usr/bin/env bash
# Syncs the GitBook branch with a source branch, without a Git merge:
# changes from the source are converted THEN applied (see port_changes.py),
# following renames made in GitBook.
#
# Usage:
#   scripts/sync_from_branch.sh main                         # production docs (writers)
#   scripts/sync_from_branch.sh gitbook-migration-tooling    # Integrations team
#   PUSH=1 scripts/sync_from_branch.sh main                  # push at the end
# Variables: GB_BRANCH (default gitbook), DOCS_ROOT (default docs), EXCLUDE (default integration),
#   SKIP (paths never ported; default from main: the Integrations content, which reaches gitbook
#   through the Integrations generators and branch only)
set -euo pipefail
SRC="${1:-main}"; GB="${GB_BRANCH:-gitbook}"; ROOT="${DOCS_ROOT:-docs}"
TAG="gitbook-last-sync"; SYNC_TAG="sync/$SRC"
# Manifests of the pages added (and renamed) by the sync, written by port_changes.py: committed
# with the pages (evaluated at commit time: port_changes.py may create them)
manifests() { for f in migration/ported_pages.tsv migration/renamed_on_port.tsv; do [ -e "$f" ] && echo "$f"; done; }
EXARGS=(); for e in ${EXCLUDE-integration}; do EXARGS+=(--exclude "$e"); done
if [ -z "${SKIP+x}" ]; then
  if [ "$SRC" = main ]; then SKIP="$ROOT/integration _shared_content/integration _shared_content/operations_center/integrations $ROOT/assets/integration"; else SKIP=""; fi
fi
SKARGS=(); for s in $SKIP; do SKARGS+=(--skip "$s"); done

finish() {
  echo "== Refreshing included content from _shared_content"
  python3 scripts/convert_mkdocs.py "$ROOT" --since "$TAG" "${EXARGS[@]}" --inline-includes --write | grep -v '^ ' || true
  git add -A "$ROOT" && git commit -qm "Sync from $SRC: included content" || true

  echo "== Adding new pages to SUMMARY.md"
  python3 scripts/add_to_summary.py --source "origin/$SRC" --docs "$ROOT" || true
  git add -A "$ROOT" && git commit -qm "Sync from $SRC: navigation" || true

  echo "== Pages still missing from SUMMARY.md (to place in GitBook)"
  git diff --name-only --diff-filter=A "$TAG" HEAD -- "$ROOT" | grep '\.md$' | grep -v "^$ROOT/integration/" \
    | python3 -c '
import sys
from pathlib import Path
for f in map(str.strip, sys.stdin):
    if Path(f).name == "SUMMARY.md" or not Path(f).exists():
        continue
    s = next((p / "SUMMARY.md" for p in Path(f).parents if (p / "SUMMARY.md").exists()), None)
    rel = Path(f).relative_to(s.parent).as_posix() if s else f
    if s is None or "](" + rel + ")" not in s.read_text(encoding="utf-8"):
        print("  !", f)
' || true

  git tag -f "$SYNC_TAG" "$(cat .git/port_source_ref)" >/dev/null
  git tag -f "$TAG" >/dev/null
  if [ "${PUSH:-0}" = "1" ]; then
    git push -q origin "$GB" && git push -q -f origin "$SYNC_TAG" "$TAG"; echo "Pushed."
  else
    echo "Review (git log -p origin/$GB..HEAD), then: git push origin $GB && git push -f origin $SYNC_TAG $TAG"
  fi
}

# After resolving conflicts manually: FINISH=1 scripts/sync_from_branch.sh <source>
if [ "${FINISH:-0}" = "1" ]; then
  git add -A "$ROOT" _shared_content $(manifests) && git commit -qm "Sync from $SRC (conflicts resolved)" || true
  finish; exit 0
fi

git diff --quiet && git diff --cached --quiet || { echo "Uncommitted local changes. Aborting."; exit 1; }
git fetch -q origin   # no --force on the other tags: unpushed local tags stay intact
# Sync tags: the remote ones are authoritative (the daily workflow moves them), stale local
# copies would make the sync port again changes already ported
git fetch -q origin "+refs/tags/sync/*:refs/tags/sync/*" "+refs/tags/gitbook-last-sync:refs/tags/gitbook-last-sync"
git checkout -q "$GB"
git pull -q --ff-only origin "$GB"     # commits made by GitBook (renames, edits)

echo "== Porting converted changes from origin/$SRC"
set +e
python3 scripts/port_changes.py --source "origin/$SRC" --docs "$ROOT" "${EXARGS[@]}" ${SKARGS[@]+"${SKARGS[@]}"} --write
status=$?
set -e
[ $status -eq 0 ] || [ $status -eq 2 ] || exit $status
[ -f .git/port_source_ref ] || exit 0

if [ $status -eq 2 ]; then
  echo
  echo 'Conflicts marked <<<<<<< in the "conflict" files above. Resolve them, then:'
  echo "  FINISH=1 scripts/sync_from_branch.sh $SRC"
  exit 2
fi
git add -A "$ROOT" _shared_content $(manifests) && git commit -qm "Sync from $SRC (converted)" || true
finish
