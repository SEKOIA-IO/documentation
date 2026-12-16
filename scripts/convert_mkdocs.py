#!/usr/bin/env python3
"""
Converts the MkDocs Material syntax of the Sekoia docs to GitBook syntax.

Idempotent: safe to re-run (content already converted is no longer detected).

Conversions:
  !!! type "Title"         -> {% hint style="..." %}   (title kept in bold)
  ??? type "Title"         -> <details><summary>Title</summary> ... </details>   (???+ -> <details open>)
  === "Tab"                -> {% tabs %}{% tab title="Tab" %} ... {% endtabs %}
  ![img](x){: style=...}   -> ![img](x)                (MkDocs attributes removed)
  ](/xdr/page.md)          -> ](../../xdr/page.md)     (absolute links -> relative)
  {!_shared_content/x.md!} -> content of the included file (--inline-includes option)
  {!_shared_content/a/x.md!} -> {% include "../.gitbook/includes/a-x.md" %} (--gitbook-includes option:
                              GitBook reusable content, generated includes are left as is)
  {!.../generated/<uuid>.md!} -> {% include "../.gitbook/includes/intakes/<uuid>.md" %} (--generated-includes
                              option: linked only if the generator already wrote the include, else kept;
                              the converter never writes intakes/ or asset_connectors/, only suggested rules)
  ++ctrl+c++               -> `Ctrl+C`
  | `` | `a || b` |        -> |  | `a \\|\\| b` |       (table cells GitBook would break or split)
  code  # (1)              -> code                     (annotation markers removed, the list is kept)
  ```py title="x" linenums -> {% code title="x" lineNumbers="true" %} ... {% endcode %}  (hl_lines dropped)
  uuid: ...                -> ---\nuuid: ...\n---     (metadata lines at the top of a page, hidden by
  name: ...                                            MkDocs, become a front matter GitBook hides too)

The line endings (LF or CRLF) of each file are preserved.

{!...!} inside code blocks and inline code is left as is.

What has to be fixed by hand (HTML with style, <br>, <table>, <iframe>/<video>,
attributes outside links, admonitions the script cannot parse) is listed in the report, file by file, without being changed.

Usage:
  python scripts/convert_mkdocs.py docs/ --exclude integration            # dry run
  python scripts/convert_mkdocs.py docs/ --exclude integration --write
  python scripts/convert_mkdocs.py docs/ --since gitbook-last-sync --write  # changed files only

  # Integration team usage:
  python scripts/convert_mkdocs.py docs/ --only integration --exclude integration/action_library
"""
import argparse
import os
import re
import subprocess
import sys
from urllib.parse import quote, unquote

from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import section_links as SL  # noqa: E402
import yaml  # noqa: E402

HINT_STYLE = {
    "note": "info", "info": "info", "abstract": "info", "summary": "info", "example": "info",
    "quote": "info", "question": "info", "alternative": "info",
    "tip": "success", "tips": "success", "success": "success", "check": "success", "done": "success",
    "information": "info", "prerequisites": "info",
    "warning": "warning", "important": "warning", "caution": "warning", "attention": "warning",
    "warn": "warning", "disclaimer": "warning",
    "danger": "danger", "error": "danger", "failure": "danger", "bug": "danger",
}
# The words after the type (extra CSS classes, "inline", "inline end") have no GitBook equivalent: ignored
ADMON_RE = re.compile(r'^(?P<ind>[ \t]*)(?P<mark>!!!|\?\?\?\+?)\s*(?P<type>[\w-]+)?'
                      r'(?:\s+[\w-]+)*\s*(?:"(?P<title>[^"]*)")?\s*$')
