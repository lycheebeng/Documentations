# bojieli/ai-agent-book

[https://github.com/bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book) · list: [AI learning](README.md) · captured 2026-12-09

## What it is for

The open-source main repo of the Chinese book 《深入理解 AI Agent：设计原理与工程实践》 (Li Bojie): the full text, a compiled PDF and per-chapter code. It covers agent design and engineering: context engineering, memory, tools and MCP, RAG, multi-agent design, evaluation, and post-training with SFT, DPO and RL. It also ships 22 reusable skills that condense chapters into design checklists. The skill descriptions are in Chinese. Chapter example skills (multi-role transfer, pptx, curly-quote SFT, AI style) are book demos and are not counted.

**Use it when:** You want a deep, engineering-focused Chinese-language reference on building agents, or ready-made design skills for agent work.

## How it works

```mermaid
flowchart LR
  Book["Book chapters + code"] --> Sk["skills/ design checklists"]
  Sk --> C["Context: engineering, compression, KV cache"]
  Sk --> T["Tools: design, discovery, MCP hub"]
  Sk --> R["Runtime: loops, recovery, state bar, async events"]
  Sk --> E["Eval: evaluation, dataset design"]
  Sk --> P["Training: post-training, reward, bad case to DPO"]
```

## Skills (22)

| Skill | What it does / when to use |
|---|---|
| [`agent-evaluation`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/agent-evaluation/SKILL.md) | Build or improve an agent evaluation system: metrics (Pass@k, Pass^k, cost), reproducible eval environments, deterministic verifiers vs LLM-as-a-Judge and where each applies. |
| [`agent-evolution`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/agent-evolution/SKILL.md) | Make an agent learn from run experience: extract learning signals from trajectories (three-level verification) and evolve via knowledge base, prompt/skill or code changes. |
| [`agent-state-bar`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/agent-state-bar/SKILL.md) | For agents stuck in loops, losing count of tool calls, forgetting TODOs or drifting from the goal: a state bar injected at the end as a user message, with the KV-cache reasoning for it. |
| [`async-event-agent`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/async-event-agent/SKILL.md) | Build event-driven agents that react to emails, webhooks, IM messages, timers and alerts, handle user interrupts during tool runs, and run tasks concurrently. |
| [`bad-case-to-dpo`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/bad-case-to-dpo/SKILL.md) | Turn production bad cases into training data: failure attribution, trajectory-prefix cutting, DPO preference pairs, LoRA training, validated on a boundary set and a holdout set. |
| [`coding-agent-harness`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/coding-agent-harness/SKILL.md) | Build a coding agent or add guardrails: constraints, verification and correction mechanisms for an agent that reads and writes code, runs tests and self-corrects. |
| [`computer-use`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/computer-use/SKILL.md) | Build GUI-automation agents that see the screen and use mouse and keyboard: the perceive-think-act loop, action space (GUI, bash, file edit) and vision handling. |
| [`context-compression`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/context-compression/SKILL.md) | For context bloat, tool results filling the window, or decisions degrading over turns: why to compress (cost, thinking quality, context anxiety) and compression as retrieval. |
| [`context-engineering`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/context-engineering/SKILL.md) | Design system prompts, context structure and on-demand skill loading: API message roles, the "static prefix + trajectory" layout, structured prompts, SOPs and business rules. |
| [`error-recovery`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/error-recovery/SKILL.md) | Diagnose or harden agent failure recovery: infinite loops, interrupted streams, context overflow, rate limits, and taking over a half-finished trajectory across vendors. |
| [`eval-dataset-design`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/eval-dataset-design/SKILL.md) | Design an agent eval dataset or a single eval task: the four parts of a task, verifiers and acceptance criteria (with anti-cheating fixes), difficulty levels and traps. |
| [`knowledge-org`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/knowledge-org/SKILL.md) | Organize and retrieve knowledge beyond flat chunks: RAPTOR and GraphRAG indexes, a filesystem paradigm with L0/L1/L2 on-demand loading, incremental updates with PR review, agentic RAG. |
| [`kv-cache-design`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/kv-cache-design/SKILL.md) | Cut agent latency and cost, or diagnose slow first tokens and falling cache hit rates: the prefix-stability principle, three rules, and five context-management patterns that break the cache. |
| [`loop-engineering`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/loop-engineering/SKILL.md) | Build or fix agent iteration loops: premature "done", stopping halfway, fake success, loops that never end. Design verifiers and stop conditions and a proposer-reviewer setup. |
| [`mcp-skill-hub`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/mcp-skill-hub/SKILL.md) | Connect third-party capabilities: choose MCP or Skill Hub distribution, build or pick MCP servers, design tool/resource/prompt primitives, weigh token cost. |
| [`memory-system`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/memory-system/SKILL.md) | Design, build or evaluate a user memory system: a three-level capability framework, trajectory vs long-term memory, and storage formats from simple notes to JSON cards to executable code. |
| [`multi-agent-design`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/multi-agent-design/SKILL.md) | Decide single vs multi-agent and design the system: peer, manager or decentralized topologies, shared vs separate context, inter-agent communication and a shared filesystem. |
| [`post-training-strategy`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/post-training-strategy/SKILL.md) | Choose a post-training route for an agent model: mid-training vs SFT vs RL, building corpora and SFT data, RL environments, GRPO/PPO/DPO and distillation trade-offs. |
| [`rag-pipeline`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/rag-pipeline/SKILL.md) | Build or tune a RAG pipeline: chunking, dense embeddings (BGE-M3, cosine, ANNOY/HNSW), sparse retrieval (TF-IDF to BM25), and three-stage hybrid retrieval. |
| [`reward-design`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/reward-design/SKILL.md) | Design RL reward functions or debug reward hacking: rules vs human preference vs model judge, outcome vs process reward, scalar vs vector vs generative signals. |
| [`tool-design`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/tool-design/SKILL.md) | Design agent tools: add or refactor toolsets, tools for MCP servers, tool vs Skill, descriptions and parameter schemas, paginated and aware outputs. |
| [`tool-discovery`](https://github.com/bojieli/ai-agent-book/blob/HEAD/skills/tool-discovery/SKILL.md) | For too many tools filling the context: progressive disclosure, a `discover_tools` meta-tool, two-level semantic routing, indexed vs retrieval vs proactive discovery. |

## Agents (0)

_No agents found._
