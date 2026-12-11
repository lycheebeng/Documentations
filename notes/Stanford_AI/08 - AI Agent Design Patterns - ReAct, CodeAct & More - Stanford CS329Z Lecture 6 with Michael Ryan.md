---
title: "AI Agent Design Patterns: ReAct, CodeAct & More | Stanford CS329Z Lecture 6 with Michael Ryan"
channel: "Stanford Online"
url: https://www.youtube.com/watch?v=JC_pLC5EX_w
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: allowed model (not runtime-verified)
transcript: manual, en
tags:
  - ai-agents
  - design-patterns
  - workflows
  - react
  - codeact
  - context-engineering
  - stanford-cs329z
  - pi
---

# AI Agent Design Patterns: ReAct, CodeAct & More | Stanford CS329Z Lecture 6 with Michael Ryan

## TL;DR
This Stanford CS329Z lecture surveys practical design patterns for building LLM-based workflows and autonomous agents, aimed at AI engineers and students designing production agentic systems. It distinguishes deterministic, code-controlled workflows from LLM-controlled agents, then breaks down five core workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, and evaluator-optimizer) and shows how real systems like STORM and Archon compose them. For agents, it examines reasoning-and-acting patterns (ReAct, Reflexion/CRITIC, CodeAct, and plan-then-execute systems like ReWOO and LLM Compiler) alongside five context-management strategies (persistent event logs, memory offloading, compaction, observation masking, and context isolation). The main takeaway is that design patterns are "half-baked" starting points that must be adapted to your evals and domain—and as frontier models improve, simpler harnesses like Pi can succeed by keeping tools minimal and relying on model reasoning and extensible context management.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Workflows trade agency for predictability, whereas agents trade predictability for adaptability (*speaker claim*) | Control flow in workflows lives in program code (e.g., email-to-calendar pipeline), while agents let the LLM choose tools until done (e.g., resolving a support ticket). | [04:23](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=263s) |
| Composing workflow patterns with multi-perspective research produces better Wikipedia-style articles than direct generation or standard RAG (*cited source*) | In the STORM paper (2023/2024), combining orchestrator-workers, conversation loops, prompt chaining, and parallelization outperformed direct generation, RAG, and Oracle RAG on similarity and LLM-rubric scores. | [15:18](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=918s) |
| Automated Bayesian architecture search over inference-time techniques can outperform a frontier reasoning model given sufficient token budget (*cited source*) | In the Archon paper, searching over generators, critics, rankers, fusers, and verifiers produced a math pipeline that outperformed o1 once token budget scaled past a threshold. | [25:13](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=1513s) |
| Reasoning before acting (ReAct) improves agent accuracy over action-only loops, especially when post-trained/fine-tuned (*cited source*) | ReAct paper example (Apple remote / Front Row software) and benchmark plots showing reasoning+acting beating act-only, and fine-tuning beating 540B in-context prompting. | [34:06](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2046s) |
| Pure LLM self-reflection without external feedback can degrade performance on reasoning benchmarks (*cited source*) | "Large Language Models Cannot Self-Correct Reasoning Yet" showed self-correction loops hurt capable models on GSM8K and CommonsenseQA, whereas Reflexion (unit tests) and CRITIC (external tools) improved results. | [40:53](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2453s) |
| Generating executable code as actions (CodeAct) achieves higher success rates in fewer turns than JSON or text tool calls (*cited source*) | CodeAct paper comparison across models (smartphone pricing across 4 countries in one Python script) showing higher success and fewer turns than JSON/text actions. | [45:29](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2729s) |
| Plan-then-execute DAGs (ReWOO, LLM Compiler) reduce tokens and latency while preserving or improving accuracy compared to step-by-step ReAct (*cited source*) | ReWOO and LLM Compiler papers showing lower token usage, higher accuracy, and parallel DAG execution on multi-hop QA/math queries. | [49:12](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2952s) |
| Programmatic observation masking can match LLM compaction solve rates without summarization latency (*cited source*) | "The Complexity Trap" paper showing observations dominate coding-agent context budgets and programmatic masking achieves similar solve rates to LLM summaries at lower complexity/latency. | [1:04:39](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3879s) |
| Minimalist harnesses like Pi work well with strong frontier models because models no longer need heavy scaffolding (*speaker claim*) | Pi uses only 4 default tools (read, bash, edit, write), ReAct loop, event-log tree, skill files, and no sub-agents or permission pop-ups; weaker models may still need heavier harnesses. | [1:12:07](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=4327s) |

## Section Breakdown

