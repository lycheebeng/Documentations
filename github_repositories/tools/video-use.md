# browser-use/video-use

[https://github.com/browser-use/video-use](https://github.com/browser-use/video-use) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

Edit videos by chatting with Claude Code. You drop raw footage in a folder and describe the cut you want. It transcribes with ElevenLabs Scribe (word-level timestamps) into a compact `takes_packed.md`, looks at timeline images only when needed, writes an edit decision list, renders with ffmpeg and checks its own result (up to 3 passes). It cuts filler words, colour grades, adds 30 ms audio fades, burns in subtitles and makes overlay animations with HyperFrames, Remotion, Manim or PIL. A `project.md` file remembers the project between sessions.

**Use it when:** You have raw talking-head, tutorial, interview or travel footage and want an agent to cut it into a finished video.

## How it works

```mermaid
flowchart LR
  R["Raw footage"] --> T["ElevenLabs Scribe<br/>word timestamps"]
  T --> P["takes_packed.md"]
  P --> L["Claude: plan the cut"]
  L --> E["Edit decision list"]
  E --> F["ffmpeg render:<br/>cuts, grade, fades, subs, overlays"]
  F --> C{"Self-check<br/>(max 3)"}
  C -- fix --> L
  C -- ok --> O["Final video"]
```

## Skills (2)

| Skill | What it does / when to use |
|---|---|
| [`video-use`](https://github.com/browser-use/video-use/blob/HEAD/SKILL.md) | Edit any video by conversation. Transcribe, cut, color grade, generate overlay animations, burn subtitles — for talking heads, montages, tutorials, travel, interviews… |
| [`manim-video`](https://github.com/browser-use/video-use/blob/HEAD/skills/manim-video/SKILL.md) | 3Blue1Brown-style math and explainer animations with the Manim Community Edition pipeline, used as overlays in a video-use edit. |

## Agents (0)

_No agents found._
