"""
Shared link rules after the section split (one folder = one GitBook space):
  - image from docs/assets/ -> copied into <section>/assets/, relative link;
  - page in the same section -> relative link;
  - page in another section -> absolute site URL (a space cannot see the others);
  - old path (before the section split or a GitBook rename) -> followed through the Git history.
"""
import csv
import os
import re
import shutil
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import yaml

CONFIG = Path("migration/sections.yaml")
PORTED = Path("migration/ported_pages.tsv")   # source path -> page created by the sync
RENAMED = Path("migration/renamed_on_port.tsv")   # source path -> new page renamed by the sync
BASELINE = "gitbook-baseline"
URLS = Path("migration/gitbook_urls.csv")   # real URLs of the pages (scripts/export_gitbook_urls.py)


@lru_cache(maxsize=1)
def mkdocs_text():
    """mkdocs.yml from origin/main (up-to-date nav); otherwise the one from the mkdocs-final tag (set at the freeze),
    then from pre-migration, then the local file if it still exists."""
    for ref in ("origin/main", "mkdocs-final", "pre-migration"):
        r = subprocess.run(["git", "show", f"{ref}:mkdocs.yml"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout
    if Path("mkdocs.yml").exists():
        return Path("mkdocs.yml").read_text(encoding="utf-8")
    raise SystemExit("mkdocs.yml not found (origin/main, tag mkdocs-final, pre-migration): run git fetch --tags")


@lru_cache(maxsize=1)
def config():
    if not CONFIG.exists():
        return None
    return yaml.safe_load(CONFIG.read_text(encoding="utf-8"))


def section_of(docs_rel):
    cfg = config()
    if not cfg:
        return None
    top = docs_rel.split("/", 1)[0]
    return next((s for s in cfg["sections"] if s["dir"] == top), None)


def is_stub(path):
    """Generated group page ("# Title" only): Git pairs them at random, so they are ignored."""
    if not str(path).endswith(".md"):
        return False
    try:
        body = Path(path).read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        return False
    return body.startswith("# ") and "\n" not in body


@lru_cache(maxsize=1)
def rename_map():
    """Original path -> current path, for every file moved since the baseline.

    Renames are followed commit by commit: compared in one go from the baseline, a page that
    was moved, then reformatted by GitBook, falls below Git's similarity threshold and is seen
    as deleted + added (its changes on the source branch would then recreate it elsewhere)."""
    files = {}

    def follow(name_status):
        for line in name_status.splitlines():
            p = line.split("\t")
            if not p[0].startswith("R") or is_stub(p[2]):
                continue
            old, new = p[1], p[2]
            for k, v in files.items():
                if v == old:
                    files[k] = new
            files.setdefault(old, new)

    # Pages added by the sync: their source path never existed on this branch, so Git history
    # cannot link it to the page; the sync records it (later moves are followed below)
    for manifest in (PORTED, RENAMED):
        if manifest.exists():
            for line in manifest.read_text(encoding="utf-8").splitlines():
                if "\t" in line and not line.startswith("#"):
                    src, dest = line.split("\t")
                    files[src] = dest
    follow(subprocess.run(["git", "log", "--reverse", "-M", "-l0", "--name-status", "--format=",
                           f"{BASELINE}..HEAD"], capture_output=True, text=True).stdout)
    # --cached: moves staged but not committed yet (during the section split)
    follow(subprocess.run(["git", "diff", "-M", "-l0", "--cached", "--name-status", "HEAD"],
                          capture_output=True, text=True).stdout)
    return files, {}


@lru_cache(maxsize=1)
def _present():
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split()
    targets = set(rename_map()[0].values())
    return [f for f in out if f not in targets]


@lru_cache(maxsize=None)
def _dir_destination(d):
    """Where did the files of folder d go? Vote of the moved files and of those left in place."""
    files, _ = rename_map()
    votes = {}
    for old, new in files.items():
        if old.startswith(d + "/"):
            rest = old[len(d):]
            if new.endswith(rest):
                votes[new[: -len(rest)]] = votes.get(new[: -len(rest)], 0) + 1
    stayed = sum(1 for f in _present() if f.startswith(d + "/"))
    if stayed:
        votes[d] = votes.get(d, 0) + stayed
    return max(votes, key=votes.get) if votes else None


def map_path(path):
    dest = _map_path(path)
    if dest.endswith(".md") and not Path(dest).exists() and (path in rename_map()[0] or path in _premigration()):
        dest = _same_page(dest) or dest
    return dest


def _map_path(path):
    files, _ = rename_map()
    if path in files:
        return files[path]
    d = os.path.dirname(path)
    while d:
        dest = _dir_destination(d)
        if dest is not None:
            return dest + path[len(d):]
        d = os.path.dirname(d)
    return path


def _page_key(path):
    """Name of a page whatever GitBook did to it: x_y.md, x-y.md and x_y/README.md give x-y."""
    d, b = os.path.split(path)
    return (os.path.basename(d) if b == "README.md" else b[:-3]).lower().replace("_", "-")


@lru_cache(maxsize=1)
def _premigration():
    out = subprocess.run(["git", "ls-tree", "-r", "--name-only", "pre-migration", "docs"],
                         capture_output=True, text=True).stdout.split()
    return set(out)


@lru_cache(maxsize=1)
def _pages_by_key():
    pages = {}
    for f in subprocess.run(["git", "ls-files", "docs"], capture_output=True, text=True).stdout.split():
        if f.endswith(".md") and "/.gitbook/" not in f and os.path.basename(f) != "SUMMARY.md":
            pages.setdefault(_page_key(f), []).append(f)
    return pages


def _same_page(dest):
    """Page moved by GitBook below Git's rename threshold (moved and reformatted in one commit,
    seen as deleted + added): the only page of the same section with the same name, if any."""
    section = "/".join(dest.split("/")[:2]) + "/"
    found = [f for f in _pages_by_key().get(_page_key(dest), []) if f.startswith(section)]
    return found[0] if len(found) == 1 else None


@lru_cache(maxsize=None)
def _layout(sec_dir):
    """Target structure of a section managed by another team (layout_ref option):
    files present on its branch and redirects from its .gitbook.yaml."""
    sec = next(s for s in config()["sections"] if s["dir"] == sec_dir)
    ref = sec.get("layout_ref")
    if not ref:
        return None
    tree = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, f"docs/{sec_dir}"],
                          capture_output=True, text=True).stdout.split()
    if not tree:
        print(f"  ! layout_ref {ref} not found: run git fetch origin", flush=True)
        return None
    files = {f[len(f"docs/{sec_dir}/"):] for f in tree}
    gb = subprocess.run(["git", "show", f"{ref}:docs/{sec_dir}/.gitbook.yaml"], capture_output=True, text=True)
    redirects = (yaml.safe_load(gb.stdout) or {}).get("redirects", {}) if gb.returncode == 0 else {}
    return files, {k.strip("/"): v for k, v in redirects.items()}, sec.get("fallback")


