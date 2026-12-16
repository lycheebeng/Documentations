"""Mechanical gates for course_2, plus the eval scorer.

python gate.py                         # run every gate on every stage, and the note map
python gate.py eval FACTS [--label L]  # score extracted facts against evals/golden.json
python gate.py init-map                # add every note missing from note-map.md as 'unscreened'
python gate.py selftest                # prove the gates catch broken input

Citation *support* (does the note back the sentence?) needs judgment: that is pipeline/05-judge.md, not this script.
"""
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
GRADES = "ABC"
STATUSES = {"unscreened", "included", "excluded"}
TAG = re.compile(r"\[(f\d+(?:,\s*f\d+)*)\]")
MD_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def norm(text):
    """Compare quotes loosely: drop markdown links, emphasis and code ticks, collapse whitespace."""
    text = MD_LINK.sub(r"\1", text)
    text = re.sub(r"[*`_]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def notes_on_disk(root):
    for p in sorted((root / "notes").rglob("*")):
        if (p.is_file() and p.suffix in {".md", ".pdf"} and "media" not in p.parts
                and p.name not in ("README.md", "sync-report.md")):
            yield p.relative_to(root).as_posix()


def load_facts(path):
    facts, errors = {}, []
    for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            f = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"{path}:{n}: bad JSON ({e})")
            continue
        missing = {"id", "claim", "quote", "note", "grade"} - f.keys()
        if missing:
            errors.append(f"{path}:{n}: missing {sorted(missing)}")
        elif f["id"] in facts:
            errors.append(f"{path}:{n}: duplicate id {f['id']}")
        else:
            facts[f["id"]] = f
    return facts, errors


def check_facts(path, root):
    """Gate 1: every quote is verbatim in the note it cites, and every grade is valid."""
    facts, errors = load_facts(path)
    texts = {}
    for f in facts.values():
        if f["grade"] not in GRADES:
            errors.append(f"{f['id']}: grade '{f['grade']}' not one of {GRADES}")
        note = root / f["note"]
        if not note.exists():
            errors.append(f"{f['id']}: note not found: {f['note']}")
            continue
        if note.suffix == ".pdf":
            print(f"  warn {f['id']}: quote in a PDF, not checked")
            continue
        if note not in texts:
            texts[note] = norm(note.read_text(encoding="utf-8"))
        if norm(f["quote"]) not in texts[note]:
            errors.append(f"{f['id']}: quote not found verbatim in {f['note']}: {f['quote'][:60]}...")
    return facts, errors


def check_page(page, facts, objective_ids=()):
    """Gate 2: every content line cites a known fact; every objective appears in the page."""
    errors, in_fence = [], False
    text = Path(page).read_text(encoding="utf-8")
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if (in_fence or not s or s.startswith(("#", "→")) or set(s) <= set("|-: ") or "⚠️" in s
                or (s[0] == "<" and s[-1] == ">")):  # bare HTML lines: comments, <details>

            continue
        tags = [t.strip() for group in TAG.findall(s) for t in group.split(",")]
        if not tags:
            errors.append(f"{Path(page).name}:{n}: no [fNN] citation: {s[:70]}")
        errors += [f"{Path(page).name}:{n}: cites unknown fact [{t}]" for t in tags if t not in facts]
    errors += [f"{Path(page).name}: objective {o} has no section" for o in objective_ids
               if not re.search(rf"^#+ .*\b{o}\b", text, re.M)]
    return errors


def read_map(course):
    rows = {}
    path = course / "note-map.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[0].startswith("notes/"):
            rows[cells[0]] = dict(zip(("status", "reason", "grade", "stages"), cells[1:]))
    return rows


def check_map(course, root):
    """Gate 3: the PRISMA-style record covers every note, with a reason for every decision."""
    rows, errors = read_map(course), []
    for note, r in rows.items():
        if r["status"] not in STATUSES:
            errors.append(f"note-map: bad status '{r['status']}' for {note}")
        elif r["status"] != "unscreened" and not r["reason"]:
            errors.append(f"note-map: {note} is {r['status']} with no reason")
    errors += [f"note-map: note not listed (run init-map): {n}" for n in notes_on_disk(root) if n not in rows]
    counts = {s: sum(r["status"] == s for r in rows.values()) for s in sorted(STATUSES)}
    print(f"  note-map: {len(rows)} identified, " + ", ".join(f"{v} {k}" for k, v in counts.items()))
    return errors


def run_all(course, root):
    errors = []
    for stage in sorted((course / "stages").glob("*/")):
        print(f"stage {stage.name}")
        facts, errs = check_facts(stage / "facts.jsonl", root)
        errors += errs
        obj = stage / "objectives.md"
        ids = re.findall(r"^## (O\d+)\b", obj.read_text(encoding="utf-8"), re.M) if obj.exists() else []
        if not ids:
            errors.append(f"{stage.name}: objectives.md has no '## O1.' sections")
        for page in ("tutorial.md", "reference.md"):
            if (stage / page).exists():
                errors += check_page(stage / page, facts, ids if page == "tutorial.md" else ())
            else:
                errors.append(f"{stage.name}: missing {page}")
    errors += check_map(course, root)
    return errors


