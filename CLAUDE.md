@AGENTS.md

# docs.sekoia.com migration: MkDocs Material -> GitBook

## Context

- Current source: MkDocs Material (`mkdocs.yml`, nav, mkdocs-redirects plugin, includes
  `{!_shared_content/...!}`, symlinks to `_shared_content`).
- `main` keeps feeding the production MkDocs site until the cutover.
- The Integrations team works on `gitbook-migration-tooling`, scope `docs/integration/`.
  NEVER modify `docs/integration/` or `_shared_content/integration/` without asking me.
  Exception: the `gitbook-migrator` agent (`.claude/agents/`), when asked to migrate given paths,
  runs the converter with `--write` on those paths and fixes the `_shared_content/integration/`
  sources it reports, on a migration branch (never `main` nor `gitbook`), without committing.
- `gitbook` branch: connected to GitBook through Git Sync. The structure (renames, page order,
  SUMMARY.md) is driven FROM GITBOOK. Planned example: `xdr` renamed to `defend`.

## Mandatory rules

- Always `git pull` the `gitbook` branch before doing anything: GitBook pushes its own commits there.
- Do not move or rename files locally on `gitbook` unless explicitly asked, and only when no change
  request is open in GitBook. Never rename the README.md files of parent pages: this is GitBook's
  convention, and their URL uses the folder name.
- Never edit or remove the `<a href="#..." id="..."></a>` anchors on group headings in SUMMARY.md:
  they hold the group slugs set in GitBook, which are part of the published URLs.
  GitBook may also move files (pages with children become `<folder>/README.md`): this is expected.
- Never convert syntax by hand: use `scripts/convert_mkdocs.py`.
- Do not modify the content between `<!-- include:... -->` and `<!-- endinclude:... -->`:
  it is regenerated from `_shared_content` on every sync.
- Always run without `--write` first, show me the result, wait for my approval.
- Everything pushed to GitHub is in English: branches, commit messages, PRs, issues, scripts.

## Commands

- First conversion (once only): `scripts/prepare_gitbook_branch.sh`
- Regular sync: `scripts/sync_from_branch.sh main` then `scripts/sync_from_branch.sh gitbook-migration-tooling`
  (no `git merge`: changes are converted, then applied by `scripts/port_changes.py`).
  On conflict (exit code 2): resolve the `<<<<<<<` markers, then `FINISH=1 scripts/sync_from_branch.sh <source>`.
  NEVER run the normal sync again before running FINISH.
  The sync from `main` never ports the Integrations content (`docs/integration/`,
  `_shared_content/integration/`, `docs/assets/integration/`,
  `_shared_content/operations_center/integrations/`): it reaches `gitbook` through the
  Integrations generators and branch only (`SKIP` variable of `sync_from_branch.sh`).
  Changes on `main` in `_shared_content/operations_center/integrations/` (hand-written Integrations
  sources such as `event_hub.md`) are ported by hand by the Integrations team.
  A daily GitHub workflow on `main` (`sync-gitbook.yml`) runs the sync from `main` and opens or
  comments on the `gitbook-sync` issue when a conflict or a manual action needs me.
  An issue that reports a manual update (`manual:` line: the source of a page listed in
  `migration/detached_includes.tsv` changed on main) stays open after clean syncs: close it by
  hand once the page is updated in GitBook.
  New pages ported from main are renamed to lowercase with hyphens by the sync; this is a standing request.
- Whenever the structure changes in GitBook (slugs, pages moved), re-run export_gitbook_urls.py before
  regenerating cross-space links or redirects.

On a sync conflict: explain each conflict to me file by file and propose a resolution.
Default rule: structure and location = `gitbook` version; text = source version.

## Cutover steps

### Before the freeze

- All open PRs on `main` are merged or closed.
- The Integrations content is merged into `gitbook` (converted pages, `action_library`, SUMMARY.md)
  and their generators point to `gitbook`.
- After the last Integrations batch is merged: re-run export_gitbook_urls.py, then rewrite_site_links.py --write,
  so that links to the Integrations space use their real URLs.
- Remove the temporary integration entries from .github/CODEOWNERS on main once the Integrations team
  confirms batch 4 is merged.
- The GitBook equivalent of the UUID redirects (`plugins/integration_by_uuid.py`) is ready.

### At the freeze (no more merges on `main` from then on)

1. `git fetch`, then put the `mkdocs-final` tag on `origin/main` and push it:
   `git fetch origin && git tag mkdocs-final origin/main && git push origin mkdocs-final`.
2. Last sync: `scripts/sync_from_branch.sh main`, then the Integrations generators.
3. `python3 scripts/check_links.py`: zero everywhere.
4. `python3 scripts/export_redirects.py`, then import `migration/redirects.csv` into the GitBook site
   redirects (together with the Integrations-specific redirects).
