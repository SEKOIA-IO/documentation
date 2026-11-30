"""Report conflicts and manual actions of a GitBook sync to the `gitbook-sync` issue.

Usage: report_sync.py <sync.log> <sync exit status> <run url>
"""

import os
import re
import subprocess
import sys
from datetime import datetime, timezone

LOG_LINE = re.compile(r"^\s*(!|conflict:|new:|deleted at source:)")


def main() -> None:
    log_path, status, run_url = sys.argv[1:4]
    lines = open(log_path, encoding="utf-8").read().splitlines() if os.path.exists(log_path) else []
    conflict = any(re.match(r"^\s*conflict:", line) for line in lines)
    if status == "0" and not any(line.lstrip().startswith("!") for line in lines):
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
    # The port_changes.py report ("Porting ..." then indented lines) comes first: conversion
    # warnings printed before it can be numerous and must not push the conflicts out.
    start = next((i for i, line in enumerate(lines) if line.startswith("Porting ")), len(lines))
    end = start + 1
    while end < len(lines) and lines[end].startswith(" "):
        end += 1
    report = [line for line in lines[start + 1:end] if LOG_LINE.match(line)]
    others = [line for line in lines[:start] + lines[end:] if LOG_LINE.match(line)]
    excerpt = (report + others)[:100]
    omitted = len(report) + len(others) - len(excerpt)
    body += ["```", *excerpt, "```"]
    if omitted:
        body.append(f"{omitted} more line(s) in the full log.")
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
