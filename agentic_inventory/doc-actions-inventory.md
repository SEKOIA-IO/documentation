# Inventory of AI documentation actions

Date: 2026-12-15. Versioned on the `main` and `gitbook` branches, together with the archived Dust instructions it analyzes. The decisions taken after this inventory are in section 6.

Goal: version in the SEKOIA-IO/documentation repo the documentation actions that AI agents run locally, so they can be shared and automated, with the GitBook style guide as the single source of the writing rules.

## 1. What was scanned

| Location | Found |
|---|---|
| Repo, `main` (`origin/main`) | No agent configuration at all: no `CLAUDE.md`, `AGENTS.md`, `.claude/`, `.github/prompts/`, `.github/instructions/`, `copilot-instructions.md`. `mkdocs.yml` is here. |
| Repo, `gitbook` (local branch, up to date) | `CLAUDE.md` (MkDocs to GitBook migration runbook), `.claude/agents/gitbook-migrator.md` (Integrations batch converter). No `mkdocs.yml` (removed on 2026-11-30 as part of the migration). |
| Repo, other branches | Same two files on `migrate/integration-batch-2/3/4`; `CLAUDE.md` alone on `feat/gitbook-intake-documentation` and `test/gitbook-intake-preview`. Nothing else. |
| `.vscode/` | Not in the repo (ignored by `.gitignore`). |
| `~/.claude/` | Memory `github-english` (everything pushed to GitHub in English). Personal skill `sekoia-slides-artifact` (slide decks, not documentation). No global `CLAUDE.md`, no personal commands or agents, no `settings.json`. |
| `~/.copilot/`, VS Code user settings | No custom instructions, no prompt files, no Copilot or chat setting. |
| Claude Code sessions (`~/.claude/projects/`) | 9 sessions between 2026-11-10 and 2026-12-15, about 95 user messages. Summary in section 3. |
| Dust (exported files) | `generate-doc` (write and proofread) and `SekoiaUseCaseWriter` (use cases). |
| GitBook | Style guide `Sekoia documentation style guide` (SG-1 to SG-53). It is not in the repo on any branch. |

## 2. Actions table