5. `python3 scripts/check_urls.py --sitemap https://docs.sekoia.com/sitemap.xml --new-base <GitBook site URL> --extra migration/redirects.csv`:
   zero failures.

### Cutover day

6. Disable the MkDocs deployment workflow on `main` (GitHub > Actions > Disable workflow),
   then the `main` → `gitbook` sync workflow.
7. Point docs.sekoia.com to the GitBook site (custom domain).
8. `git checkout gitbook && git merge -s ours main`, then bring `main` to `gitbook`
   (`git checkout main && git merge --ff-only gitbook`, or a `gitbook` → `main` PR) and push.
9. Check that no change request is open in GitBook, then reconnect each space to the `main` branch.
10. Run `check_urls.py` again with `--new-base https://docs.sekoia.com`.

### After the cutover

- Port late PRs with `scripts/port_changes.py`, then open a new PR.
- Remove what is no longer used: `_shared_content/` (except what the Integrations generators still
  use), `docs/assets/`, `plugins/`, `lib/openapi-viewer/` and `mise.toml` (with the API team),
  then archive `migration/` and the migration scripts.
- Rewrite `README.md` as a GitBook contribution guide.
- Delete the `gitbook` branch once the spaces are reconnected to `main`.

## Generated content (never edit in GitBook or by hand)

- `docs/integration/` (intakes, from SEKOIA-IO/intake-formats)
- Asset connectors (from SEKOIA-IO/automation-library)
- `integration/action_library/` (playbook library, ~100 pages: lives in Integrations;
  the Defend copy was removed during the section split and its URLs redirected)
- The included block in `built_in_detection_rules.md` (detection rules)
Any change to these pages must go through the Integrations team's generators.

## GitBook syntax produced

- `!!!` -> `{% hint style="info|success|warning|danger" %}` ... `{% endhint %}`
- `???` -> `<details><summary>...</summary>` ... `</details>`
  (`???+` -> `<details open>`; the `inline` / `inline end` modifiers are ignored)
- `===` -> `{% tabs %}{% tab title="..." %}` ... `{% endtab %}{% endtabs %}`
- `++ctrl+c++` -> `` `Ctrl+C` ``
- Code block `title="..."` / `linenums` -> `{% code title="..." lineNumbers="true" %}` ... `{% endcode %}`; `hl_lines` is dropped.
- Code annotations (`# (1)` at the end of a line): marker removed, the list below the block is kept.
- Internal links: relative, to the `.md` file.
- Hand-written `{!_shared_content/a/x.md!}` -> `{% include "../.gitbook/includes/a-x.md" %}` (`--gitbook-includes`
  option): the converted file is written to the section's `.gitbook/includes/`, which GitBook reads as
  reusable content. Generated includes (`generated`, `do_not_edit`) are left as is, nested ones too,
  unless `--generated-includes` is given. Then the intakes, samples and asset connectors are only linked,
  never written: `update_gitbook.py` writes `.gitbook/includes/intakes/<uuid>.md` and `<uuid>_sample.md`, and
  `update_gitbook_asset_connectors.py` writes `asset_connectors/<name>.md`. The converter links one only if the
  generator already wrote the include, otherwise it keeps the `{!…!}` line and warns
  `include not found, run the generator`. Suggested rules (`detection/suggested_rules_<uuid>.md`) are still
  converted and written by the converter.
- Attributes at the end of a heading (`### Title { data-search-exclude }`) are removed; `{#id}` anchors are kept.
  `{!...!}` inside code blocks and inline code is never replaced.
- `src="/assets/..."` in HTML tags (`<img>`, `<video>`): made relative like Markdown images. With
  `--write`, images are copied into the section (`docs/integration/assets/`), to be committed with the pages.
- Relative links to a missing `.md` page are reported, never changed.
- Metadata lines at the top of a page (`uuid:`, `name:`, `type:` until the first blank line, hidden by MkDocs)
  are wrapped in `---`: GitBook only hides a YAML front matter.
- Table rows: an empty inline code cell (` `` `) becomes an empty cell (GitBook fails to parse the rest of the
  page after it), and a `|` inside inline code is escaped as `\|` (GitBook splits the cell on it, MkDocs does not).
- Line endings (LF/CRLF) are preserved.
- The rest (HTML with style, `<br>`, `<table>`, `<iframe>`/`<video>`) is not converted:
  `--report` lists it file by file, to be fixed by hand.

The Integrations team uses the same script on its scope:
`python3 scripts/convert_mkdocs.py docs --only integration --exclude integration/action_library --gitbook-includes --generated-includes --report`
(without `--inline-includes`; `--generated-includes` links the intakes and asset blocks their generators already
wrote and writes the suggested rules). A page whose intake or asset block is missing is ported only after the
intake exists upstream and the generator ran: "include not found, run the generator" is not fixed by hand. If the intake has no samples upstream, there is no `_sample` include to wait for: drop that line from the page.
