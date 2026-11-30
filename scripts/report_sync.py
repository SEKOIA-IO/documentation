"""Report conflicts and manual actions of a GitBook sync run as a GitHub issue.

Reads the log printed by scripts/port_changes.py. If the sync failed or needs a
manual action, comments on the open issue labelled `gitbook-sync`, or creates it.
"""

import argparse
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

LABEL = "gitbook-sync"
MANUAL_ACTION = re.compile(r"^\s*!")
CONFLICT = re.compile(r"^\s*conflict:")
REPORTED_LINE = re.compile(r"^\s*(!|conflict:|new:|deleted at source:)")
MAX_LOG_LINES = 100


def build_body(log: str, run_url: str, now: datetime) -> str:
    lines = log.splitlines()
    out = [f"GitBook sync of {now:%Y-%m-%d %H:%M} UTC: [full log]({run_url})", ""]
    if any(CONFLICT.match(line) for line in lines):
        out += [
            "**Conflicts: the sync is blocked until they are resolved.**",
            "Locally: `scripts/sync_from_branch.sh main`, resolve the `<<<<<<<` markers, "
            "then `FINISH=1 scripts/sync_from_branch.sh main`.",
            "",
        ]
    excerpt = [line for line in lines if REPORTED_LINE.match(line)][:MAX_LOG_LINES]
    out += ["```", *excerpt, "```"]
    return "\n".join(out) + "\n"


def needs_report(status: int, log: str) -> bool:
    return status != 0 or any(MANUAL_ACTION.match(line) for line in log.splitlines())


def publish(body: str) -> None:
    subprocess.run(
        ["gh", "label", "create", LABEL, "--color", "FBCA04", "--force"],
        check=True,
        capture_output=True,
    )
    issues = subprocess.run(
        ["gh", "issue", "list", "--label", LABEL, "--state", "open", "--json", "number", "-q", ".[0].number"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if issues:
        subprocess.run(["gh", "issue", "comment", issues, "-F", "-"], input=body, text=True, check=True)
    else:
        subprocess.run(
            ["gh", "issue", "create", "--title", "GitBook sync: action required", "--label", LABEL, "-F", "-"],
            input=body,
            text=True,
            check=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log", type=Path, required=True, help="sync log to read")
    parser.add_argument("--status", type=int, required=True, help="exit status of the sync")
    parser.add_argument("--run-url", required=True, help="URL of the workflow run")
    parser.add_argument("--dry-run", action="store_true", help="print the body instead of calling gh")
    args = parser.parse_args()

    log = args.log.read_text(encoding="utf-8") if args.log.exists() else ""
    if not needs_report(args.status, log):
        print("Clean sync, nothing to report.")
        return 0

    body = build_body(log, args.run_url, datetime.now(timezone.utc))
    if args.dry_run:
        print(body, end="")
    else:
        publish(body)
    return 0


if __name__ == "__main__":
    sys.exit(main())