| Action | What it does | Where it lives today | Source file | Trigger | Automation candidate |
|---|---|---|---|---|---|
| Write a doc page | Creates one or more Diataxis pages (concept, task, reference, tutorial) from an initiative, with placeholders where facts are missing | Dust | `dust-generate-doc.md` (mode B) | Manual: "write documentation", "document this feature" | Yes, as a skill. Not unattended: it needs source material and a human check of product behavior. |
| Proofread or rewrite a page | Rewrites existing text to the style guide, splits mixed Diataxis types, keeps all information | Dust, Claude Code sessions (asset pages restructure, 2026-11-25) | `dust-generate-doc.md` (mode A) | Manual: "proofread", "clean up", "make it follow the style guide" | Yes, as a skill. |
| Write a use case | Scenario-driven tutorial for prospects and new users: scenario, "Do it in Sekoia", steps, outcome | Dust, Claude Code sessions (Use cases PR, 2026-12-08) | `dust-usecase-writer.md` | Manual | Yes, as a skill. |
| Style conformance audit | Checks pages against a checklist: synopsis, "Before you start", "Result", "Related articles", sentence case, no em dash, no `---`, allowed hint types, no "Learning goal", "Go to" before UI paths (SG-22), valid links | Claude Code sessions (2026-12-08 checklist), Dust "final check" | Sessions only | Manual, before a PR | Yes, the best candidate. Half of it is deterministic (banned words, em dashes, hint types, heading case, missing sections) and fits a script run in CI on pull requests. The rest stays a skill that reports violations by SG ID. |
| Repo impact scan | Searches the repo for pages affected by a rename or new behavior (old names, incoming links, anchors, UI labels) and produces a "Repo impact report" | Dust, Claude Code sessions ("check first that no other article needs changing", 2026-12-14; incoming links to `assets.md`, 2026-11-25) | `dust-generate-doc.md` | Manual, or as a step of the write and proofread actions | Yes, as a skill called by the others. Read-only, low risk. |
| Apply review feedback or a patch | Applies SME or reviewer feedback, or a `.patch`, to a PR branch without renaming paths, then reports what changed | Claude Code sessions (PR #3433 SME review, 2026-12-08; Skyhigh patch, 2026-12-14) | Sessions only | Manual | Yes, as a skill. |
| PR description or PR and issue comment | Summarizes changes in English in the PR description, or as a comment on the PR and the linked bug, including what is left to check by another team | Claude Code sessions (2026-11-25, 2026-12-14) | Sessions only | Manual, after a commit | Yes, as a step of the skills above (same format every time). |
| Navigation update | Adds the page to `mkdocs.yml` nav | Dust, Claude Code sessions (2026-12-07, 2026-12-08) | `dust-generate-doc.md` | Part of writing | Until the cutover only. On GitBook, `SUMMARY.md` and the page order are driven from GitBook (see `CLAUDE.md`): agents must not edit them. No. |
| Build validation | `mkdocs build --strict` | Dust, sessions | `dust-generate-doc.md` | After every change | Until the cutover only. On `gitbook`, use `python3 scripts/check_links.py`. Already scriptable; candidate for CI after the cutover. |
| GitBook conversion of Integrations | Converts `docs/integration/` batches with `scripts/convert_mkdocs.py` | Repo (`gitbook`) | `.claude/agents/gitbook-migrator.md` | Integrations team | Already versioned. Temporary, out of scope. |
| main to gitbook sync and conflict resolution | Ports `main` changes to `gitbook`, opens or comments on the `gitbook-sync` issue | Repo (`CLAUDE.md`, `sync-gitbook.yml` on `main`, scripts) | `CLAUDE.md` | Daily workflow, manual on conflict | Already automated. Temporary, out of scope. |
| Migration reminder on open PRs | Comments on open doc PRs to ask for merge or closure before the cutover | Claude Code session (2026-12-07) | Session only | One-off | No: one-off. |
| Slide decks | Monthly review decks | `~/.claude/skills/sekoia-slides-artifact` | Personal skill | Manual | No: not a documentation action, stays personal. |

## 3. Recurring requests and repeated instructions (sessions)

Recurring documentation tasks, by frequency:

1. GitBook migration operations (most of the sessions): sync, conflicts, renames, links, redirects. Already captured in `CLAUDE.md`.
2. Rewriting pages to the style guide and Diataxis, with restructures across several pages (assets, use cases).
3. Applying reviewer or SME feedback, or a patch, to an existing PR.
4. Writing the PR description or PR and issue comments that summarize the changes.

Instructions repeated across sessions, which belong in `AGENTS.md` or in the skills rather than in each prompt:

- Everything pushed to GitHub is in English: branches, commits, PR descriptions, comments, scripts. The conversation stays in French. (Repeated 2026-11-30 three times, now a memory.)
- Keep file paths and names; never rename or move a page without an explicit request.
- Never remove or simplify existing technical content.
- Run `git status` and read the files before changing them; never discard changes that come from another task.
- Before a restructure, search the whole repo for links to the page and its anchors.
- Show the result (dry run, diff, report) and wait for approval before committing or pushing.
- Do not touch `docs/integration/` (Integrations team scope).
- "Related articles" entries use `:` as the separator and start with "How to…", "Overview of…" or "Reference for…".
- Tutorial template: `## Before you start` before the procedure, `## Result` after it (not "Outcome"), `## Related articles` at the end.
- Prefer a PR comment over rewriting an existing PR description.

## 4. Duplicates and contradictions

### Duplicates

About 80% of `dust-generate-doc.md` repeats the style guide: voice, banned words and phrases, word list, acronyms, headings, procedures, UI formatting, accessibility, Diataxis table, list punctuation. `dust-usecase-writer.md` repeats a smaller part (voice, em dashes, separators, banned words). Both are behind the style guide: they don't have SG-40 to SG-53 (images, error messages, inclusive language).

Proposal: drop all of this from the agents and cite the SG IDs.

### Contradictions between the agents and the style guide

| # | Topic | Dust agents | Style guide | Sessions or repo | Proposal |
|---|---|---|---|---|---|
| 1 | Verb before a UI path | `generate-doc` used a verb that SG-3 bans | SG-3 bans it; SG-22 uses "Go to" | The 2026-12-08 checklist asked for the same fix | Fixed: "Go to" everywhere, including the archived Dust file. |
| 2 | Tutorial structure | `usecase-writer` bans "Learning goal"; uses "Prerequisites" and "Outcome" | Tutorial row: "Learning goal, scenario, step-by-step journey, outcome" | 2026-12-08: "Before you start" and "Result", not "Outcome" | Decided: "Before you start" and "Result" belong to use cases only, in the `write-use-case` skill. Other tutorials and page types follow the style guide. No change to the style guide. |
| 3 | Prerequisites heading | `generate-doc`: "Prerequisites" | SG-33: "prerequisites" (no heading name given) | "Before you start" in the use cases | Decided with #2: "Before you start" for use cases only. |
| 4 | Title case in examples | The `generate-doc` Diataxis table used title case in its example titles | SG-17 sentence case | | Fixed in the archived Dust file. |
| 5 | Screenshot placeholder | Blockquote `> 📸 …`, "Describe the view strictly" | SG-41: no blockquote, "Describe the view precisely" | | Follow SG-41. |
| 6 | Docs domain | "docs.sekoia.io" | Not mentioned | `CLAUDE.md` and links on `gitbook`: `docs.sekoia.com` | Use `docs.sekoia.com`. |
| 7 | File names | `snake_case.md` | Not mentioned | `CLAUDE.md`: new pages are renamed to lowercase with hyphens | Lowercase with hyphens on GitBook. Gap in the style guide. |
| 8 | Collapsible blocks and tabs | `??? example`, `=== "Query"` | Not mentioned | | Gap in the style guide: add a rule, or leave it to the skills as a syntax reference. |
| 9 | Git rules | `generate-doc`: branch from up-to-date `main`, commit on request. `usecase-writer`: GitHub read-only, never commit | Not in scope | `CLAUDE.md`: work on `gitbook` after `git pull`; never `main` nor `gitbook` for migration batches | One set of git rules in `AGENTS.md` for every agent. |
| 10 | Use case backlog | "Do not pick up the five articles missing from the navigation"; Self-Hosted use case belongs to Self-Hosted docs | | Checked: on `main`, five pages of `docs/xdr/usecases/playbook/` are not in `mkdocs.yml`, and they were not migrated to `gitbook`. The Self-Hosted use case is in Use cases > Deploy and validate. | Carried into the skill: the five pages are named; the existing Self-Hosted use case stays where it is; a new Self-Hosted deployment procedure goes to the Self-Hosted docs. |

### What changes with the GitBook migration

| Topic | MkDocs today (`main`, Dust agents) | GitBook (`gitbook`, style guide) |
|---|---|---|
| Admonitions | `!!! note` / `!!! tip` / `!!! warning`, 4-space indent | `{% hint style="info" %}` / `"success"` / `"warning"` … `{% endhint %}` (SG-26; tip to success decided on 2026-11-10 and in the decision log). `danger` stays forbidden; there are 0 on `gitbook` today. |
| Collapsible blocks | `??? example "Title"` | `<details><summary>Title</summary>` … `</details>` |
| Tabs | `=== "Query"` | `{% tabs %}{% tab title="Query" %}` … `{% endtab %}{% endtabs %}` |
| Internal links | Absolute from `docs/` with `.md`: `/xdr/features/investigate/cases.md` | Same space: relative link to the `.md` file. Other space: full URL `https://docs.sekoia.com/defend/...` (rewritten by `scripts/rewrite_site_links.py`, as seen in `docs/usecases/`). The style guide says nothing about links: gap. |
| Images | Absolute `/assets/...` | Relative, inside each space (`docs/<section>/assets/`), because a space can't see the files of another. SG-40 requires a frame: today no image on `gitbook` has one, they are plain Markdown images. SG-42 requires alt text. |
| Placement | `docs/xdr/features/<area>/`, `docs/cti/features/`, `docs/xdr/usecases/` | One folder per GitBook space: `docs/sekoia-solutions/{defend,reveal,elevate,intelligence,cti,settings}/`, `docs/usecases/`, `docs/getting-started/`, `docs/faq-and-troubleshooting/`, `docs/self-hosted/`, `docs/integration/`, `docs/developer/`. `xdr` becomes `defend`. |
| Navigation | `mkdocs.yml` nav, edited by the agent | `SUMMARY.md` per space, driven from GitBook. Agents don't edit it, never touch the group anchors. |
| Validation | `mkdocs build --strict` | `python3 scripts/check_links.py` (0 broken links, 0 out-of-section links). |
| Shared content | `{!_shared_content/...!}` | `{% include ".gitbook/includes/..." %}`; never edit between `<!-- include:... -->` markers. |
| Front matter | Metadata lines at the top | Wrapped in `---` YAML front matter (GitBook only hides that). |

Rule for the transition: never convert syntax by hand (`CLAUDE.md`); `scripts/convert_mkdocs.py` does it. Skills only need to know which syntax to write on which branch.

## 5. Target structure

The same structure exists on `main` and on `gitbook`, in two pull requests. The skills and `AGENTS.md` are adapted to each branch: MkDocs syntax, `mkdocs.yml` and `mkdocs build --strict` on `main`; GitBook syntax, `SUMMARY.md` driven from GitBook and `scripts/check_links.py` on `gitbook`.

```text
AGENTS.md                          # Shared entry point for every agent (Claude Code, Copilot, Codex…)
CLAUDE.md                          # gitbook: migration runbook with @AGENTS.md added on top. main: @AGENTS.md only
STYLE_GUIDE.md                     # Copy of the GitBook style guide, which is authoritative
agentic_inventory/                 # This inventory and the archived Dust instructions
.claude/
  agents/gitbook-migrator.md       # gitbook only, existing, unchanged
  skills/
    write-doc/SKILL.md             # Create pages from an initiative
    proofread-doc/SKILL.md         # Rewrite existing text to the style guide
    write-use-case/SKILL.md        # Scenario-driven use case, with its own template
    check-style/SKILL.md           # Audit pages, report violations by SG ID
    impact-scan/SKILL.md           # Repo impact report (read-only)
    apply-review/SKILL.md          # Apply reviewer feedback or a patch to a PR, then summarize it
.github/
  copilot-instructions.md          # Read AGENTS.md and STYLE_GUIDE.md
  prompts/                         # One prompt file per skill, except apply-review, pointing to the SKILL.md
```

| Skill | Keeps from the sources | Drops |
|---|---|---|
| `write-doc` | Source material priority, choice of Diataxis type and one file per type, placement, neighboring pages as reference, impact scan, final report | Every style rule (cited by SG ID instead) |
| `proofread-doc` | Full rewrite, split of mixed types, keep all information, impact scan only when facts change | Same |
| `write-use-case` | Editorial line, research order, use case template (Scenario, Do it in Sekoia, Before you start, Result), section maintenance rules, final check | Style rules, GitHub read-only rule (replaced by the shared git rules) |
| `check-style` | The 2026-12-08 checklist, turned into checks that cite SG IDs and build their search terms from the style guide | New |
| `impact-scan` | What to search, what to report, report format, read-only | Nothing |
| `apply-review` | Keep paths, apply only the listed changes, keep earlier review fixes, English PR comment | New |

Next step, in a later pull request: turn the mechanical part of `check-style` into a script run in CI on pull requests.

## 6. Decisions (2026-12-15)

| Topic | Decision |
|---|---|
| A. Tutorial template | "Before you start" and "Result" are specific to use case tutorials. They live only in the `write-use-case` skill. They don't apply to other tutorials or to task, reference and concept pages, and are not added to the style guide or its decision log. |
| B. Style guide | A copy, `STYLE_GUIDE.md`, sits at the repo root, with a header saying the GitBook page is authoritative. |
| C. Branches | The files go to both `main` and `gitbook`, in two branches (`docs/agents-setup-main`, `docs/agents-setup-gitbook`) and two pull requests. `agentic_inventory/` is versioned on both. On `gitbook`, the Dust files carry an obsolete banner. Until the cutover, a change to these files must be made on both branches. |
| D. `CLAUDE.md` | On `gitbook`, `@AGENTS.md` is added on top, nothing else changes. On `main`, where `CLAUDE.md` didn't exist, it contains only `@AGENTS.md`, so Claude Code loads `AGENTS.md`. |
| SG-3 and SG-17 | "Go to" replaces the banned verb before UI paths everywhere, including the archived Dust file, whose example titles are also in sentence case now. |
