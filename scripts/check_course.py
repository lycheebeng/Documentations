"""Check the AI 101 course in course/ against docs/SPEC-ai-101-course.md.

Usage: python scripts/check_course.py            # check the repo
       python scripts/check_course.py --selftest # prove the checks catch a broken course
"""
import re
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

HEADINGS = ["## The idea", "## Prompts you can use", "## Tools for this stage", "## Sources"]
STATUSES = {"cited", "unused", "out-of-scope"}
LINK = re.compile(r"\[[^\]]*\]\(<?([^)>\s]+)>?\)")


def source_files(root):
    out = set()
    for p in (root / "notes").rglob("*"):
        if p.is_file() and p.suffix in {".md", ".pdf", ".html"} and "media" not in p.parts:
            out.add(p.relative_to(root).as_posix())
    for p in (root / "github_repositories").rglob("*.md"):
        if p.name not in ("README.md", "sync-report.md"):
            out.add(p.relative_to(root).as_posix())
    return out


def read_map(course):
    rows = {}
    for line in (course / "note-map.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[0] not in ("Source", "") and not set(cells[0]) <= set("-: "):
            rows[cells[0]] = (cells[1], cells[2])
    return rows


def check(root):
    root = Path(root)
    course = root / "course"
    errors = []
    modules = sorted(course.glob("[0-9][0-9]-*.md"))
    if [m.name[:2] for m in modules] != [f"{i:02d}" for i in range(10)]:
        errors.append(f"expected modules 00-09, found {[m.name for m in modules]}")

    rows = read_map(course) if (course / "note-map.md").exists() else {}
    if not rows:
        errors.append("note-map.md missing or empty")
    for src in sorted(source_files(root) - rows.keys()):
        errors.append(f"note-map: no row for {src}")
    for src, (_, status) in rows.items():
        if not (root / src).exists():
            errors.append(f"note-map: row points to missing file {src}")
        if status not in STATUSES:
            errors.append(f"note-map: bad status '{status}' for {src}")

    for md in sorted(course.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            if not (md.parent / unquote(target.split("#")[0])).exists():
                errors.append(f"{md.name}: broken link {target}")

    for m in modules:
        text = m.read_text(encoding="utf-8")
        lines = text.splitlines()
        if not lines or not lines[0].startswith("# "):
            errors.append(f"{m.name}: first line must be '# NN · Title'")
        found = [h for h in (l.strip() for l in lines) if h in HEADINGS]
        if found != HEADINGS:
            errors.append(f"{m.name}: headings {found}, expected {HEADINGS}")
        sources = text.split("## Sources", 1)[-1] if "## Sources" in text else ""
        for target in LINK.findall(sources):
            path = (m.parent / unquote(target.split("#")[0])).resolve()
            try:
                rel = path.relative_to(root.resolve()).as_posix()
            except ValueError:
                continue
            row = rows.get(rel)
            if not row or row[1] != "cited" or m.name[:2] not in row[0]:
                errors.append(f"{m.name}: source {rel} not marked cited for module {m.name[:2]} in note-map")
    return errors


def selftest():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "notes").mkdir()
        (root / "notes" / "a.md").write_text("x", encoding="utf-8")
        (root / "github_repositories").mkdir()
        (root / "course").mkdir()
        good = "# 00 · T\n> s\n" + "\n".join(HEADINGS) + "\n- [a](../notes/a.md) — x\n"
        for i in range(10):
            (root / "course" / f"{i:02d}-m.md").write_text(good.replace("00", f"{i:02d}", 1), encoding="utf-8")
        mods = ", ".join(f"{i:02d}" for i in range(10))
        (root / "course" / "note-map.md").write_text(
            f"| Source | Modules | Status |\n|---|---|---|\n| notes/a.md | {mods} | cited |\n", encoding="utf-8")
        assert check(root) == [], check(root)
        (root / "notes" / "new.md").write_text("x", encoding="utf-8")
        (root / "course" / "03-m.md").write_text("# 03\n## Sources\n- [b](../notes/gone.md)\n", encoding="utf-8")
        errs = check(root)
        assert any("no row for notes/new.md" in e for e in errs), errs
        assert any("broken link" in e for e in errs), errs
        assert any("03-m.md: headings" in e for e in errs), errs
    print("selftest passed")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit(0)
    errs = check(Path(__file__).resolve().parent.parent)
    for e in errs:
        print(e)
    print(f"{len(errs)} problem(s)" if errs else "course OK")
    sys.exit(1 if errs else 0)
