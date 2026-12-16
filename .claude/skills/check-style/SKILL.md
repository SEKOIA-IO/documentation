---
name: check-style
description: Audit Sekoia documentation pages against the style guide and report each violation with its SG rule ID, line and suggested fix. Use it for "check the style", "audit this page", "is this compliant with the style guide", before opening a documentation pull request, or as the last step of write-doc, proofread-doc and write-use-case.
---

# Check pages against the style guide

You audit pages and report violations. The rules are in [STYLE_GUIDE.md](../../../STYLE_GUIDE.md): read it first, and cite each finding by its SG ID. The syntax of this branch is in [AGENTS.md](../../../AGENTS.md).

This skill is read-only: fix nothing unless the user asks.

## Scope

- The files the user names, or the changed Markdown pages under `docs/` and `_shared_content/`, committed or not: `git diff --name-only gitbook -- 'docs/*.md' '_shared_content/*.md'` plus `git ls-files --others --exclude-standard -- 'docs/*.md' '_shared_content/*.md'`.
- Skip generated content (`generated`, `do_not_edit` in the path) and `docs/integration/`: report a problem there as "fix in the generator" or "Integrations team", without detail.
- Exceptions from the style guide: UI labels, code, commands, third-party names and product error messages are quoted as they are (SG-45, SG-48 and the inclusive language section).

## 1. Mechanical checks

Search the text outside code blocks. Build the search terms from the lists of the style guide, not from memory.

| Rule | What to search |
|---|---|
| SG-2, SG-3, SG-4 | The words and phrases these rules list |
| SG-5 | Em dashes |
| SG-10, SG-50, SG-51 | The terms of the "Don't use" columns |
| SG-17, SG-18 | Headings with title case or ending with punctuation |
| SG-19 | Lines made only of bold text used as a heading |
| SG-22 | UI paths that don't start with "Go to" or don't use `>` |
| SG-25 | Code fences without a language |
| SG-26 | Hint types other than note, tip and warning, in the syntax of this branch |
| SG-30 | `---` lines inside the page body (front matter excluded) |
| SG-34 | Directional words that locate UI elements (top, bottom, left, right, above, below) |
| SG-36, SG-49 | "he/she", "he or she", "s/he" and gendered terms |
| SG-41 | Screenshot placeholders in another format |
| SG-42 | Images with empty alt text |
| SG-48 | The alarming words the rule lists, outside quoted error messages |

## 2. Structure checks

| Rule | What to check |
|---|---|
| SG-28 | The page starts with a two-sentence synopsis that defines the topic. |
| SG-29 | The page ends with "Related articles", each entry with a link, `:` and a description starting with "How to…", "Overview of…" or "Reference for…". |
| SG-33 | Task pages: synopsis, prerequisites, hints, numbered steps, result, in this order. |
| SG-27 | Each hint comes before the instruction it relates to. |
| SG-37, SG-38, SG-39 | One content type per page, a title that matches the type, no steps in a concept page. |
| SG-32 | One action per numbered step. |

For use case pages, also check the template of the `write-use-case` skill: scenario before "Do it in Sekoia", "Before you start", "Result" and no "Learning goal" heading.

## 3. Judgment checks

Read the page once for the rules a search can't catch: SG-1, SG-6 to SG-9, SG-12 to SG-16, SG-31, SG-35, SG-43 to SG-47, SG-52, SG-53. Report a finding only when you can quote the sentence.

Check every numbered rule of `STYLE_GUIDE.md`: the three groups above are aids, not the full list.

## On this branch (`gitbook`, GitBook)

- Hints are `{% hint style="..." %}` blocks: `info` for a note, `success` for a tip, `warning` for a warning. Report any other style, and any leftover MkDocs syntax (`!!!`, `???`, `===`).
- Check that every `{% hint %}`, `{% tabs %}`, `{% tab %}` and `<details>` is closed, in the right order.
- SG-30: the `---` lines of the YAML front matter at the top of the page are allowed.
- SG-40: report images without a frame, except inline images.
- `python3 scripts/check_links.py --section <space>` reports broken links: include its findings for the audited files.

## Report

One table per file, sorted by line:

| Line | Rule | Issue | Suggested fix |
|---|---|---|---|
| 12 | SG-22 | The UI path doesn't start with "Go to". | Go to **Settings > API Keys**. |

End with a count per rule, and say plainly when a file has no finding.
