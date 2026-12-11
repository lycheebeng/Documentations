# Panniantong/Agent-Reach

[https://github.com/Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) · list: [Research & understanding](README.md) · captured 2026-12-03

## What it is for

Gives the agent read-only reach into platforms it can't normally use: Xiaohongshu, Bilibili, X, Reddit, YouTube subtitles, GitHub, V2EX, stock quotes, LinkedIn and Boss jobs, Instagram and more. It handles search, posts, comments and transcripts.

**Use it when:** Research that needs content from social platforms or login-walled sites, especially Chinese ones.

## How it works

```mermaid
flowchart LR
  A["Agent"] --> AR["agent-reach CLI"]
  AR --> CN["Xiaohongshu, Bilibili, V2EX"]
  AR --> GL["X, Reddit, YouTube,<br/>Instagram, GitHub"]
  AR --> FI["Stocks, LinkedIn / Boss jobs"]
  CN --> R["Read-only results"]
  GL --> R
  FI --> R
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`agent-reach`](https://github.com/Panniantong/Agent-Reach/blob/HEAD/agent_reach/skill/SKILL.md) | 只读读取各平台内容：搜索、读帖、看评论、取字幕、查行情和职位。 Use when 用户提到或贴出链接：小红书/xiaohongshu、B站/bilibili、Twitter/X、Reddit、 YouTube（字幕、转录）、GitHub、V2EX、雪球/股票行情、LinkedIn/Boss直聘 职位、 Instagram、Facebook、小宇宙播客；或说"帮我搜/看看/读一下这个链接"而自带网页搜索/读取不可用、失败或拿不到正文； 或… |

## Agents (0)

_No agents found._