TAB_RE = re.compile(r'^(?P<ind>[ \t]*)===\+?\s+"(?P<title>[^"]*)"\s*$')
FENCE_RE = re.compile(r'^\s*(`{3,}|~{3,})')
ATTR_RE = re.compile(r'(\]\([^)]*\))\{[^}\n]*\}')
LINK_RE = re.compile(r'(\]\(<?)(/[^)\s#>]*(?: [^)#>]*)?)(#[^)\s>]*)?(>?\))')
INCLUDE_RE = re.compile(r'\{!\s*([^!\s]+)\s*!\}')
# Included content is wrapped in markers so it can be refreshed
# when the source file in _shared_content changes (generated content in particular).
MARKED_RE = re.compile(r'<!-- include:(?P<p>[^ ]+) -->\n.*?\n<!-- endinclude:(?P=p) -->', re.S)
# pymdownx.keys keyboard shortcuts: ++ctrl+alt+del++
KEYS_RE = re.compile(r'\+\+([A-Za-z0-9]+(?:\+[A-Za-z0-9]+)*)\+\+')
# Code annotations (content.code.annotate): "# (1)" or "// (1)!" marker at the end of a line,
# removed only if the block is followed by its annotation list ("1. ..."), so that
# ordinary code such as "count // (2)" is left alone. In Python, "//" is floor division, never a
# comment: only "#" markers are removed there.
ANNOT_RE = re.compile(r'\s*(?:#|//)\s*\(\d+\)!?\s*$')
HASH_ANNOT_RE = re.compile(r'\s*#\s*\(\d+\)!?\s*$')
HASH_ONLY_LANGS = {"python", "py", "python3", "py3", "pycon", "pyi"}
FENCE_LANG_RE = re.compile(r'^\s*(?:`{3,}|~{3,})\s*\{?\s*\.?([\w+#-]+)')
ANNOT_LIST_RE = re.compile(r'\s*1\.\s+\S')
# Inline code `...` (or ``...``), left as is by convert_keys
CODE_SPAN_RE = re.compile(r'(`+).*?\1')
# Same, across the lines of a paragraph (a code span may contain line breaks)
CODE_SPAN_ML_RE = re.compile(r'(`+).*?\1', re.S)
# Table cells GitBook (GFM) parses differently from MkDocs: an empty code span cell breaks the rest
# of the page, and a | inside inline code splits the cell
EMPTY_CODE_CELL_RE = re.compile(r'(?<=\|)( *)``( *)(?=\|)')
TABLE_CODE_SPAN_RE = re.compile(r'(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)')
# Relative link or image in shared content: in MkDocs it resolves from the including page,
# in GitBook from .gitbook/includes/, so it cannot be kept (absolute links are converted)
SHARED_REL_LINK_RE = re.compile(r'(?:\]\(<?|src=")(?![a-z][\w+.-]*:|/|#|<)([^)"\s>]+)', re.I)
# Syntax not converted automatically, reported to be fixed by hand (outside code blocks)
TO_REVIEW = {
    "HTML with style": re.compile(r'<[a-z][\w-]*\b[^>]*\bstyle=', re.I),
    "<br> tags": re.compile(r'<br\s*/?>', re.I),
    "HTML tables": re.compile(r'<table\b', re.I),
    "<iframe>/<video>": re.compile(r'<(?:iframe|video)\b', re.I),
    "{: ...} / {#...} attributes outside links": re.compile(r'\{:[^}\n]*\}|\{\s*[#.][\w-][^}\n%]*\}\s*$'),
    "unconverted admonitions": re.compile(r'^\s*(?:!!!|\?\?\?)'),
    "<aside>/<div>/<center> blocks": re.compile(r'<(?:aside|div|center)\b', re.I),
}
# src="/assets/..." in HTML tags (<img>, <video>, <source>): made relative like Markdown images
SRC_RE = re.compile(r'(src=")(/(?!/)[^"]+)(")')  # not protocol-relative URLs (src="//host/...")
# {% include "../.gitbook/includes/x.md" %} already written by a previous run
GB_INCLUDE_RE = re.compile(r'\{%\s*include\s+"([^"]*\.gitbook/includes/[^"]+)"\s*%\}')
# Relative links to a .md page: checked, never changed
REL_MD_RE = re.compile(r'\]\((?!https?://|mailto:|/|#)([^)\s#]+\.md)(?:#[^)\s]*)?\)')
# Fence attributes (pymdownx.highlight): ```py title="x" linenums="1" hl_lines="2 3"
FENCE_TITLE_RE = re.compile(r'\s*\btitle="([^"]*)"')
FENCE_LINENUMS_RE = re.compile(r'\s*\blinenums(?:="[^"]*")?')
FENCE_HL_RE = re.compile(r'\s*\bhl_lines="[^"]*"')

# Includes produced by the generators (intakes generator: #3383, asset connectors generator: #3413)
GENERATED_INCLUDE_RE = re.compile(r'generated|do_not_edit')
# --generated-includes: generated include -> path under .gitbook/includes/ where the GitBook generator
# writes it. Owned targets (GENERATOR_OWNED) are only linked, suggested rules are written. (source, reusable content)
GENERATOR_OWNED = ("intakes/", "asset_connectors/")  # written only by their generators, never by the converter
GENERATED_TARGETS = [
    ("_shared_content/operations_center/integrations/generated/{}.md", "intakes/{}.md"),  # also <uuid>_sample
    ("_shared_content/operations_center/integrations/generated_assets_documentation/{}.md", "asset_connectors/{}.md"),
    ("_shared_content/operations_center/detection/generated/suggested_rules_{}_do_not_edit_manually.md",
     "detection/suggested_rules_{}.md"),
]
# Attribute at the end of a heading: ### Title { data-search-exclude }. Not {#id}: links may use it.
HEADING_ATTR_RE = re.compile(r'^(#{1,6}[ \t].*?)[ \t]*\{:?[ \t]*(?![#%])[^}#%\n]*\}[ \t]*$', re.M)


