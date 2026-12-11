---
name: Claude Code Course
description: A course in learning to ship with Claude Code, written as calm and exact reference pages
colors:
  aluminium: "#e9eaec"
  card-white: "#ffffff"
  gauge-black: "#0c0d0e"
  graphite-mute: "#55585e"
  hairline: "#c9cbcf"
  pointer-orange: "#ff4f00"
  pointer-deep: "#b33700"
  night-ground: "#141517"
  night-card: "#1d1f22"
  night-ink: "#ececee"
  night-mute: "#a3a6ad"
  night-hairline: "#33363b"
  night-pointer: "#ff7a3d"
typography:
  display:
    fontFamily: "Geist, system-ui, sans-serif"
    fontSize: "clamp(34px, 5vw, 52px)"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Geist, system-ui, sans-serif"
    fontSize: "28px"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Geist, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 700
  body:
    fontFamily: "Geist, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Geist, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 500
  mono:
    fontFamily: "Geist Mono, ui-monospace, monospace"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  pill: "4px"
  control: "6px"
  card: "8px"
  loop: "14px"
  dot: "50%"
spacing:
  xs: "8px"
  sm: "14px"
  md: "16px"
  lg: "20px"
  band-block: "clamp(28px, 4vw, 56px)"
  band-inline: "max(5vw, 16px)"
components:
  button:
    backgroundColor: "{colors.card-white}"
    textColor: "{colors.gauge-black}"
    rounded: "{rounded.control}"
    padding: "10px 14px"
    height: "44px"
  button-prompt:
    backgroundColor: "{colors.pointer-orange}"
    textColor: "#000000"
    rounded: "{rounded.control}"
    padding: "10px 14px"
  card:
    backgroundColor: "{colors.card-white}"
    rounded: "{rounded.card}"
    padding: "18px 20px"
  prompt:
    backgroundColor: "{colors.gauge-black}"
    textColor: "{colors.aluminium}"
    rounded: "{rounded.card}"
    padding: "16px 18px"
  nav-link:
    textColor: "{colors.gauge-black}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "10px 12px"
  result-pill:
    backgroundColor: "{colors.pointer-orange}"
    textColor: "#000000"
    typography: "{typography.mono}"
    rounded: "{rounded.pill}"
    padding: "2px 8px"
  gauge-dot:
    backgroundColor: "{colors.gauge-black}"
    rounded: "{rounded.dot}"
    size: "48px"
  gauge-dot-done:
    backgroundColor: "{colors.pointer-orange}"
    textColor: "#000000"
---

# Design System: Claude Code Course

## Overview

**Creative North Star: "The Inspection Gauge"**

Every lesson reads like a precision instrument laid on a workbench. The page is brushed aluminium, the text is black ink stamped on it, and one orange pointer shows what matters. A change moves along a fixed scale of gates before anyone may call it done, and the page's signature, the verification track, draws that scale literally: change → cheap checks → real run → evidence → done, with a dashed return loop back to debugging when a gate fails.

The voice is an everyday learning reference: calm, exact, and never selling. Pages are meant to be kept open beside the work and read in full, so structure comes before ornament. Depth comes from alternating aluminium and white bands and from 1px hairlines, not from shadows. Orange is rationed. It marks the current pointer, a passed gate, a result, or a link, and nothing else.

The course turns down marketing gloss, gradient heroes, glassmorphism, and card-in-card dashboards. It should feel like a well-made manual, not a landing page.

**Key Characteristics:**
- An aluminium ground and gauge-black ink, with one orange pointer accent
- Geist for words, Geist Mono for paths, commands and results
- Flat, tonal bands separated by hairlines, with no drop shadows
- A dark verification track as the visual signature of every lesson
- A reading measure held to about 52ch, with sticky in-page navigation

## Colors

A cool, near-monochrome instrument palette, with a single saturated orange doing all of the signalling.

