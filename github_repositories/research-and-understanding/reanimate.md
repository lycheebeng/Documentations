# NiazMorshed2007/reanimate

[https://github.com/NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) · list: [Research & understanding](README.md) · captured 2026-12-09

## What it is for

Reverse-engineers an animation you like (from a live site, a screen recording, an mp4, a gif or a Lottie file) and rebuilds it in your codebase, then films the copy the same way and compares them frame by frame until timing, easing and layout match. Handles CSS/JS motion as well as canvas, WebGL, WebGPU and three.js. Runs on Bun; first run downloads ffmpeg and Playwright Chromium (~250 MB). Tested on macOS/Linux, Windows untested.

**Use it when:** You want a hero entrance, hover effect, marquee or loader to move exactly like one you saw on another site or in a video.

Install: `npx skills add NiazMorshed2007/reanimate -g`, then `/reanimate the hero entrance on https://example.com, into components/Hero.tsx`. Default matches motion only; say "match it exactly" for pixel-level match.

## How it works

```mermaid
flowchart LR
  Ref["Site / video / gif / Lottie"] --> Rec["Record frames + animations"]
  Rec --> Sp["Spec: per element, timing & easing"]
  Sp --> B["Build in your stack (CSS, Framer Motion, GSAP, three.js)"]
  B --> V["Film copy, compare frames"]
  V -->|off| B
  V -->|matches| Done["Report"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`reanimate`](https://github.com/NiazMorshed2007/reanimate/blob/HEAD/skills/reanimate/SKILL.md) | Clone a section, widget, page or animation from any reference (a live website URL, a screen recording, an mp4/mov/webm, a gif, a Lottie file, a prototype export) frame by frame into the user's own codebase, then record t… |

## Agents (0)

_No agents found._