def score(facts_path, course, root, label=None):
    """Eval: recall of must-have facts, trap hits, grade caps, quote failures, intake decisions."""
    facts, errors = check_facts(facts_path, root)
    golden = json.loads((course / "evals" / "golden.json").read_text(encoding="utf-8"))
    rows, hit, total, fails = read_map(course), 0, 0, list(errors)
    for case in golden:
        if "expect_status" in case:
            got = rows.get(case["note"], {}).get("status")
            ok = got == case["expect_status"]
            hit, total = hit + ok, total + 1
            print(f"  {case['id']} intake: expected {case['expect_status']}, got {got} {'ok' if ok else 'MISS'}")
            continue
        mine = [f for f in facts.values() if f["note"] == case["note"]]
        blob = [norm(f["claim"] + " " + f["quote"]) for f in mine]
        missed = [m for m in case["must"] if not any(all(norm(k) in b for k in m) for b in blob)]
        traps = [t for t in case.get("must_not", []) if any(norm(t) in b for b in blob)]
        cap = case.get("max_grade")
        over = [f["id"] for f in mine if cap and GRADES.index(f["grade"]) < GRADES.index(cap)]
        hit, total = hit + len(case["must"]) - len(missed), total + len(case["must"])
        fails += [f"{case['id']}: trap '{t}' extracted" for t in traps]
        fails += [f"{case['id']}: {i} graded above cap {cap}" for i in over]
        print(f"  {case['id']} {len(case['must']) - len(missed)}/{len(case['must'])} must-haves"
              + (f", missed {missed}" if missed else "") + f", {len(mine)} facts")
    line = f"recall {hit}/{total}, {len(fails)} failures"
    print(line, *fails, sep="\n  ")
    if label:
        with open(course / "evals" / "history.tsv", "a", encoding="utf-8") as h:
            h.write(f"{label}\t{facts_path}\t{hit}/{total}\t{len(fails)}\n")
    return hit, total, fails


def init_map(course, root):
    rows = read_map(course)
    new = [n for n in notes_on_disk(root) if n not in rows]
    with open(course / "note-map.md", "a", encoding="utf-8") as m:
        m.writelines(f"| {n} | unscreened |  |  |  |\n" for n in new)
    print(f"added {len(new)} notes as unscreened")


def selftest():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "notes").mkdir()
        (root / "notes" / "a.md").write_text("Run **the app** [end to end](http://x).\n", encoding="utf-8")
        course = root / "c"
        (course / "evals").mkdir(parents=True)
        good = '{"id":"f1","claim":"c","quote":"run the app end to end","note":"notes/a.md","grade":"B"}\n'
        bad = '{"id":"f2","claim":"c","quote":"invented","note":"notes/a.md","grade":"D"}\n'
        (course / "f.jsonl").write_text(good + bad, encoding="utf-8")
        facts, errs = check_facts(course / "f.jsonl", root)
        assert len(errs) == 2 and all("f2" in e for e in errs), errs
        page = course / "p.md"
        page.write_text("## O1. Run it\n<details>\nCited [f1].\nUncited line.\nBad [f9].\n```\ncode\n```\n", encoding="utf-8")
        errs = check_page(page, facts, ["O1", "O2"])
        assert len(errs) == 3, errs  # uncited, unknown f9, missing O2
        (course / "note-map.md").write_text("| Note | Status | Reason | Grade | Stages |\n"
                                            "| notes/a.md | excluded |  |  |  |\n", encoding="utf-8")
        assert len(check_map(course, root)) == 1  # excluded with no reason
        (course / "evals" / "golden.json").write_text(json.dumps([
            {"id": "g1", "note": "notes/a.md", "must": [["end to end"], ["missing"]], "max_grade": "C"},
            {"id": "g2", "note": "notes/a.md", "expect_status": "excluded"}]), encoding="utf-8")
        (course / "f.jsonl").write_text(good, encoding="utf-8")
        hit, total, fails = score(course / "f.jsonl", course, root)
        assert (hit, total) == (2, 3) and len(fails) == 1, (hit, total, fails)  # grade B above cap C
    print("selftest ok")


if __name__ == "__main__":
    args, root = sys.argv[1:], HERE.parents[1]
    if args[:1] == ["selftest"]:
        selftest()
    elif args[:1] == ["init-map"]:
        init_map(HERE, root)
    elif args[:1] == ["eval"] and len(args) >= 2:
        label = args[args.index("--label") + 1] if "--label" in args else None
        sys.exit(1 if score(Path(args[1]), HERE, root, label)[2] else 0)
    elif not args:
        errs = run_all(HERE, root)
        print(*(errs or ["all gates pass"]), sep="\n")
        sys.exit(1 if errs else 0)
    else:
        print(__doc__)
        sys.exit(2)
