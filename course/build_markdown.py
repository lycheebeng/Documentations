"""Write a Markdown copy of every lesson to md/, so an agent can read lessons without the CSS and JS.

The HTML stays the source: edit a lesson's HTML, then rerun this.
Usage: python build_markdown.py            # rebuild md/
       python build_markdown.py --check    # exit 1 if md/ is out of date
       python build_markdown.py --selftest # prove the converter works
"""
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

from build_checklists import rows

HERE = Path(__file__).resolve().parent
OUT = HERE / "md"
BLOCK = {"p", "ul", "ol", "table", "pre", "h1", "h2", "h3", "h4", "details", "blockquote", "div", "section",
         "header", "main", "footer", "figure", "aside", "nav"}


def inline(el):
    if isinstance(el, NavigableString):
        return re.sub(r"\s+", " ", str(el))
    if el.name in ("script", "style", "button", "input"):
        return ""
    if el.name == "details":  # recall answers: "Question — Answer: text"
        summary = el.find("summary")
        rest = "".join(inline(c) for c in el.children if c is not summary)
        return f" — {inline(summary).strip() if summary else 'Details'}: {rest.strip()}"
    text = "".join(inline(c) for c in el.children)
    if el.name == "code":
        return f"`{text}`"
    if el.name in ("b", "strong") and text.strip():
        return f"**{text.strip()}**"
    if el.name in ("i", "em") and text.strip():
        return f"*{text.strip()}*"
    if el.name == "a" and el.get("href") and not el["href"].startswith("#"):
        return f"[{text}]({el['href']})"
    if el.name == "br":
        return "\n"
    return text


def block(el, out):
    if isinstance(el, NavigableString):
        if str(el).strip():
            out.append(inline(el).strip())
        return
    name = el.name
    if name in ("script", "style", "button", "nav") or el.get("id") in ("srcs", "list-before", "list-done"):
        return
    if name in ("h1", "h2", "h3", "h4"):
        out.append("#" * int(name[1]) + " " + inline(el).strip())
    elif name == "p":
        out.append(inline(el).strip())
    elif name in ("ul", "ol"):
        items = [li for li in el.find_all("li", recursive=False)]
        out.append("\n".join(f"{f'{i}.' if name == 'ol' else '-'} {inline(li).strip()}" for i, li in enumerate(items, 1)))
    elif name == "pre":
        out.append("```\n" + el.get_text().strip("\n") + "\n```")
    elif name == "table":
        trs = [[inline(c).strip().replace("|", "\\|") for c in tr.find_all(["th", "td"])] for tr in el.find_all("tr")]
        if trs:
            out.append("\n".join(["| " + " | ".join(trs[0]) + " |", "|" + "---|" * len(trs[0])]
                                 + ["| " + " | ".join(r) + " |" for r in trs[1:]]))
    elif name == "details":
        summary = el.find("summary")
        out.append(f"<details><summary>{inline(summary).strip() if summary else 'Details'}</summary>")
        for c in el.children:
            if c is not summary:
                block(c, out)
        out.append("</details>")
    elif name in BLOCK and any(getattr(c, "name", None) in BLOCK for c in el.children):
        for c in el.children:
            block(c, out)
    elif name == "blockquote" or (name == "div" and "note" in el.get("class", [])):
        out.append("> " + inline(el).strip())
    else:
        text = inline(el).strip()
        if text:
            out.append(text)


def convert(html):
    soup = BeautifulSoup(html, "html.parser")
    out = []
    for c in soup.body.children:
        block(c, out)
    md = "\n\n".join(s for s in out if s.strip())
    checks = [f"### {label}\n\n" + "\n".join(f"- [ ] **{c[0]}** {c[1]} [{c[2]}]" for c in rows(html, name))
              for name, label in (("before", "Before you start"), ("done", "Before you call it done"))
              if rows(html, name)]
    if checks:
        md = md.replace("## Checklist", "## Checklist\n\n" + "\n\n".join(checks), 1)
    srcs = rows(html, "srcs")
    if srcs:
        lines = "\n".join(f"- **[{s[0]}]** [{s[1]}]({s[3]}), {s[2]}" + (f". {s[4]}" if len(s) > 4 else "") for s in srcs)
        md = md.replace("## Sources", "## Sources\n\n" + lines, 1)
    md = re.sub(r"\*\*([^*\s](?:[^*\n]*[^*\s])?)\*\*(?=[A-Za-z0-9])", r"**\1** ", md)  # CSS shows a bold title as its own line
    md = re.sub(r"[ \t]+\n", "\n", md)
    return md + "\n"


def build():
    pages = {}
    for p in sorted(HERE.glob("*.html")):
        if p.name in ("index.html", "checklists.html"):
            continue
        header = f"<!-- Generated from ../{p.name} by build_markdown.py. Edit the HTML, not this file. -->\n\n"
        # Links are relative to the HTML; md/ is one level deeper.
        body = convert(p.read_text(encoding="utf-8")).replace("../notes/", "../../notes/")
        body = re.sub(r"\]\((?!\.\./|https?:|mailto:)([^)]+\.html[^)]*)\)", r"](../\1)", body)
        pages[p.with_suffix(".md").name] = header + body
    return pages


def selftest():
    html = ('<body><h2>Why</h2><ul><li><b>Title</b>Body</li></ul><ol><li>Q?<details><summary>Answer</summary>A.</details></li></ol>'
            '<table><tr><th>K</th></tr><tr><td><code>x|y</code></td></tr></table><nav>skip</nav><h2>Checklist</h2><h2>Sources</h2>'
            '<script>\nconst done=[\n ["Run it.","Really.","a"]\n];\nconst srcs=[\n ["a","T","by","../notes/a.md"]\n];\n</script></body>')
    md = convert(html)
    for want in ("- **Title** Body", "1. Q? — Answer: A.", "| `x\\|y` |", "- [ ] **Run it.** Really. [a]", "- **[a]** [T](../notes/a.md), by"):
        assert want in md, (want, md)
    assert "skip" not in md
    print("selftest OK")


def main():
    if "--selftest" in sys.argv:
        return selftest()
    pages = build()
    if "--check" in sys.argv:
        stale = [n for n, t in pages.items() if not (OUT / n).is_file() or (OUT / n).read_text(encoding="utf-8") != t]
        for n in stale:
            print(f"md/{n} is out of date: run python build_markdown.py")
        sys.exit(1 if stale else 0)
    OUT.mkdir(exist_ok=True)
    for n, t in pages.items():
        (OUT / n).write_text(t, encoding="utf-8", newline="\n")
    print(f"wrote {len(pages)} files to md/")


if __name__ == "__main__":
    main()
