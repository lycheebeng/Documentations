---
name: note-summary-html
description: Turns an article, PDF or saved note (any language) into an English full-text note plus a one-page HTML study summary in the repo's Swiss timetable style. Use when the user asks to summarise, translate or "make an HTML summary" of a document in notes/, or names the Addy Osmani summary page as the example to follow.
---

# Note summary as HTML

Two files go next to the source, named `YYYY-MM-DD-<slug>` from the source's own date:

- `<slug>.md`: the **full note**, in English. If the source is in another language, translate all of it, not a digest. Keep headings, tables and lists; write diagrams out as text; keep source citations and timestamps.
- `<slug>.html`: the **summary page**, linking to the source and to the `.md` as “Full note”.

Never edit or move the source file (notes in `notes/` are read-only).

## 1. Get the text

- Web page or X article: use the `web-to-note` skill.
- PDF: use `pypdfium2` (in `.venv`). `pdftotext` drops CJK text. Write to a UTF-8 file in the scratchpad, never print CJK to the console (cp1252 crashes). Render pages to PNG only if diagrams need looking at.

```python
import sys, pypdfium2 as pdfium
pdf = pdfium.PdfDocument(sys.argv[1])
with open(sys.argv[2], "w", encoding="utf-8") as f:
    for i, page in enumerate(pdf):
        f.write(f"\n=== PAGE {i+1} ===\n" + page.get_textpage().get_text_range())
```

## 2. Translate and read

Write the full note first. Keep the author's markers for who said what (e.g. compiler's inference vs. the subject's own words, self-reported numbers). Those labels carry into the summary.

## 3. Build the summary page

Copy the head and `<style>` from `notes/X/AddyOsmani/2026-12-02-your-ambition-is-your-agents-bottleneck.html` and change only the design comment. Use the `.steps` rule from `notes/X/Lauren/2026-11-18-lauren-tan-let-ai-work.html` instead (the grid version breaks `<li><b>x</b> text</li>` onto separate lines).

Structure:

1. `header.band` > `.hero`. Left: `h1` = the argument as a punchy claim (not the title), `.lead` in 2–3 sentences, `.meta` (“Summary of “Title”, Author, date. Original · Full note”), `.stats` of three red words or numbers, `ol.first` of three takeaways you could act on today. Right: one picture of the core model as `.stack` / `.rung` rows, the most important rung `.hot`, plus a `.cap` saying why it's red.
2. `nav.scroll`: one short link per section.
3. One `section.band` per main idea, each with `.shead` (red number, `h2` claim, grey one-line point). Pick the block that fits the content:
   - `.tips` / `.tip` cards: `h3`, `p`, `.why` for context, `.do` for the action
   - table with one `tr.hot` row: comparisons, ladders, rule lists
   - `.grid2`: two-way or 2x2 contrasts
   - `blockquote`: one line worth remembering
   - `.prompt` with a Copy button: any reusable prompt or template
   - `ol.steps`: ordered procedures
4. Copy-button script at the end.

Writing: plain English, short sentences, the claim before the explanation. Red only marks the one thing per block that matters most. Credit claims to the right person; keep “self-reported” style labels as small `.tag` spans.

## 4. Check before saying done

Render at 1280 and 390 px with patchright (in `.venv`): full-page screenshot, and `document.documentElement.scrollWidth > innerWidth` must be false. Look at the screenshot. Both links in `.meta` must open.

The impeccable hook flags Archivo as outside `DESIGN.md`. That file is for `course/`; notes summaries use Archivo on purpose.
