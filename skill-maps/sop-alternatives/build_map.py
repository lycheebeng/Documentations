#!/usr/bin/env python3
"""Turn github_repositories/SOP-skill-alternatives.md into a drill-down map and render it.

  python skill-maps/sop-alternatives/build_map.py            writes model.json, then index.html via _visual
  python skill-maps/sop-alternatives/build_map.py --no-check skips the headless-Chrome layout check

Levels: SOP phases -> the steps in a phase -> every skill for one step, boxed by fit.
Side branches: the debug fork, and the whole-flow tracks (each track opens its own run order).
Prompts: notes/prompts/suggested-prompts.md adds a Prompts box to each phase view and an Anytime prompts branch.
The markdown stays the source of truth: edit it, then rerun this script."""
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
SRC = REPO / "github_repositories" / "SOP-skill-alternatives.md"
VISUAL = HERE.parent / "_visual" / "scripts" / "visual.py"

PHASES = [  # (id, label, sublabel, step numbers)
    ("think", "Think it through", "understand, name, test, sharpen", [1, 2, 3, 4]),
    ("specify", "Spec and plan", "write it down, break it up", [5, 6]),
    ("build", "Build", "isolate, then build", [7, 8]),
    ("check", "Check", "prove it, then review", [9, 10]),
    ("finish", "Finish", "merge, PR or keep", [11]),
]
PROMPTS = REPO / "notes" / "prompts" / "suggested-prompts.md"
# Situation number in suggested-prompts.md -> SOP phase id ("anytime" = its own branch off the overview).
PROMPT_PHASE = {1: "think", 2: "think", 3: "specify", 4: "specify", 5: "build", 6: "build", 7: "check", 8: "finish",
                9: "anytime", 10: "anytime", 11: "anytime", 12: "anytime"}
CMD_PHASE = {"/code-review": "check", "/verify": "check", "code-review-and-quality": "check", "/ship": "finish", "/steward": "finish"}
FITS = [("SOP", "SOP skill"), ("strong", "Strong fit"), ("partial", "Partial fit"), ("weak", "Weak fit"), ("guard", "Guard")]
LINK = re.compile(r"\[`([^`]+)`\]\((https?://[^)]+)\)((?:\s*\((?:agent|[\w.-]+)\))?)")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(lines):
    """Yield (heading, rows) for every markdown table, rows as cell lists without header/separator."""
    head, rows = None, []
    for ln in lines + [""]:
        if ln.startswith("#"):
            head = ln.lstrip("#").strip()
        if ln.startswith("|"):
            rows.append(cells(ln))
        elif rows:
            yield head, rows[2:]
            rows = []


