# ai-job-search-dev/ai-job-search

[https://github.com/ai-job-search-dev/ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) · list: [Writing & video editing](README.md) · captured 2026-12-03

## What it is for

A job-search framework you fork and run inside Claude Code. You fill in your profile once; slash commands then scrape new postings, score them against you, tailor your CV, write cover letters, and prep interviews.

**Use it when:** You are applying for jobs and want each application tailored and reviewed, not mass-sent.

## How it works

```mermaid
flowchart LR
  P["Your profile + CV"] --> S["/scrape postings"]
  S --> R["/rank: posting-scorer agent"]
  R --> A["/apply"]
  A --> T["Tailor CV + cover letter"]
  T --> V["application-reviewer agent<br/>hiring-manager critique"]
  V --> I["/interview prep"]
  R --> U["/upskill: skill-gap plan"]
```

## Skills (3)

| Skill | What it does / when to use |
|---|---|
| [`job-application-assistant`](https://github.com/ai-job-search-dev/ai-job-search/blob/HEAD/.claude/skills/job-application-assistant/SKILL.md) | Assists with job applications: evaluating job postings, tailoring CVs, writing cover letters, and preparing for interviews. Triggers on keywords like: job posting, job application, CV, cover letter, resume, interview pre… |
| [`scrape`](https://github.com/ai-job-search-dev/ai-job-search/blob/HEAD/.claude/skills/job-scraper/SKILL.md) | Finds new job postings matching your profile via the portal-search CLIs installed in .agents/skills/ (copied from community-portals or built with /add-portal), with WebSearch as the fallback. Deduplicates across runs. Tr… |
| [`upskill`](https://github.com/ai-job-search-dev/ai-job-search/blob/HEAD/.claude/skills/upskill/SKILL.md) | Compares tracked job postings against the candidate profile to identify skill gaps and generate a prioritized learning plan with study resources. Triggers on: /upskill, upskill, skill gaps, what should I learn, learning… |

## Agents (3)

| Agent | What it does / when to use |
|---|---|
| [`application-reviewer`](https://github.com/ai-job-search-dev/ai-job-search/blob/HEAD/.claude/agents/application-reviewer.md) | Hiring-manager proxy that researches the company and critiques a drafted CV and cover letter against the posting and the candidate profile. Dispatched by /apply Step 3 with the drafts and posting inline. Reads and resear… |
| [`posting-fetcher`](https://github.com/ai-job-search-dev/ai-job-search/blob/HEAD/.claude/agents/posting-fetcher.md) | Retrieves one job posting from a URL the user supplied, runs the posting integrity gate on it, and returns the cleaned text with the gate's verdict and basic metadata. Dispatched by /apply Step 0. Reads and fetches only;… |
| [`posting-scorer`](https://github.com/ai-job-search-dev/ai-job-search/blob/HEAD/.claude/agents/posting-scorer.md) | Fetches a batch of scraped postings, runs the integrity gate on each, and scores them against the candidate rubric the orchestrator passes inline. Dispatched by /rank Step 2. Reads and fetches only; cannot edit or write… |

## Slash commands (12)

`/add-portal`, `/add-template`, `/apply`, `/expand`, `/gmail-sync`, `/html-report`, `/interview`, `/notion-sync`, `/outcome`, `/rank`, `/reset`, `/setup`
