# GitBook Intake Documentation

Run from the repository root, with an intake-formats checkout next to this repository:

```shell
uv run --project scripts/update_mkdocs python scripts/update_mkdocs/update_gitbook.py ../intake-formats . --section-root docs/integration
uv run --project scripts/update_mkdocs python -m unittest discover -s scripts/update_mkdocs/tests -v
```

The Integrations space is `docs/integration`, which is the default section root.
The generator writes reusable Markdown to
`docs/integration/.gitbook/includes/intakes/`. Use `--section-root` to select
another root. Without it, the script reads `root` from the repository's
`.gitbook.yaml` if there is one, and uses `docs/integration` otherwise.

The script renders every intake in memory first. It exits with code 1, and writes
nothing, when a page of the space includes an intake file under
`.gitbook/includes/intakes/` that this run does not produce, for example after an
intake was removed or a page was moved. An intake without samples gets no
`<uuid>_sample.md` file.

Integration pages (`docs/integration/categories/<category>/<page>.md`) use
`{% include "../../.gitbook/includes/intakes/<uuid>.md" %}`, with paths relative
to each page. `<uuid>_sample.md` contains raw examples.
Edit the intake source or templates rather than the generated files.
The intake workflow regenerates GitBook includes, runs tests, and
opens a pull request against the branch that ran it, from the
`update-intake-documentation-gitbook` branch.

Only generated intake fragments are migrated here. Other MkDocs-specific syntax
and shared content belong to the broader migration. Final rendering still needs
to be verified in GitBook.

# GitBook Asset Connector Documentation

Run from the repository root, with an automation-library checkout next to this repository:

```shell
uv run --project scripts/update_mkdocs python scripts/update_mkdocs/update_gitbook_asset_connectors.py ../automation-library .
uv run --project scripts/update_mkdocs python -m unittest discover -s scripts/update_mkdocs/tests -v
```

The generator writes one GitBook reusable content block per asset connector to
`docs/integration/.gitbook/includes/asset_connectors/<slug>_<type>.md` and removes the blocks
of connectors that no longer exist. The generator owns this folder: any other
Markdown file in it is deleted, so keep hand-written reusable content elsewhere
in `.gitbook/includes/`. `docs/integration/` is the root of the Integrations GitBook space,
so no `--section-root` is needed. Use `--section-root` only to select another root.

It also rewrites the legacy MkDocs includes in the pages of that space
(`{!_shared_content/.../generated_assets_documentation/<slug>_<type>.md!}`,
including the form escaped by GitBook) to
`{% include "<relative path>/.gitbook/includes/asset_connectors/<slug>_<type>.md" %}`.

The script exits with code 1 when a module has two connectors with the same
`<slug>_<type>` (the second one is skipped, the rest is still written), or when
a page would include a block under `asset_connectors/` that this run does not
produce, for example after a connector was removed or a page was moved. In that
case nothing is written, so the tree stays as it was.

Generated blocks are overwritten on every run: edit the mapping files in
automation-library or `templates/asset_connector_gitbook.md.jinja`, not the blocks
in GitBook. The `update-asset-connectors-documentation` workflow runs this generator
and opens its pull request from the `update-assets-documentation-gitbook` branch against
the branch the workflow was run on.
