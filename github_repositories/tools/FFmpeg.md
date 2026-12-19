# FFmpeg/FFmpeg

[https://github.com/FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

The GitHub mirror of FFmpeg, the standard command-line toolkit and set of libraries for recording, converting, cutting, filtering and streaming audio and video. Many video tools in this catalogue (yt-dlp, video-use, HyperFrames) call it under the hood. It is a CLI and C libraries, not an agent skill.

**Use it when:** You or an agent need to convert, trim, merge, resize, extract audio from or burn subtitles into media files.

## How it works

```mermaid
flowchart LR
  I["Input files / streams"] --> D["Demux + decode"]
  D --> F["Filters:<br/>cut, scale, fade, subtitles"]
  F --> E["Encode + mux"]
  E --> O["Output file / stream"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
