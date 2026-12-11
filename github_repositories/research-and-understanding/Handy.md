# cjpais/Handy

[https://github.com/cjpais/Handy](https://github.com/cjpais/Handy) · list: [Research & understanding](README.md) · captured 2026-12-09

## What it is for

A free, open-source, cross-platform (Tauri) speech-to-text desktop app that works completely offline. Press a shortcut, speak, and the transcription is pasted into whatever text field is focused. It filters silence with Silero VAD and transcribes with Whisper models (GPU-accelerated when available) or the CPU-friendly Parakeet V3. It is an app, not an agent skill.

**Use it when:** You want to dictate into any app, such as a prompt box, without sending audio to the cloud.

## How it works

```mermaid
flowchart LR
  K["Hold / tap shortcut"] --> R["Record speech"]
  R --> V["Silero VAD removes silence"]
  V --> M{"Model"}
  M --> W["Whisper (GPU)"]
  M --> P["Parakeet V3 (CPU)"]
  W --> T["Text pasted into focused app"]
  P --> T
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