### Primary
- **Pointer Orange** (#ff4f00): Passed gauge dots, result pills, the prompt copy buttons, focus outlines on nav links, accent borders on notes and blockquotes, and the dashed return loop. It is never used as a large fill outside the track.
- **Pointer Deep** (#b33700 by day, Night Pointer #ff7a3d by night): Link text, card numerals, the `ol.steps` counters, and the `.vv` labels. This is the text-safe orange: it passes contrast on aluminium and white, where Pointer Orange does not.

### Neutral
- **Aluminium** (#e9eaec): The page ground and the default band.
- **Card White** (#ffffff): Alternate bands (`.alt`), cards, checklist rows and tables. Inside an `.alt` band, cards flip back to Aluminium.
- **Gauge Black** (#0c0d0e): Body ink, the verification track background, prompt blocks and `pre`.
- **Graphite Mute** (#55585e): Kickers, citations, source paths, checked checklist items and the footer.
- **Hairline** (#c9cbcf): Every 1px border and divider.
- **Night set:** Night Ground (#141517), Night Card (#1d1f22), Night Ink (#ececee), Night Mute (#a3a6ad) and Night Hairline (#33363b). They swap in through `light-dark()`. Pointer Orange stays the same in both schemes.

### Named Rules
**The One Pointer Rule.** Orange marks what matters right now, and only that. If two orange things compete in one viewport for different reasons, one of them is wrong.

**The Inverted Instrument Rule.** Dark surfaces (the track, prompts, `pre`) use the ink as their background and the ground as their text. They invert the tokens instead of adding new colors.

## Typography

**Display Font:** Geist (falling back to system-ui), at 700 for titles.
**Body Font:** Geist at 400 and 500. Its neutral, engineered shapes fit the instrument metaphor.
**Mono Font:** Geist Mono (falling back to ui-monospace), for paths, commands, code and result pills.

### Hierarchy
- **Display** (700, clamp(34px, 5vw, 52px), 1.05, -0.02em, balanced wrap): The lesson title, one per page.
- **Headline** (700, 28px, 1.1, -0.02em): Section headings (Why, Worked examples, Pitfalls and so on).
- **Title** (700, 19px): Card and sub-section headings.
- **Body** (400, 16px, 1.6, max 52ch): Paragraphs and list items. 52ch in Geist comes to about 75 characters per line.
- **Label** (500, 14px): Navigation links, button text, citations and track captions.
- **Mono** (400, 14px inside blocks, 0.9em inline): Code, file paths and `.result` pills.

### Named Rules
**The Measure Rule.** Running text never goes wider than 52ch. Grids may span the full 1100px wrap, but a paragraph inside them may not.

## Layout

A single centred column (`.wrap`, max-width 1100px) inside full-bleed bands. Bands pad by clamp(28px, 4vw, 56px) vertically and max(5vw, 16px) horizontally, and alternate Aluminium and Card White to separate sections. Content grids are two columns (`.why`, `.cards`, `.vv`) with gaps of 14–20px, or 20px by 40px for `.why`. The TL;DR is a four-column strip.

Breakpoints: at 900px the TL;DR drops to two columns. At 760px every two-column grid stacks to one. At 600px the track turns vertical (the dots sit in a left rail joined by a vertical line) and tables marked `.stack` turn each row into a labelled block. The navigation stays sticky at every width, and `scroll-padding-top` is 72px so anchored headings clear it.

Each lesson follows a fixed order: header with TL;DR and a pointer to the checklist → track → Why → Worked examples → Pitfalls → Where sources differ → In Claude Code → Quick exercise → Checklist → Sources.

## Elevation & Depth

Flat. There are no drop shadows. Depth comes from tonal layering: Aluminium ground, Card White bands and cards, and Gauge Black instrument surfaces, separated by 1px Hairline borders and, at the very top of the page, a 6px ink rule (`.top`).

**Shadow Vocabulary:** none for elevation. The only `box-shadow` is the motion-only pulse ring on a passed gauge dot (`0 0 0 8px`, Pointer Orange at 25%). It runs only when `prefers-reduced-motion: no-preference`.

### Named Rules
**The Flat Bench Rule.** Nothing floats. When something needs separating, use a band change or a hairline, never a shadow.

## Shapes

The corners are gently machined. Controls and nav links use a 6px radius. Cards, prompts, tables, `pre` and checklist rows use 8px. Result pills use a tight 4px. Gauge dots are full circles. The track's return loop is the only large curve, with 14px corners that tighten to 10px on phones. Accent bars appear only on `.note` and `blockquote`, as a 4px orange left border with that corner left square (radius `0 8px 8px 0`).

## Components

### Buttons
Quiet until touched. Card White fill, Gauge Black text, a 1px Hairline border, 6px radius, 10px by 14px padding, and a minimum height of 44px. On hover the border turns Pointer Orange. On keyboard focus it gets a 2px Gauge Black outline offset by 2px. Inside a prompt the button is filled Pointer Orange with black text, and its focus outline switches to Aluminium so it shows on the dark block.

### Cards
Plain containers. Card White fill, a 1px Hairline border, 8px radius and 18px by 20px padding, in a two-column grid. Inside an `.alt` band they take the Aluminium ground instead. The variants `.vv`, `.diff` and the checklist rows share the same anatomy.

### Navigation
A sticky strip of 500-weight label links on the Aluminium ground, with a Hairline bottom border. It scrolls horizontally when it overflows. On hover and focus, a link gets a Card White fill and a 2px Pointer Orange inset outline.

### Checklist
A list of rows with their native checkboxes kept: Card White, a Hairline border, 8px radius, 14px by 16px padding and a minimum height of 44px. The checkbox takes `accent-color` Pointer Orange. Once an item is checked, its text fades to Graphite Mute.

### Prompt
A Gauge Black block (8px radius, 16px by 18px padding) holding a copy-ready prompt and an orange copy button.

### Result Pill
A Geist Mono label at 14px: Pointer Orange fill, black text, 4px radius, 2px by 8px padding. It marks the outcome of a worked example.

### Verification Track (signature)
A full-bleed Gauge Black band holding five 48px dots on a 2px rail, joined by a dashed Pointer Orange return loop underneath. A passed dot fills Pointer Orange and pulses. On phones the rail turns vertical.

## Do's and Don'ts

### Do:
- **Do** keep running text at max-width 52ch.
- **Do** use Pointer Deep (#b33700, night #ff7a3d) for any orange text; keep Pointer Orange (#ff4f00) for fills, borders and black-on-orange labels.
- **Do** separate sections by alternating Aluminium and Card White bands.
- **Do** give every interactive control a minimum height of 44px and a visible `:focus-visible` outline.
- **Do** set paths, commands and results in Geist Mono.
- **Do** honour `prefers-reduced-motion`: the dot pulse is the only motion, and it is opt-in.

### Don't:
- **Don't** add drop shadows, gradients or glass effects.
- **Don't** use Pointer Orange (#ff4f00) as body or link text on light grounds; it fails contrast.
- **Don't** add a second accent hue.
- **Don't** put a one-sided accent border on a fully rounded box; accent bars are only for `.note` and `blockquote`, with the barred corner left square.
- **Don't** nest cards inside cards.
