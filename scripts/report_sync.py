"""Report conflicts and manual actions of a GitBook sync to the `gitbook-sync` issue.

Usage: report_sync.py <sync.log> <sync exit status> <run url>
"""

import os
import re
import subprocess
import sys
from datetime import datetime, timezone

LOG_LINE = re.compile(r"^\s*(!|conflict:|new:|deleted at source:)")
CONFLICT = re.compile(r"^\s*conflict:")


def main() -> None:
    log_path, status, run_url = sys.argv[1:4]
    lines = open(log_path, encoding="utf-8").read().splitlines() if os.path.exists(log_path) else []
    # Only the port_changes.py report counts: conversion warnings ("  ! link target not found: ...")
    # share the "!" marker but are not actions.
    start = next((i for i, line in enumerate(lines) if line.startswith("Porting ")), None)
    report = []
    if start is not None:
        for line in lines[start + 1 :]:
            if not line.startswith(" "):
                break
            report.append(line)
    conflict = any(CONFLICT.match(line) for line in report)
    manual = any(line.lstrip().startswith("!") for line in report)
    if status == "0" and not manual:
        print("Clean sync, nothing to report.")
        return

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    body = [f"GitBook sync of {now} UTC: [full log]({run_url})", ""]
    if conflict:
        body += [
            "**Conflicts: the sync is blocked until they are resolved.**",
            "Locally: `scripts/sync_from_branch.sh main`, resolve the `<<<<<<<` markers, then `FINISH=1 scripts/sync_from_branch.sh main`.",
            "",
        ]
    # Failures before the report (no "Porting" block) fall back to the end of the log.
    excerpt = [line for line in report if LOG_LINE.match(line)][:100] or lines[-100:]
    body += ["```", *excerpt, "```"]
    text = "\n".join(body) + "\n"

    def gh(*args: str) -> str:
        return subprocess.run(["gh", *args], input=text, text=True, capture_output=True, check=True).stdout.strip()

    gh("label", "create", "gitbook-sync", "--color", "FBCA04", "--force")
    number = subprocess.run(
        ["gh", "issue", "list", "--label", "gitbook-sync", "--state", "open", "--json", "number", "-q", ".[0].number"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    if number:
        gh("issue", "comment", number, "-F", "-")
    else:
        gh("issue", "create", "--title", "GitBook sync: action required", "--label", "gitbook-sync", "-F", "-")


if __name__ == "__main__":
    main()
