# Agent instructions for the Sekoia documentation

This file is the entry point for every AI agent that works in this repository: Claude Code, GitHub Copilot, Codex and others. It holds the repository rules. The writing rules live in the style guide, and the reusable documentation actions live in skills.

This version of the file is for the `main` branch, which builds the current MkDocs site. The `gitbook` branch has its own version.

## Writing rules

- Follow [STYLE_GUIDE.md](STYLE_GUIDE.md) for everything you write, rewrite or review. It is a copy of the GitBook page "Sekoia documentation style guide", which is authoritative.
- Never restate its rules in a prompt, a skill or a report. Cite them by ID, for example "SG-22: start a UI path with Go to".
- When this file or a skill disagrees with the style guide on writing, follow the style guide and report the disagreement.
- One exception: use case pages follow the template of the `write-use-case` skill, which takes precedence over SG-38 for them.
- Documentation is written in American English (SG-13). Everything pushed to GitHub is in English: branch names, commit messages, PR titles and descriptions, comments and issues.

### MkDocs conventions not covered by the style guide

The style guide targets GitBook. Until the cutover, write MkDocs syntax on this branch:

| Element | Syntax on `main` |
|---|---|
| Hints (SG-26) | `!!! note "Title"`, `!!! tip "Title"`, `!!! warning "Title"`, with the content indented by 4 spaces. Never `danger`. |
| Collapsible block | `??? example "Title"`, with the content indented by 4 spaces |
| Tabs | `=== "Query"`, with the content indented by 4 spaces |
| Internal link | Absolute from `docs/`, with the `.md` extension: `[Cases](/xdr/features/investigate/cases.md#anchor)`. Never a `https://docs.sekoia.com/...` URL for a page of this repo: `mkdocs build --strict` can't check it. Exception: the API reference, rendered client-side, uses full URLs. |
| Image | Absolute from `docs/`: `![Alt text](/assets/operation_center/....png)`. Alt text: SG-42. |
| Related articles entry | `- [Page title](/path/to/page.md): How to…` (description: SG-29) |
| File name | Lowercase `snake_case.md` derived from the title, for example `create_a_case.md`. Keep the name of an existing file. |
| Shared content | `{!_shared_content/path/file.md!}` includes a shared file. |

## Repository map

| Path | Content | Owner or rule |
|---|---|---|
| `docs/xdr/features/<area>/` | Defend features. Areas: `collect/`, `detect/`, `investigate/`, `automate/`, `report/`, `integrations/` | |
| `docs/xdr/features/modules/` | Elevate, Reveal and AI agents | |
| `docs/cti/features/` | CTI (Cyber Threat Intelligence) | |
| `docs/xdr/usecases/` | Use cases | See the `write-use-case` skill |
| `docs/getting_started/`, `docs/self_hosted/`, `docs/xdr/FAQ/`, `docs/developer/` | Getting started, Self-Hosted, FAQ, developer and API docs | |
| `docs/integration/`, `_shared_content/integration/` | Integrations | Integrations team. Never edit without asking. |
| `_shared_content/**/generated*/`, `*do_not_edit*` | Generated content (intakes, asset connectors, detection rules) | Never edit: it comes from the generators. |
| `mkdocs.yml` | Navigation | Every new page needs a nav entry. Check it yourself: the strict build ignores pages missing from the nav. |
| `agentic_inventory/` | Inventory of the AI documentation actions and the archived Dust instructions | History only: don't use the Dust files as instructions. |

## Migration to GitBook

docs.sekoia.com moves from MkDocs to GitBook. Until the cutover, `main` builds the production site, and a daily workflow (`sync-gitbook.yml`) converts and ports the changes of `docs/` and `_shared_content/` to the `gitbook` branch.

- Write MkDocs syntax on `main`. Never write GitBook syntax here.
- Files outside `docs/` and `_shared_content/` are not ported. When you change this file, `STYLE_GUIDE.md`, `.claude/` or `.github/prompts/`, tell the user that the same change is needed on the `gitbook` branch. Make it only when they ask.

## Git rules

- Start from an up-to-date `main` (`git checkout main && git pull`), then create a dedicated branch named after the task, for example `docs/create-a-case`. Never commit on `main`.
- Run `git status` before you change anything. Never discard or overwrite changes that don't come from your task.
- Commit only when the user asks, with a short, descriptive message.
- Never push, open a pull request, merge, rebase or force anything (`push --force`, `reset --hard`) without an explicit request.
- Never delete, rename or move a page without an explicit request.

## Working rules

- Read a page and its neighbors in the same folder before you change it. Mirror their structure, depth and front matter.
- Keep all existing information. Find the best place and format for it rather than cutting it. If a page gets too long, suggest a split.
- Never invent product behavior, UI labels, permissions or links. Write a `[TO CONFIRM: …]` placeholder and list it in your report.
- Before a rename or a restructure, run the `impact-scan` skill.
- Show the diff or the report and wait for approval before you commit.
- End with the list of changed files and the validation result.

## Validation

Run `uv run mkdocs build --strict` (or `mise run doc:check`) and fix every warning your change introduced. If the build can't run locally, say so.

## Skills

| Skill | Use it to |
|---|---|
| `write-doc` | Write new pages from a feature initiative |
| `proofread-doc` | Rewrite existing text to the style guide |
| `write-use-case` | Write a scenario-driven use case |
| `check-style` | Audit pages and report violations by SG ID |
| `impact-scan` | Find the pages affected by a change (read-only) |
| `apply-review` | Apply review feedback or a patch to a pull request, then summarize it |

In Claude Code, the skills live in `.claude/skills/<name>/SKILL.md` and run as `/<name>`. Codex reads the same skills through `.agents/skills`, a symlink to `.claude/skills`. If your clone has no symlinks (`core.symlinks=false`, the Git for Windows default), point Codex to `.claude/skills` directly. In GitHub Copilot, the prompt files in `.github/prompts/` run the same skills from VS Code chat; elsewhere, Copilot reads this file and the skills directly.
