#!/usr/bin/env python3
"""
Rewrites the absolute links https://docs.sekoia.com/... of our sections to the real URL of the page
they point to (migration/gitbook_urls.csv, exported by scripts/export_gitbook_urls.py).

For each link, the target file is found first, then its URL is given by section_links.url_of():
  1. URL already in gitbook_urls.csv: kept as is; playbook library page (moved to the
     Integrations space, flat there);
  2. URL built by the previous rule (section folder or former section path + path of the file),
     e.g. https://docs.sekoia.com/sekoia-solutions/defend/collect/intake_x;
  3. MkDocs URL (before the migration, or a page created on main since): docs/<path>.md,
     docs/<path>/index.md, or a redirect of mkdocs.yml;
then the file is followed to its current location (section split, GitBook renames; as a last
resort, the only page of the same section with the same name, reported as "same name").
The anchor (#...) is kept. Links between <!-- include:... --> markers are not touched: they are
regenerated from _shared_content by the sync. docs/integration/ and docs/developer/ are never touched.

Usage: python3 scripts/rewrite_site_links.py           (dry run: prints the changes)
       python3 scripts/rewrite_site_links.py --write
"""
import argparse
import csv
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import section_links as SL  # noqa: E402
from build_summary import Loader  # noqa: E402

LINK = re.compile(r"https?://docs\.sekoia\.(?:com|io)(/[^\s)\"'<>`\]]*)?")
INCLUDE_START = re.compile(r"<!--\s*include:")
INCLUDE_END = re.compile(r"<!--\s*endinclude:")
# Former section paths (before the GitBook site structure was set) -> section folder
FORMER_PATHS = {"usecases": "usecases", "faq-and-troubleshooting": "faq-and-troubleshooting",
                "api-documentation": "developer", "sekoia-solutions": "sekoia-solutions"}
# Links decided by hand (11 Dec 2026): former OpenAPI pages (their #tag/... anchors no longer exist in
# GitBook) and the former integrations list. None = kept as is (GitBook MCP server, not a page).
SITE = "https://docs.sekoia.com"
DECIDED = {
    f"{SITE}/developer/api/#/intelligence": f"{SITE}/api/intelligence/reports",
    f"{SITE}/api-documentation/api#/configuration/intakes": f"{SITE}/api/configuration/intakes",
    f"{SITE}/xdr/develop/rest_api/playbooks/": f"{SITE}/api/automation/playbooks",
    f"{SITE}/xdr/develop/rest_api/playbooks/#tag/Playbooks/operation/post_playbooks_resource": f"{SITE}/api/automation/playbooks",
    f"{SITE}/cti/develop/rest_api/intelligence/": f"{SITE}/api/intelligence/ioc-collections",
    f"{SITE}/cti/develop/rest_api/intelligence/#tag/IOC-Collections/operation/post_collection_indicators_text_resource":
        f"{SITE}/api/intelligence/ioc-collections",
    f"{SITE}/integration/integrations/": f"{SITE}/integrations",
    f"{SITE}/~gitbook/mcp": None,
}
# Pages merged into another one in GitBook (no rename in the Git history)
MERGED = {"docs/developer/quickstart.md": "docs/developer/README.md"}
# Playbook library: moved to the Integrations space (orphans.delete of migration/sections.yaml),
# flat there: .../automate/library/<name> and .../action_library/<category>/<name>
LIBRARY = re.compile(r"(?:^|/)(?:automate/library|action_library(?:/[^/]+)?)/([^/]+)$")
LIBRARY_DIR = "docs/integration/action_library"


def tree(ref):
    return set(subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, "docs"],
                              capture_output=True, text=True).stdout.split())


