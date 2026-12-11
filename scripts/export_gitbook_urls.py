#!/usr/bin/env python3
"""
Exports the real URLs of every page of the GitBook site, as GitBook computes them, to build the
redirect plan (old MkDocs URLs -> GitBook URLs).

  - Sections of the site (all of them, drafts, Integrations and API Reference included) and their
    spaces: GET /orgs/{orgId}/sites/{siteId}/sections (path, default, siteSpaces).
  - Pages of each space: GET /spaces/{spaceId}/content/pages, whole tree, groups included.
  - Final URL: https://docs.sekoia.com/ + section path (nothing for the default section)
    + / + page path; the first page of a space (its home page) is served at the section root.
  - Markdown file of each page, for the sections of this repository (migration/sections.yaml,
    skip sections included): from the API when it gives the Git path of the page, otherwise by walking the
    section's SUMMARY.md alongside the API tree (same order, same title, same depth). Never an
    approximate match: when in doubt the file is left empty and the page is reported.

Output: migration/gitbook_urls.csv
  section_title, section_path, page_title, gitbook_path, final_url, md_file, match (api|summary|unmatched)

The API token is read from GITBOOK_TOKEN: never written, printed or committed.

Usage: GITBOOK_TOKEN=... python3 scripts/export_gitbook_urls.py [--site site_Gngbm] [--seed N]
"""
import argparse
import csv
import difflib
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

API = "https://api.gitbook.com/v1"
BASE_URL = "https://docs.sekoia.com"
PREVIEW = "https://sites.gitbook.com/preview/{site}/"
CONFIG = Path("migration/sections.yaml")
OUT = Path("migration/gitbook_urls.csv")
# Section paths set in GitBook (Site structure), "" for the default section served at the root.
# The export stops if the API gives other sections or paths: update this list when the site
# structure changes in GitBook.
EXPECTED_SECTIONS = {
    "Getting started": "getting-started",
    "Solutions": "",
    "Use cases": "use-cases",
    "Integrations": "integrations",
    "FAQ & Troubleshooting": "faq",
    "Self-Hosted V1.0": "self-hosted",
    "API Reference": "api",
}
COLUMNS = ["section_title", "section_path", "page_title", "gitbook_path", "final_url", "md_file", "match"]


# --- API -------------------------------------------------------------------------------------

