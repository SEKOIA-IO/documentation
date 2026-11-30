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
    body += ["```", *[line for line in lines if LOG_LINE.match(line)][:100], "```"]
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