### [00:00] Introduction & Software Design Patterns Framing
- Introduces design patterns for AI agents by analogy to the classic 23 software engineering design patterns (e.g., Singleton).
- Emphasizes that patterns are "half-baked" and must be adapted to your specific environment and evals, though some conventions like ReAct and MCP (Model Context Protocol) for tool structuring are becoming durable standards.
- **Why:** Design patterns provide reusable vocabulary and starting architectures for making the many design decisions required in agent systems.
- **Trade-offs / alternatives:** Over-relying on rigid patterns without customization can hurt; adapting patterns per task is necessary.
- Link: [00:05](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=5s)

### [03:30] Review: Models vs. Workflows vs. Agents
- Recaps the control-flow spectrum: single model calls → workflows (control flow in program code, e.g., parsing email events and adding to calendar) → agents (control flow in the LLM, calling tools in a loop until done).
- Contrasts customer-support workflows (classify ticket, retrieve policy, draft reply) with agents (investigate and resolve the issue with tools).
- **Why:** Matching control flow to task structure avoids unnecessary complexity or unpredictability.
- **Trade-offs / alternatives:** Workflows offer high predictability and easier debugging/evaluation; agents offer adaptability and flexibility at the cost of lower predictability and harder optimization.
- Link: [03:30](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=210s)

### [06:47] Workflow Design Patterns (Anthropic Taxonomy)
Covers five core workflow patterns from Anthropic's "Building Effective Agents" post:
1. **Prompt Chaining ([07:55](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=475s)):** Decomposes a task into sequential LLM calls with programmatic gates (if/else checks) between steps.
   - **Why:** Complex tasks are easier and more accurate when broken into focused sub-calls.
   - **Trade-offs / alternatives:** Trades higher latency (multiple sequential calls) for higher accuracy.
2. **Routing ([09:16](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=556s)):** Uses an LLM as a switch statement to classify an input and dispatch it to specialized models, prompts, or downstream workflows (e.g., routing easy math to a 3B model and hard math to a frontier model).
   - **Why:** Saves cost and time while allowing specialized handling per category.
   - **Trade-offs / alternatives:** Not discussed beyond misclassification risk if routing is inaccurate.
3. **Parallelization ([10:35](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=635s)):** Splits work across concurrent threads via *sectioning* (independent subtasks, e.g., safety classifier alongside response generation, or 10 rubric items) or *voting* (running the same input multiple times and aggregating, e.g., majority vote on math).
   - **Why:** Focuses each call on a single aspect or boosts reliability without adding sequential latency.
   - **Trade-offs / alternatives:** Higher token/compute cost for parallel calls.
4. **Orchestrator-Workers ([12:12](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=732s)):** An orchestrator LLM dynamically decides how many subtasks/workers to spawn and delegates them.
   - **Why:** Useful when the number and nature of subtasks cannot be predetermined in code.
   - **Trade-offs / alternatives:** Less predictable than static parallelization.
5. **Evaluator-Optimizer ([13:23](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=803s)):** One LLM generates a response, another LLM (or external verifier) evaluates it and returns feedback in a loop until accepted.
   - **Why:** Iteratively improves quality when clear, articulable feedback exists and an LLM can reliably provide it.
   - **Trade-offs / alternatives:** Fails if feedback cannot be articulated or requires human-preference judgment; user-in-the-loop optimization is an alternative.

### [15:18] Composing Workflow Patterns: STORM & Archon
- **STORM ([15:18](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=918s)):** Generates full Wikipedia-style articles with citations. Combines orchestrator-workers (dynamically generating diverse perspectives like seismologist, geologist, politician), an evaluator-optimizer-like Q&A loop with web search, prompt chaining (topic → survey → outline), and parallelization (running perspective research alongside a direct draft outline). Outperformed direct generation, RAG, and Oracle RAG on similarity and rubric scores.
- **Archon ([25:13](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=1513s)):** Uses Bayesian architecture search over off-the-shelf LLMs and inference-time building blocks (generator, fuser, critic, ranker, verifier, unit test generator/evaluator) given a target benchmark and inference budget. Discovered a multi-model math pipeline (20 candidate samples → Claude critique → Claude 3.5 Sonnet ranker → GPT-4o fusers/verifier) that outperformed o1 at higher token budgets.
- **Why:** Real production workflows are compositions of basic patterns; automated search can discover non-obvious combinations tailored to a budget.
- **Trade-offs / alternatives:** Higher token cost and latency; requires diverse generator models and relies on models actually terminating with an answer.

### [33:45] Agent Reasoning & Acting Patterns
- **ReAct ([34:06](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2046s)):** Interleaves chain-of-thought reasoning with tool actions and environment observations. Illustrated with a multi-step search for what device controls Apple's Front Row software. Notes that in-context ReAct initially lagged 540B parametric baselines until fine-tuned—and today post-training models for agentic ReAct loops is standard.
  - **Why:** Reasoning before acting prevents premature or misdirected tool calls.
  - **Trade-offs / alternatives:** Act-only or pure CoT baselines performed worse on multi-step tool tasks.