class Api:
    def __init__(self, token):
        self._token = token   # kept in memory only: never printed (not even in errors)

    def get(self, path, params=None):
        url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
        for attempt in range(6):
            req = urllib.request.Request(url, headers={"Authorization": f"Bearer {self._token}",
                                                       "Accept": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    return json.loads(r.read().decode("utf-8"))
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt < 5:   # rate limited: wait as told, then retry
                    time.sleep(int(e.headers.get("Retry-After") or 2 ** attempt))
                    continue
                try:
                    message = json.loads(e.read().decode("utf-8")).get("error", {}).get("message", "")
                except (ValueError, AttributeError):
                    message = ""
                raise ApiError(e.code, path, message) from None
            except urllib.error.URLError as e:
                raise ApiError(None, path, str(e.reason)) from None
        raise ApiError(429, path, "still rate limited after several retries")

    def items(self, path):
        """All items of a paginated list (follows the "next" field)."""
        out, params = [], {}
        while True:
            data = self.get(path, params)
            out += data.get("items", [])
            page = (data.get("next") or {}).get("page")
            if not page:
                return out
            params = {"page": page}


class ApiError(Exception):
    def __init__(self, code, path, message):
        super().__init__(f"GitBook API {code or 'error'} on {path}" + (f": {message}" if message else ""))
        self.code = code


# --- Site and sections -----------------------------------------------------------------------

def find_site(api, site_id):
    """(org id, site) of the site, or stops with the list of the sites found."""
    found = []
    for org in api.items("/orgs"):
        for site in api.items(f"/orgs/{org['id']}/sites"):
            if site.get("id") == site_id:
                return org["id"], site
            found.append((org.get("title", org["id"]), site.get("id"), site.get("title", "")))
    print(f"Site {site_id} not found. Sites visible with this token:", file=sys.stderr)
    for org, sid, title in found or [("-", "-", "none")]:
        print(f"  {sid}  {title}  (organization: {org})", file=sys.stderr)
    sys.exit(1)


def ref_id(value):
    """A reference given either as an id or as an object with an id."""
    return value.get("id") if isinstance(value, dict) else value


def site_spaces(api, org_id, site):
    """One entry per space of the site, from GET /orgs/{org}/sites/{site}/sections: each section
    gives its path ("path") and whether it is the default section served at the root of the site
    ("default"), and lists its site spaces ("siteSpaces"). The "default" of a site space only says
    it is the default variant of its own section: it is not the default section."""
    base = f"/orgs/{org_id}/sites/{site['id']}"
    out = []
    for sec in api.items(base + "/sections"):
        variants = sec.get("siteSpaces") or []
        for ss in variants:
            space = ss.get("space") or {}
            git_dir = ((space.get("gitSync") or {}).get("installationProjectDirectory") or "").strip()
            out.append({
                "space_id": ref_id(space),
                "space_title": space.get("title", ""),
                "section_title": sec.get("title", ""),
                # Default section: served at the root of the site, no path in the URL
                "section_path": "" if sec.get("default") else (sec.get("path") or "").strip("/"),
                "section_default": bool(sec.get("default")),
                # Several site spaces in one section (variants): the non-default ones add their path
                "variant_path": "" if len(variants) < 2 or ss.get("default") else (ss.get("path") or "").strip("/"),
                # Repository folder synced with the space (Git Sync), e.g. "usecases"
                "git_dir": re.sub(r"^(\./)?docs/", "", git_dir).strip("/") if git_dir else "",
                "published": ((sec.get("urls") or {}).get("published") or "").rstrip("/"),
                "draft": bool(sec.get("draft") or sec.get("hidden")),
            })
    return out


# --- Pages -----------------------------------------------------------------------------------

def check_sections(spaces):
    """Stops if the sections and paths read from the API are not EXPECTED_SECTIONS."""
    read = {sp["section_title"]: sp["section_path"] for sp in spaces}
    if read == EXPECTED_SECTIONS:
        return
    print("Section paths read from the API do not match EXPECTED_SECTIONS: nothing written.", file=sys.stderr)
    for title in sorted(set(read) | set(EXPECTED_SECTIONS)):
        got, want = read.get(title, "(missing)"), EXPECTED_SECTIONS.get(title, "(unexpected)")
        mark = "  " if got == want else "! "
        print(f"  {mark}{title}: read '{got}', expected '{want}'", file=sys.stderr)
    sys.exit(1)


def walk(pages, depth=0, groups=(), out=None):
    """API tree in order: documents and groups, with their depth (groups do not count) and the
    slugs of their ancestors."""
    out = [] if out is None else out
    for p in pages:
        kind = p.get("type")
        if kind == "group":
            out.append({"kind": "group", "title": p.get("title", ""), "slug": p.get("slug", ""), "depth": depth})
            walk(p.get("pages", []), depth, groups + (p.get("slug", ""),), out)
        elif kind == "document":
            out.append({"kind": "document", "page": p, "title": p.get("title", ""), "depth": depth,
                        "slug_chain": "/".join(s for s in (*groups, p.get("slug", "")) if s)})
            walk(p.get("pages", []), depth + 1, groups + (p.get("slug", ""),), out)
        # links (type "link") are not pages of the site
    return out


def space_pages(api, space_id):
    data = api.get(f"/spaces/{space_id}/content/pages")
    pages = data.get("pages", data.get("items", []))
    while (data.get("next") or {}).get("page"):
        data = api.get(f"/spaces/{space_id}/content/pages", {"page": data["next"]["page"]})
        pages += data.get("pages", data.get("items", []))
    return pages


# --- SUMMARY.md ------------------------------------------------------------------------------

ENTRY = re.compile(r"^(\s*)[*-] \[(.*?)\]\((.*?)\)\s*$")


def summary_entries(path):
    """Documents of a SUMMARY.md in order: title, file (relative to the section), depth."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = ENTRY.match(line)
        if m and not re.match(r"[a-z]+:", m.group(3)):
            out.append({"title": m.group(2), "file": m.group(3).split("#")[0], "depth": len(m.group(1)) // 2})
    return out


def norm_title(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()


def align(docs, entries):
    """Index of the SUMMARY entry of each API document (same order, same title, same depth), or
    None. Only exact matches: the two lists are aligned on their titles, then each pair must have
    the same depth."""
    sm = difflib.SequenceMatcher(None, [norm_title(d["title"]) for d in docs],
                                 [norm_title(e["title"]) for e in entries], autojunk=False)
    match = [None] * len(docs)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            if docs[a + k]["depth"] == entries[b + k]["depth"]:
                match[a + k] = b + k
    return match


# --- Main ------------------------------------------------------------------------------------

def repo_sections():
    """All the sections of migration/sections.yaml, skip ones included (Integrations, API Reference):
    their files are only read here, to give each page its file."""
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    return cfg["sections"]


def repo_section_of(sp, docs, sections, forced):
    """(section of this repository, how) for a GitBook section: --map, else the Git Sync folder of
    the space, else same path or title,
    else the only section whose SUMMARY.md has the same page titles (at least 80% of them, none
    other above 50%). (None, reason) otherwise: Integrations, API Reference, unknown section."""
    if sp["section_title"] in forced:
        d = forced[sp["section_title"]]
        return next((s for s in sections if s["dir"] == d), None), f"--map {d}"
    if sp["git_dir"]:
        found = next((s for s in sections if s["dir"] == sp["git_dir"]), None)
        return (found, "Git Sync") if found else (None, f"Git Sync docs/{sp['git_dir']}, not in {CONFIG}")
    keys = {sp["section_path"].lower(), sp["section_title"].lower(), sp["space_title"].lower()} - {""}
    found = [s for s in sections if {s["url"].lower(), s["dir"].lower(), s["title"].lower()} & keys]
    if len(found) == 1:
        return found[0], "same path or title"
    scores = []
    for s in sections:
        summary = Path("docs") / s["dir"] / "SUMMARY.md"
        entries = summary_entries(summary) if summary.exists() else []
        same = sum(m is not None for m in align(docs, entries)) if entries and docs else 0
        scores.append((same / max(len(docs), len(entries), 1), s))
    scores.sort(key=lambda x: -x[0])
    if scores and scores[0][0] >= 0.8 and (len(scores) == 1 or scores[1][0] < 0.5):
        return scores[0][1], f"same page titles ({scores[0][0]:.0%})"
    return None, "no section of this repository"


def preview_of(url, site_id):
    """The same URL on the preview host of the site (published URLs of draft sections use it)."""
    return PREVIEW.format(site=site_id) + url[len(BASE_URL):].lstrip("/")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--site", default="site_Gngbm")
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--seed", type=int, help="seed of the random choice of the pages to check by hand")
    ap.add_argument("--map", action="append", default=[], metavar="TITLE=DIR",
                    help="force the repository folder of a GitBook section, e.g. 'Solutions=sekoia-solutions'")
    args = ap.parse_args()

    token = os.environ.get("GITBOOK_TOKEN", "").strip()
    if not token:
        sys.exit("GITBOOK_TOKEN is not set: export your GitBook API token in this variable first "
                 "(it is only read from the environment, never written).")
    forced = dict(m.split("=", 1) for m in args.map)
    api = Api(token)
    del token

    try:
        org_id, site = find_site(api, args.site)
        spaces = site_spaces(api, org_id, site)
        check_sections(spaces)
        ours = repo_sections()
        rows, unmatched, url_gaps, notes, path_gaps = [], [], [], [], {}
        print(f"Site {site['id']} ({site.get('title', '')}): {len(spaces)} section(s)")
        for sp in spaces:
            prefix = "/".join(p for p in (sp["section_path"], sp["variant_path"]) if p)
            root = f"{BASE_URL}/{prefix}".rstrip("/")
            docs = [d for d in walk(space_pages(api, sp["space_id"])) if d["kind"] == "document"]
            sec, how_sec = repo_section_of(sp, docs, ours, forced)
            summary = Path("docs") / sec["dir"] / "SUMMARY.md" if sec else None
            entries = summary_entries(summary) if summary and summary.exists() else []
            matched = align(docs, entries) if entries else [None] * len(docs)
            for i, d in enumerate(docs):
                page = d["page"]
                path = (page.get("path") or d["slug_chain"]).strip("/")
                if page.get("path") and d["slug_chain"] and page["path"].strip("/") != d["slug_chain"]:
                    path_gaps.setdefault(sp["section_title"], []).append(f"{page['path']} (slugs: {d['slug_chain']})")
                final = root if i == 0 else f"{root}/{path}"   # home page: root of the section
                md, how = "", "unmatched"
                git_path = ((page.get("git") or {}).get("path") or "").strip("/")
                if sec and git_path:
                    for cand in (Path(git_path), Path("docs") / sec["dir"] / git_path):
                        if cand.is_file():
                            md, how = cand.as_posix(), "api"
                            break
                if sec and not md and matched[i] is not None:
                    md, how = (Path("docs") / sec["dir"] / entries[matched[i]]["file"]).as_posix(), "summary"
                    if not Path(md).is_file():
                        md, how = "", "unmatched"
                if sec and not md:
                    unmatched.append(f"{sp['section_title']}: {d['title']} ({final})")
                published = ((page.get("urls") or {}).get("published") or "").rstrip("/")
                if published and published.rstrip("/") != preview_of(final, site["id"]).rstrip("/"):
                    url_gaps.append(f"{d['title']}: computed {final}, published {published}")
                rows.append({"section_title": sp["section_title"], "section_path": sp["section_path"],
                             "page_title": d["title"], "gitbook_path": path, "final_url": final,
                             "md_file": md, "match": how})
            if sec and entries and len(docs) != len(entries):
                notes.append(f"{sp['section_title']}: {len(docs)} pages in GitBook, "
                             f"{len(entries)} in {summary}")
            sp.update(pages=len(docs), repo=sec["dir"] if sec else None, root=root, how=how_sec)
    except ApiError as e:
        sys.exit(str(e))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)

    # --- Summary
    print(f"\n{args.out}: {len(rows)} pages\n")
    for sp in spaces:
        flags = ", ".join(x for x in ("default section" if sp["section_default"] else "",
                                       "draft" if sp["draft"] else "",
                                       f"files: docs/{sp['repo']}, {sp['how']}" if sp["repo"] else f"files: {sp['how']}")
                          if x)
        print(f"  {sp['section_title']:<32} {sp['pages']:>4} pages  {sp['root']}  ({flags})")
        if sp["published"] and sp["published"] != preview_of(sp["root"], site["id"]).rstrip("/"):
            url_gaps.append(f"section {sp['section_title']}: computed {sp['root']}, published {sp['published']}")
    by_match = {k: sum(1 for r in rows if r["match"] == k) for k in ("api", "summary", "unmatched")}
    print(f"\nFiles: {by_match['api']} from the API, {by_match['summary']} from SUMMARY.md, "
          f"{by_match['unmatched']} without file (of which {len(unmatched)} in our sections)")

    # --- Checks
    problems = 0
    for title, items in (("Pages of our sections without file", unmatched),
                         ("Computed URL different from the published URL", url_gaps),
                         ("To check", notes)):
        if items:
            print(f"\n{title} ({len(items)}):")
            for x in items:
                print(f"  ! {x}")
    if path_gaps:
        print("\nAPI path different from the chain of group and page slugs (the API path is used):")
        for s, gaps in path_gaps.items():
            print(f"  ! {s}: {len(gaps)} pages, e.g. " + "; ".join(gaps[:3]))
    for col, what in (("final_url", "URL"), ("md_file", "file")):
        seen = {}
        for r in rows:
            if r[col]:
                seen.setdefault(r[col], []).append(r["page_title"])
        dups = {k: v for k, v in seen.items() if len(v) > 1}
        problems += len(dups)
        print(f"\n{what}s used twice: {len(dups)}")
        for k, v in dups.items():
            print(f"  ! {k}: {', '.join(v)}")

    # --- Pages to open by hand: one random page of each section
    rnd = random.Random(args.seed)
    print("\nPreview URLs to open by hand (one page of each section):")
    for s in dict.fromkeys(r["section_title"] for r in rows):
        r = rnd.choice([r for r in rows if r["section_title"] == s])
        print(f"  {s}: {r['page_title']}\n    {preview_of(r['final_url'], args.site)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
