#!/usr/bin/env python3
"""
Ports to the GitBook branch the changes made on a source branch (main, or the
Integrations team's branch) since the last sync, WITHOUT a Git merge.

For each file changed at source:
  base   = source version at the last sync, converted to GitBook syntax
  source = current source version, converted to GitBook syntax
  ours   = current version on the GitBook branch, at its current location
           (renames made in GitBook followed automatically, e.g. xdr -> defend)
then a three-way merge (git merge-file): only the writer's change is
applied, already converted. Conflicts stay marked <<<<<<< in the file.

Usage: python scripts/port_changes.py --source origin/main [--write]
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import convert_mkdocs as cm  # noqa: E402
import section_links as SL  # noqa: E402

BASELINE = "gitbook-baseline"   # end of preparation: starting point of GitBook renames
MANIFEST = Path("migration/materialized.tsv")
# Pages whose included content is maintained in GitBook: a change to their source is reported
DETACHED = Path("migration/detached_includes.tsv")
LINK_RE = re.compile(r'(\]\(|src=")([^)"\s#:?]+)(#[^)"\s]*)?(\)|")')


def normalized(path):
    """File name of a new page on gitbook: lowercase, hyphens instead of underscores."""
    d, b = os.path.split(path)
    return os.path.join(d, b.lower().replace("_", "-")) if b.endswith(".md") else path


def read_tsv(path):
    if not path.exists():
        return []
    return [l.split("\t") for l in path.read_text(encoding="utf-8").splitlines()
            if "\t" in l and not l.startswith("#")]


def git(*a, check=True):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=check).stdout


def show(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def sync_tag(source):
    return "sync/" + source.split("/", 1)[-1]


def build_rename_map():
    return SL.rename_map()


def map_path(path, files=None, dirs=None):
    return SL.map_path(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, help="e.g. origin/main")
    ap.add_argument("--docs", default="docs")
    ap.add_argument("--exclude", action="append", default=[], help="docs subfolder not converted")
    ap.add_argument("--skip", action="append", default=[],
                    help="path never ported, e.g. docs/integration (repeatable)")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    tag = sync_tag(args.source)
    # Branch never synced (e.g. a PR left open): start from the last point of main
    # already ported, so as not to re-apply main changes already present.
    base_ref = git("rev-parse", "-q", "--verify", f"refs/tags/{tag}", check=False).strip()
    if not base_ref:
        anchor = "sync/main" if git("rev-parse", "-q", "--verify", "refs/tags/sync/main", check=False).strip() \
            else "pre-migration"
        base_ref = git("merge-base", args.source, anchor).strip()
    src_ref = git("rev-parse", args.source).strip()
    Path(".git/port_source_ref").unlink(missing_ok=True)
    Path(".git/port_new_pages.tsv").unlink(missing_ok=True)
    if base_ref == src_ref:
        print("Nothing new.")
        return
    files_map, dirs_map = build_rename_map()
    dropped_file = Path("migration/dropped_copies.txt")
    dropped = dropped_file.read_text(encoding="utf-8").split() if dropped_file.exists() else []
    manifest = [l.split("\t") for l in MANIFEST.read_text().splitlines() if l.strip()] if MANIFEST.exists() else []

    # Source tree to resolve links and includes as MkDocs would
    wt = Path(tempfile.mkdtemp(prefix="port-src-"))
    git("worktree", "add", "--detach", "-f", str(wt), src_ref)
    new_pages = []
    renamed = []      # new pages whose file name was normalized: (path at source, path on gitbook)
    detached = {}     # _shared_content source -> pages that no longer include it
    for page, src in read_tsv(DETACHED):
        detached.setdefault(src, []).append(page)
    manual_diffs = {}
    report = {"applied": [], "conflict": [], "new": [], "deleted at source": [], "manual": [], "copied raw": []}
    try:
        diff = git("diff", "-M", "-l0", "--name-status", base_ref, src_ref, "--", args.docs, "_shared_content")
        skipped = lambda paths: any(p == s or p.startswith(s.rstrip("/") + "/") for p in paths for s in args.skip)

        # New pages get a normalized file name: decided before the loop, so that the links of
        # the pages ported in the same run already point to the new name
        def shared_docs_path(src):
            """docs path of a _shared_content file published through a materialized folder (or None)."""
            return next((d + src[len(s):] for d, s in manifest if src == s or src.startswith(s + "/")), None)

        planned = {}
        for line in diff.splitlines():
            st, *paths = line.split("\t")
            if st[0] == "D" or not paths[-1].endswith(".md") or skipped(paths):
                continue
            # A page of a folder that MkDocs publishes from _shared_content (symlink) is named
            # like any other new page: key = its docs path, as used by dest_of() below
            page = shared_docs_path(paths[-1]) if paths[-1].startswith("_shared_content/") else paths[-1]
            if not page or skipped((page,)) or any(page == d or page.startswith(d + "/") for d in dropped):
                continue
            dest = map_path(page, files_map, dirs_map)
            if not Path(dest).exists() and normalized(dest) != dest:
                planned[page] = normalized(dest)

        def dest_of(path):
            return planned.get(path) or map_path(path, files_map, dirs_map)

        for line in diff.splitlines():
            st, *paths = line.split("\t")
            old_src, new_src = (paths[0], paths[-1])
            if skipped((old_src, new_src)):
                continue   # owned by another team (e.g. Integrations): never ported from this source
            for src in dict.fromkeys(p for p in (old_src, new_src) if p in detached):
                # Included content maintained in GitBook: the page is updated by hand
                manual_diffs[src] = git("diff", base_ref, src_ref, "--", src)
                # Version of the source in the report line: a new change is reported again
                now = git("rev-parse", "-q", "--short", "--verify", f"{src_ref}:{src}", check=False).strip()
                what = f"changed at source (now {now})" if now else "deleted or moved at source"
                for page in detached[src]:
                    report["manual"].append((page, src, what))
            if new_src.startswith("_shared_content/"):
                # Raw mirror (for includes), then port into the copy, if any
                if args.write and st[0] != "D":
                    Path(new_src).parent.mkdir(parents=True, exist_ok=True)
                    Path(new_src).write_bytes(subprocess.run(["git", "show", f"{src_ref}:{new_src}"],
                                                             capture_output=True).stdout)   # images: binary
                report["copied raw"].append(new_src)
                docs_path = next((d + new_src[len(s):] for d, s in manifest
                                  if new_src == s or new_src.startswith(s + "/")), None)
                if not docs_path:
                    continue
                if any(docs_path == d or docs_path.startswith(d + "/") for d in dropped):
                    continue   # copy deleted during the section split (duplicate): do not recreate it
            else:
                docs_path = new_src
            if any(docs_path == d or docs_path.startswith(d + "/") for d in dropped):
                continue   # page deliberately deleted from the GitBook version
            if st[0] == "D":
                report["deleted at source"].append(map_path(docs_path, files_map, dirs_map))
                continue
            if not new_src.endswith(".md"):
                if docs_path.startswith(args.docs + "/assets/") and args.write:
                    rest = docs_path[len(args.docs) + 1:]
                    for copy in Path(args.docs).glob(f"*/{rest}"):
                        copy.write_bytes(subprocess.run(["git", "show", f"{src_ref}:{new_src}"],
                                                        capture_output=True).stdout)
                        report["applied"].append(str(copy))
                dest = map_path(docs_path, files_map, dirs_map)
                if args.write:
                    Path(dest).parent.mkdir(parents=True, exist_ok=True)
                    Path(dest).write_bytes(subprocess.run(["git", "show", f"{src_ref}:{new_src}"],
                                                          capture_output=True).stdout)
                report["applied"].append(dest)
                continue

            rel = docs_path[len(args.docs) + 1:]
            excluded = any(rel.startswith(e.strip("/") + "/") for e in args.exclude)

            def conv(text):
                if text is None or excluded:
                    return text
                return cm.convert(text, wt / docs_path, wt / args.docs, wt, True)

            base_txt = conv(show(base_ref, old_src))
            src_txt = conv(show(src_ref, new_src))
            dest = dest_of(docs_path)
            ours = Path(dest).read_text(encoding="utf-8") if Path(dest).exists() else None

            # The source versions have links written for the source location: rebase them
            # BEFORE the merge, so that the lines coming from GitBook are left untouched
            def fix(m):
                link = m.group(2)
                if link.startswith(("/", "http")) or Path(os.path.normpath(
                        os.path.join(os.path.dirname(dest), link))).exists() and not link.startswith("../"):
                    return m.group(0)
                tgt = os.path.normpath(os.path.join(os.path.dirname(docs_path), link))
                if not tgt.startswith(args.docs + "/"):
                    return m.group(0)
                tgt_rel = tgt[len(args.docs) + 1:]
                if not tgt_rel.startswith("assets/"):
                    tgt_rel = dest_of(tgt)[len(args.docs) + 1:]
                new = SL.link_for(tgt_rel, dest[len(args.docs) + 1:], Path(args.docs), wt / args.docs)
                return f"{m.group(1)}{new}{m.group(3) or ''}{m.group(4)}"
            if base_txt is not None:
                base_txt = LINK_RE.sub(fix, base_txt)
            if src_txt is not None:
                src_txt = LINK_RE.sub(fix, src_txt)

            if ours is None or base_txt is None:
                result, conflicts = src_txt, 0
                report["new"].append(dest)
                new_pages.append((docs_path, dest))
                if dest != map_path(docs_path, files_map, dirs_map):
                    renamed.append((docs_path, dest))
            else:
                with tempfile.TemporaryDirectory() as td:
                    o, b, s = (Path(td) / n for n in ("ours", "base", "src"))
                    o.write_text(ours), b.write_text(base_txt), s.write_text(src_txt)
                    r = subprocess.run(["git", "merge-file", "-p", "-L", "GitBook", "-L", "base",
                                        "-L", args.source, str(o), str(b), str(s)],
                                       capture_output=True, text=True)
                    result, conflicts = r.stdout, r.returncode
                report["conflict" if conflicts else "applied"].append(dest)

            if args.write:
                Path(dest).parent.mkdir(parents=True, exist_ok=True)
                Path(dest).write_text(result, encoding="utf-8")
    finally:
        git("worktree", "remove", "--force", str(wt), check=False)

    print(f"Porting {args.source} ({base_ref[:8]}..{src_ref[:8]})")
    for k, v in report.items():
        if v and k == "manual":
            print(f"  {k}: {len(v)}")
            for page, src, what in v:
                print(f"    ! {page}: update it in GitBook, its source {src} was {what}"
                      " (detached include; diff of the source below)")
                for d in manual_diffs[src].splitlines():
                    print(f"      | {d}")
        elif v and k != "copied raw":
            print(f"  {k}: {len(v)}")
            for p in v:
                print(f"    {'!' if k in ('conflict', 'deleted at source') else '-'} {p}")
    if args.write:
        Path(".git/port_source_ref").write_text(src_ref)
        Path(".git/port_new_pages.tsv").write_text("".join(f"{a}\t{b}\n" for a, b in new_pages))
        if new_pages:
            known = SL.PORTED.read_text(encoding="utf-8").splitlines() if SL.PORTED.exists() else []
            known += [f"{a}\t{b}" for a, b in new_pages if f"{a}\t{b}" not in known]
            SL.PORTED.write_text("\n".join(known) + "\n", encoding="utf-8")
        if renamed:
            # Path at source -> normalized path on gitbook, so that the next syncs find the page
            known = SL.RENAMED.read_text(encoding="utf-8").splitlines() if SL.RENAMED.exists() \
                else ["# path on the source branch\tpath on gitbook (new page renamed by the sync)"]
            known += [f"{a}\t{b}" for a, b in renamed if f"{a}\t{b}" not in known]
            SL.RENAMED.write_text("\n".join(known) + "\n", encoding="utf-8")
    sys.exit(2 if report["conflict"] else 0)


if __name__ == "__main__":
    main()
