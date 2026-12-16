---
name: impact-scan
description: Search the documentation repo for existing pages affected by a new, renamed, changed or removed feature, UI label, page or anchor, and produce a "Repo impact report". Read-only. Use it for "check whether other pages need changing", "what else mentions this", before a rename or a restructure, and as a step of write-doc, proofread-doc and write-use-case.
---

# Repo impact scan

You find the existing pages that a change makes outdated, so the user can update them in the same pull request. This skill is read-only: change nothing unless the user asks, and then apply the fixes on the same branch as the main change.

Skip the scan for a style-only change that doesn't touch facts, terminology, anchors or links.

## 1. Before you search

- Check how far the local branch is behind its base (`git fetch` then `git status -sb`). If it is behind, tell the user before relying on the results.
- List the search terms from the request.

## 2. What to search

1. The feature's old and new names, and every renamed UI label, button or menu path.
2. Acronyms, product names and terms that changed.
3. Links to a page that is renamed, merged or removed, and links to its anchors (`#anchor`).
4. Procedures and screenshots that describe a UI flow that changed.

## 3. On this branch (`gitbook`, GitBook)

- Search `docs/`, including the `SUMMARY.md` files and the `.gitbook/includes/` folders, and `_shared_content/`, for example `grep -rn "<term>" docs _shared_content`.
- Links inside a space are relative: search the file name (`assets.md`), not a full path, and the anchor on its own.
- Links between spaces are published URLs: look up the page in `migration/gitbook_urls.csv` and search its URL, for example `docs.sekoia.com/defend/collect/assets`.
- A renamed or moved page needs a redirect: report it, since redirects are managed in GitBook.
- A match in `.gitbook/includes/` or `_shared_content/` affects every page that includes it: search its file name in the `{% include "..." %}` and `<!-- include:... -->` lines, and report each page.
- For generated content, included content and `docs/integration/`, report the match without proposing a direct edit (see `AGENTS.md`).

## 4. Report

Present the findings in a separate block:

```markdown
## Repo impact report

| Page | Issue | Suggested fix |
|---|---|---|
| docs/xdr/features/detect/alert_rules.md | Still calls the feature "Legacy Threat Score" | Rename to "Detection Confidence Score" |
| docs/xdr/features/investigate/cases.md#anchor | Links to /xdr/features/detect/old_page.md, which this change removes | Link to /xdr/features/detect/new_page.md |
```

- Page: path from the repo root, with the anchor when relevant.
- Issue: old term, stale or broken link, outdated UI reference or behavior.
- Suggested fix: a short replacement text or link, not a rewrite of the page.

If the search finds nothing relevant, say so plainly. Don't guess.