def generated_target(src):
    """Generated include source -> path under .gitbook/includes/, or None."""
    for source, target in GENERATED_TARGETS:
        m = re.fullmatch(re.escape(source).replace(r"\{\}", r"([^/]+?)"), src)
        if m:
            return target.format(m.group(1))
    return None


def generated_source(target):
    """Path under .gitbook/includes/ -> generated include source, or None."""
    for source, pattern in GENERATED_TARGETS:
        m = re.fullmatch(re.escape(pattern).replace(r"\{\}", r"([^/]+?)"), target)
        if m:
            return source.format(m.group(1))
    return None

stats = Counter()
REUSABLE = {}  # reusable content to write (path -> text), --gitbook-includes option
CURRENT = [""]  # current file, for messages
WRITE = [False]  # --write: images are copied into the section only then, a dry run writes nothing
ANNOTATED = set()  # files already reported for code annotations


def indent_width(s):
    return len(s.expandtabs(4)) - len(s.expandtabs(4).lstrip(" "))


def take_block(lines, i, base):
    """Collects the indented lines (body of an admonition or a tab), dedented by the body's own
    indentation (4 spaces as a rule, but a body indented by 8 must not become a code block)."""
    body = []
    while i < len(lines):
        line = lines[i]
        if line.strip() == "":
            body.append("")
            i += 1
            continue
        if indent_width(line) > base:
            body.append(line.expandtabs(4))
            i += 1
            continue
        break
    while body and body[-1] == "":
        body.pop()
        i -= 1
    while body and body[0] == "":
        body.pop(0)
    strip = min((indent_width(b) for b in body if b), default=0)
    return [b[strip:] if b else "" for b in body], i


def convert_blocks(lines):
    out, i, fence = [], 0, None
    while i < len(lines):
        line = lines[i]
        m_f = FENCE_RE.match(line)
        if m_f:
            mk = m_f.group(1)
            if fence is None:
                fence = (mk[0], len(mk))
                closing = closing_fence_index(lines, i, fence)
                annotated = has_annotation_list(lines, closing)
                lang = FENCE_LANG_RE.match(line)
                annot_re = HASH_ANNOT_RE if lang and lang.group(1).lower() in HASH_ONLY_LANGS else ANNOT_RE
                line = re.sub(r'\s*\{\s*\.annotate\s*\}', '', line)
                line, code_open = fence_attributes(line)
                if code_open and closing is None:
                    stats["code blocks without a closing fence (attributes kept, fix by hand)"] += 1
                    print(f"  ! {CURRENT[0]}: code block without a closing fence: {line.strip()[:80]}", file=sys.stderr)
                    code_open, line = None, lines[i]
                if code_open:
                    out.append(line[:len(line) - len(line.lstrip())] + code_open)
                    wrapped = True
                else:
                    wrapped = False
            elif mk[0] == fence[0] and len(mk) >= fence[1]:
                fence = None
                if wrapped:
                    out.append(line)
                    line = line[:len(line) - len(line.lstrip())] + "{% endcode %}"
            out.append(line)
            i += 1
            continue
        if fence:
            out.append(strip_annotation(line, annot_re) if annotated else line)
            i += 1
            continue

        m = ADMON_RE.match(line)
        if m:
            ind, base = m.group("ind"), indent_width(line)
            kind = (m.group("type") or "note").lower()
            title = m.group("title")
            body, i = take_block(lines, i + 1, base)
            if not any(b.strip() for b in body):
                stats["empty admonitions in the source (text not indented: fix by hand)"] += 1
                print(f"  ! {CURRENT[0]}: empty admonition: '{line.strip()}' (the text that follows is not indented)", file=sys.stderr)
            body = [ind + b if b else "" for b in convert_blocks(body)]
            if m.group("mark").startswith("???"):
                summary = title or kind.capitalize()
                opening = "<details open>" if m.group("mark") == "???+" else "<details>"
                out += [f"{ind}{opening}", f"{ind}<summary>{summary}</summary>", ""] + body + ["", f"{ind}</details>"]
                stats["??? collapsibles"] += 1
            else:
                style = HINT_STYLE.get(kind, "info")
                if kind not in HINT_STYLE:
                    stats[f"unknown admonition type '{kind}' -> info"] += 1
                head = [f"{ind}**{title}**", ""] if title else []
                out += [f'{ind}{{% hint style="{style}" %}}'] + head + body + [f"{ind}{{% endhint %}}"]
                stats["!!! admonitions"] += 1
            continue

        m = TAB_RE.match(line)
        if m:
            ind, base = m.group("ind"), indent_width(line)
            out.append(f"{ind}{{% tabs %}}")
            while True:
                body, i = take_block(lines, i + 1, base)
                body = [ind + b if b else "" for b in convert_blocks(body)]
                out += [f'{ind}{{% tab title="{m.group("title")}" %}}'] + body + [f"{ind}{{% endtab %}}"]
                stats["=== tabs"] += 1
                j = i
                while j < len(lines) and lines[j].strip() == "":
                    j += 1
                m = TAB_RE.match(lines[j]) if j < len(lines) else None
                if not m or indent_width(lines[j]) != base:
                    break
                i = j
            out.append(f"{ind}{{% endtabs %}}")
            continue

        out.append(convert_keys(line))
        i += 1
    return out


