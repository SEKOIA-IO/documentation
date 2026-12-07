"""Report conflicts and manual actions of a GitBook sync to the `gitbook-sync` issue.

Usage: report_sync.py <sync.log> <sync exit status> <run url>

GITBOOK_SYNC_NOTIFY (comma-separated GitHub logins): assigned to the issue and mentioned in
every report, so that they get a notification. If a login cannot be assigned, the issue is
created without assignee (the mention still notifies).

The same actions are not reported again for REMIND_DAYS days: each report carries a fingerprint
of its actions, compared with the last report in the issue.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

LOG_LINE = re.compile(r"^\s*(!|conflict:|new:|deleted at source:)")
# Blocks of the sync log that list actions: the port_changes.py report and the pages that
# sync_from_branch.sh could not add to a SUMMARY.md
ACTION_BLOCKS = ("Porting ", "== Pages still missing from SUMMARY.md")
REMIND_DAYS = 7
FINGERPRINT = re.compile(r"<!-- gitbook-sync:([0-9a-f]+) -->")
CONFLICT = re.compile(r"^\s*conflict:")


def main() -> None:
    log_path, status, run_url = sys.argv[1:4]
    lines = open(log_path, encoding="utf-8").read().splitlines() if os.path.exists(log_path) else []
    # Only the action blocks count: conversion warnings ("  ! link target not found: ...")
    # share the "!" marker but are not actions.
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
    if status == "0" and not manual:
        print("Clean sync, nothing to report.")
        return

    notify = [login.strip() for login in os.environ.get("GITBOOK_SYNC_NOTIFY", "").split(",") if login.strip()]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    mentions = " ".join(f"@{login}" for login in notify)
    body = [f"{mentions} GitBook sync of {now} UTC: [full log]({run_url})".strip(), ""]
    if conflict:
        body += [
            "**Conflicts: the sync is blocked until they are resolved.**",
            "Locally: `scripts/sync_from_branch.sh main`, resolve the `<<<<<<<` markers, then `FINISH=1 scripts/sync_from_branch.sh main`.",
            "",
        ]
    # Failures before the report (no "Porting" block) fall back to the end of the log.
    excerpt = [line for line in report if not line or line.startswith(ACTION_BLOCKS) or LOG_LINE.match(line)]
    excerpt = excerpt[:100] if any(LOG_LINE.match(line) for line in excerpt) else lines[-100:]
    body += ["```", *excerpt, "```"]
    # Fingerprint of the actions only: the commit range and the counts change on every run
    actions = sorted({line.strip() for line in report if line.lstrip().startswith("!")}) or lines[-20:]
    fingerprint = hashlib.sha1("\n".join([str(conflict), *actions]).encode()).hexdigest()[:16]
    body += ["", f"<!-- gitbook-sync:{fingerprint} -->"]
    text = "\n".join(body) + "\n"

    def gh(*args: str) -> str:
        return subprocess.run(["gh", *args], input=text, text=True, capture_output=True, check=True).stdout.strip()

    gh("label", "create", "gitbook-sync", "--color", "FBCA04", "--force")
    number = subprocess.run(
        ["gh", "issue", "list", "--label", "gitbook-sync", "--state", "open", "--json", "number", "-q", ".[0].number"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    if number:
        issue = json.loads(gh("issue", "view", number, "--json", "body,createdAt,comments"))
        reports = [(c["createdAt"], c["body"]) for c in issue["comments"]] + [(issue["createdAt"], issue["body"])]
        reports = [(date, m.group(1)) for date, body in reports if (m := FINGERPRINT.search(body or ""))]
        if reports:
            date, last = max(reports)
            age = datetime.now(timezone.utc) - datetime.fromisoformat(date.replace("Z", "+00:00"))
            if last == fingerprint and age < timedelta(days=REMIND_DAYS):
                print(f"Same actions as the report of {date} in issue #{number}: not reported again.")
                return
        gh("issue", "comment", number, "-F", "-")
        return
    create = ["issue", "create", "--title", "GitBook sync: action required", "--label", "gitbook-sync", "-F", "-"]
    try:
        gh(*create, *[arg for login in notify for arg in ("--assignee", login)])
    except subprocess.CalledProcessError as error:
        if not notify:
            raise
        print(f"Could not assign {', '.join(notify)} ({error.stderr.strip()}): issue created without assignee.")
        gh(*create)


if __name__ == "__main__":
    main()
