"""Check the AI 101 HTML lessons: section order, recall boxes, citations, source files, unreviewed notes.

Usage: python check_course.py [--root REPO]   # REPO holds notes/; default: this folder's parent
       python check_course.py --selftest     # prove the checks catch a broken course
"""
import re
import sys
import tempfile
from pathlib import Path

ORDER = ["Why", "Worked examples", "Pitfalls", "Where sources differ",
         "In Claude Code", "Quick exercise", ("Checklist", "Reading progress"), "Sources"]
STATUSES = {"unused", "out-of-scope"}
H2 = re.compile(r"<h2[^>]*>(.*?)</h2>", re.S)
SRC_SPAN = re.compile(r'<span class="src">(.*?)</span>')
STR = r'"(?:[^"\\]|\\.)*"'
SRC_ROW = re.compile(rf'^ \[("[a-z0-9]+"),{STR},{STR},({STR})(?:,{STR})?\],?$', re.M)
CHECK_ROW = re.compile(rf'^ \[{STR},{STR},"([a-z0-9, ]*)"\],?$', re.M)


def read_map(course):
    rows = {}
    path = course / "note-map.md"
    for line in (path.read_text(encoding="utf-8").splitlines() if path.exists() else []):
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[0] not in ("Source", "") and not set(cells[0]) <= set("-: "):
            rows[cells[0]] = cells[2]
    return rows


def check(course, root):
    course, root = Path(course), Path(root)
    errors, cited = [], set()
    for page in sorted(course.glob("*.html")):
        if page.name in ("index.html", "checklists.html"):
            continue
        html = page.read_text(encoding="utf-8")
        num = re.match(r"(\d+)-", page.name)
        if num and 3 <= int(num.group(1)) <= 10 and 'class="note recall"' not in html:
            errors.append(f"{page.name}: no recall box (lessons 3-10 open with one)")
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in H2.findall(html)]
        pos = [next((i for i, h in enumerate(heads) if h.startswith(want)), -1) for want in ORDER]
        if -1 in pos or pos != sorted(pos):
            errors.append(f"{page.name}: sections {heads}, expected in order {ORDER}")
        keys = {}
        for key, target in SRC_ROW.findall(html):
            keys[key.strip('"')] = target.strip('"')
        used = {k for span in SRC_SPAN.findall(html) if "${" not in span  # skip the JS render template
                for k in re.findall(r"\[([a-z0-9]+)\]", span)}
        used |= {k for row in CHECK_ROW.findall(html) for k in re.split(r"[ ,]+", row) if k}
        for k in sorted(used - keys.keys()):
            errors.append(f"{page.name}: cites [{k}] but Sources has no [{k}]")
        for k, target in keys.items():
            if target.startswith("http"):  # web source: no local file to check
                continue
            path = (root / course.name / target).resolve()  # links assume the course sits in root
            if (root / "notes").exists() and not path.exists():
                errors.append(f"{page.name}: source [{k}] missing file {target}")
            try:
                cited.add(path.relative_to(root.resolve()).as_posix())
            except ValueError:
                pass

    if (root / "notes").exists():
        rows = read_map(course)
        for status_src, status in rows.items():
            if status not in STATUSES:
                errors.append(f"note-map: bad status '{status}' for {status_src}")
        for p in sorted((root / "notes").rglob("*")):
            rel = p.relative_to(root).as_posix()
            if (p.is_file() and p.suffix in {".md", ".pdf"} and "media" not in p.parts
                    and p.name not in ("README.md", "sync-report.md")
                    and rel not in cited and rel not in rows):
                errors.append(f"unreviewed note (cite it or add it to note-map.md): {rel}")
    return errors


def selftest():
    good = ("".join(f"<h2>{h if isinstance(h, str) else h[0]}</h2>" for h in ORDER) + '<p>x <span class="src">[a]</span></p>\n'
            'const done=[\n ["t","d","a"]\n];\nconst srcs=[\n ["a","T","by","../notes/a.md"],\n ["w","T","by","https://x.test/","n"]\n];\n')
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "notes").mkdir()
        (root / "notes" / "a.md").write_text("x", encoding="utf-8")
        course = root / "course"
        course.mkdir()
        (course / "01-x.html").write_text(good, encoding="utf-8")
        assert check(course, root) == [], check(course, root)
        (root / "notes" / "new.md").write_text("x", encoding="utf-8")
        bad = good.replace("[a]</span>", "[a] [q]</span>").replace("<h2>Pitfalls</h2>", "")
        (course / "02-y.html").write_text(bad.replace("../notes/a.md", "../notes/gone.md"), encoding="utf-8")
        (course / "03-z.html").write_text(good, encoding="utf-8")
        errs = check(course, root)
        for want in ("03-z.html: no recall box", "unreviewed note (cite it or add it to note-map.md): notes/new.md",
                     "02-y.html: cites [q]", "02-y.html: sections", "02-y.html: source [a] missing file"):
            assert any(want in e for e in errs), (want, errs)
        (course / "note-map.md").write_text("| Source | Lessons | Status |\n|---|---|---|\n"
                                           "| notes/new.md |  | unused |\n", encoding="utf-8")
        assert not any("unreviewed" in e for e in check(course, root))
    print("selftest passed")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit(0)
    here = Path(__file__).resolve().parent
    root = Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv else here.parent
    if not (root / "notes").exists():
        print(f"note: {root / 'notes'} not found, so source files and unreviewed notes are not checked")
    errs = check(here, root)
    for e in errs:
        print(e)
    print(f"{len(errs)} problem(s)" if errs else "course OK")
    sys.exit(1 if errs else 0)
