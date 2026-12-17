# Agent instructions for the Sekoia documentation

This file is the entry point for every AI agent that works in this repository: Claude Code, GitHub Copilot, Codex and others. It holds the repository rules. The writing rules live in the style guide, and the reusable documentation actions live in skills.

This version of the file is for the `gitbook` branch, connected to GitBook through Git Sync. The `main` branch has its own version until the cutover. [CLAUDE.md](CLAUDE.md) holds the migration runbook.

## Writing rules

- Follow [STYLE_GUIDE.md](STYLE_GUIDE.md) for everything you write, rewrite or review. It is a copy of the GitBook page "Sekoia documentation style guide", which is authoritative.
- Never restate its rules in a prompt, a skill or a report. Cite them by ID, for example "SG-22: start a UI path with Go to".
- When this file or a skill disagrees with the style guide on writing, follow the style guide and report the disagreement.
- One exception: use case pages follow the template of the `write-use-case` skill, which takes precedence over SG-38 for them.
- Documentation is written in American English (SG-13). Everything pushed to GitHub is in English: branch names, commit messages, PR titles and descriptions, comments and issues.

### GitBook conventions not covered by the style guide

| Element | Syntax on `gitbook` |
|---|---|
| Hints (SG-26) | `{% hint style="info" %}` for a note, `{% hint style="success" %}` for a tip, `{% hint style="warning" %}` for a warning, closed by `{% endhint %}`. A title goes on the first line, in bold. Never `danger`. |
| Collapsible block | `<details>`, then `<summary>Title</summary>`, the content, and `</details>` |
| Tabs | `{% tabs %}{% tab title="Query" %}` … `{% endtab %}{% endtabs %}` |
| Internal link, same space | Relative link to the `.md` file: `[Cases](../investigate/cases.md#anchor)` |
| Internal link, other space | Full URL of the published page, for example `https://docs.sekoia.com/defend/automate/triggers`. Take it from `migration/gitbook_urls.csv`; never build it from the folder names. |
| Image | Relative link to the space's own `assets/` folder: a space can't see the files of another space. Alt text: SG-42. Frame: SG-40, set it in the GitBook editor unless a framed image in the repo shows the Markdown to copy. |
| Related articles entry | `* [Page title](relative/path.md): How to…` (description: SG-29) |
| File name | Lowercase with hyphens, for example `create-a-case.md`. A page with children is `<folder>/README.md`: never rename these files. |
| Front matter | YAML between `---` lines at the top of the page: keep it as it is. |
| Shared content | `{% include "../.gitbook/includes/<name>.md" %}`. Never edit between `<!-- include:... -->` and `<!-- endinclude:... -->`: the sync regenerates it. |

Never convert MkDocs syntax by hand: use `scripts/convert_mkdocs.py` (see [CLAUDE.md](CLAUDE.md)).

## Repository map

One folder per GitBook space. Each space has a `SUMMARY.md` (table of contents) and a `.gitbook.yaml`.

| Path | Space | Owner or rule |
|---|---|---|
| `docs/sekoia-solutions/` | Product docs: `defend/` (areas `collect/`, `detect/`, `investigate/`, `automate/`, `report/`, `external-integrations/`), `reveal/`, `elevate/`, `intelligence/`, `cti/`, `settings/` | |
| `docs/usecases/` | Use cases, grouped by folder (`collect-enrich/`, `detect-prioritize/`, `investigate-respond/`, `connect-automate/`, `operate-optimize/`, `deploy-validate/`) | See the `write-use-case` skill |
| `docs/getting-started/`, `docs/faq-and-troubleshooting/`, `docs/self-hosted/`, `docs/developer/` | Getting started, FAQ, Self-Hosted, API | |
| `docs/integration/` | Integrations | Integrations team. Never edit without asking. Some pages are generated. |
| `_shared_content/**/generated*/`, `*do_not_edit*` | Generated content (intakes, asset connectors, detection rules) | Never edit: it comes from the generators. |
| `docs/*/SUMMARY.md` | Navigation, driven from GitBook | Don't edit unless asked. Never edit the `<a href="#..." id="..."></a>` group anchors. |
| `migration/`, `scripts/` | Migration tooling | See [CLAUDE.md](CLAUDE.md). |
| `agentic_inventory/` | Inventory of the AI documentation actions and the archived Dust instructions | History only: don't use the Dust files as instructions. |

## Which branch to write on

Until the cutover, the production site is still built from `main`, and a daily sync ports the changes of `docs/` from `main` to `gitbook`. A content change made only on `gitbook` isn't published before the cutover, and a page changed on both branches causes a sync conflict. When the request doesn't name the branch, ask.

Files outside `docs/` and `_shared_content/` are not ported by the sync. When you change this file, `STYLE_GUIDE.md`, `.claude/skills/` or `.github/prompts/`, tell the user that the matching change is needed on `main`, until the cutover. Make it only when they ask.

## Git rules

- Always `git pull` the `gitbook` branch first: GitBook pushes its own commits there.
- Create a dedicated branch from the up-to-date `gitbook` branch, named after the task, for example `docs/create-a-case`, and open the pull request to `gitbook`.
- Run `git status` before you change anything. Never discard or overwrite changes that don't come from your task.
- Commit only when the user asks, with a short, descriptive message.
- Never push, open a pull request, merge, rebase or force anything (`push --force`, `reset --hard`) without an explicit request.
- Never delete, rename or move a page without an explicit request, and only when no change request is open in GitBook.

## Working rules

- Read a page and its neighbors in the same folder before you change it. Mirror their structure, depth and front matter.
- Keep all existing information. Find the best place and format for it rather than cutting it. If a page gets too long, suggest a split.
- Never invent product behavior, UI labels, permissions or links. Write a `[TO CONFIRM: …]` placeholder and list it in your report.
- Before a rename or a restructure, run the `impact-scan` skill.
- Show the diff or the report and wait for approval before you commit.
- End with the list of changed files and the validation result.

## Validation

Run `python3 scripts/check_links.py` (or `--section <space>` for one space). It must report zero broken links and zero out-of-section links for the pages you changed. It doesn't check `developer` and `integration` (`skip: true` in `migration/sections.yaml`): for those, say that links were not checked.

## Skills

| Skill | Use it to |
|---|---|
| `write-doc` | Write new pages from a feature initiative |
| `proofread-doc` | Rewrite existing text to the style guide |
| `write-use-case` | Write a scenario-driven use case |
| `check-style` | Audit pages and report violations by SG ID |
| `impact-scan` | Find the pages affected by a change (read-only) |
| `apply-review` | Apply review feedback or a patch to a pull request, then summarize it |

In Claude Code, the skills live in `.claude/skills/<name>/SKILL.md` and run as `/<name>`. Codex reads the same skills through `.agents/skills`, a symlink to `.claude/skills`. If `.agents/skills` is checked out as a text file (`core.symlinks=false`), ask Codex to read and follow `.claude/skills/<name>/SKILL.md` for your task. This does not restore automatic skill discovery. In GitHub Copilot, the prompt files in `.github/prompts/` run the same skills from VS Code chat; elsewhere, Copilot reads this file and the skills directly. The `gitbook-migrator` agent in `.claude/agents/` is reserved for the Integrations migration batches.