def fence_attributes(line):
    """Opening fence: moves title= / linenums to a GitBook {% code %} block, drops hl_lines.
    Returns the cleaned fence line and the {% code %} opening tag (or None)."""
    title = FENCE_TITLE_RE.search(line)
    linenums = FENCE_LINENUMS_RE.search(FENCE_TITLE_RE.sub("", line))
    if FENCE_HL_RE.search(line):
        line = FENCE_HL_RE.sub("", line)
        stats["hl_lines removed from code blocks (no GitBook equivalent)"] += 1
    if not (title or linenums):
        return line, None
    line = FENCE_LINENUMS_RE.sub("", FENCE_TITLE_RE.sub("", line))
    attrs = (f' title="{title.group(1)}"' if title else "") + (' lineNumbers="true"' if linenums else "")
    stats["code block attributes -> {% code %}"] += 1
    return line.rstrip(), f"{{% code{attrs} %}}"


def sub_outside_code(rx, repl, text):
    """rx.sub(repl, text), except inside fenced code blocks and inline code.
    Inline code is found paragraph by paragraph, since a code span may contain line breaks."""
    out, fence, para = [], None, []

    def flush():
        if para:
            chunk, parts, pos = "\n".join(para), [], 0
            for m in CODE_SPAN_ML_RE.finditer(chunk):
                parts += [rx.sub(repl, chunk[pos:m.start()]), m.group(0)]
                pos = m.end()
            parts.append(rx.sub(repl, chunk[pos:]))
            out.append("".join(parts))
            para.clear()

    for line in text.split("\n"):
        m_f = FENCE_RE.match(line)
        if m_f:
            flush()
            mk = m_f.group(1)
            if fence is None:
                fence = (mk[0], len(mk))
            elif mk[0] == fence[0] and len(mk) >= fence[1]:
                fence = None
            out.append(line)
        elif fence or not line.strip():
            flush()
            out.append(line)
        else:
            para.append(line)
    flush()
    return "\n".join(out)


def closing_fence_index(lines, opening_fence_index, fence):
    """Index of the fence that closes the one opened at opening_fence_index, or None."""
    fence_char, fence_len = fence
    for j in range(opening_fence_index + 1, len(lines)):
        match = FENCE_RE.match(lines[j])
        if match and match.group(1)[0] == fence_char and len(match.group(1)) >= fence_len:
            return j
    return None


def has_annotation_list(lines, closing_fence_index):
    if closing_fence_index is None:
        return False
    next_text_index = closing_fence_index + 1
    while next_text_index < len(lines) and lines[next_text_index].strip() == "":
        next_text_index += 1

    return next_text_index < len(lines) and bool(ANNOT_LIST_RE.match(lines[next_text_index]))


def strip_annotation(line, annot_re=ANNOT_RE):
    """Removes a code annotation marker; the annotation list below the block is kept."""
    new = annot_re.sub("", line)
    if new != line:
        stats["code annotations removed (review the list below the block)"] += 1
        if CURRENT[0] not in ANNOTATED:
            ANNOTATED.add(CURRENT[0])
            print(f"  ! {CURRENT[0]}: code annotations removed, review the list below the block", file=sys.stderr)
    return new


def convert_keys(line):
    def keys(m):
        stats["++keys++ shortcuts"] += 1
        return "`" + "+".join(k.capitalize() for k in m.group(1).split("+")) + "`"
    parts, pos = [], 0
    for m in CODE_SPAN_RE.finditer(line):
        parts += [KEYS_RE.sub(keys, line[pos:m.start()]), m.group(0)]
        pos = m.end()
    parts.append(KEYS_RE.sub(keys, line[pos:]))
    return "".join(parts)


