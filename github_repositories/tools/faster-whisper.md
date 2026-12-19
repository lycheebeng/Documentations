# SYSTRAN/faster-whisper

[https://github.com/SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

A reimplementation of OpenAI's Whisper speech-to-text model on CTranslate2. It is up to 4x faster than the original at the same accuracy and uses less memory, with optional 8-bit quantization on CPU and GPU, a batched pipeline for extra speed, word timestamps and voice-activity filtering. It decodes audio with PyAV, so it needs no system FFmpeg. It is a Python library (`WhisperModel(...).transcribe(...)`), not an agent skill.

**Use it when:** You want to transcribe audio or video locally and quickly, for example after downloading it with yt-dlp.

## How it works

```mermaid
flowchart LR
  A["Audio / video file"] --> P["PyAV decode"]
  P --> V["VAD filter (optional)"]
  V --> M["WhisperModel<br/>CTranslate2, int8 / fp16"]
  M --> S["Segments + word timestamps"]
  S --> O["Transcript / subtitles"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