- **Reflexion & CRITIC ([37:38](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2258s)):** Reflexion stores past trajectories and LLM-generated self-reflections in episodic memory, improving across trials. However, *Large Language Models Cannot Self-Correct Reasoning Yet* showed pure self-reflection without external feedback hurt accuracy on GSM8K and CommonsenseQA. CRITIC adds external tools to the verifier, beating tool-less reflection.
  - **Why:** External ground-truth signals (unit tests, search, tools) anchor reflection and prevent hallucinated self-correction.
  - **Trade-offs / alternatives:** Modern reasoning models perform self-correction internally in their reasoning trace, often making explicit extra reflection loops unnecessary—though teams should benchmark/ablate.
- **CodeAct ([45:29](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2729s)):** Uses executable code (e.g., Python calling tool functions, loops, `min()`) as the action representation instead of one-by-one JSON or text tool calls. Achieves higher success rates in fewer turns.
  - **Why:** Code natively expresses control flow, loops, variables, and data processing in a single turn.
  - **Trade-offs / alternatives:** Exposing too many tools can confuse the model; mitigated via progressive disclosure.
- **Plan-Then-Execute: ReWOO & LLM Compiler ([49:12](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2952s)):** ReWOO (Reasoning Without Observation) pre-generates a full plan of tool calls with variable references and executes them without keeping the LLM in the loop at every step. LLM Compiler compiles user queries into a DAG of tool calls executed in parallel, replanning only on failure.
  - **Why:** Reduces token consumption and latency compared to step-by-step ReAct.
  - **Trade-offs / alternatives:** Largely superseded today by general code generation (CodeAct) and parallel tool calling, though explicit planning remains useful for sub-agent orchestration.

