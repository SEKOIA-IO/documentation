"""Tests for scripts/convert_mkdocs.py. Run with: uvx --with pyyaml pytest scripts/tests"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import convert_mkdocs as cm


@pytest.fixture(autouse=True)
def reset_state():
    cm.stats.clear()
    cm.ANNOTATED.clear()
    cm.REUSABLE.clear()
    cm.CURRENT[0] = "test.md"


@pytest.fixture
def docs(tmp_path):
    root = tmp_path / "docs"
    (root / "xdr").mkdir(parents=True)
    (root / "xdr" / "events.md").write_text("# Events\n")
    (root / "integration" / "categories").mkdir(parents=True)
    return root


def blocks(text):
    return "\n".join(cm.convert_blocks(text.split("\n")))


def test_admonition_with_title():
    assert blocks('!!! warning "Careful"\n    Body text.') == (
        '{% hint style="warning" %}\n**Careful**\n\nBody text.\n{% endhint %}'
    )


def test_body_indented_by_more_than_four_is_not_a_code_block():
    assert blocks("!!! warning\n        Eight spaces\n        - item") == (
        '{% hint style="warning" %}\nEight spaces\n- item\n{% endhint %}'
    )


def test_leading_blank_lines_of_a_body_are_dropped():
    assert blocks('!!! note "T"\n\n    x') == '{% hint style="info" %}\n**T**\n\nx\n{% endhint %}'
    assert blocks("!!! note\n\n    x") == '{% hint style="info" %}\nx\n{% endhint %}'


def test_multi_word_admonition_line():
    assert blocks("!!! Alternative Log Collection Method\n    x") == '{% hint style="info" %}\nx\n{% endhint %}'


def test_collapsible():
    assert blocks('??? example "Log"\n    line') == (
        "<details>\n<summary>Log</summary>\n\nline\n\n</details>"
    )


def test_open_collapsible():
    assert blocks('???+ note "Open"\n    line').startswith("<details open>\n<summary>Open</summary>")


@pytest.mark.parametrize("head", ['!!! note inline "Side"', '!!! note inline end "Side"'])
def test_admonition_modifiers_are_ignored(head):
    assert blocks(f"{head}\n    x") == '{% hint style="info" %}\n**Side**\n\nx\n{% endhint %}'


def test_code_block_attributes():
    text = '```python title="run.py" linenums="1" hl_lines="2"\nprint(1)\n```'
    assert blocks(text) == '{% code title="run.py" lineNumbers="true" %}\n```python\nprint(1)\n```\n{% endcode %}'
    assert cm.stats["hl_lines removed from code blocks (no GitBook equivalent)"] == 1
    assert blocks(blocks(text)) == blocks(text)


def test_code_block_without_closing_fence_is_left_alone(capsys):
    text = '```python title="x"\nprint(1)\n'
    assert blocks(text) == text
    assert cm.stats["code blocks without a closing fence (attributes kept, fix by hand)"] == 1


def test_linenums_inside_title_is_not_an_attribute():
    assert blocks('```bash title="show linenums"\nls\n```').startswith('{% code title="show linenums" %}')


def test_code_block_attributes_in_admonition():
    out = blocks('!!! note\n    ```bash title="x"\n    ls\n    ```')
    assert '{% code title="x" %}\n```bash\nls\n```\n{% endcode %}' in out


def test_tabs_are_grouped():
    out = blocks('=== "Linux"\n    a\n\n=== "Windows"\n    b')
    assert out == (
        '{% tabs %}\n{% tab title="Linux" %}\na\n{% endtab %}\n'
        '{% tab title="Windows" %}\nb\n{% endtab %}\n{% endtabs %}'
    )


def test_nested_admonition_in_tab():
    out = blocks('=== "Tab"\n    !!! note\n        inner')
    assert '{% hint style="info" %}\ninner\n{% endhint %}' in out
    assert out.startswith("{% tabs %}") and out.endswith("{% endtabs %}")


def test_code_blocks_are_untouched():
    text = '```\n!!! note\n=== "x"\n```'
    assert blocks(text) == text


def test_absolute_link_and_attribute(docs):
    page = docs / "integration" / "categories" / "page.md"
    out = cm.convert_inline("[E](/xdr/events.md#a) [Go](https://x.io){ .md-button }", page, docs)
    assert out == "[E](../../xdr/events.md#a) [Go](https://x.io)"


def test_html_src_is_made_relative_and_relative_links_are_checked(docs, capsys):
    (docs / "assets").mkdir()
    (docs / "assets" / "a.png").write_bytes(b"")
    page = docs / "integration" / "categories" / "page.md"
    out = cm.convert_inline('<img src="/assets/a.png"> [ok](../../xdr/events.md) [ko](../missing.md)', page, docs)
    assert out.startswith('<img src="../../assets/a.png">')
    assert "[ko](../missing.md)" in out
    assert cm.stats["relative links to a missing target (left as is)"] == 1
    assert "relative link target not found: ../missing.md" in capsys.readouterr().err


def test_protocol_relative_src_is_left_alone(docs, capsys):
    text = '<script src="//cdn.example.com/x.js"></script>'
    assert cm.convert_inline(text, docs / "integration" / "p.md", docs) == text
    assert "not found" not in capsys.readouterr().err


@pytest.mark.parametrize("copy", [False, True])
def test_section_images_are_copied_only_on_write(tmp_path, monkeypatch, copy):
    import section_links as SL
    monkeypatch.setattr(SL, "section_of", lambda rel: {"dir": "integration"} if rel.startswith("integration/") else None)
    (tmp_path / "assets" / "img").mkdir(parents=True)
    (tmp_path / "assets" / "img" / "a.png").write_bytes(b"png")
    link = SL.link_for("assets/img/a.png", "integration/categories/p.md", tmp_path, copy=copy)
    assert link == "../assets/img/a.png"
    assert (tmp_path / "integration" / "assets" / "img" / "a.png").exists() is copy


def test_conversion_is_idempotent():
    once = blocks('!!! tip\n    a\n\n=== "T"\n    b')
    assert blocks(once) == once


@pytest.mark.parametrize("kind,style", [
    ("warn", "warning"), ("disclaimer", "warning"), ("information", "info"), ("prerequisites", "info"),
])
def test_extra_admonition_types(kind, style):
    assert blocks(f"!!! {kind}\n    x").startswith(f'{{% hint style="{style}" %}}')
    assert not any("unknown" in k for k in cm.stats)


def test_keys():
    assert blocks("Press ++ctrl+alt+del++ or ++f5++.") == "Press `Ctrl+Alt+Del` or `F5`."


def test_keys_inside_admonition_but_not_in_code():
    assert "`Ctrl+C`" in blocks("!!! tip\n    Use ++ctrl+c++")
    assert blocks("```\nx = ++a++\n```") == "```\nx = ++a++\n```"


def test_keys_are_kept_inside_inline_code():
    text = "Type `++ctrl+c++` or ``x ++a++ y`` then ++ctrl+v++"
    assert blocks(text) == "Type `++ctrl+c++` or ``x ++a++ y`` then `Ctrl+V`"


def test_code_annotations_are_removed():
    text = "``` { .annotate }\nprint(x) # (1)\ny = 2  // (2)!\nz = f(1)  # keep (1) here\n```\n\n1. Prints x"
    assert blocks(text) == "```\nprint(x)\ny = 2\nz = f(1)  # keep (1) here\n```\n\n1. Prints x"
    assert cm.stats["code annotations removed (review the list below the block)"] == 2


def test_annotation_markers_are_kept_without_annotation_list():
    text = "```python\nhalf = count // (2)\nn = f(x)  # (1)\n```\n\nSome paragraph."
    assert blocks(text) == text
    assert not cm.stats


@pytest.mark.parametrize("after", ["1. Divide by two", "1. Run the script\n2. Check the output"])
def test_python_floor_division_is_kept_before_a_numbered_list(after):
    text = f"```python\nhalf = count // (2)\nn = f(x)  # (1)\n```\n\n{after}"
    assert blocks(text) == f"```python\nhalf = count // (2)\nn = f(x)\n```\n\n{after}"


def test_slash_annotations_are_removed_in_other_languages():
    text = "```js\nlet a = 1;  // (1)\n```\n\n1. Sets a"
    assert blocks(text) == "```js\nlet a = 1;\n```\n\n1. Sets a"


def test_annotation_list_is_detected_after_blank_lines_and_in_admonition():
    text = "!!! note\n    ```\n    a  # (1)\n    ```\n\n\n    1. Note A"
    assert "a\n" in blocks(text) and "# (1)" not in blocks(text)


def test_unconverted_admonition_is_reported(capsys):
    cm.report_to_review('!!! note "a" "b"\n    x')
    assert cm.stats["to fix by hand: unconverted admonitions"] == 1


def test_report_line_numbers_follow_the_file_on_disk(docs, capsys):
    page = docs / "integration" / "p.md"
    page.write_text("!!! note\n    a\n\n!!! note\n    b\n\nx <br>\n")
    run(docs, "--only", "integration", "--report")
    assert "integration/p.md:7: to fix by hand (<br> tags)" in capsys.readouterr().err
    run(docs, "--only", "integration", "--report", "--write")
    assert "integration/p.md:9: to fix by hand (<br> tags)" in capsys.readouterr().err


def test_other_html_blocks_are_reported():
    cm.report_to_review("<aside>\ni\n</aside>\n<center>x</center>")
    assert cm.stats["to fix by hand: <aside>/<div>/<center> blocks"] == 2


def test_report_to_review(capsys):
    cm.report_to_review('a <span style="color:red">b</span><br/>\n```\n<br/>\n```\n<iframe src="x">')
    err = capsys.readouterr().err
    assert "HTML with style" in err and "<br> tags" in err and "<iframe>/<video>" in err
    cm.report_to_review('<img src="x" style="width:50%">\n<a href="y" style="color:red">z</a>')
    assert cm.stats["to fix by hand: HTML with style"] == 3
    assert cm.stats["to fix by hand: <br> tags"] == 1  # the one in the code block is ignored


def run(docs, *args):
    cm.main([str(docs), "--repo-root", str(docs.parent), *args])


def test_crlf_is_preserved(docs):
    page = docs / "integration" / "crlf.md"
    page.write_bytes(b"!!! note\r\n    text\r\n")
    run(docs, "--only", "integration", "--write")
    assert page.read_bytes() == b'{% hint style="info" %}\r\ntext\r\n{% endhint %}\r\n'


def test_crlf_file_without_syntax_is_not_rewritten(docs):
    page = docs / "integration" / "plain.md"
    page.write_bytes(b"# Title\r\n\r\nText\r\n")
    run(docs, "--only", "integration", "--write")
    assert page.read_bytes() == b"# Title\r\n\r\nText\r\n"


def test_only_and_exclude_accept_files_and_folders(docs):
    lib = docs / "integration" / "action_library"
    lib.mkdir()
    (lib / "gen.md").write_text("!!! note\n    generated\n")
    index = docs / "integration" / "index.md"
    index.write_text("!!! note\n    index\n")
    other = docs / "integration" / "categories" / "other.md"
    other.write_text("!!! note\n    other\n")

    run(docs, "--only", "integration/index.md", "--write")
    assert "{% hint" in index.read_text()
    assert "!!!" in other.read_text()

    run(docs, "--only", "integration", "--exclude", "integration/action_library", "--write")
    assert "{% hint" in other.read_text()
    assert "!!!" in (lib / "gen.md").read_text()


def test_includes_are_kept_without_inline_option(docs):
    page = docs / "integration" / "inc.md"
    page.write_text("{!_shared_content/x.md!}\n")
    run(docs, "--only", "integration", "--write")
    assert page.read_text() == "{!_shared_content/x.md!}\n"


# --- --gitbook-includes -------------------------------------------------------

@pytest.fixture
def shared(docs):
    root = docs.parent / "_shared_content"
    (root / "integration").mkdir(parents=True)
    (root / "integration" / "detection.md").write_text(
        "## Detection\n\n!!! note\n    See [events](/xdr/events.md).\n"
    )
    (root / "integration" / "outer.md").write_text("Outer\n\n{!_shared_content/integration/detection.md!}\n")
    (root / "integration" / "generated").mkdir()
    (root / "integration" / "generated" / "x.md").write_text("generated\n")
    page = docs / "integration" / "categories" / "page.md"
    page.write_text(
        "{!_shared_content/integration/detection.md!}\n\n"
        "{!_shared_content/integration/generated/x.md!}\n\n"
        "{!_shared_content/integration/outer.md!}\n"
    )
    return page


def test_includes_in_code_are_kept(docs):
    root = docs.parent / "_shared_content"
    root.mkdir()
    (root / "x.md").write_text("X\n")
    text = "```\n{!_shared_content/x.md!}\n```\n`{!_shared_content/x.md!}` {!_shared_content/x.md!}"
    out = cm.inline_includes(text, docs.parent)
    assert out.startswith("```\n{!_shared_content/x.md!}\n```\n`{!_shared_content/x.md!}` <!-- include:")


def test_gitbook_includes_write_reusable_content(shared, docs):
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    assert shared.read_text() == (
        '{% include "../.gitbook/includes/integration-detection.md" %}\n\n'
        "{!_shared_content/integration/generated/x.md!}\n\n"
        '{% include "../.gitbook/includes/integration-outer.md" %}\n'
    )
    includes = docs / "integration" / ".gitbook" / "includes"
    assert (includes / "integration-detection.md").read_text() == (
        '## Detection\n\n{% hint style="info" %}\nSee [events](../../../xdr/events.md).\n{% endhint %}\n'
    )
    # nested inclusion: copied into the reusable content, no reusable content inside another one
    assert "{% include" not in (includes / "integration-outer.md").read_text()
    assert "{% hint" in (includes / "integration-outer.md").read_text()
    assert cm.stats["includes -> GitBook reusable content {% include %}"] == 2
    assert cm.stats["generated includes left as is (generators to adapt)"] == 1


def test_gitbook_includes_same_name_in_two_folders(docs):
    root = docs.parent / "_shared_content"
    for d in ("a", "b"):
        (root / d).mkdir(parents=True)
        (root / d / "x.md").write_text(f"from {d}\n")
    page = docs / "integration" / "page.md"
    page.write_text("{!_shared_content/a/x.md!}\n\n{!_shared_content/b/x.md!}\n")
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    includes = docs / "integration" / ".gitbook" / "includes"
    assert (includes / "a-x.md").read_text() == "from a\n"
    assert (includes / "b-x.md").read_text() == "from b\n"


def test_gitbook_includes_collision_writes_nothing(docs):
    root = docs.parent / "_shared_content"
    (root / "a-b").mkdir(parents=True)
    (root / "a" / "b-x.md").parent.mkdir(parents=True)
    (root / "a-b" / "x.md").write_text("one\n")
    (root / "a" / "b-x.md").write_text("two\n")
    p1 = docs / "integration" / "p1.md"
    p1.write_text("{!_shared_content/a-b/x.md!}\n")
    (docs / "integration" / "p2.md").write_text("{!_shared_content/a/b-x.md!}\n")
    with pytest.raises(SystemExit):
        run(docs, "--only", "integration", "--gitbook-includes", "--write")
    assert p1.read_text() == "{!_shared_content/a-b/x.md!}\n"
    assert not (docs / "integration" / ".gitbook").exists()


def test_gitbook_includes_collision_is_caught_across_runs(docs):
    root = docs.parent / "_shared_content"
    (root / "a-b").mkdir(parents=True)
    (root / "a").mkdir(parents=True)
    (root / "a-b" / "x.md").write_text("one\n")
    (root / "a" / "b-x.md").write_text("two\n")
    (docs / "integration" / "one").mkdir()
    (docs / "integration" / "two").mkdir()
    (docs / "integration" / "one" / "p1.md").write_text("{!_shared_content/a-b/x.md!}\n")
    p2 = docs / "integration" / "two" / "p2.md"
    p2.write_text("{!_shared_content/a/b-x.md!}\n")
    with pytest.raises(SystemExit):
        run(docs, "--only", "integration/one", "--gitbook-includes", "--write")
    cm.REUSABLE.clear()
    with pytest.raises(SystemExit):
        run(docs, "--only", "integration/two", "--gitbook-includes", "--write")
    assert p2.read_text() == "{!_shared_content/a/b-x.md!}\n"
    assert not (docs / "integration" / ".gitbook").exists()


def test_gitbook_includes_collision_with_a_source_added_later(shared, docs):
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    (docs.parent / "_shared_content" / "integration-detection.md").write_text("other\n")
    cm.REUSABLE.clear()
    with pytest.raises(SystemExit):
        run(docs, "--only", "integration", "--gitbook-includes", "--write")


def test_relative_link_in_shared_content_is_reported(docs, capsys):
    root = docs.parent / "_shared_content" / "integration"
    root.mkdir(parents=True)
    (root / "rel.md").write_text("See [guide](../guide.md), ![x](img.png) and [ok](/xdr/events.md)\n")
    (docs / "integration" / "p.md").write_text("{!_shared_content/integration/rel.md!}\n")
    run(docs, "--only", "integration", "--gitbook-includes")
    err = capsys.readouterr().err
    assert "relative link in shared content, use an absolute link: ../guide.md" in err
    assert "img.png" in err and "events.md" not in err
    assert cm.stats["relative links in shared content (use an absolute link in the source)"] == 2


def test_since_is_refused_with_gitbook_includes(docs):
    with pytest.raises(SystemExit):
        run(docs, "--since", "HEAD", "--gitbook-includes")


def test_includes_in_multiline_inline_code_are_kept(docs):
    text = "Write `the line\n{!_shared_content/x.md!}\nin a page` to include.\n\n{!_shared_content/x.md!}"
    out = cm.sub_outside_code(cm.INCLUDE_RE, lambda m: "DONE", text)
    assert out == "Write `the line\n{!_shared_content/x.md!}\nin a page` to include.\n\nDONE"


def test_gitbook_includes_keep_nested_generated_include(docs):
    root = docs.parent / "_shared_content"
    (root / "generated").mkdir(parents=True)
    (root / "generated" / "g.md").write_text("generated\n")
    (root / "outer.md").write_text("Outer\n\n{!_shared_content/generated/g.md!}\n")
    (docs / "integration" / "page.md").write_text("{!_shared_content/outer.md!}\n")
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    assert (docs / "integration" / ".gitbook" / "includes" / "outer.md").read_text() == (
        "Outer\n\n{!_shared_content/generated/g.md!}\n"
    )


def test_gitbook_includes_are_refreshed_from_source_after_conversion(shared, docs, capsys):
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    src = docs.parent / "_shared_content" / "integration" / "detection.md"
    src.write_text("## Detection changed\n")
    cm.REUSABLE.clear()
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    assert "2 file(s) converted" in capsys.readouterr().out  # detection + outer, which embeds it
    include = docs / "integration" / ".gitbook" / "includes" / "integration-detection.md"
    assert include.read_text() == "## Detection changed\n"


def test_gitbook_includes_dry_run_writes_nothing(shared, docs, capsys):
    run(docs, "--only", "integration", "--gitbook-includes")
    assert "{!" in shared.read_text()
    assert not (docs / "integration" / ".gitbook").exists()
    assert "3 file(s) to convert" in capsys.readouterr().out  # page + 2 reusable contents


def test_gitbook_includes_is_idempotent(shared, docs, capsys):
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    cm.REUSABLE.clear()
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    assert "0 file(s) converted" in capsys.readouterr().out


def test_inline_and_gitbook_includes_are_exclusive(docs):
    with pytest.raises(SystemExit):
        run(docs, "--inline-includes", "--gitbook-includes")


def test_metadata_lines_become_front_matter():
    text = "uuid: 1234\nname: Akamai WAF\ntype: intake\n\n## Overview\n"
    assert cm.wrap_metadata(text) == "---\nuuid: 1234\nname: Akamai WAF\ntype: intake\n---\n\n## Overview\n"


def test_metadata_value_that_is_not_valid_yaml_is_quoted():
    text = 'uuid: 1234\nname: Akamai: "WAF"\n\nText'
    out = cm.wrap_metadata(text)
    assert out == '---\nuuid: 1234\nname: "Akamai: \\"WAF\\""\n---\n\nText'
    assert cm.yaml.safe_load(out.split("---")[1]) == {"uuid": 1234, "name": 'Akamai: "WAF"'}


def test_front_matter_is_left_as_is():
    text = "---\nuuid: 1234\n---\n\n## Overview\n"
    assert cm.wrap_metadata(text) == text
    assert cm.wrap_metadata(cm.wrap_metadata("uuid: 1\n\nText")) == "---\nuuid: 1\n---\n\nText"


def test_page_without_metadata_is_left_as_is():
    for text in ("# Title\n\nuuid: 1234\n", "Some text\n", "", "[Link](x.md): text\n"):
        assert cm.wrap_metadata(text) == text


def test_invalid_metadata_is_reported_and_left_as_is(capsys):
    text = "uuid: 1234\nnot a key\n\nText"
    assert cm.wrap_metadata(text) == text
    assert "not valid YAML" in capsys.readouterr().err


def test_metadata_is_wrapped_by_convert(docs):
    page = docs / "integration" / "categories" / "page.md"
    out = cm.convert("uuid: 1234\nname: Page\n\n!!! note\n    Body\n", page, docs, docs.parent, False)
    assert out.startswith("---\nuuid: 1234\nname: Page\n---\n\n{% hint style=\"info\" %}")


@pytest.fixture
def generated(docs):
    root = docs.parent / "_shared_content" / "operations_center"
    (root / "integrations" / "generated").mkdir(parents=True)
    (root / "integrations" / "generated_assets_documentation").mkdir()
    (root / "detection" / "generated").mkdir(parents=True)
    (root / "integrations" / "generated" / "u-1.md").write_text(
        "### Events { data-search-exclude }\n\n=== \"a.json\"\n\n    Sample\n"
    )
    (root / "integrations" / "generated" / "u-1_sample.md").write_text("### Raw\n")
    (root / "integrations" / "generated_assets_documentation" / "okta_user.md").write_text("## Okta\n")
    (root / "detection" / "generated" / "suggested_rules_u-1_do_not_edit_manually.md").write_text(
        '[Navigator](https://x){ .md-button }\n??? abstract "Rule"\n    Text\n'
    )
    page = docs / "integration" / "categories" / "page.md"
    page.write_text(
        "{!_shared_content/operations_center/integrations/generated/u-1.md!}\n"
        "{!_shared_content/operations_center/integrations/generated/u-1_sample.md!}\n"
        "{!_shared_content/operations_center/integrations/generated_assets_documentation/okta_user.md!}\n"
        "{!_shared_content/operations_center/detection/generated/suggested_rules_u-1_do_not_edit_manually.md!}\n"
    )
    return page


def owned_includes(docs):
    """Pre-create the intake and asset includes as the generators would write them."""
    includes = docs / "integration" / ".gitbook" / "includes"
    for name in ("intakes/u-1.md", "intakes/u-1_sample.md", "asset_connectors/okta_user.md"):
        (includes / name).parent.mkdir(parents=True, exist_ok=True)
        (includes / name).write_text("GEN\n")
    return includes


def test_owned_includes_are_linked_when_the_generator_wrote_them(generated, docs):
    includes = owned_includes(docs)
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    assert generated.read_text() == (
        '{% include "../.gitbook/includes/intakes/u-1.md" %}\n'
        '{% include "../.gitbook/includes/intakes/u-1_sample.md" %}\n'
        '{% include "../.gitbook/includes/asset_connectors/okta_user.md" %}\n'
        '{% include "../.gitbook/includes/detection/suggested_rules_u-1.md" %}\n'
    )
    for name in ("intakes/u-1.md", "intakes/u-1_sample.md", "asset_connectors/okta_user.md"):
        assert (includes / name).read_text() == "GEN\n"
    rules = (includes / "detection" / "suggested_rules_u-1.md").read_text()
    assert rules == "[Navigator](https://x)\n<details>\n<summary>Rule</summary>\n\nText\n\n</details>\n"
    assert cm.stats["generated includes -> GitBook reusable content {% include %}"] == 4


def test_owned_includes_are_kept_when_missing(generated, docs, capsys):
    before = generated.read_text().split("\n")
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    assert generated.read_text().split("\n")[:3] == before[:3]
    assert generated.read_text().split("\n")[3] == (
        '{% include "../.gitbook/includes/detection/suggested_rules_u-1.md" %}'
    )
    includes = docs / "integration" / ".gitbook" / "includes"
    assert not (includes / "intakes").exists()
    assert not (includes / "asset_connectors").exists()
    assert cm.stats["generated includes not produced yet (run the generator)"] == 3
    assert "run the generator" in capsys.readouterr().err


def test_generated_includes_are_kept_without_the_option(generated, docs):
    before = generated.read_text()
    run(docs, "--only", "integration", "--gitbook-includes", "--write")
    assert generated.read_text() == before
    assert not (docs / "integration" / ".gitbook" / "includes" / "intakes").exists()


def test_owned_include_is_linked_without_its_shared_content_source(generated, docs):
    includes = owned_includes(docs)
    shared = docs.parent / "_shared_content/operations_center/integrations"
    for f in (shared / "generated").glob("*.md"):
        f.unlink()
    (shared / "generated_assets_documentation" / "okta_user.md").unlink()
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    assert generated.read_text().split("\n")[:3] == [
        '{% include "../.gitbook/includes/intakes/u-1.md" %}',
        '{% include "../.gitbook/includes/intakes/u-1_sample.md" %}',
        '{% include "../.gitbook/includes/asset_connectors/okta_user.md" %}',
    ]
    assert (includes / "intakes" / "u-1.md").read_text() == "GEN\n"
    assert "includes not found" not in cm.stats


def test_owned_include_without_source_nor_file_is_not_produced_yet(generated, docs):
    shared = docs.parent / "_shared_content/operations_center/integrations"
    for f in (shared / "generated").glob("*.md"):
        f.unlink()
    (shared / "generated_assets_documentation" / "okta_user.md").unlink()
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    assert cm.stats["generated includes not produced yet (run the generator)"] == 3
    assert "includes not found" not in cm.stats


@pytest.mark.parametrize("extra", [(), ("--generated-includes",)])
def test_owned_include_files_are_never_converted_as_pages(docs, extra):
    includes = docs / "integration" / ".gitbook" / "includes"
    (includes / "intakes").mkdir(parents=True)
    (includes / "asset_connectors").mkdir()
    sample = includes / "intakes" / "u-1_sample.md"
    asset = includes / "asset_connectors" / "okta_user.md"
    sample.write_bytes(b"a\r\nb\nc\n")
    asset.write_bytes(b"!!! note\n    x\n")
    run(docs, "--only", "integration", "--gitbook-includes", *extra, "--write")
    assert sample.read_bytes() == b"a\r\nb\nc\n"
    assert asset.read_bytes() == b"!!! note\n    x\n"


def test_owned_include_files_are_skipped_with_a_deeper_docs_root(docs):
    includes = docs / "integration" / ".gitbook" / "includes"
    (includes / "intakes").mkdir(parents=True)
    (includes / "asset_connectors").mkdir()
    sample = includes / "intakes" / "u-1_sample.md"
    asset = includes / "asset_connectors" / "okta_user.md"
    sample.write_bytes(b"a\r\nb\nc\n")
    asset.write_bytes(b"!!! note\n    x\n")
    cm.main([str(docs / "integration"), "--repo-root", str(docs.parent), "--gitbook-includes", "--write"])
    assert sample.read_bytes() == b"a\r\nb\nc\n"
    assert asset.read_bytes() == b"!!! note\n    x\n"


def test_owned_includes_are_not_refreshed_from_their_source(generated, docs):
    includes = owned_includes(docs)
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    source = docs.parent / "_shared_content/operations_center/integrations/generated_assets_documentation/okta_user.md"
    source.write_text("## Okta v2\n")
    cm.REUSABLE.clear()
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    assert (includes / "asset_connectors" / "okta_user.md").read_text() == "GEN\n"


def test_suggested_rules_are_still_refreshed_from_their_source(generated, docs):
    owned_includes(docs)
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    source = docs.parent / "_shared_content/operations_center/detection/generated/suggested_rules_u-1_do_not_edit_manually.md"
    source.write_text("New rules\n")
    cm.REUSABLE.clear()
    run(docs, "--only", "integration", "--gitbook-includes", "--generated-includes", "--write")
    assert (docs / "integration/.gitbook/includes/detection/suggested_rules_u-1.md").read_text() == "New rules\n"


def test_generated_includes_need_gitbook_includes(docs):
    with pytest.raises(SystemExit):
        run(docs, "--generated-includes")


def test_empty_inline_code_cell_becomes_an_empty_cell():
    out = cm.convert_inline("| Kind | `` |\n| Type | `info` |\n", Path("x.md"), Path("docs"))
    assert out == "| Kind |  |\n| Type | `info` |\n"


def test_pipe_in_inline_code_in_a_table_is_escaped():
    out = cm.convert_inline("| `a || b` | `c` | d |\n", Path("x.md"), Path("docs"))
    assert out == "| `a \\|\\| b` | `c` | d |\n"


def test_escaped_pipe_in_inline_code_is_kept():
    text = "| `a \\| b` | c |\n"
    assert cm.convert_inline(text, Path("x.md"), Path("docs")) == text


def test_pipes_outside_tables_and_in_code_blocks_are_kept():
    text = "Use `a | b` here.\n\n```\n| `a | b` | `` |\n```\n"
    assert cm.convert_inline(text, Path("x.md"), Path("docs")) == text


def test_heading_attributes_are_removed_but_not_anchors():
    out = cm.convert_inline("### Raw { data-search-exclude }\n## Keep {#anchor}\n## B {: .x }\n", Path("x.md"), Path("docs"))
    assert out == "### Raw\n## Keep {#anchor}\n## B\n"
