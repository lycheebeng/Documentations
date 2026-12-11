# imlewc/video-to-subtitle-summary-skill

[https://github.com/imlewc/video-to-subtitle-summary-skill](https://github.com/imlewc/video-to-subtitle-summary-skill) · list: [Research & understanding](README.md) · captured 2026-12-09

## What it is for

A Codex / Claude Code skill (Chinese-first) that turns Douyin, Xiaohongshu, Bilibili, X and YouTube videos, or local audio/video files, into transcripts, SRT subtitles and an AI summary, plus Douyin comment-section insights and batch analysis of a Douyin creator's recent posts. The cloud mode runs on the paid top9.cc (i琢片) API and needs `AI_DOUYIN_API_KEY`; local mode uses FFmpeg + faster-whisper, and YouTube subtitles come free through yt-dlp.

**Use it when:** You want the text and a summary of a Chinese short-video post (or a whole creator's feed) without watching it.

## How it works

```mermaid
flowchart LR
  In["Video URL / creator page / local file"] --> K{"Source"}
  K -->|Douyin, XHS, Bilibili, X| C["top9.cc cloud API (paid)"]
  K -->|YouTube| Y["yt-dlp subtitles"]
  K -->|local file| W["FFmpeg + faster-whisper"]
  C --> O["Transcript + SRT + AI summary"]
  Y --> O
  W --> O
  C --> I["Douyin comment insights"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`video-to-subtitle-summary-skill`](https://github.com/imlewc/video-to-subtitle-summary-skill/blob/HEAD/SKILL.md) | Use when user provides a short video platform URL (Douyin, Xiaohongshu, Bilibili, X/Twitter, YouTube), a Douyin creator homepage URL/sec_user_id for batch post analysis, a local video/audio file, or asks for cloud video… |

## Agents (0)

_No agents found._