def report_to_review(text):
    """Reports (without changing it) the syntax the script cannot convert, outside code blocks.
    Run it on the text as it is on disk, so the line numbers can be followed."""
    fence = None
    for n, line in enumerate(text.split("\n"), 1):
        m_f = FENCE_RE.match(line)
        if m_f:
            mk = m_f.group(1)
            if fence is None:
                fence = (mk[0], len(mk))
            elif mk[0] == fence[0] and len(mk) >= fence[1]:
                fence = None
            continue
        if fence:
            continue
        for label, rx in TO_REVIEW.items():
            # What the converter handles itself is not reported: parsable admonitions, link attributes
            if rx.search(ATTR_RE.sub(r"\1", line)) and not ADMON_RE.match(line):
                stats[f"to fix by hand: {label}"] += 1
                print(f"  ! {CURRENT[0]}:{n}: to fix by hand ({label}): {line.strip()[:100]}", file=sys.stderr)


def fix_table_cells(text):
    """In table rows (outside code blocks): an empty code span cell (``) becomes an empty cell,
    and a | inside inline code is escaped (\\|). Escaped pipes are kept, so a re-run changes nothing."""
    def empty(m):
        stats["empty inline code cells -> empty cells"] += 1
        return m.group(1) + m.group(2)

    def escape(m):
        code = re.sub(r"(?<!\\)\|", r"\\|", m.group(2))
        if code != m.group(2):
            stats["| in inline code in tables escaped"] += 1
        return m.group(1) + code + m.group(1)

    out, fence = [], None
    for line in text.split("\n"):
        m_f = FENCE_RE.match(line)
        if m_f:
            mk = m_f.group(1)
            if fence is None:
                fence = (mk[0], len(mk))
            elif mk[0] == fence[0] and len(mk) >= fence[1]:
                fence = None
        elif not fence and line.lstrip().startswith("|"):
            line = TABLE_CODE_SPAN_RE.sub(escape, EMPTY_CODE_CELL_RE.sub(empty, line))
        out.append(line)
    return "\n".join(out)


def convert_inline(text, path, docs_root):
    def attr(m):
        stats["{: ...} attributes removed"] += 1
        return m.group(1)
    text = ATTR_RE.sub(attr, text)

    def heading_attr(m):
        stats["{ ... } heading attributes removed"] += 1
        return m.group(1)
    text = sub_outside_code(HEADING_ATTR_RE, heading_attr, text)

    sectioned = SL.config() and docs_root == Path("docs").absolute()

    def resolve(target):
        """Site-absolute path (/xdr/page.md, /assets/x.png) -> link relative to the page, or None."""
        target = unquote(target)
        abs_target = docs_root / target.lstrip("/")
        if not abs_target.exists() and not Path(target).suffix:
            abs_target = docs_root / (target.strip("/") + ".md")
        if not abs_target.exists() and sectioned:   # old path: follow the moves
            moved = SL.map_path("docs/" + abs_target.relative_to(docs_root).as_posix())
            abs_target = Path(moved).absolute()
        if not abs_target.exists():
            stats["absolute links to a missing target (left as is)"] += 1
            print(f"  ! link target not found: {path}: {target}", file=sys.stderr)
            return None
        if sectioned:
            rel = SL.link_for(abs_target.relative_to(docs_root).as_posix(),
                              path.relative_to(docs_root).as_posix(), docs_root, copy=WRITE[0])
        else:
            rel = os.path.relpath(abs_target, path.parent).replace(os.sep, "/")
        stats["absolute links -> relative"] += 1
        return quote(rel, safe="/:#")

    def link(m):
        rel = resolve(m.group(2))
        return m.group(0) if rel is None else f"{m.group(1)}{rel}{m.group(3) or ''}{m.group(4)}"

    def src(m):
        rel = resolve(m.group(2))
        return m.group(0) if rel is None else f"{m.group(1)}{rel}{m.group(3)}"

    text = fix_table_cells(SRC_RE.sub(src, LINK_RE.sub(link, text)))
    for m in REL_MD_RE.finditer(text):
        if not Path(os.path.normpath(path.parent / unquote(m.group(1)))).exists():
            stats["relative links to a missing target (left as is)"] += 1
            print(f"  ! {CURRENT[0]}: relative link target not found: {m.group(1)}", file=sys.stderr)
    return text


REL_RE = re.compile(r'(\]\(<?|src=")([^/<)"\s#:?][^)"\s#?>]*)((?:#[^)"\s>]*)?>?[)"])')


