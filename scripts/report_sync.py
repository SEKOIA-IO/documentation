"""Report conflicts and manual actions of a GitBook sync to the `gitbook-sync` issue.

Usage: report_sync.py <sync.log> <sync exit status> <run url>

GITBOOK_SYNC_NOTIFY (comma-separated GitHub logins): assigned to the issue and mentioned in
every report, so that they get a notification. If a login cannot be assigned, the issue is
created without assignee (the mention still notifies).

The same actions are not reported again for REMIND_DAYS days: each report carries a fingerprint
of its actions, compared with the last report in the issue. A clean sync closes the open issue,
so that a later conflict opens a new one, except when the issue reports a manual update of a
detached include: that issue stays open until it is closed by hand.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

# "manual:" and "|" (diff of its source): a detached include, whose page is updated by hand
LOG_LINE = re.compile(r"^\s*(!|\||conflict:|new:|deleted at source:|manual:)")
# Blocks of the sync log that list actions: the port_changes.py report and the pages that
# sync_from_branch.sh could not add to a SUMMARY.md
ACTION_BLOCKS = ("Porting ", "== Pages still missing from SUMMARY.md")
REMIND_DAYS = 7
MAX_EXCERPT = 100   # lines of the log shown in the issue
RANGE = re.compile(r"^Porting \S+ \(([0-9a-f]+)\.\.([0-9a-f]+)\)")
FINGERPRINT = re.compile(r"<!-- gitbook-sync:([0-9a-f]+) -->")
CONFLICT = re.compile(r"^\s*conflict:")
DETACHED = re.compile(r"^\s*manual:")


def parse_report(lines: list[str]) -> tuple[list[str], bool, bool]:
    """Return the action blocks of the log, whether one is a conflict, and whether one needs a manual action."""
    report = []
    for i, line in enumerate(lines):
        if line.startswith(ACTION_BLOCKS):
            if report:
                report.append("")
            report.append(line)
            for following in lines[i + 1 :]:
                if not following.startswith(" "):
                    break
                report.append(following)
    conflict = any(CONFLICT.match(line) for line in report)
    manual = any(line.lstrip().startswith("!") for line in report)
    return report, conflict, manual


def excerpt_of(report: list[str], lines: list[str]) -> list[str]:
    """Lines of the action blocks shown in the issue, at most MAX_EXCERPT, then a line saying how
    many were left out; failures before the report (no "Porting" block) fall back to the end of
    the log."""
    excerpt = [line for line in report if not line or line.startswith(ACTION_BLOCKS) or LOG_LINE.match(line)]
    if not any(LOG_LINE.match(line) for line in excerpt):
        return lines[-MAX_EXCERPT:]
    if len(excerpt) <= MAX_EXCERPT:
        return excerpt
    more = len(excerpt) - MAX_EXCERPT
    return excerpt[:MAX_EXCERPT] + [f"… truncated ({more} more lines): see the full source diff on main and the full log"]


def source_diff_url(report: list[str]) -> "str | None":
    """Comparison on GitHub of the source range ported by the sync, when run in GitHub Actions."""
    repo, server = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GITHUB_SERVER_URL", "https://github.com")
    ranges = [m.groups() for line in report if (m := RANGE.match(line))]
    return f"{server}/{repo}/compare/{ranges[0][0]}...{ranges[0][1]}" if repo and ranges else None


def fingerprint_of(report: list[str], conflict: bool, lines: list[str]) -> str:
    # Fingerprint of the actions only: the commit range and the counts change on every run
    actions = sorted({line.strip() for line in report if line.lstrip().startswith("!")}) or lines[-20:]
    return hashlib.sha1("\n".join([str(conflict), *actions]).encode()).hexdigest()[:16]


def previous_fingerprints(issue: dict) -> list[tuple[str, str]]:
    bodies = [(c["createdAt"], c["body"]) for c in issue["comments"]] + [(issue["createdAt"], issue["body"])]
    return [(date, m.group(1)) for date, body in bodies if (m := FINGERPRINT.search(body or ""))]


def is_already_reported(previous: list[tuple[str, str]], fingerprint: str, now: datetime) -> bool:
    if not previous:
        return False
    date, last = max(previous)
    age = now - datetime.fromisoformat(date.replace("Z", "+00:00"))
    return last == fingerprint and age < timedelta(days=REMIND_DAYS)


def has_manual_update(issue: dict) -> bool:
    """Whether the issue reports a manual update (a detached include whose source changed)."""
    bodies = [issue.get("body") or ""] + [c.get("body") or "" for c in issue.get("comments", [])]
    return any(DETACHED.match(line) for body in bodies for line in body.splitlines())


def gh(*args: str, text: "str | None" = None) -> str:
    return subprocess.run(["gh", *args], input=text, text=True, capture_output=True, check=True).stdout.strip()


def open_issue_number() -> str:
    return gh("issue", "list", "--label", "gitbook-sync", "--state", "open", "--json", "number", "-q", ".[0].number")


def main() -> None:
    log_path, status, run_url = sys.argv[1:4]
    lines = open(log_path, encoding="utf-8").read().splitlines() if os.path.exists(log_path) else []
    # Only the action blocks count: conversion warnings ("  ! link target not found: ...")
    # share the "!" marker but are not actions.
    report, conflict, manual = parse_report(lines)
    number = open_issue_number()
    if status == "0" and not manual:
        if number and has_manual_update(json.loads(gh("issue", "view", number, "--json", "body,comments"))):
            # The page is updated by hand: a clean sync does not mean it was done
            print(f"Clean sync: issue #{number} kept open (manual update to do, close it by hand).")
        elif number:
            gh("issue", "close", number, "--comment", f"Clean sync again ({run_url}): closing.")
            print(f"Clean sync: issue #{number} closed.")
        else:
            print("Clean sync, nothing to report.")
        return

    notify = [login.strip() for login in os.environ.get("GITBOOK_SYNC_NOTIFY", "").split(",") if login.strip()]
    now = datetime.now(timezone.utc)
    mentions = " ".join(f"@{login}" for login in notify)
    body = [f"{mentions} GitBook sync of {now:%Y-%m-%d %H:%M} UTC: [full log]({run_url})".strip(), ""]
    if conflict:
        body += [
            "**Conflicts: the sync is blocked until they are resolved.**",
            "Locally: `scripts/sync_from_branch.sh main`, resolve the `<<<<<<<` markers, then `FINISH=1 scripts/sync_from_branch.sh main`.",
            "",
        ]
    if any(DETACHED.match(line) for line in report):
        body += [
            "**Manual update: the source of a detached include changed on main.** Apply the diff below to the page in GitBook (`migration/detached_includes.tsv`).",
            "",
        ]
    excerpt = excerpt_of(report, lines)
    body += ["```", *excerpt, "```"]
    if excerpt and excerpt[-1].startswith("… truncated") and (url := source_diff_url(report)):
        body += ["", f"Full source diff on main: {url}"]
    fingerprint = fingerprint_of(report, conflict, lines)
    body += ["", f"<!-- gitbook-sync:{fingerprint} -->"]
    text = "\n".join(body) + "\n"

    gh("label", "create", "gitbook-sync", "--color", "FBCA04", "--force")
    if number:
        issue = json.loads(gh("issue", "view", number, "--json", "body,createdAt,comments"))
        if is_already_reported(previous_fingerprints(issue), fingerprint, now):
            print(f"Same actions as in issue #{number} within {REMIND_DAYS} days: not reported again.")
            return
        gh("issue", "comment", number, "-F", "-", text=text)
        return
    create = ["issue", "create", "--title", "GitBook sync: action required", "--label", "gitbook-sync", "-F", "-"]
    try:
        gh(*create, *[arg for login in notify for arg in ("--assignee", login)], text=text)
    except subprocess.CalledProcessError as error:
        if not notify:
            raise
        print(f"Could not assign {', '.join(notify)} ({error.stderr.strip()}): issue created without assignee.")
        gh(*create, text=text)


if __name__ == "__main__":
    main()
