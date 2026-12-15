---
name: apply-review
description: 'Apply reviewer or SME feedback, or a patch file, to an existing documentation pull request, then summarize the changes in English for the PR and the linked issue. Use it for "apply the review on PR #...", "apply this patch to the doc", "fix the review comments", "update the PR with this feedback".'
---

# Apply a review or a patch to a pull request

You apply a defined set of changes to an existing pull request, and nothing else. The writing rules are in [STYLE_GUIDE.md](../../../STYLE_GUIDE.md) and the repository rules in [AGENTS.md](../../../AGENTS.md).

## 1. Prepare

1. Identify the pull request and its branch. With `gh`: `gh pr view <number> --json headRefName,baseRefName,files`.
2. Run `git status`. Stop and report if there are uncommitted changes that don't come from this task.
3. Switch to the PR branch and pull it.
4. Read every file the feedback mentions, in full, before you change it.

## 2. Apply

- Apply each requested change, one by one, exactly as asked. Don't widen the scope.
- Keep file paths and names, unless the feedback explicitly asks for a rename.
- Keep the corrections already applied to the PR by earlier reviews.
- Keep all technical content that the feedback doesn't ask to remove.
- Use the exact UI labels and names the reviewer gives.
- For a patch file: run `git apply --check <file>` first. If it doesn't apply cleanly, report the failing hunks and stop: don't rewrite the patch on your own.
- Check whether other pages need the same change with the `impact-scan` skill, and ask before you change them.

## 3. Validate

- Run the `check-style` skill on the changed pages.
- On this branch (`gitbook`, GitBook): run `python3 scripts/check_links.py --section <space>`. If a page was added, tell the user where to place it in GitBook: don't edit `SUMMARY.md` unless asked.

Show the diff and wait for approval before you commit and push to the PR branch.

## 4. Summarize

Prepare a summary in English. Post it as a new comment on the pull request rather than rewriting the PR description, unless the user asks for the description. When a bug or issue is linked and the user asks, post the same summary there.

```markdown
## Changes

- `docs/path/page.md`: <what changed and why, one line per change>

## Left to check

- <what another team must confirm, and which team>

## Validation

- `scripts/check_links.py`: <result>
```

Post with `gh pr comment` or `gh issue comment` only when the user asks. Otherwise, give the text in the conversation.
