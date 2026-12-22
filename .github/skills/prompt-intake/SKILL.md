---
name: prompt-intake
description: Scan new notes in notes/ for suggested prompts, judge whether each is worth keeping, and add the good ones to notes/prompts/suggested-prompts.md under the right situation. Use when new notes were added and the user asks to check them for prompts, or /prompt-intake. The prompt-intake job in .github/workflows/pipeline.yml runs it on every push that adds notes.
---

# Prompt intake

Input: a list of note files (`.md` under `notes/`). If none is given, take the notes added since the last line of `notes/prompts/intake-log.md`: `git log --since=<that date> --diff-filter=A --name-only --format= -- notes/ ':!notes/prompts/'`, `.md` files only.

Output: edits to `notes/prompts/suggested-prompts.md` and one line per note in `notes/prompts/intake-log.md`. Touch no other file.

## 1. Find the candidates

Read each note in full. A candidate is text the note suggests you **send to an agent**:
- code blocks with no language or `text`, `prompt`, `markdown` that read as an instruction;
- quoted prompts in the prose ("Example prompt:", "you can ask…", a `> ` quote that is an instruction);
- `claude --cloud "…"` / `claude -p "…"` lines and slash commands with arguments (`/goal …`, `/schedule …`).

## 2. Judge each one

Keep it only if **all** hold:
1. **Copy-ready:** a reader can paste it, maybe after filling `[slots]`.
2. **Reusable:** the move transfers to other projects. A project-specific prompt is fine when the pattern is clear (keep it as written, or put `[slots]` in for the specifics).
3. **The situation is clear:** you can write one "When:" line saying the moment to use it.
4. **New:** `suggested-prompts.md` has nothing that does the same job. If the new one is clearly better, replace the old one and say so in the log.

Drop: config and file templates (SKILL.md, REVIEW.md, YAML, frontmatter), diagrams and tables in code blocks, CLI output, file trees, one-liners too vague to teach anything ("Update the API documentation"), and drafts the note itself improves on later (keep only the final one).

## 3. Add the keepers

Put each one in the existing section of `suggested-prompts.md` that matches the moment of use (sections 1–12, or the slash-command table). Follow the shape already there:

````markdown
**When:** <the moment, one line>

```text
<the prompt, word for word from the note>
```
````

Add the note to that section's `Sources:` line as a relative link from `notes/prompts/` (for example `../claude/blog/<file>.md`) if it isn't there yet. Don't create a new section unless no existing one fits. If you do, add it to the "Jump to" line too. Don't reword the prompt itself, except for swapping specifics for `[slots]`.

## 4. Log and check

Append one line per note to `notes/prompts/intake-log.md`:

```
YYYY-MM-DD  <note path>  found N, added M (<section numbers>) | dropped: <short reasons> 
```

Then check that every `](../…)` link in `suggested-prompts.md` points to an existing file. Use Grep and Glob: in CI, Bash is limited to `git log`.

Done when every input note has a log line (including notes with 0 prompts) and the links resolve. Report what was added, and where.