def repo_blob():
    """GitHub blob URL prefix for this repo's main branch, so prompt sources open from the built page."""
    try:
        url = subprocess.run(["git", "-C", str(REPO), "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
    except OSError:
        url = ""
    m = re.match(r"(?:https://github\.com/|git@github\.com:)(.+?)(?:\.git)?$", url)
    return f"https://github.com/{m.group(1)}/blob/main/" if m else ""


def gh_anchor(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def parse_prompts():
    """Read suggested-prompts.md into situations: {key, title, intro, prompts: [{text, when}], sources: [(label, repo path)]}.
    Numbered sections hold ```text blocks under **When:** lines; the slash-command table becomes one situation per phase."""
    if not PROMPTS.exists():
        return []
    secs, cur, group, code = [], None, None, None
    rel = lambda u: re.sub(r"^(\.\./)+", "", u) if u.startswith("..") else "notes/prompts/" + u
    for ln in PROMPTS.read_text(encoding="utf-8").splitlines():
        if code is not None:
            if ln.startswith("```"):
                cur["prompts"].append({"text": "\n".join(code).strip(), "when": group or cur["title"]})
                code = None
            else:
                code.append(ln)
            continue
        m = re.match(r"## (\d+)\. (.+)", ln)
        if m:
            cur = {"key": int(m.group(1)), "title": m.group(2).strip(), "intro": None, "prompts": [], "sources": [], "anchor": gh_anchor(ln[3:])}
            secs.append(cur)
            group = None
            continue
        if ln.startswith("## "):
            cur = {"key": "cmd", "title": "Slash commands", "intro": None, "prompts": [], "sources": [], "anchor": gh_anchor(ln[3:])} \
                if ln.startswith("## Slash commands") else None
            if cur:
                secs.append(cur)
            continue
        if cur is None:
            continue
        if ln.startswith("```"):
            code = []
        elif ln.startswith("**When:**"):
            group = ln[len("**When:**"):].strip()
        elif ln.startswith("**"):
            group = re.sub(r"[*]", "", ln).strip().rstrip(":")
        elif ln.startswith("Sources:"):
            cur["sources"] = [(t, rel(u)) for t, u in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", ln)]
        elif ln.startswith("|") and cur["key"] == "cmd":
            c = cells(ln)
            if len(c) == 2 and c[0] not in ("When",) and not set(c[0]) <= set("-: "):
                cur["prompts"].append({"text": re.sub(r"\s*\(.*\)$", "", c[1]).replace("`", "").strip(), "when": c[0], "full": c[1]})
        elif ln.strip() and cur["intro"] is None and group is None and not cur["prompts"]:
            cur["intro"] = ln.strip()
    out = [s for s in secs if s["key"] != "cmd"]
    cmd = next((s for s in secs if s["key"] == "cmd"), None)
    if cmd:  # split the command table by phase
        by = {}
        for p in cmd["prompts"]:
            ph = next((v for k, v in CMD_PHASE.items() if k in p["full"]), "anytime")
            by.setdefault(ph, []).append(p)
        for ph, ps in by.items():
            out.append({**cmd, "key": f"cmd-{ph}", "phase": ph, "prompts": ps})
    for s in out:
        s.setdefault("phase", PROMPT_PHASE.get(s["key"], "anytime"))
    return out


def snippet(text, lim=26):
    one = re.sub(r"\s+", " ", text).strip()
    if len(one) <= lim:
        return one
    cut = one[:lim].rsplit(" ", 1)[0]
    return (cut if len(cut) > 8 else one[:lim]).rstrip(",.:;") + "…"


def main():
    text = SRC.read_text(encoding="utf-8")
    lines = text.splitlines()
    nodes, by_name, steps, debug, flow, tracks = {}, {}, {}, None, {}, []

    def skill_node(cell, repo, status, fit, why, where):
        links = LINK.findall(cell)
        name, url, tag = links[0]
        nid = "s-" + slug(name + "-" + repo.split("/")[-1])
        also = [f"[{n}]({u}){(' ' + t.strip()) if t.strip() else ''}" for n, u, t in links[1:]]
        n = nodes.get(nid)
        if not n:
            n = nodes[nid] = {"author": repo.split("/")[0], "id": nid, "label": name, "kind": "public" if fit == "SOP" else ("lane" if status == "installed" else "external"),
                              "origin": repo, "source": url, "_status": status, "_uses": [], "_also": []}
            if "agent" in tag:
                n["sublabel"] = "agent"
            by_name.setdefault(name, nid)
        if fit == "SOP":
            n["kind"] = "public"
        n["_uses"].append((where, fit, why))
        n["_also"] += [a for a in also if a not in n["_also"]]
        return nid

    for head, rows in tables(lines):
        if not head:
            continue
        m = re.match(r"(\d+)\. (.+?) — SOP: (.+)", head)
        if head.startswith("Step flow"):
            for r in rows:
                if r[0].isdigit():
                    flow[int(r[0])] = dict(zip(["n", "step", "sop", "inst", "cat", "swap"], r))
                else:
                    flow["debug"] = dict(zip(["n", "step", "sop", "inst", "cat", "swap"], r))
        elif head.startswith("Whole-flow"):
            tracks = [dict(zip(["track", "seq", "status", "pick"], r)) for r in rows]
        elif m or head.startswith("Debug fork"):
            key = int(m.group(1)) if m else "debug"
            title = m.group(2) if m else "Debug fork"
            where = f"step {key} ({title})" if m else "the debug fork"
            ids = [(skill_node(r[0], r[1], r[2], r[3], r[4], where), r[3]) for r in rows if LINK.search(r[0])]
            steps[key] = {"title": title, "sop": m.group(3) if m else "`systematic-debugging`", "skills": ids}

    plain = lambda s: re.sub(r"[`*]", "", s)
    # node text: what it is, when it fits, how to get it
    for n in nodes.values():
        uses = n.pop("_uses")
        first = uses[0][2]
        n["what"] = first if len({u[2] for u in uses}) == 1 else " ".join(f"In {w}: {y}" for w, _, y in uses)
        st = n.pop("_status")
        n["when"] = " ".join(f"{'The SOP skill' if f == 'SOP' else f.capitalize() + ' fit'} for {w}." for w, f, _ in uses) + (
            " Installed, so you can run it now." if st == "installed" else " Catalogue only, so install it first.")
        how = f"From `{n['origin']}`, **{st}**."
        if "needs" in first.lower():
            how += " " + next(s for s in re.split(r"(?<=[.;])\s", first) if "needs" in s.lower()).rstrip(";")
        also = n.pop("_also")
        if also:
            how += "\n\nSimilar skills merged into this row: " + ", ".join(also) + "."
        n["how"] = how
        n["verbs"] = sorted({f for _, f, _ in uses if f != "SOP"}) or ["SOP"]

    V, E = [], []
    local = []  # view-local nodes live in their view
    blob = repo_blob()
    situations = parse_prompts()

    def prompt_card(sec, parent):
        """One card for a prompt situation; it opens a view with every prompt of that situation, its When line on each card."""
        key, ps = sec["key"], sec["prompts"]
        vid = f"prompts-{key}"
        home = blob + "notes/prompts/suggested-prompts.md#" + sec["anchor"] if blob else "notes/prompts/suggested-prompts.md"
        srcs = [home] + [blob + path for _, path in sec["sources"] if blob]
        vnodes, layout = [], {}
        per_row = 4 if len(ps) > 6 else 3  # a grid in file order; every card carries its When line, so no boxes are needed
        for i, p in enumerate(ps):
            when = p["when"]
            head = re.split(r"(?<=[.!?])\s", when, 1)[0].rstrip(".")
            nid = f"pr-{key}-{i}"
            layout[nid] = [i % per_row, i // per_row]
            vnodes.append({"id": nid, "label": snippet(p["text"]), "kind": "prompt", "prompt": p["text"],
                           "what": f"A copy-ready prompt from **{sec['title']}** in the suggested prompts." +
                                   (" Square brackets are slots to fill in." if "[" in p["text"] else ""),
                           "when": when.rstrip(".") + ".",
                           "how": "Copy it from the Prompt tab, swap in your own nouns, and paste it into Claude." +
                                  (f" Full entry: {p['full']}." if p.get("full") else ""),
                           "sublabel": snippet(head, 28), "source": srcs})
        V.append({"id": vid, "parent": parent, "title": sec["title"], "caption": sec["intro"] or f"{len(ps)} prompts. Click one to read and copy it.",
                  "nodes": vnodes, "nodeIds": [n["id"] for n in vnodes], "layout": layout, "edges": []})
        short = sec["title"].split(":")[0]
        return {"id": f"ps-{key}", "label": short, "sublabel": f"{len(ps)} prompt{'s' if len(ps) != 1 else ''}", "kind": "prompt", "opensView": vid,
                "what": f"Situation from the suggested prompts: **{sec['title']}**." + (f" {sec['intro']}" if sec["intro"] else ""),
                "when": "; ".join(dict.fromkeys(p["when"].rstrip(".") for p in ps)) + ".",
                "how": f"Double-click to open its {len(ps)} prompts. Each one has a Prompt tab with the full text and a copy button.",
                "source": srcs}
    phase_ids = [f"p-{p[0]}" for p in PHASES]
    root_nodes = []
    for (pid, label, sub, nums), nid in zip(PHASES, phase_ids):
        root_nodes.append({"id": nid, "label": label, "sublabel": sub, "kind": "step", "opensView": pid,
                           "what": f"Steps {nums[0]}–{nums[-1]} of the SOP." if len(nums) > 1 else f"Step {nums[0]} of the SOP.",
                           "when": "; ".join(f"**{n}. {flow[n]['step']}** with {flow[n]['sop']}" for n in nums) + ".",
                           "how": "Double-click to open the steps. Each step lists every catalogue skill that does the same job, boxed by how well it fits."})
    d = flow.get("debug", {})
    root_nodes.append({"id": "p-debug", "label": "Debug fork", "sublabel": "when a step fails", "kind": "step", "opensView": "debug",
                       "what": f"Leave the flow when something breaks. SOP skill: {d.get('sop', '')}.",
                       "when": d.get("swap", "") + ".", "how": f"Best installed alternative: {d.get('inst', '')}. Catalogue only: {d.get('cat', '')}."})
    root_nodes.append({"id": "p-tracks", "label": "Whole-flow tracks", "sublabel": "swap several steps at once", "kind": "step", "opensView": "tracks",
                       "what": "Each track replaces several SOP steps with one family's own sequence.",
                       "when": "You want one pack's style from start to end instead of mixing skills per step.",
                       "how": "Double-click to compare the tracks; each opens its run order."})
    anytime = [sec for sec in situations if sec["phase"] == "anytime"]
    if anytime:
        root_nodes.append({"id": "p-prompts", "label": "Anytime prompts", "sublabel": "repo, memory, data, cloud", "kind": "prompt",
                           "opensView": "anytime-prompts",
                           "what": "Suggested prompts that do not belong to one phase: " + ", ".join(s["title"].split(":")[0] for s in anytime) + ".",
                           "when": "Once per project, or whenever the situation comes up, outside the step flow.",
                           "how": "Double-click to open the situations, then a situation to read and copy its prompts.",
                           "source": "notes/prompts/suggested-prompts.md"})
    root_edges = [{"from": a, "to": b} for a, b in zip(phase_ids, phase_ids[1:])]
    root_edges += [{"from": "p-build", "to": "p-debug", "label": "fails"}, {"from": "p-debug", "to": "p-check", "label": "fixed"}]
    V.append({"id": "sop", "parent": None, "title": "SOP build workflow", "mainSteps": True, "stepIds": phase_ids,
              "caption": "The 11-step SOP in five phases. Double-click a phase, then a step, to see every skill that could do it.",
              "nodes": root_nodes, "nodeIds": [n["id"] for n in root_nodes], "edges": root_edges})

    def step_view(key, parent):
        s = steps[key]
        vid = "debug" if key == "debug" else f"step-{key}"
        sop_ids = [i for i, f in s["skills"] if f == "SOP"]
        containers, layout, col = [], {}, 0
        for fit, label in FITS:
            ids = [i for i, f in s["skills"] if f == fit]
            if not ids:
                continue
            containers.append({"id": f"{vid}-{slug(fit)}", "label": f"{label} ({len(ids)})", "nodeIds": ids})
            per = 6  # wrap a long fit group into side-by-side columns so the view stays readable
            for r, i in enumerate(ids):
                layout[i] = [col + r // per, r % per]
            col += (len(ids) - 1) // per + 1
        f = flow.get(key, {})
        cap = f"SOP: {plain(s['sop'])}. Swap when: {f.get('swap', '').rstrip('.')}." if f else None
        overrides = {i: {"sublabel": nodes[i]["origin"]} for i, _ in s["skills"]}
        V.append({"id": vid, "parent": parent, "title": (f"{key}. " if key != "debug" else "") + s["title"], "caption": cap,
                  "nodeIds": [i for i, _ in s["skills"]], "containers": containers, "layout": layout, "edges": [],
                  "nodeOverrides": overrides})
        return vid

    for (pid, label, sub, nums) in PHASES:
        snodes = []
        for n in nums:
            f, s = flow[n], steps[n]
            counts = {}
            for _, fit in s["skills"]:
                counts[fit] = counts.get(fit, 0) + 1
            snodes.append({"id": f"st-{n}", "label": f"{n}. {f['step']}", "sublabel": "SOP: " + plain(f["sop"]), "kind": "step",
                           "opensView": f"step-{n}",
                           "what": f"The SOP uses {f['sop']}. Best installed alternative: {f['inst']}. Best catalogue-only alternative: {f['cat']}.",
                           "when": f"Swap when: {f['swap']}.",
                           "how": f"{len(s['skills'])} skills in the catalogue do this job: " + ", ".join(f"{c} {k}" for k, c in counts.items()) + ". Double-click to see them all."})
            step_view(n, pid)
        pcards = [prompt_card(sec, pid) for sec in situations if sec["phase"] == pid]
        pv = {"id": pid, "parent": "sop", "title": label, "caption": sub[0].upper() + sub[1:] + ".", "mainSteps": True,
              "nodes": snodes + pcards, "nodeIds": [x["id"] for x in snodes + pcards], "stepIds": [x["id"] for x in snodes],
              "edges": [{"from": a["id"], "to": b["id"]} for a, b in zip(snodes, snodes[1:])]}
        if pcards:
            n_pr = sum(int(c["sublabel"].split()[0]) for c in pcards)
            pv["containers"] = [{"id": f"{pid}-prompts", "label": f"Prompts ({n_pr})", "nodeIds": [c["id"] for c in pcards]}]
            pv["caption"] += " Below the steps: suggested prompts for this phase."
            pv["layout"] = {**{x["id"]: [i, 0] for i, x in enumerate(snodes)}, **{c["id"]: [i, 2] for i, c in enumerate(pcards)}}
        V.append(pv)
    step_view("debug", "sop")

    tnodes = []
    for i, t in enumerate(tracks):
        tid = f"t-{slug(re.sub(r'[()]', '', t['track']))}"
        tv = "track-" + tid[2:]
        tnodes.append({"id": tid, "label": t["track"], "sublabel": plain(t["status"]).split(";")[0], "kind": "step", "opensView": tv,
                       "what": "Run order: " + t["seq"], "when": t["pick"] + ".", "how": f"Status: {t['status']}."})
        seq_ids, vnodes, overrides = [], [], {}
        for j, seg in enumerate(s.strip() for s in t["seq"].split("→")):
            names = re.findall(r"`([^`]+)`", seg)
            hit = next((by_name[nm.lstrip("/")] for nm in names if nm.lstrip("/") in by_name), None)
            if hit and hit not in seq_ids:
                seq_ids.append(hit)
                rest = [nm for nm in names if by_name.get(nm.lstrip("/")) != hit]
                if rest:
                    overrides[hit] = {"sublabel": "+ " + ", ".join(rest)}
            else:
                lid = f"{tid}-{j}"
                vnodes.append({"id": lid, "label": plain(names[0]) if names else plain(seg), "kind": "external",
                               "sublabel": ("+ " + ", ".join(names[1:])) if len(names) > 1 else None,
                               "what": plain(seg) if names else f"{plain(seg)} (no named skill).",
                               "when": f"Step {j + 1} of the {t['track']} track.",
                               "how": "Not in the per-step tables, so there are no more details here."})
                seq_ids.append(lid)
        for vn in vnodes:
            if vn.get("sublabel") is None:
                vn.pop("sublabel")
        V.append({"id": tv, "parent": "tracks", "title": t["track"], "caption": t["pick"] + ".", "render": "sequence", "lanes": False,
                  "nodes": vnodes, "nodeIds": seq_ids, "nodeOverrides": overrides,
                  "edges": [{"from": a, "to": b} for a, b in zip(seq_ids, seq_ids[1:])]})
    V.append({"id": "tracks", "parent": "sop", "title": "Whole-flow tracks", "caption": "Each track replaces several SOP steps at once.",
              "nodes": tnodes, "nodeIds": [x["id"] for x in tnodes], "edges": [],
              "layout": {x["id"]: [i % 3, i // 3] for i, x in enumerate(tnodes)}})

    if anytime:
        acards = [prompt_card(sec, "anytime-prompts") for sec in anytime]
        V.append({"id": "anytime-prompts", "parent": "sop", "title": "Anytime prompts",
                  "caption": "Suggested prompts outside the step flow. Double-click a situation to see its prompts.",
                  "nodes": acards, "nodeIds": [c["id"] for c in acards], "edges": [],
                  "layout": {c["id"]: [i % 3, i // 3] for i, c in enumerate(acards)}})

    for v in V:
        if v.get("caption") is None:
            v.pop("caption")
    model = {
        "title": "SOP skill alternatives",
        "root": "sop",
        "kindLabels": {"public": ["SOP skill", "the SOP uses it"], "lane": ["Installed", "an alternative you have"],
                       "external": ["Catalogue only", "install it first"], "step": ["SOP step", "double-click to open"],
                       "prompt": ["Prompt", "from notes/prompts"]},
        "kindTabs": {"m-public": "SOP", "m-lane": "INSTALLED", "m-ext": "CATALOGUE", "m-prompt": "PROMPT"},
        "authors": {a: {"name": a, "url": f"https://github.com/{a}"} for a in sorted({n["author"] for n in nodes.values()})},
        "nodes": list(nodes.values()),
        "edges": [],
        "views": V,
    }
    out = HERE / "model.json"
    out.write_text(json.dumps(model, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"model.json: {len(nodes)} skills, {sum(len(s['prompts']) for s in situations)} prompts, {len(V)} views")
    cmd = [sys.executable, str(VISUAL), "render", "--map", str(out), "--out", str(HERE / "index.html"), "--no-open",
           "--shots", str(HERE.parent / ".shots")] + [a for a in sys.argv[1:] if a == "--no-check"]
    sys.exit(subprocess.run(cmd).returncode)


if __name__ == "__main__":
    main()
