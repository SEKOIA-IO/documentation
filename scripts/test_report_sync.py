"""Tests of report_sync.py. Run with: python3 -m unittest discover -s scripts"""

import os
import unittest
from unittest import mock
from datetime import datetime, timedelta, timezone

from report_sync import MAX_EXCERPT, REMIND_DAYS, excerpt_of, fingerprint_of, has_manual_update, is_already_reported, parse_report, source_diff_url

NOW = datetime(2026, 12, 7, 9, 0, tzinfo=timezone.utc)
CONFLICT_LOG = [
    "Porting main (1a2b3c4d..5e6f7a8b)",
    "  conflict: 1",
    "    ! docs/a.md",
    "  new: 1",
    "    - docs/b.md",
]


def stamp(days_ago: int) -> str:
    return (NOW - timedelta(days=days_ago)).strftime("%Y-%m-%dT%H:%M:%SZ")


class ParseReportTests(unittest.TestCase):
    def test_conflict_is_detected(self):
        _, conflict, manual = parse_report(CONFLICT_LOG)
        self.assertTrue(conflict)
        self.assertTrue(manual)

    def test_clean_log_needs_no_action(self):
        _, conflict, manual = parse_report(["Porting main (1a2b3c4d..5e6f7a8b)", "  applied: 2"])
        self.assertFalse(conflict)
        self.assertFalse(manual)

    def test_conversion_warning_outside_action_block_is_not_an_action(self):
        lines = ["  ! link target not found: x.md", "Porting main (1a2b3c4d..5e6f7a8b)", "  applied: 2"]
        _, _, manual = parse_report(lines)
        self.assertFalse(manual)


DETACHED_LOG = [
    "Porting main (1a2b3c4d..5e6f7a8b)",
    "  applied: 1",
    "    - docs/c.md",
    "  manual: 1",
    "    ! docs/page.md: update it in GitBook, its source _shared_content/x.md was changed at source (detached include; diff of the source below)",
    "      | @@ -1 +1 @@",
    "      | -old line",
    "      | +new line",
]


class DetachedIncludeTests(unittest.TestCase):
    def test_detached_include_needs_a_manual_action(self):
        _, conflict, manual = parse_report(DETACHED_LOG)
        self.assertFalse(conflict)
        self.assertTrue(manual)

    def test_issue_shows_the_page_and_the_diff_of_the_source(self):
        report, _, _ = parse_report(DETACHED_LOG)
        excerpt = excerpt_of(report, DETACHED_LOG)
        self.assertIn("  manual: 1", excerpt)
        self.assertIn(DETACHED_LOG[4], excerpt)
        self.assertIn("      | +new line", excerpt)
        self.assertNotIn("    - docs/c.md", excerpt)

    def test_issue_with_a_manual_update_stays_open(self):
        body = "\n".join(["```", *DETACHED_LOG, "```"])
        self.assertTrue(has_manual_update({"body": "conflicts", "comments": [{"body": body}]}))

    def test_issue_with_conflicts_only_can_be_closed(self):
        body = "\n".join(["```", *CONFLICT_LOG, "```"])
        self.assertFalse(has_manual_update({"body": body, "comments": []}))


class ExcerptTests(unittest.TestCase):
    def test_long_excerpt_is_truncated_with_an_explicit_line(self):
        diff = [f"      | +line {i}" for i in range(150)]
        lines = DETACHED_LOG[:5] + diff
        report, _, _ = parse_report(lines)
        excerpt = excerpt_of(report, lines)
        # header, "manual: 1" and the "!" line ("applied" lines are not shown), then the diff
        self.assertEqual(len(excerpt), MAX_EXCERPT + 1)
        self.assertEqual(excerpt[-1], "… truncated (53 more lines): see the full source diff on main and the full log")

    def test_source_diff_link_points_to_the_ported_range(self):
        report, _, _ = parse_report(DETACHED_LOG)
        with mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "org/repo", "GITHUB_SERVER_URL": "https://github.com"}):
            self.assertEqual(source_diff_url(report), "https://github.com/org/repo/compare/1a2b3c4d...5e6f7a8b")

    def test_short_excerpt_is_not_truncated(self):
        report, _, _ = parse_report(DETACHED_LOG)
        self.assertFalse(excerpt_of(report, DETACHED_LOG)[-1].startswith("… truncated"))

    def test_log_without_report_falls_back_to_its_end(self):
        lines = [f"Traceback line {i}" for i in range(150)]
        report, _, _ = parse_report(lines)
        self.assertEqual(excerpt_of(report, lines), lines[-MAX_EXCERPT:])


class FingerprintTests(unittest.TestCase):
    def test_commit_range_and_counts_do_not_change_fingerprint(self):
        other = ["Porting main (9f8e7d6c..0a1b2c3d)", "  conflict: 1", "    ! docs/a.md", "  applied: 7"]
        first = parse_report(CONFLICT_LOG)
        second = parse_report(other)
        self.assertEqual(fingerprint_of(first[0], first[1], CONFLICT_LOG), fingerprint_of(second[0], second[1], other))

    def test_new_action_changes_fingerprint(self):
        more = [*CONFLICT_LOG, "    ! docs/c.md"]
        first = parse_report(CONFLICT_LOG)
        second = parse_report(more)
        self.assertNotEqual(fingerprint_of(first[0], first[1], CONFLICT_LOG), fingerprint_of(second[0], second[1], more))


class IsAlreadyReportedTests(unittest.TestCase):
    def test_identical_recent_report_is_skipped(self):
        self.assertTrue(is_already_reported([(stamp(1), "abc")], "abc", NOW))

    def test_identical_report_is_repeated_after_remind_days(self):
        self.assertFalse(is_already_reported([(stamp(REMIND_DAYS + 1), "abc")], "abc", NOW))

    def test_different_actions_are_reported_at_once(self):
        self.assertFalse(is_already_reported([(stamp(1), "abc")], "def", NOW))

    def test_no_previous_report_is_reported(self):
        self.assertFalse(is_already_reported([], "abc", NOW))


if __name__ == "__main__":
    unittest.main()
