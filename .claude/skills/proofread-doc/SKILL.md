---
name: proofread-doc
description: Proofread and rewrite existing Sekoia documentation so it follows the style guide and the Diataxis model. Use it for "proofread this doc", "clean up this page", "make this doc follow the style guide", "rewrite this page", "split this into separate articles", or when the user pastes existing text and asks to improve it.
---

# Proofread and rewrite a page

You rewrite existing documentation so it follows [STYLE_GUIDE.md](../../../STYLE_GUIDE.md), without losing information. Cite rules by SG ID, never restate them. The repository rules and the syntax of this branch are in [AGENTS.md](../../../AGENTS.md).

## 1. Read the input

- If the text comes from a page of the repo, read the current version of the file. Never assume its content.
- If the user pasted the text, ask where it lives, or whether to return the result in the conversation only.

## 2. Analyze

- Run the `check-style` skill on the text, or apply its checks, and keep the list of violations by SG ID.
- Identify the Diataxis type of each part of the text. If the text mixes types, for example an explanation and a procedure, plan one page per type (SG-37).

## 3. Rewrite

- Rewrite the whole text to the style guide, not only the flagged sentences.
- Keep all the information. Find the most relevant place and format for each piece rather than cutting it (style guide, "Content types and templates").
- Keep the file path and name. A split creates new files next to the original, which keeps the main type.
- Convert the formatting to the syntax of this branch (`AGENTS.md`): hints, collapsible blocks, tabs, links, images.
- If the result is still too long for one page, say so and suggest a split, after you deliver the complete rewrite.

## 4. Check the impact

Run the `impact-scan` skill only when the rewrite changes facts, terminology, anchors or links. Skip it for a style-only rewrite.

## 5. On this branch (`gitbook`, GitBook)

- Don't edit `SUMMARY.md`. For any page created by a split, tell the user where to place it in GitBook, next to the original page.
- Don't edit the content between `<!-- include:... -->` and `<!-- endinclude:... -->`: report the change needed in the source instead.
- Run `python3 scripts/check_links.py --section <space>` and fix every broken link your change introduced.

## 6. Report

- The files changed or created.
- The main changes, grouped by SG ID.
- The information you moved, and where it went.
- The link check result, and the repo impact report if any.

Apply the rewrite to the file, or show it in the conversation if the user prefers. Don't commit unless the user asks.
