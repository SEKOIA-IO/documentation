#!/usr/bin/env bash
# Initial conversion: run ONCE on the branch that will be connected to GitBook.
# Each step makes its own commit, to keep a readable and reversible history.
#
# Usage: scripts/prepare_gitbook_branch.sh
# Variables: DOCS_ROOT (default docs), EXCLUDE (default integration: the other team's scope)
set -euo pipefail
ROOT="${DOCS_ROOT:-docs}"
EXCLUDE="${EXCLUDE:-integration}"
HERE="$(cd "$(dirname "$0")" && pwd)"

git diff --quiet && git diff --cached --quiet || { echo "Working tree not clean. Aborting."; exit 1; }
git tag -f pre-migration

echo "== 1/4 Replacing symlinks with real files (except $EXCLUDE)"
bash "$HERE/materialize_symlinks.sh" "$ROOT" $EXCLUDE
git add -A "$ROOT" migration && git commit -qm "GitBook: replace symlinks" || true
git tag -f gitbook-materialized

echo "== 2/4 Converting MkDocs syntax (except $EXCLUDE)"
EXARGS=(); for e in $EXCLUDE; do EXARGS+=(--exclude "$e"); done
python3 "$HERE/convert_mkdocs.py" "$ROOT" "${EXARGS[@]}" --inline-includes --write
git commit -qam "GitBook: convert MkDocs syntax" || true

echo "== 3/4 Navigation (SUMMARY.md) from mkdocs.yml"
python3 "$HERE/build_summary.py" --docs "$ROOT" --exclude-section Integrations --create-stubs | grep -v '^  +' || true
# redirects: scripts/export_redirects.py, after the section split

echo "== 4/4 Git Sync configuration"
cat > .gitbook.yaml << YAML
root: ./$ROOT/

structure:
  readme: index.md
  summary: SUMMARY.md
YAML
git add -A "$ROOT" .gitbook.yaml migration && git commit -qm "GitBook: SUMMARY.md, section pages, .gitbook.yaml, redirects export" || true

git tag -f gitbook-last-sync
git tag -f gitbook-baseline
git tag -f "sync/main" pre-migration
echo
echo "Done. Review (git log -p pre-migration..HEAD), then push the branch and tags:"
echo "  git push -u origin HEAD && git push -f origin pre-migration gitbook-materialized gitbook-baseline gitbook-last-sync sync/main"