@lru_cache(maxsize=1)
def real_urls():
    """Markdown file (relative to docs/) -> URL of the page on the GitBook site, as exported from the
    GitBook API by scripts/export_gitbook_urls.py."""
    if not URLS.exists():
        return {}
    with URLS.open(encoding="utf-8", newline="") as f:
        return {r["md_file"][len("docs/"):]: r["final_url"] for r in csv.DictReader(f) if r["md_file"]}


_warned = set()


def url_of(target_rel):
    """Public GitBook URL of a page (path relative to docs/), or None outside any section.
    The real URL from migration/gitbook_urls.csv; otherwise (page missing from the export) the URL
    is built from the folders and sections.yaml, with a warning."""
    if target_rel in real_urls():
        return real_urls()[target_rel]
    sec = section_of(target_rel)
    if not sec or "/" not in target_rel:
        return None
    if target_rel.endswith(".md") and target_rel not in _warned:
        _warned.add(target_rel)
        print(f"  ! {target_rel} is not in {URLS}: URL built from the folders "
              f"(re-run scripts/export_gitbook_urls.py)", file=sys.stderr, flush=True)
    inner = target_rel.split("/", 1)[1]
    layout = _layout(sec["dir"])
    if layout:
        files, redirects, fallback = layout
        if inner not in files:
            key = inner[:-3] if inner.endswith(".md") else inner
            # flat path -> category (the team's redirects), otherwise fallback page
            key_tail = key.split("/", 1)[1] if key.count("/") else key
            inner = redirects.get(key) or redirects.get(f"{key.split('/')[0]}/{key_tail}") or fallback or inner
    if inner == _readme(sec["dir"]):
        inner = ""   # the space home page is served at the root of the space
    inner = re.sub(r"(^|/)(README|index)$", "", inner[:-3] if inner.endswith(".md") else inner)
    return "/".join(p for p in (config()["site_url"].rstrip("/"), sec["url"].strip("/"), inner) if p)


@lru_cache(maxsize=None)
def _readme(sec_dir):
    """Home page of a space (structure.readme of its .gitbook.yaml), relative to the section folder."""
    gb = Path(f"docs/{sec_dir}/.gitbook.yaml")
    if not gb.exists():
        return None
    return ((yaml.safe_load(gb.read_text(encoding="utf-8")) or {}).get("structure") or {}).get("readme")


def link_for(target_rel, from_rel, docs_root, copy_from=None, copy=True):
    """target_rel, from_rel: paths relative to docs/ (current locations).
    copy=False (dry run): the link to the section's copy of an image is returned, nothing is copied."""
    here = section_of(from_rel)
    if here and target_rel.startswith("assets/"):
        dest = f"{here['dir']}/{target_rel}"
        if copy and not (docs_root / dest).exists():
            for src_root in (copy_from, docs_root):
                if src_root and (src_root / target_rel).exists():
                    (docs_root / dest).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src_root / target_rel, docs_root / dest)
                    break
        target_rel = dest
    there = section_of(target_rel)
    if here and there and there is not here and target_rel.endswith(".md"):
        return url_of(target_rel)
    return os.path.relpath(target_rel, os.path.dirname(from_rel)).replace(os.sep, "/")
