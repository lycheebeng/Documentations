# instaloader/instaloader

[https://github.com/instaloader/instaloader](https://github.com/instaloader/instaloader) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

A command-line tool and Python library that downloads Instagram content: public and private profiles, hashtags, stories, feeds, saved media, comments, geotags and captions. It resumes interrupted downloads, `--fast-update` only fetches new posts, and `--login` lets it reach content your account can see. It is a plain CLI, not an agent skill.

**Use it when:** You need Instagram posts, stories or captions as local files, for example to save or analyse a profile.

## How it works

```mermaid
flowchart LR
  T["Profile / #hashtag /<br/>:stories / :feed"] --> I["instaloader"]
  L["--login (optional)"] --> I
  I --> D["Download photos, videos,<br/>captions, comments, metadata"]
  D --> F["Local folder per target"]
  F --> U["--fast-update:<br/>only new posts next time"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
