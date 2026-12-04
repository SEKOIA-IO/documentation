#!/usr/bin/env python3
"""
Full table of docs.sekoia.com (MkDocs) -> GitBook site redirects, to import into
the GitBook site redirects:

  1. every page published by MkDocs before the migration (pre-migration tag), to its
     current location on the GitBook branch (section split, GitBook renames);
  2. the redirects already declared in mkdocs.yml (mkdocs-redirects plugin), whose
     destination is also mapped to its current location;
  3. the pages deleted or deduplicated during the section split (migration/redirects_dedup.csv).

Output: migration/redirects.csv (source = MkDocs path, destination = GitBook URL).
Usage:  python scripts/export_redirects.py
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import section_links as SL  # noqa: E402
from build_summary import Loader  # noqa: E402

OUT = Path("migration/redirects.csv")


def mkdocs_url(docs_rel):
    p = re.sub(r"(^|/)index$", "", docs_rel[:-3])
    return "/" + (p + "/" if p else "")


def gitbook_url(current, site):
    """GitBook URL of a docs/<section>/... file; None if outside any section."""
    return SL.url_of(current[len("docs/"):])


def main():
    site = SL.config()["site_url"].rstrip("/")
    rows, missing = {}, []

    # 1. All pages from before the migration
    before = subprocess.run(["git", "ls-tree", "-r", "--name-only", "pre-migration", "docs"],
                            capture_output=True, text=True, check=True).stdout.split()
    excluded = set()
    cfg_mk = yaml.load(SL.mkdocs_text(), Loader=Loader)
    for line in str(cfg_mk.get("exclude_docs") or "").splitlines():
        if line.strip():
            excluded.add("docs/" + line.strip())
    # Pages created on main since the preparation (carried over by the sync)
    after = subprocess.run(["git", "ls-tree", "-r", "--name-only", "origin/main", "docs"],
                           capture_output=True, text=True).stdout.split()
    before += [f for f in after if f not in set(before)]
    # Pages served by MkDocs through a symlink (materialized folders)
    manifest = Path("migration/materialized.tsv")
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            dest_dir, src = line.split("\t")
            src_files = [Path(src)] if Path(src).is_file() else sorted(Path(src).rglob("*.md"))
            for sf in src_files:
                before.append(dest_dir + sf.as_posix()[len(src):])
    before = sorted(set(before))
    dropped_file = Path("migration/dropped_copies.txt")
    dropped = dropped_file.read_text(encoding="utf-8").split() if dropped_file.exists() else []
    for f in before:
        if not f.endswith(".md") or f in excluded or f.startswith("docs/integration/") \
                or f.startswith("docs/developer/"):
            continue
        if any(f == d or f.startswith(d + "/") for d in dropped):
            continue   # deliberately deleted: redirect provided by redirects_dedup.csv
        cur = SL.map_path(f)
        url = gitbook_url(cur, site) if Path(cur).exists() else None
        if url:
            rows[mkdocs_url(f[len("docs/"):])] = url
        else:
            missing.append(f)

    # 2. Existing redirects from mkdocs.yml, destination mapped to the current location
    maps = {}
    for p in cfg_mk.get("plugins", []):
        if isinstance(p, dict) and "redirects" in p:
            maps = p["redirects"].get("redirect_maps", {})
    for old, new in maps.items():
        if str(new).startswith("http"):
            rows[mkdocs_url(old)] = new
            continue
        url = gitbook_url(SL.map_path("docs/" + new), site)
        if url is None:  # destination outside any known section
            url = f"{site}{mkdocs_url(new)}"
        rows[mkdocs_url(old)] = url

    # 3. Duplicates and pages deleted during the section split
    dedup = Path("migration/redirects_dedup.csv")
    if dedup.exists():
        with dedup.open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                rows[r["source"]] = r["destination"]

    # Drop the rows that change nothing (same path)
    rows = {s: d for s, d in rows.items() if d.rstrip("/") != f"{site}{s}".rstrip("/")}
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["source", "destination"])
        w.writerows(sorted(rows.items()))
    print(f"{OUT}: {len(rows)} redirect(s)")
    for m in missing:
        if mkdocs_url(m[len("docs/"):]) not in rows:
            print(f"  ! no destination: {m}")


if __name__ == "__main__":
    main()