def rebase_included(content):
    """After the section split, included content re-inserted into a moved page keeps relative links
    written for the page's old location: recompute them (section rules)."""
    cur = CURRENT[0]
    docs_root = Path("docs").absolute()
    if not (SL.config() and cur and (docs_root / cur).exists()):
        return content
    inverse = {v: k for k, v in SL.rename_map()[0].items()}
    orig = inverse.get("docs/" + cur, "docs/" + cur)[len("docs/"):]
    if orig == cur:
        return content

    def fix(m):
        t = unquote(m.group(2))
        old_target = os.path.normpath(os.path.join(os.path.dirname(orig), t))
        if old_target.startswith("assets/"):
            new_rel = old_target
        else:
            moved = SL.map_path("docs/" + old_target)
            if not Path(moved).exists():
                return m.group(0)
            new_rel = moved[len("docs/"):]
        return m.group(1) + SL.link_for(new_rel, cur, docs_root, copy=WRITE[0]) + m.group(3)
    return REL_RE.sub(fix, content)


def inline_includes(text, repo_root, depth=0, skip_generated=False):
    def raw(rel):
        content = (repo_root / rel).read_text(encoding="utf-8").rstrip("\n")
        content = inline_includes(content, repo_root, depth + 1, skip_generated) if depth < 5 else content
        return rebase_included(content) if depth == 0 else content

    def repl(m):
        rel = m.group(1)
        if skip_generated and GENERATED_INCLUDE_RE.search(rel):
            stats["generated includes left as is (generators to adapt)"] += 1
            return m.group(0)
        if not (repo_root / rel).exists():
            stats["includes not found"] += 1
            print(f"  ! {CURRENT[0]}: include not found: {rel}", file=sys.stderr)
            return m.group(0)
        stats["{!...!} includes replaced"] += 1
        if depth:  # nested include: no markers
            return raw(rel)
        return f"<!-- include:{rel} -->\n{raw(rel)}\n<!-- endinclude:{rel} -->"

    def refresh(m):
        rel = m.group("p")
        if not (repo_root / rel).exists():
            return m.group(0)
        return f"<!-- include:{rel} -->\n{raw(rel)}\n<!-- endinclude:{rel} -->"

    if depth == 0:
        text = MARKED_RE.sub(refresh, text)
    return sub_outside_code(INCLUDE_RE, repl, text)


@lru_cache(maxsize=None)
def shared_sources(repo_root):
    """reusable content name -> source paths under _shared_content (hand-written files only).

    Built from the whole tree, not from the files met by the current run, so that two sources that
    would share a reusable content are caught whatever the folders converted in each run."""
    index = {}
    for src in sorted((repo_root / "_shared_content").rglob("*.md")):
        rel = src.relative_to(repo_root).as_posix()
        if not GENERATED_INCLUDE_RE.search(rel):
            index.setdefault(reusable_name(rel), []).append(rel)
    return index


