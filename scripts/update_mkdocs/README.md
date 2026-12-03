# GitBook Intake Documentation

Run from the repository root, with an intake-formats checkout next to this repository:

```shell
uv run --project scripts/update_mkdocs python scripts/update_mkdocs/update_gitbook.py ../intake-formats . --section-root docs/integration
uv run --project scripts/update_mkdocs python -m unittest discover -s scripts/update_mkdocs/tests -v
```

The Integrations space is `docs/integration`, so the generator must run with
`--section-root docs/integration` (as the workflow does). It then writes reusable
Markdown to `docs/integration/.gitbook/includes/intakes/`. Without this option,
the script reads `root` from the repository's `.gitbook.yaml`, or falls back to
`docs/`, and the includes end up outside the space.

Integration pages (`docs/integration/categories/<category>/<page>.md`) use
`{% include "../../.gitbook/includes/intakes/<uuid>.md" %}`, with paths relative
to each page. `<uuid>_sample.md` contains raw examples.
Edit the intake source or templates rather than the generated files.
The intake workflow regenerates GitBook includes, runs tests, and
opens a pull request.

Only generated intake fragments are migrated here. Other MkDocs-specific syntax
and shared content belong to the broader migration. Final rendering still needs
to be verified in GitBook.