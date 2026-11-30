#!/usr/bin/env python3
"""
After the section split, makes each space complete and free of duplicates:

1. Duplicates from _shared_content: the same source file may have been copied to
   several places (former symlinks). We keep the copy or copies listed in a SUMMARY.md,
   remove the others and record a redirect from their old public URL to the kept copy
   (migration/redirects_dedup.csv).
2. Pages outside SUMMARY.md (public in MkDocs even when not in the nav, invisible
   in GitBook): attached as a subpage of the section page that links to them.

Usage: python scripts/tidy_sections.py            # dry run
        python scripts/tidy_sections.py --write
"""
import argparse
import csv
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).parent))
import section_links as SL  # noqa: E402

DOCS = Path("docs")
LINK_RE = re.compile(r'\]\(<?([^)\s#>]+\.md)')


def summary_entries(sec_dir):
    s = DOCS / sec_dir / "SUMMARY.md"
    return set(re.findall(r"\]\(([^)]+\.md)\)", s.read_text(encoding="utf-8"))) if s.exists() else set()


def sources_of_copies():
    """Current path of a copy -> (source file, original MkDocs path)."""
    out = {}
    manifest = Path("migration/materialized.tsv")
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            dest_dir, src = line.split("\t")
            files = [Path(src)] if Path(src).is_file() else list(Path(src).rglob("*.md"))
            for f in files:
                rest = f.as_posix()[len(src):]
                original = dest_dir + rest
                out[SL.map_path(original)] = (f.as_posix(), original)
    # Symlinks still present (folders not materialized, e.g. integration/)
    for link in subprocess.run(["find", str(DOCS), "-type", "l"], capture_output=True, text=True).stdout.split():
        target = Path(os.path.relpath(os.path.realpath(link)))
        files = [target] if target.is_file() else list(target.rglob("*.md"))
        for f in files:
            cur = link + f.as_posix()[len(target.as_posix()):]
            out[cur] = (f.as_posix(), cur)
    return out


