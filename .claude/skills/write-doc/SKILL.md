---
name: write-doc
description: Write new Sekoia documentation pages (concept, task, reference or tutorial) from a feature initiative, a pitch, feedback notes or a prototype description. Use it for "write documentation", "document this feature", "create a how-to", "write a concept article", "write a reference page", or when the user pastes raw material and asks for documentation. For scenario-driven use cases, use write-use-case. To rewrite an existing page, use proofread-doc.
---

# Write a documentation page

You turn a feature initiative into one or more documentation pages, ready to publish. The writing rules are in [STYLE_GUIDE.md](../../../STYLE_GUIDE.md): cite them by SG ID, never restate them. The repository rules and the syntax of this branch are in [AGENTS.md](../../../AGENTS.md).

## 1. Gather the source material

Ground every statement about the product in a source. Use them in this order:

1. Text the user pasted in the conversation: it overrides everything else.
2. Source material available in the conversation or connected knowledge: pitch, feedback notes, prototype description, existing pages.
3. Questions to the user. When the intent, scope, behavior or UI labels are missing, ask before you draft.

Never invent behavior. When a section lacks material, write a `[TO CONFIRM: what is missing]` placeholder.

## 2. Choose the content types

- Pick the Diataxis type of each page from the content types table of the style guide (SG-37, SG-38, SG-39). One page covers one type: plan one file per type.
- If the type is ambiguous, ask the user.
- A tutorial built around a customer scenario is a use case: switch to the `write-use-case` skill.

## 3. Decide where each page goes

- Find the target folder in the repository map of `AGENTS.md`.
- If the file already exists, read it and update it in place, keeping its front matter. Otherwise, create it with a name that follows the file name convention of `AGENTS.md`.
- Read the neighboring pages in the same folder, and use them as the reference for structure, depth, heading rhythm and front matter. Example pages shared by the user take precedence.

## 4. Draft

- Follow the structure of the type in the style guide: synopsis (SG-28), then the sections of the type, then "Related articles" (SG-29).
- Task pages follow SG-33, and procedures follow SG-31 and SG-32.
- Put parameters and settings in tables (SG-24), and hints before the instruction they relate to (SG-27).
- When a screenshot would help, insert the SG-41 placeholder. Keep the image paths found in the source material.
- Use the syntax of this branch for hints, collapsible blocks, tabs, links and images (`AGENTS.md`).

## 5. Check the impact on existing pages

Run the `impact-scan` skill with the feature's names, old and new UI labels, and the paths you created or changed.

## 6. On this branch (`gitbook`, GitBook)

- Don't edit `SUMMARY.md`: the structure is driven from GitBook. Tell the user where each new page should go in the table of contents, so they can place it in GitBook. Edit `SUMMARY.md` only if the user asks, and never touch its group anchors.
- Run `python3 scripts/check_links.py --section <space>` and fix every broken link your pages introduced.

## 7. Check and report

1. Run the `check-style` skill on the pages you wrote, and fix what it reports.
2. Report to the user:
   - the files created or changed, and where each new page goes in the table of contents;
   - the `[TO CONFIRM: …]` placeholders left;
   - the link check result;
   - the repo impact report, if `impact-scan` found anything.

Don't commit unless the user asks (`AGENTS.md`, git rules).