### [55:46] Context Engineering & Management Patterns
- Shifts from prompt engineering (crafting one prompt) to context engineering (curating docs, tools, instructions, and history inside a finite context window where "lost-in-the-middle" degradation occurs).
- Two core principles ([57:33](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3453s)): **keep it focused** (remove bloat) and **preserve continuity** (retain goals, constraints, requirements, and avoid invalidating the KV cache unnecessarily).
- Five context management patterns (also mapped to LangChain's write / select / compress / isolate taxonomy at [1:11:17](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=4277s)):
  1. **Persistent Event Log ([59:07](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3547s)):** OpenHands stores all user messages, actions, and observations in an immutable event stream and rebuilds/filters LLM messages on each call; also enables observer hooks.
  2. **Memory Offloading ([1:01:48](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3708s)):** Saves facts/files outside the context window (e.g., MemGPT) and retrieves them via tools or RAG when needed (covered in depth in the next lecture).
  3. **Compaction ([1:03:23](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3803s)):** Summarizes older turns into a condensed summary once context approaches a threshold; can be simple summarization or agentic. Trade-off: adds summarization latency while the user waits.
  4. **Observation Masking ([1:04:39](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3879s)):** Programmatically truncates or deletes old tool observations (which dominate coding-agent token budgets) while keeping reasoning/actions. Matches compaction solve rates without LLM summarization latency, though frequent edits invalidate the KV cache unless batched (e.g., every 5–10 turns).
  5. **Context Isolation ([1:07:30](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=4050s)):** Uses **sub-agents** (isolated context windows for noisy search/doc tasks, returning only a summary) and **progressive disclosure** via skill files (listing skill names in the system prompt and loading full instructions only when invoked).
- **Why:** Keeps context clean and within budget while preserving critical task constraints; strategies are composable.

### [1:12:07] Case Study: Pi (Minimalist Production Agent Harness)
- Analyzes **Pi**, a minimalist, highly extensible agent harness built on the philosophy: "adapt Pi to your workflows, not your workflows to Pi."
- Lacks built-in sub-agents, permission checks, plan mode, to-do lists, and background bash.
- Built-in tools include read, write, bash, PowerShell, edit, grep, find, ls—with only four enabled by default (**read, bash, edit, write**), allowing bash scripts to act like CodeAct.
- Uses a ReAct loop with JSON tool calls, a tree-structured event log (supporting conversation rollback/branching), progressive disclosure via skill files, and cutoff-based compaction.
- **Why:** Frontier models are capable enough that minimal harnesses plus targeted extensions outperform bloated scaffolding.
- **Trade-offs / alternatives:** No built-in safety/permission prompts (effectively always-on auto mode, running with the host process permissions), which is risky depending on the application. Also, weaker/smaller models may still require heavier harnesses.

## Concepts and Terminology
- **Workflow vs. Agent:** Workflows keep control flow in deterministic program code; agents delegate control flow and tool selection to the LLM.
- **Prompt Chaining / Routing / Parallelization (Sectioning & Voting) / Orchestrator-Workers / Evaluator-Optimizer:** Anthropic's five foundational workflow design patterns.
- **ReAct:** Reasoning + Acting loop interleaving chain-of-thought thoughts, tool calls, and environment observations.
- **Reflexion / Episodic Memory (EPM):** Agent pattern that stores past trajectories and LLM-generated reflections on errors/successes to improve future trials.
- **CodeAct:** Pattern where the agent emits executable code (e.g., Python) as its action rather than individual JSON/text tool calls.
- **ReWOO (Reasoning Without Observation) / LLM Compiler:** Plan-then-execute patterns that pre-compile tool calls into a dependency graph (DAG) before executing them.
- **Context Engineering:** Curating, compressing, isolating, and ordering all information (docs, tools, history, instructions) in an LLM's context window.
- **KV Cache Preservation:** Avoiding unnecessary mutations to earlier parts of the prompt/context so inference engines can reuse cached key-value states.
- **Observation Masking:** Programmatically truncating or dropping older tool outputs from context while retaining reasoning and actions.
- **Progressive Disclosure (Skill Files):** Keeping only skill names/pointers in the system prompt and loading detailed instructions/code into context on demand.

## Tools, Resources, References
- **Textbooks / Blogs:** Classic 23 Software Design Patterns textbook (referenced at [00:16](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=16s)); Anthropic's *Building Effective Agents* taxonomy ([06:49](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=409s)); LangChain context management taxonomy blog post ([1:11:19](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=4279s)).
- **Papers & Systems:**
  - **STORM** (Wikipedia-style article generation)
  - **Archon** (inference-time architecture search)
  - **ReAct**, **Reflexion**, **Large Language Models Cannot Self-Correct Reasoning Yet**, **CRITIC**
  - **CodeAct**, **ReWOO** (transcribed as "REWU"), **LLM Compiler**
  - **OpenHands** (CMU / Graham Neubig event-stream architecture)
  - **MemGPT** (memory offloading)
  - **"The Complexity Trap"** (observation masking vs. compaction)
  - **Pi** (minimalist extensible agent harness)
  - **Claude Code** (mentioned for dynamic sub-agent workflows)
  - **MCP** (Model Context Protocol for structuring tools)
- **Models mentioned:** GPT-4o, Claude 3.5 Sonnet, o1, Llama 3.1, Qwen 2.5, Wizard, text-davinci-003, GPT-5.4 (mentioned hypothetically as a frontier model in a routing example).

## Action Items
- Start simple: use a deterministic workflow when task structure is known; reach for an agent only when dynamic exploration and tool decisions are required.
- Establish benchmarks and evals first, then ablate components (e.g., explicit reflection vs. native reasoning models, compaction vs. observation masking) rather than assuming extra scaffolding helps.
- Use CodeAct or parallel tool calling when tasks involve loops, aggregation, or multi-step data manipulation across tools.
- Manage context via an immutable event log + programmatic observation masking (batched every N turns to protect KV cache) and progressive disclosure (skill files) for specialized instructions.
- If adopting a minimalist harness like Pi, wrap it in appropriate sandboxing or permission boundaries if safety is required.

## Open Questions and Caveats
- **Visuals & slides:** Diagrams, plots, and exact benchmark numbers shown on slides (e.g., STORM tables, Archon math pipeline, Reflexion/CRITIC/CodeAct/Observation Masking charts) are not visible in the transcript.
- **Transcript / spelling notes:** "REWU" in the captions refers to the **ReWOO** paper; "ORAG" is described as Oracle RAG; "henchata" ([49:57](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2997s)) appears to be a HotpotQA entity name (or caption rendering of the speaker's pronunciation); co-instructors "Dee" and "Kazee" and a few audience question words (`[INAUDIBLE]`, "3.0 walkers" at [22:10](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=1330s)) reflect live classroom audio/captioning.
- **Unfinished topics:** Multi-agent benchmarking/systems and in-depth memory architectures are explicitly deferred to subsequent lectures.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Design patterns require adaptation — `[00:53]` `"Patterns are half-baked, meaning you always have to finish them yourself"` (11 words).
  2. CodeAct efficiency — `[48:01]` `"code as action has a higher success rate and accomplishes in fewer turns."` (13 words).
  3. Pi philosophy — `[1:12:15]` `"adapting Pi to your workflows, not adapting your workflows to Pi."` (11 words).
- Not covered: visuals, slides, speaker identity.