def gitbook_includes(text, path, docs_root, repo_root, do_generated=False):
    """{!_shared_content/a/x.md!} -> {% include "<relative>/.gitbook/includes/a-x.md" %}.

    The included file (hand-written) is converted and written to the .gitbook/includes/ folder of the
    GitBook section (first folder under docs_root), where GitBook reads it as reusable content.
    Its name is built from its whole path under _shared_content/, so that files with the same name in
    different folders (ioccollections.md, misp.md...) never share a reusable content.
    A nested include is copied into the reusable content. Generated includes are left as is, unless
    do_generated (--generated-includes): then suggested rules are converted and written, and
    the intakes and asset connectors (GENERATOR_OWNED) are only linked once their generator wrote them.
    The reusable contents already referenced by a converted page are regenerated from their source
    too, so a change in _shared_content/ reaches .gitbook/includes/ on the next run.
    """
    rel = path.relative_to(docs_root)
    section = docs_root / rel.parts[0] if len(rel.parts) > 1 else docs_root
    includes_dir = section / ".gitbook" / "includes"

    def generate(src, target=None):
        if target is None:
            target = includes_dir / reusable_name(src)
            others = [o for o in shared_sources(repo_root).get(target.name, []) if o != src]
            if others:
                raise SystemExit(f"{src} and {others[0]} would share {target}: rename one of them")
        if target not in REUSABLE:
            page, CURRENT[0] = CURRENT[0], target.relative_to(docs_root).as_posix()
            content = (repo_root / src).read_text(encoding="utf-8").rstrip("\n")
            content = inline_includes(content, repo_root, depth=1, skip_generated=True)

            def relative(m):
                stats["relative links in shared content (use an absolute link in the source)"] += 1
                print(f"  ! {src}: relative link in shared content, use an absolute link: {m.group(1)}",
                      file=sys.stderr)
                return m.group(0)
            sub_outside_code(SHARED_REL_LINK_RE, relative, content)
            content = "\n".join(convert_blocks(content.split("\n")))
            REUSABLE[target] = convert_inline(content, target, docs_root) + "\n"
            CURRENT[0] = page
        return target

    def repl(m):
        src = m.group(1)
        generated = GENERATED_INCLUDE_RE.search(src)
        sub = generated_target(src) if generated and do_generated else None
        if generated and not sub:
            stats["generated includes left as is (generators to adapt)"] += 1
            return m.group(0)
        if sub and sub.startswith(GENERATOR_OWNED):
            if not (includes_dir / sub).exists():
                stats["generated includes not produced yet (run the generator)"] += 1
                print(f"  ! {CURRENT[0]}: include not found, run the generator: {sub}", file=sys.stderr)
                return m.group(0)
            target = includes_dir / sub
            stats["generated includes -> GitBook reusable content {% include %}"] += 1
        elif not (repo_root / src).exists():
            stats["includes not found"] += 1
            print(f"  ! {CURRENT[0]}: include not found: {src}", file=sys.stderr)
            return m.group(0)
        elif sub:
            target = generate(src, includes_dir / sub)
            stats["generated includes -> GitBook reusable content {% include %}"] += 1
        else:
            target = generate(src)
            stats["includes -> GitBook reusable content {% include %}"] += 1
        link = os.path.relpath(target, path.parent).replace(os.sep, "/")
        return f'{{% include "{link}" %}}'

    def refresh(m):
        target = (path.parent / m.group(1)).resolve()
        if do_generated and target.is_relative_to(includes_dir.resolve()):
            rel_target = target.relative_to(includes_dir.resolve()).as_posix()
            if rel_target.startswith(GENERATOR_OWNED):
                return m.group(0)
            src = generated_source(rel_target)
            if src and (repo_root / src).exists():
                generate(src, includes_dir / target.relative_to(includes_dir.resolve()))
                return m.group(0)
        name = Path(m.group(1)).name
        srcs = shared_sources(repo_root).get(name, [])
        if srcs and (path.parent / m.group(1)).resolve() == (includes_dir / name).resolve():
            generate(srcs[0])  # with several sources, generate() stops on the collision
        return m.group(0)

    text = sub_outside_code(INCLUDE_RE, repl, text)
    return sub_outside_code(GB_INCLUDE_RE, refresh, text)


def reusable_name(src):
    """_shared_content/cti/ioccollections.md -> cti-ioccollections.md (flat: one file per source)."""
    parts = Path(src).parts
    if parts and parts[0] == "_shared_content":
        parts = parts[1:]
    return "-".join(parts)


META_KEY_RE = re.compile(r"[A-Za-z0-9_-]+:(\s|$)")


def is_yaml_mapping(text):
    try:
        return isinstance(yaml.safe_load(text), dict)
    except yaml.YAMLError:
        return False


def quote_value(line):
    """`name: Akamai: WAF` is not valid YAML: quote the value."""
    key, _, value = line.partition(":")
    value = value.strip().replace("\\", "\\\\").replace('"', '\\"')
    return f'{key}: "{value}"'


def wrap_metadata(text):
    """Wrap the metadata lines at the top of a page (`key: value` until the first blank line,
    the MkDocs `meta` format) in `---` lines: GitBook only hides a YAML front matter."""
    lines = text.split("\n")
    if not META_KEY_RE.match(lines[0]):
        return text
    end = 1
    while end < len(lines) and lines[end].strip():
        end += 1
    block = [line if is_yaml_mapping(line) or not META_KEY_RE.match(line) else quote_value(line)
             for line in lines[:end]]
    if not is_yaml_mapping("\n".join(block)):
        print(f"  ! {CURRENT[0]}: metadata at the top of the page is not valid YAML, wrap it in --- by hand",
              file=sys.stderr)
        stats["metadata blocks that are not valid YAML (fix by hand)"] += 1
        return text
    stats["metadata -> front matter"] += 1
    return "\n".join(["---", *block, "---", *lines[end:]])


def convert(text, path, docs_root, repo_root, do_includes, do_gitbook_includes=False, do_generated=False):
    text = wrap_metadata(text)
    if do_includes:
        text = inline_includes(text, repo_root)
    if do_gitbook_includes:
        text = gitbook_includes(text, path, docs_root, repo_root, do_generated)
    text = "\n".join(convert_blocks(text.split("\n")))
    return convert_inline(text, path, docs_root)


def changed_files(ref, root):
    top = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                              text=True, check=True).stdout.strip())
    out = subprocess.run(["git", "diff", "--name-only", "-M", "-l0", "--diff-filter=ACMR", ref, "HEAD", "--", str(root)],
                         capture_output=True, text=True, check=True).stdout
    return [(top / f).absolute() for f in out.splitlines() if f.endswith(".md") and (top / f).exists()]