def mkdocs_url(original):
    p = original[len("docs/"):-3]
    p = re.sub(r"(^|/)index$", "", p)
    return "/" + (p + "/" if p else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cfg = SL.config()
    site = cfg["site_url"].rstrip("/")
    listed = {s["dir"]: summary_entries(s["dir"]) for s in cfg["sections"]}
    skipped = {s["dir"] for s in cfg["sections"] if s.get("skip")}
    # Untouched sections (no SUMMARY.md here): rely on the mkdocs.yml nav
    import yaml
    from build_summary import Loader
    nav_files = set()

    def walk(v):
        if isinstance(v, str):
            nav_files.add(v)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
    walk(yaml.load(SL.mkdocs_text(), Loader=Loader)["nav"])

    def is_listed(path):
        sec = path.split("/")[1]
        if sec in skipped:
            return path[len("docs/"):] in nav_files
        return path.split("/", 2)[2] in listed.get(sec, set())

    # 1. Duplicates
    replaced_by = {}
    copies = defaultdict(list)
    def under_symlink(path):
        return any(p.is_symlink() for p in [Path(path), *Path(path).parents])

    for cur, (src, original) in sources_of_copies().items():
        # A copy under a symlink does not exist for GitBook: never kept instead of a real file
        if Path(cur).exists() and not under_symlink(cur):
            copies[src].append((cur, original))
    removed, redirects, unlisted_home = [], [], []
    # "Home" section of each source folder: the one where its files are in the nav
    home_votes = defaultdict(lambda: defaultdict(int))
    for src, cps in copies.items():
        for cur, _ in cps:
            if is_listed(cur):
                home_votes[os.path.dirname(src)][os.path.dirname(cur)] += 1
    for src, cps in copies.items():
        if len(cps) < 2:
            continue
        keep = [c for c in cps if is_listed(c[0])]
        if not keep:   # no copy in the nav: keep the one in the folder where its siblings live
            votes = home_votes.get(os.path.dirname(src))
            if not votes:
                continue
            home = max(votes, key=votes.get)
            keep = [c for c in cps if os.path.dirname(c[0]) == home]
            if not keep:
                continue
            unlisted_home.append(keep[0][0])
        kept = keep[0][0]
        for cur, original in cps:
            if is_listed(cur) or Path(cur).is_symlink() or any(Path(cur).parents[i].is_symlink() for i in range(3)):
                continue
            removed.append(cur)
            replaced_by[cur] = kept
            redirects.append((mkdocs_url(original), SL.url_of(kept[len("docs/"):])))

    # 2. Orphan pages: attached under the page that links to them
    attach, unplaced = defaultdict(list), []
    for s in cfg["sections"]:
        if s.get("skip"):
            continue
        root = DOCS / s["dir"]
        backlinks = defaultdict(list)
        for f in root.rglob("*.md"):
            rel_f = f.relative_to(root).as_posix()
            if rel_f not in listed[s["dir"]] or f.is_symlink():
                continue
            for m in LINK_RE.finditer(f.read_text(encoding="utf-8")):
                t = os.path.normpath(os.path.join(os.path.dirname(rel_f), unquote(m.group(1))))
                backlinks[t].append(rel_f)
        for f in sorted(root.rglob("*.md")):
            rel_f = f.relative_to(root).as_posix()
            if rel_f == "SUMMARY.md" or rel_f in listed[s["dir"]] or str(f) in removed:
                continue
            if any(p.is_symlink() for p in [f, *f.parents]):
                continue
            parents = backlinks.get(rel_f)
            if parents:
                attach[s["dir"]].append((sorted(parents, key=len)[0], rel_f))
            else:
                unplaced.append(str(f))

    # Explicit decisions (migration/sections.yaml > orphans), original MkDocs paths
    decisions = cfg.get("orphans") or {}
    to_delete, to_keep, dropped_dirs = {}, {}, set()
    for orig, target in (decisions.get("delete") or {}).items():
        if orig.endswith("/"):   # whole folder -> page with the same name in the target folder
            cur_dir = os.path.dirname(SL.map_path("docs/" + orig + "__probe__.md"))
            dropped_dirs.add("docs/" + orig.rstrip("/"))
            for f in sorted(Path(cur_dir).glob("*.md")) if Path(cur_dir).is_dir() else []:
                name = f.name
                dest = f"{target.rstrip('/')}/{name}" if target and not str(target).startswith("http") else target
                to_delete[f.as_posix()] = (orig + name, dest)
                replaced_by[f.as_posix()] = "docs/" + dest if dest and not str(dest).startswith("http") else None
            continue
        cur = SL.map_path("docs/" + orig)
        if Path(cur).exists():
            to_delete[cur] = (orig, target)
    keep_under = {}   # whole folder attached under a page: {current folder: current parent page}
    for orig, opts in (decisions.get("keep") or {}).items():
        opts = opts or {}
        if orig.endswith("/"):
            cur_dir = os.path.dirname(SL.map_path("docs/" + orig + "__probe__.md"))
            if cur_dir and Path(cur_dir).is_dir() and opts.get("under"):
                keep_under[cur_dir] = SL.map_path("docs/" + opts["under"])
            continue
        cur = SL.map_path("docs/" + orig)
        after = SL.map_path("docs/" + opts["after"]) if opts.get("after") else None
        if Path(cur).exists():
            to_keep[cur] = after
    in_kept_dir = lambda u: any(u.startswith(d + "/") for d in keep_under)  # noqa: E731
    unplaced = [u for u in unplaced if u not in to_delete and u not in to_keep and not in_kept_dir(u)]
    for sec_dir_, sec_items in attach.items():
        sec_items[:] = [(p, pg) for p, pg in sec_items
                        if not any(k.endswith("/" + pg) for k in list(to_delete) + list(to_keep))
                        and not in_kept_dir(f"docs/{sec_dir_}/{pg}")]

    print(f"{len(removed)} duplicate(s) to remove (copies outside the navigation), with redirect")
    for r in removed[:5]:
        print(f"  - {r}")
    if len(removed) > 5:
        print(f"  ... and {len(removed) - 5} more")
    if unlisted_home:
        print(f"  ! {len(unlisted_home)} copy(ies) kept but missing from every nav (report to the section owners):")
        for u in unlisted_home[:5]:
            print(f"      {u}")
    print(f"{sum(len(v) for v in attach.values())} page(s) outside SUMMARY attached under the page that links to them")
    for sec, items in attach.items():
        for parent, page in items:
            print(f"  + {sec}/{page}  (under {parent})")
    for cur, (orig, target) in to_delete.items():
        print(f"  x {cur}: deleted (decision), redirect -> {target}")
    for cur, after in to_keep.items():
        print(f"  + {cur}: kept (decision), placed after {after}")
    for d, parent in keep_under.items():
        n = len(list(Path(d).glob("*.md")))
        print(f"  + {d}/: {n} page(s) kept (decision), attached under {parent}")
    for u in unplaced:
        print(f"  ! {u}: not linked from any page of the section, place by hand or delete")
    if not args.write:
        print("Dry run complete. Run again with --write to apply.")
        return

    for cur, (orig, target) in to_delete.items():
        if target:
            if not str(target).startswith("http"):
                target = SL.url_of(SL.map_path("docs/" + target)[len("docs/"):]) or target
            redirects.append((mkdocs_url("docs/" + orig), target))
        removed.append(cur)
    for cur, after in to_keep.items():
        sec_dir = cur.split("/")[1]
        sp = DOCS / sec_dir / "SUMMARY.md"
        rel = cur.split("/", 2)[2]
        lines = sp.read_text(encoding="utf-8").split("\n")
        if any(f"]({rel})" in l for l in lines):
            continue
        k = next((i for i, l in enumerate(lines) if after and f"]({after.split('/', 2)[2]})" in l), None)
        if k is None:
            print(f"  ! {cur}: \"after\" page not found in {sp}, place by hand")
            continue
        indent = len(lines[k]) - len(lines[k].lstrip())
        title = next((l[2:].strip() for l in Path(cur).read_text(encoding="utf-8").splitlines()
                      if l.startswith("# ")), Path(cur).stem)
        lines.insert(k + 1, " " * indent + f"* [{title}]({rel})")
        sp.write_text("\n".join(lines), encoding="utf-8")
    for d, parent in keep_under.items():
        sec_dir = d.split("/")[1]
        sp = DOCS / sec_dir / "SUMMARY.md"
        lines = sp.read_text(encoding="utf-8").split("\n")
        k = next((i for i, l in enumerate(lines) if f"]({parent.split('/', 2)[2]})" in l), None)
        if k is None:
            print(f"  ! {d}/: parent page {parent} not found in {sp}")
            continue
        indent = len(lines[k]) - len(lines[k].lstrip()) + 2
        pos = k + 1
        while pos < len(lines) and lines[pos].strip() and len(lines[pos]) - len(lines[pos].lstrip()) >= indent:
            pos += 1
        entries = []
        for f in sorted(Path(d).glob("*.md"), key=lambda f: f.name.lower()):
            rel = f.as_posix().split("/", 2)[2]
            if any(f"]({rel})" in l for l in lines):
                continue
            title = next((l[2:].strip() for l in f.read_text(encoding="utf-8").splitlines()
                          if l.startswith("# ")), f.stem)
            entries.append(" " * indent + f"* [{title}]({rel})")
        lines[pos:pos] = entries
        sp.write_text("\n".join(lines), encoding="utf-8")
    for r in removed:
        subprocess.run(["git", "rm", "-q", "-f", r], check=True)
    # Original folders whose copy was removed: the sync must not recreate them
    if removed:
        dropped = Path("migration/dropped_copies.txt")
        old = set(dropped.read_text(encoding="utf-8").split()) if dropped.exists() else set()
        originals = {os.path.dirname(o) for src, cps in copies.items() for cur, o in cps if cur in removed}
        originals |= {"docs/" + orig for orig, _ in to_delete.values()} | dropped_dirs
        dropped.write_text("\n".join(sorted(old | originals)) + "\n", encoding="utf-8")
    # Links that pointed to a removed copy -> kept copy (absolute URL if other section)
    fixed = 0
    rel_removed = {k[len("docs/"):]: v[len("docs/"):] for k, v in replaced_by.items() if v}
    for f in DOCS.glob("*/**/*.md"):
        if f.is_symlink() or any(p.is_symlink() for p in f.parents):
            continue
        rel_f = f.relative_to(DOCS).as_posix()
        text = f.read_text(encoding="utf-8")

        def fix(m):
            nonlocal fixed
            t = os.path.normpath(os.path.join(os.path.dirname(rel_f), unquote(m.group(2))))
            if t not in rel_removed:
                return m.group(0)
            fixed += 1
            return m.group(1) + SL.link_for(rel_removed[t], rel_f, DOCS) + m.group(3)
        new = re.sub(r'(\]\(<?)([^)\s#>:]+\.md)((?:#[^)\s>]*)?>?\))', fix, text)
        if new != text:
            f.write_text(new, encoding="utf-8")
    print(f"{fixed} link(s) redirected to the kept copy")
    if redirects:
        out = Path("migration/redirects_dedup.csv")
        with out.open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["source", "destination"])
            w.writerows(sorted(set(redirects)))
        print(f"{out}: {len(set(redirects))} redirect(s)")
    for sec, items in attach.items():
        sp = DOCS / sec / "SUMMARY.md"
        lines = sp.read_text(encoding="utf-8").split("\n")
        for parent, page in items:
            k = next((i for i, l in enumerate(lines) if f"]({parent})" in l), None)
            if k is None:
                continue
            indent = len(lines[k]) - len(lines[k].lstrip()) + 2
            title = next((l[2:].strip() for l in (DOCS / sec / page).read_text(encoding="utf-8").splitlines()
                          if l.startswith("# ")), Path(page).stem.replace("_", " ").capitalize())
            pos = k + 1   # after the existing children: order is preserved
            while pos < len(lines) and lines[pos].strip() and len(lines[pos]) - len(lines[pos].lstrip()) >= indent:
                pos += 1
            lines.insert(pos, " " * indent + f"* [{title}]({page})")
        sp.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
