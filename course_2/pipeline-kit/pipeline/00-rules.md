# Shared rules (every step reads this first)

## Inputs and outputs

- Notes live in `notes/` and are **never edited**. Paths are written from the repo root, e.g. `notes/claude/blog/2026-11-16-how-the-claude-code-team-thinks-about-verification.md`.
- One folder per project stage: `course_2/stages/<stage>/` holds `objectives.md`, `facts.jsonl`, `tutorial.md` and `reference.md`.
- Every step after extraction works **only from `facts.jsonl`**, never from memory or from the notes directly. If a page needs something that isn't a fact, go back to step 02.

## Fact format (`facts.jsonl`, one JSON object per line)

```json
{"id":"f07","stage":"verification","objective":"O1","claim":"Own words, one idea.","quote":"Exact words copied from the note.","note":"notes/....md","grade":"B"}
```

- `quote` is copied **verbatim** from the note: 1–2 sentences, at most ~300 characters. The gate ignores markdown link syntax, `*`, `_`, backticks and whitespace, but nothing else. Don't fix typos or swap quote characters.
- `claim` states one idea in plain words. It must not say more than the quote supports.
- `objective` names the objective the fact serves. Use `-` if none.
- Ids are `f` + number, unique within the stage, and never reused after deletion.

## Evidence grades

| Grade | Means | Examples |
|---|---|---|
| **A** | A measured result whose method you can check (a study, a benchmark, a public dataset) | A paper's result table; a public benchmark |
| **B** | First-hand practice report: the author's own team or project describes what they do | "On our team, Claude runs the tests before opening a PR" |
| **C** | Secondhand, summarised, sponsored, or opinion with no practice behind it | A video summary written by a model; a sponsor's paragraph; "I think…" |

- Grade the **source of the claim**, not how much you agree with it. A number cited verbally in a talk that you only have as a summary is **C**, not A.
- Sponsored passages are never extracted as practice.

## Conflicts

When facts disagree, the default goes to the higher grade. On equal grades, it goes to Anthropic or Addy Osmani, then to the more recent note, then to what fits a solo developer using Claude Code. The losing practice still appears in the page's "Where sources differ" section, cited.

## Citations in pages

- Every content line in `tutorial.md` and `reference.md` ends with one or more fact tags: `[f07]` or `[f07, f12]`.
- Material not from the notes goes on its own line, marked `⚠️ Not from your notes`. Use this rarely.
- Headings, code blocks, table separators and `→` navigation lines need no tags.
- `python course_2/pipeline-kit/gate.py` checks all of this. It can't check whether a fact really supports the sentence; step 05 does that.

## Style

Plain, short sentences in your own words. No marketing tone. Tool-agnostic everywhere except the reference page's "In Claude Code" recipes.
