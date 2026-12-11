# yt-dlp/yt-dlp

[https://github.com/yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) · list: [Research & understanding](README.md) · captured 2026-12-09

## What it is for

A feature-rich command-line audio/video downloader that supports thousands of sites. It is a fork of youtube-dl (via youtube-dlc), with SponsorBlock support and many options for format selection, subtitles, thumbnails, post-processing and output naming. It is a plain CLI and Python library, not an agent skill.

**Use it when:** You need the video, audio or subtitles of a page as local files, for example as the first step before transcribing or summarising a video.

## How it works

```mermaid
flowchart LR
  U["Video / playlist URL"] --> Y["yt-dlp"]
  Y --> F["Pick format + subtitles"]
  F --> D["Download"]
  D --> P["Post-process: merge, convert, SponsorBlock"]
  P --> O["Local audio / video / subs"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
