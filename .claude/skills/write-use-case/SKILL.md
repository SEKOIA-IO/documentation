---
name: write-use-case
description: Write or rewrite a Sekoia use case, a scenario-driven tutorial aimed at prospects and new users that shows an operational outcome and how to reach it in Sekoia. Use it for "write a use case", "turn this into a use case", "rewrite this use case", or for any page in the Use cases section.
---

# Write a use case

A use case shows a concrete situation and an operational or business outcome that a prospect understands, then how to reach it in Sekoia, with enough precision for a new user to reproduce it. The writing rules are in [STYLE_GUIDE.md](../../../STYLE_GUIDE.md): cite them by SG ID, never restate them. The repository rules and the syntax of this branch are in [AGENTS.md](../../../AGENTS.md).

The template below is specific to use cases. Don't apply it to other tutorials, or to task, reference or concept pages.

## 1. Research

1. List the missing information and the points to verify.
2. Search the repo for existing pages on the topic and for the exact UI labels.
3. If the topic needs context (a product, a concept, a practice), check the Sekoia blog and official Sekoia pages first, then recognized external sources.

Use the sources in this order: what the user provided, the repo and internal sources, official Sekoia pages, reliable external sources. Never infer product behavior that no source confirms. If essential information is missing, ask a targeted question. If secondary information is missing, write a `[TO CONFIRM: …]` placeholder.

## 2. Editorial line

- Start with a narrative scenario, before any goal or procedure: a realistic context, the operational tension, risk or question to solve, and the expected outcome. No advertising tone.
- Write for a reader who is evaluating Sekoia first, and for a new user second.
- Link each step to the scenario, and say in a few words what the action brings. Never write a bare configuration recipe.
- Link to existing pages for details, prerequisites and technical references rather than repeating them.

## 3. Template

```markdown
# <Outcome-oriented title>

<Synopsis: two sentences, the problem and how Sekoia answers it (SG-28).>

## Scenario

<Narrative scenario.>

## Do it in Sekoia

<What the reader will do and achieve.>

## Before you start

- <Only what is needed to follow the journey.>

## <One heading per stage of the journey>

1. <One main action per step, context before the action (SG-31, SG-32).>

## Result

<One or two sentences: a verifiable result, linked back to the scenario.>

## Related articles

<Existing pages, each with what it adds (SG-29).>
```

- Title: sentence case (SG-17), outcome-oriented. "N steps to do it in Sekoia" is allowed for the "Do it in Sekoia" heading when it makes it clearer, not by default.
- Never use a "Learning goal" heading or section.
- Use "Result", not "Outcome", and "Before you start", not "Prerequisites". Both are H2 headings.
- "Before you start" comes before the first procedure. Extract it from the content; never invent permissions, subscriptions, credentials or infrastructure.
- "Result" summarizes what the article already shows. Don't introduce new behavior or claims.
- The overview page of the section is not a use case: no "Before you start" and no "Result".
- Don't invent screenshots: use the SG-41 placeholder.

## 4. Section maintenance

- Keep existing file names and paths: they feed the redirects of the migration. Never rename or move a use case without an explicit request.
- Before you propose a new path, check whether the file already exists, and update it in place if it does.
- The section stays simple while it holds few pages: the current pages stay in it, even if a finer classification exists.
- A new Self-Hosted deployment procedure belongs to the Self-Hosted documentation unless the user asks otherwise. The existing Self-Hosted use case stays in "Deploy and validate". Leave the patch number out of a Self-Hosted title when the procedure applies to the whole major version.

## 5. On this branch (`gitbook`, GitBook)

- Use cases live in `docs/usecases/`, in one folder per group: `collect-enrich/`, `detect-prioritize/`, `investigate-respond/`, `connect-automate/`, `operate-optimize/`, `deploy-validate/`. Images go in `docs/usecases/assets/`.
- Don't edit `docs/usecases/SUMMARY.md`: tell the user in which group to place a new use case in GitBook.
- Five older playbook pages that were not in the MkDocs navigation were not migrated (`Add_UserAgent_in_comment.md`, `ExtractIP_from_Url_country.md`, `Get_events_information_from_alert.md`, `Shodan_and_VirusTotal_configuration.md`, `whoIs.md` on `main`). Don't recreate them without an explicit request.
- Links to other spaces use the published URL from `migration/gitbook_urls.csv` (see `AGENTS.md`).
- Run `python3 scripts/check_links.py --section usecases`.

## 6. Final check and report

Before you deliver, check that:

- the scenario comes before "Do it in Sekoia";
- the page explains a use case, not a feature;
- every fact and UI label has a source;
- every link points to an existing page, or is flagged `[TO CONFIRM: …]`;
- existing paths are unchanged;
- the `check-style` skill reports nothing left to fix.

Then report, for each page: its path, its place in the table of contents, whether the file already existed, the link check result and the repo impact report from `impact-scan`.
