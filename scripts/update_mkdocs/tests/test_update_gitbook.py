import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from intake_common import IntakeLoadingError
from update_gitbook import _escape_json_invisible_chars, update_doc


class GitBookGenerationTests(unittest.TestCase):
    def test_generate_includes_with_mixed_samples(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "intakes"
            intake = source / "Example" / "example"
            metadata = intake / "_meta"
            metadata.mkdir(parents=True)
            (metadata / "manifest.yml").write_text(
                yaml.safe_dump({"uuid": "example", "name": "Example"})
            )
            tests = intake / "tests"
            tests.mkdir()
            for name, message in (("json", '{"value": 1}'), ("text", "raw log")):
                (tests / f"{name}.json").write_text(
                    json.dumps({"expected": {"message": message}})
                )

            destination = root / "documentation"
            update_doc(str(source), str(destination))
            includes = destination / "docs" / "integration" / ".gitbook" / "includes" / "intakes"
            content = (includes / "example.md").read_text()
            samples = (includes / "example_sample.md").read_text()
            self.assertIn('{% tab title="json.json" %}', content)
            self.assertIn('{% tab title="text.json" %}', content)
            self.assertIn("```json", samples)
            self.assertIn("```text\nraw log", samples)
            self.assertNotIn('=== "', content + samples)
            self.assertIn("intake-formats/tree/main/Example/example", content)

    def test_custom_section_without_parser_or_tests(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            metadata = root / "intakes" / "Example" / "example" / "_meta"
            metadata.mkdir(parents=True)
            (metadata / "manifest.yml").write_text("uuid: example\n")
            update_doc(str(root / "intakes"), str(root / "output"), "section")
            includes = root / "output" / "section" / ".gitbook" / "includes" / "intakes"
            self.assertTrue((includes / "example.md").is_file())
            self.assertFalse((includes / "example_sample.md").exists())

    def test_escape_and_fence_for_raw_samples(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "intakes"
            intake = source / "Example" / "example"
            metadata = intake / "_meta"
            metadata.mkdir(parents=True)
            (metadata / "manifest.yml").write_text(
                yaml.safe_dump(
                    {
                        "uuid": "example",
                        "data_sources": {'source|name': "line 1 | line 2\nline 3"},
                    }
                )
            )
            tests = intake / "tests"
            tests.mkdir()
            (tests / 'dangerous"a.log.json').write_text(
                json.dumps(
                    {
                        "expected": {
                            "message": "before ``` inside {% dangerous %} and {{ value }}"
                        }
                    }
                )
            )

            destination = root / "documentation"
            update_doc(str(source), str(destination))
            includes = destination / "docs" / "integration" / ".gitbook" / "includes" / "intakes"
            content = (includes / "example.md").read_text()
            samples = (includes / "example_sample.md").read_text()

            self.assertIn("`source\\|name`", content)
            self.assertIn("line 1 \\| line 2<br/>line 3", content)
            self.assertIn('{% tab title="dangerous\\"a.log.json" %}', content)
            self.assertIn("````text", samples)
            self.assertIn("{% dangerous %}", samples)
            self.assertIn("{{ value }}", samples)

    def test_remove_stale_includes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            metadata = root / "intakes" / "Example" / "example" / "_meta"
            metadata.mkdir(parents=True)
            (metadata / "manifest.yml").write_text("uuid: example\n")
            includes = root / "documentation" / "docs" / "integration" / ".gitbook" / "includes" / "intakes"
            includes.mkdir(parents=True)
            (includes / "stale.md").write_text("stale")

            update_doc(str(root / "intakes"), str(root / "documentation"))
            self.assertFalse((includes / "stale.md").exists())
            self.assertTrue((includes / "example.md").exists())

    def test_read_section_root_from_gitbook_config(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            metadata = root / "intakes" / "Example" / "example" / "_meta"
            metadata.mkdir(parents=True)
            (metadata / "manifest.yml").write_text("uuid: example\n")
            (root / "documentation").mkdir()
            (root / "documentation" / ".gitbook.yaml").write_text("root: handbook\n")

            update_doc(str(root / "intakes"), str(root / "documentation"))
            includes = (
                root / "documentation" / "handbook" / ".gitbook" / "includes" / "intakes"
            )
            self.assertTrue((includes / "example.md").exists())

    def test_report_all_invalid_intakes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            module = root / "intakes" / "Example"

            invalid_yaml = module / "invalid_yaml" / "_meta"
            invalid_yaml.mkdir(parents=True)
            (invalid_yaml / "manifest.yml").write_text("uuid: [unclosed\n")

            invalid_json = module / "invalid_json"
            (invalid_json / "_meta").mkdir(parents=True)
            (invalid_json / "_meta" / "manifest.yml").write_text("uuid: invalid_json\n")
            (invalid_json / "tests").mkdir()
            (invalid_json / "tests" / "broken.json").write_text("{bad")

            missing_uuid = module / "missing_uuid" / "_meta"
            missing_uuid.mkdir(parents=True)
            (missing_uuid / "manifest.yml").write_text("name: Missing uuid\n")

            untyped_field = module / "untyped_field"
            (untyped_field / "_meta").mkdir(parents=True)
            (untyped_field / "_meta" / "manifest.yml").write_text("uuid: untyped_field\n")
            (untyped_field / "_meta" / "fields.yml").write_text(
                "custom.field:\n  description: no type here\n"
            )
            (untyped_field / "ingest").mkdir()
            (untyped_field / "ingest" / "parser.yml").write_text(
                yaml.safe_dump(
                    {"stages": {"s": {"actions": [{"set": {"custom.field": "v"}}]}}}
                )
            )

            with self.assertRaises(IntakeLoadingError) as context:
                update_doc(str(root / "intakes"), str(root / "documentation"))

            message = str(context.exception)
            self.assertIn(str(module / "invalid_yaml"), message)
            self.assertIn(str(invalid_json / "tests" / "broken.json"), message)
            self.assertIn(str(missing_uuid / "manifest.yml"), message)
            self.assertIn(f"Field 'custom.field' has no 'type'", message)
            self.assertIn(str(untyped_field), message)

    def _make_intake(self, root, parser=None, fields=None, tests=None, uuid="example"):
        intake = root / "intakes" / "Example" / uuid
        (intake / "_meta").mkdir(parents=True, exist_ok=True)
        (intake / "_meta" / "manifest.yml").write_text(yaml.safe_dump({"uuid": uuid}))
        if parser is not None:
            (intake / "ingest").mkdir(exist_ok=True)
            (intake / "ingest" / "parser.yml").write_text(yaml.safe_dump(parser))
        if fields is not None:
            (intake / "_meta" / "fields.yml").write_text(yaml.safe_dump(fields))
        if tests:
            (intake / "tests").mkdir(exist_ok=True)
            for name, message in tests.items():
                (intake / "tests" / name).write_text(
                    json.dumps({"expected": {"message": message}})
                )
        return intake

    def test_empty_event_values_give_an_empty_cell(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._make_intake(
                root,
                parser={"stages": {"main": {"actions": [{"set": {"event.category": "network"}}]}}},
            )
            update_doc(str(root / "intakes"), str(root / "documentation"), "docs/integration")
            content = (
                root / "documentation" / "docs" / "integration" / ".gitbook" / "includes"
                / "intakes" / "example.md"
            ).read_text()
            self.assertIn("| Kind |  |", content)
            self.assertIn("| Type |  |", content)
            self.assertIn("| Category | `network` |", content)
            self.assertNotIn("``", content)

    def test_intro_links_and_inferred_fields_note(self):
        intro = (
            "This section demonstrates how the raw logs will be transformed by our parsers. "
            "It shows the extracted fields that will be available for use in the "
            "[built-in detection rules](https://docs.sekoia.com/defend/detect/rules-catalog) "
            "and hunting activities in the "
            "[events page](https://docs.sekoia.com/defend/investigate/events). "
            "Understanding these transformations is essential for analysts to create effective "
            "detection mechanisms with "
            "[custom detection rules](https://docs.sekoia.com/defend/detect/sigma) "
            "and to leverage the full potential of the collected data."
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._make_intake(
                root,
                parser={"stages": {"main": {"actions": [{"set": {"event.category": "network"}}]}}},
                tests={"a.json": "hello"},
            )
            update_doc(str(root / "intakes"), str(root / "documentation"), "docs/integration")
            content = (
                root / "documentation" / "docs" / "integration" / ".gitbook" / "includes"
                / "intakes" / "example.md"
            ).read_text()
            self.assertIn(
                '{% hint style="info" %}\n' + intro + "\n{% endhint %}", content
            )
            lines = content.splitlines()
            heading = lines.index("### Extracted Fields")
            self.assertTrue(lines[heading + 2].endswith("Inferred fields are not listed."))

    def _dangling_fixture(self, root, include_name):
        self._make_intake(root, tests={"a.json": "hello"})
        section = root / "documentation" / "docs" / "integration"
        (section / "categories").mkdir(parents=True)
        (section / "categories" / "x.md").write_text(
            f'# X\n\n{{% include "../.gitbook/includes/intakes/{include_name}" %}}\n'
        )
        includes = section / ".gitbook" / "includes" / "intakes"
        includes.mkdir(parents=True)
        (includes / "old.md").write_text("old")
        return includes

    def test_dangling_include_fails_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            includes = self._dangling_fixture(root, "missing.md")
            output = io.StringIO()
            with redirect_stdout(output):
                problems = update_doc(
                    str(root / "intakes"), str(root / "documentation"), "docs/integration"
                )
            self.assertIn(
                "Error: include of an intake that is not generated: "
                "categories/x.md -> ../.gitbook/includes/intakes/missing.md",
                output.getvalue(),
            )
            self.assertEqual(len(problems), 1)
            self.assertIn("categories/x.md -> ../.gitbook/includes/intakes/missing.md", problems[0])
            self.assertTrue((includes / "old.md").exists())
            self.assertFalse((includes / "example.md").exists())

    def test_include_of_a_produced_intake_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            includes = self._dangling_fixture(root, "example.md")
            with redirect_stdout(io.StringIO()):
                problems = update_doc(
                    str(root / "intakes"), str(root / "documentation"), "docs/integration"
                )
            self.assertEqual(problems, [])
            self.assertTrue((includes / "example.md").exists())
            self.assertFalse((includes / "old.md").exists())

    def test_no_sample_file_without_samples(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._make_intake(root)
            update_doc(str(root / "intakes"), str(root / "documentation"), "docs/integration")
            includes = (
                root / "documentation" / "docs" / "integration" / ".gitbook" / "includes" / "intakes"
            )
            self.assertTrue((includes / "example.md").is_file())
            self.assertFalse((includes / "example_sample.md").exists())

    def test_cli_exits_non_zero_on_problems(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._dangling_fixture(root, "missing.md")
            result = subprocess.run(
                [
                    sys.executable,
                    str(Path(__file__).resolve().parents[1] / "update_gitbook.py"),
                    str(root / "intakes"),
                    str(root / "documentation"),
                    "--section-root",
                    "docs/integration",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("missing.md", result.stdout)

    def _generate(self, root, **kwargs):
        self._make_intake(root, **kwargs)
        update_doc(str(root / "intakes"), str(root / "documentation"))
        includes = (
            root / "documentation" / "docs" / "integration" / ".gitbook" / "includes" / "intakes"
        )
        return includes

    def test_default_section_root_is_integration(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            includes = self._generate(root)
            self.assertTrue((includes / "example.md").is_file())

    def test_files_end_with_a_newline(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            includes = self._generate(root, tests={"a.json": "hello"})
            for name in ("example.md", "example_sample.md"):
                self.assertTrue((includes / name).read_text().endswith("\n"), name)

    def test_tabs_and_fences_are_balanced(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            includes = self._generate(
                root,
                tests={'dangerous"a.log.json': "before ``` inside {% dangerous %}", "b.json": "x"},
            )
            for name in ("example.md", "example_sample.md"):
                text = (includes / name).read_text()
                self.assertEqual(text.count("{% tabs %}"), text.count("{% endtabs %}"))
                self.assertEqual(text.count("{% tab "), text.count("{% endtab %}"))
                open_fence = None
                for line in text.splitlines():
                    stripped = line.strip("`")
                    if open_fence is None and line.startswith("```"):
                        open_fence = len(line) - len(line.lstrip("`"))
                    elif open_fence is not None and not stripped and len(line) == open_fence:
                        open_fence = None
                self.assertIsNone(open_fence, name)

    def test_field_description_is_escaped(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            includes = self._generate(
                root,
                parser={"stages": {"main": {"actions": [{"set": {"custom.x": "v"}}]}}},
                fields={"custom.x": {"type": "keyword", "short": "a | b\nc"}},
            )
            self.assertIn(
                "| `custom.x` | `keyword` | a \\| b<br/>c |", (includes / "example.md").read_text()
            )

    def test_code_blocks_use_lf_line_endings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            includes = self._generate(root, tests={"a.json": "line 1\r\nline 2\rline 3"})
            sample = (includes / "example_sample.md").read_bytes()
            self.assertNotIn(b"\r", sample)
            self.assertIn("line 1\nline 2\nline 3", sample.decode("utf-8"))
            self.assertNotIn(b"\r", (includes / "example.md").read_bytes())

    def test_json_blocks_escape_c1_controls_and_line_separators(self):
        value = "a\u0080b\u0099c\u2028d\u2029e \u00e9 \u2019"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            intake = self._make_intake(root)
            (intake / "tests").mkdir()
            (intake / "tests" / "a.json").write_text(
                json.dumps({"expected": {"message": json.dumps({"m": value}), "custom": value}})
            )
            update_doc(str(root / "intakes"), str(root / "documentation"))
            includes = (
                root / "documentation" / "docs" / "integration" / ".gitbook" / "includes"
                / "intakes"
            )
            for name in ("example.md", "example_sample.md"):
                text = (includes / name).read_text(encoding="utf-8")
                for raw in ("\u0080", "\u0099", "\u2028", "\u2029"):
                    self.assertNotIn(raw, text, name)
                for escaped in ("\\u0080", "\\u0099", "\\u2028", "\\u2029"):
                    self.assertIn(escaped, text, name)
                self.assertIn("\u00e9", text, name)
                self.assertIn("\u2019", text, name)

    def test_json_escape_keeps_the_value(self):
        value = {"m": "a\u0080b\u009fc\u2028d\u2029e \u00e9 \u2019 \U0001f600"}
        escaped = _escape_json_invisible_chars(json.dumps(value, ensure_ascii=False, indent=4))
        self.assertEqual(json.loads(escaped), value)
        self.assertFalse(
            any("\u0080" <= char <= "\u009f" or char in "\u2028\u2029" for char in escaped)
        )


if __name__ == "__main__":
    unittest.main()