# karpathy/nanochat

[https://github.com/karpathy/nanochat](https://github.com/karpathy/nanochat) · list: [Saving tokens & agent workflows](README.md) · captured 2026-12-03

## What it is for

Karpathy's minimal harness for training a ChatGPT-like LLM end to end on one GPU node: tokenizer, pretraining, finetuning, evaluation, inference and chat UI. One `--depth` dial sets all hyperparameters. It is a learning project, not an agent toolkit; its only skill reads arXiv papers.

**Use it when:** You want to learn how LLMs are trained by doing it, for about $15-$50 of GPU time.

## How it works

```mermaid
flowchart LR
  D["Data"] --> TK["Tokenizer"]
  TK --> PT["Pretrain<br/>--depth dial"]
  PT --> FT["Midtrain + SFT"]
  FT --> EV["Evaluate"]
  EV --> INF["Inference"]
  INF --> UI["Chat CLI / web UI"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`read-arxiv-paper`](https://github.com/karpathy/nanochat/blob/HEAD/.claude/skills/read-arxiv-paper/SKILL.md) | Use this skill when asked to read an arxiv paper given an arxiv URL |

## Agents (0)

_No agents found._