class Resolver:
    def __init__(self):
        site = SL.config()["site_url"].rstrip("/")
        # URL path (without the site, "" for the home page) -> file
        self.real = {u[len(site):].strip("/"): f for f, u in SL.real_urls().items() if u.startswith(site)}
        # Every exported URL, pages without a file included (OpenAPI pages of API Reference)
        with SL.URLS.open(encoding="utf-8", newline="") as fh:
            self.site_urls = {r["final_url"].rstrip("/") for r in csv.DictReader(fh)}
        self.mkdocs_files = tree("pre-migration") | tree("origin/main")
        # Pages served by MkDocs through a symlink (materialized folders)
        manifest = Path("migration/materialized.tsv")
        if manifest.exists():
            for line in manifest.read_text(encoding="utf-8").splitlines():
                if "\t" in line:
                    dest_dir, src = line.split("\t")
                    srcs = [Path(src)] if Path(src).is_file() else sorted(Path(src).rglob("*.md"))
                    self.mkdocs_files |= {dest_dir + p.as_posix()[len(src):] for p in srcs}
        cfg = yaml.load(SL.mkdocs_text(), Loader=Loader)
        self.redirects = {}
        for p in cfg.get("plugins", []):
            if isinstance(p, dict) and "redirects" in p:
                self.redirects = {k: v for k, v in p["redirects"].get("redirect_maps", {}).items()}
        self.sections = {s["dir"]: s for s in SL.config()["sections"]}
        self.by_path = {**{s["url"]: d for d, s in self.sections.items() if s["url"]},
                        **{d: d for d in self.sections}, **FORMER_PATHS}

    def current(self, docs_path):
        """(current file docs/..., how) of a path of the history, or (None, None). Last resort: the
        only page of the same section with the same name (page moved and reformatted by GitBook
        in one commit, seen by Git as deleted + added)."""
        cur = SL.map_path(MERGED.get(docs_path, docs_path))
        if Path(cur).is_file():
            return cur, None
        same = SL._same_page(cur)
        return (same, "same name") if same else (None, None)

    def file_of(self, path):
        """(file relative to docs/, how) of a URL path without anchor, or (None, reason)."""
        path = re.sub(r"(/index)?(\.html|\.md)?/?$", "", path.strip("/"))
        if path in self.real:
            return self.real[path], "real URL"
        # Playbook library page (before any match on the name: the integrations have pages with the same names)
        m = LIBRARY.search(path)
        if m and Path(f"{LIBRARY_DIR}/{m.group(1)}.md").is_file():
            return f"{LIBRARY_DIR}/{m.group(1)}.md"[len("docs/"):], "playbook library"
        # 2. Previous rule: <section path or folder>/<path of the file in the section>
        head, _, inner = path.partition("/")
        if head in self.by_path:
            d = self.by_path[head]
            cands = [f"docs/{d}/{inner}.md", f"docs/{d}/{inner}/README.md", f"docs/{d}/{inner}/index.md"] \
                if inner else [f"docs/{d}/{SL._readme(d) or 'README.md'}"]
            for c in cands:
                cur, how = self.current(c)
                if cur:
                    return cur[len("docs/"):], how or "previous rule"
        # 3. MkDocs URL
        for c in ([f"{path}.md", f"{path}/index.md", f"{path}/README.md"] if path else ["index.md"]):
            if f"docs/{c}" in self.mkdocs_files:
                cur, how = self.current(f"docs/{c}")
                if cur:
                    return cur[len("docs/"):], how or "MkDocs page"
            if c in self.redirects and not str(self.redirects[c]).startswith("http"):
                cur, how = self.current("docs/" + self.redirects[c])
                if cur:
                    return cur[len("docs/"):], how or "MkDocs redirect"
        return None, "no page found"

    def resolve(self, url):
        if url in DECIDED:
            return DECIDED[url] or url, "decided by hand"
        if url.split("#")[0].rstrip("/") in self.site_urls:
            return url, "real URL"
        m = LINK.match(url)
        full = m.group(1) or "/"
        path, _, anchor = full.partition("#")
        path = path.split("?")[0]
        if path.startswith("/assets/") or re.search(r"\.(png|jpe?g|gif|svg|pdf|json|ya?ml|zip)$", path):
            return None, "file, not a page"
        f, how = self.file_of(path)
        if not f:
            return None, how
        new = SL.url_of(f)
        if not new:
            return None, f"{f}: outside the sections"
        return new + (f"#{anchor}" if anchor else ""), how


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    ours = [s["dir"] for s in SL.config()["sections"] if not s.get("skip")]
    files = [f for f in subprocess.run(["git", "ls-files", *[f"docs/{d}" for d in ours]],
                                       capture_output=True, text=True).stdout.split() if f.endswith(".md")]
    r = Resolver()
    stats, unresolved, changes, in_includes = Counter(), [], [], 0
    for f in files:
        text = Path(f).read_text(encoding="utf-8")
        out, inside = [], False
        for n, line in enumerate(text.splitlines(keepends=True), 1):
            if INCLUDE_START.search(line):
                inside = True
            if inside:
                in_includes += len(LINK.findall(line))
            else:
                def sub(m):
                    new, how = r.resolve(m.group(0))
                    if new is None:
                        stats["unresolved"] += 1
                        unresolved.append((f, n, m.group(0), how))
                        return m.group(0)
                    stats[how] += 1
                    if new != m.group(0):
                        stats["changed"] += 1
                        changes.append((f, n, m.group(0), new))
                    return new
                line = LINK.sub(sub, line)
            if INCLUDE_END.search(line):
                inside = False
            out.append(line)
        new_text = "".join(out)
        if args.write and new_text != text:
            Path(f).write_text(new_text, encoding="utf-8")

    total = sum(v for k, v in stats.items() if k != "changed")
    print(f"{total} links ({len(files)} files read, {in_includes} more inside include blocks, left to the sync)")
    for k in ("real URL", "previous rule", "MkDocs page", "MkDocs redirect", "same name", "playbook library",
              "decided by hand", "unresolved"):
        print(f"  {k:<16} {stats[k]}")
    print(f"  changed          {stats['changed']}" + ("" if args.write else " (dry run: nothing written)"))
    print("\nChanges (old -> new):")
    for old, new in sorted(Counter((o, n) for _, _, o, n in changes)):
        k = sum(1 for _, _, o, n in changes if (o, n) == (old, new))
        print(f"  {old}\n    -> {new}" + (f"  (x{k})" if k > 1 else ""))
    if unresolved:
        print(f"\nUnresolved ({len(unresolved)}):")
        for f, n, url, how in unresolved:
            print(f"  ! {f}:{n}  {url}  ({how})")


if __name__ == "__main__":
    main()