def in_scope(rel, prefix):
    """A folder (and all its content) or a specific file."""
    prefix = prefix.strip("/")
    return rel == prefix or rel.startswith(prefix + "/")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docs_root", type=Path)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true", help="exit code 1 if files remain to be converted (CI)")
    ap.add_argument("--since", metavar="REF", help="only files changed since this tag/commit")
    ap.add_argument("--exclude", action="append", default=[], help="subfolder to skip (repeatable)")
    ap.add_argument("--only", action="append", default=[], help="only process this subfolder (repeatable)")
    ap.add_argument("--inline-includes", action="store_true", help="replace {!...!} with the included content")
    ap.add_argument("--gitbook-includes", action="store_true",
                    help="replace hand-written {!...!} with a GitBook {%% include %%} "
                         "(converted file written to the section's .gitbook/includes/); generated includes are kept")
    ap.add_argument("--generated-includes", action="store_true",
                    help="with --gitbook-includes: link the generated includes: intakes, samples and asset "
                         "connectors are linked when their generator already wrote them (never written here), "
                         "suggested rules are converted and written")
    ap.add_argument("--repo-root", type=Path, default=Path("."), help="base of the {!...!} paths (default: .)")
    ap.add_argument("--report", action="store_true",
                    help="list, file by file, the syntax to fix by hand (HTML, embeds...)")
    args = ap.parse_args(argv)
    if args.inline_includes and args.gitbook_includes:
        ap.error("--inline-includes and --gitbook-includes are mutually exclusive")
    if args.generated_includes and not args.gitbook_includes:
        ap.error("--generated-includes needs --gitbook-includes")
    if args.since and args.gitbook_includes:
        # A change in _shared_content/ alone would select no page and leave the reusable contents stale
        ap.error("--since is not supported with --gitbook-includes: run it on the folders (--only)")
    shared_sources.cache_clear()

    docs_root = args.docs_root.absolute()
    WRITE[0] = args.write
    files = changed_files(args.since, args.docs_root) if args.since else sorted(docs_root.rglob("*.md"))
    if args.since and args.inline_includes:
        # Pages whose included content changed in _shared_content since REF
        repo = args.repo_root.absolute()
        shared = {p.relative_to(repo).as_posix() for p in changed_files(args.since, repo / "_shared_content")}
        if shared:
            for p in docs_root.rglob("*.md"):
                if not p.is_symlink() and any(f"<!-- include:{r} -->" in p.read_text(encoding="utf-8") for r in shared):
                    files.append(p.absolute())
            files = sorted(set(files))
    changed, pages = [], []
    for path in files:
        path = path.absolute()
        rel = path.relative_to(docs_root).as_posix()
        if any(in_scope(rel, e) for e in args.exclude):
            continue
        if args.only and not any(in_scope(rel, o) for o in args.only):
            continue
        parts = rel.split("/")
        if any(
            parts[i:i + 2] == [".gitbook", "includes"] and "/".join(parts[i + 2:]).startswith(GENERATOR_OWNED)
            for i in range(len(parts))
        ):
            continue  # written only by their generators, never converted as pages, at any depth of the docs root
        if path.is_symlink():
            stats["symlinks (to replace with real files, not followed)"] += 1
            print(f"  ! symlink: {rel} -> {os.readlink(path)}", file=sys.stderr)
            continue
        CURRENT[0] = rel
        # Read without normalizing line endings, to keep the CRLF of files that use it
        original = path.read_bytes().decode("utf-8")
        crlf = "\r\n" in original
        new = convert(original.replace("\r\n", "\n"), path, docs_root, args.repo_root.resolve(),
                      args.inline_includes, args.gitbook_includes, args.generated_includes)
        if crlf:
            new = new.replace("\n", "\r\n")
        pages.append((path, rel, original, new))

    # Pages are written only now: a reusable content name collision above stops the run
    # before any page points to a file that would never be written.
    for path, rel, original, new in pages:
        CURRENT[0] = rel
        if new != original:
            changed.append(rel)
            if args.write:
                path.write_bytes(new.encode("utf-8"))
        if args.report:
            report_to_review(new if args.write else original)

    for target, content in sorted(REUSABLE.items()):
        rel = target.relative_to(docs_root).as_posix()
        CURRENT[0] = rel
        if args.report:
            report_to_review(content)
        if target.exists() and target.read_text(encoding="utf-8") == content:
            continue
        changed.append(rel)
        if args.write:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

    print(f"{len(changed)} file(s) {'converted' if args.write else 'to convert'}")
    for k, v in sorted(stats.items()):
        print(f"  {v:5}  {k}")
    if args.check and changed:
        sys.exit(1)


if __name__ == "__main__":
    main()
