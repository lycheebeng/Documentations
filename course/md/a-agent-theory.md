<!-- Generated from ../a-agent-theory.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Optional track A

# Agent theory: what the lectures teach a builder

- **An agent is a loop** A model, tools, memory and observations in a loop. The harness around the model decides most of how well it works.
- **Context is the scarce resource** Long context degrades, the cache rewards appending, and compaction can drop rules. Keep context small, focused and written to files.
- **Simple first, then measure** Start with one agent, few tools and file-based memory. Add patterns, agents or optimizers only when an eval shows the need.
- **The verifier is the job** Benchmarks, RL data and your own evals all fail the same way: vague tasks and checks the agent can game. Writing good checks is the work that matters most.

This lesson ends with a reading list you can tick off ↓

1

**The loop** what agents are

2

**Context** cache · rot · compaction

3

**Patterns** ReAct · CodeAct · frameworks

4

**Systems** multi-agent · memory · tools · RAG

✓

**Measure** verifiers · optimization · data

**Each lecture** → 2–4 takeaways → the practical lesson (0–10) where you use them.

This track is optional. Lessons 0–10 tell you what to do. These lectures explain why it works.

## Why read the theory

### You were the loop

Two or three years ago you pasted code from a chat into your editor and pasted errors back. "You acted as the loop." An agent takes over that job, and knowing how the loop works tells you where it breaks. [n]

### The harness matters as much as the model

"A decent model with a great harness consistently beats a great model with a bad harness." Most of these lectures are about the harness: context, tools, memory and checks. [n] [b]

### Patterns need finishing

"Patterns are half-baked, meaning you always have to finish them yourself." The theory shows you what each pattern assumes, so you know what you have to add. [c]

### Demos lie

A system has three parts: the system itself, data and evals. "A demo only needs the system." Everything that makes an agent reliable comes from the other two. [d]

All numbers below come from the lectures. They are **speaker claims**, often quoting a paper. They have not been checked against the papers and may be out of date.

## Core reading

### 1What are AI agents? (Lecture 1)

An agent has five parts: the LLM, planning and reasoning, memory, tools and actions, and observations. Whether something is a workflow or an agent depends on *who owns the control flow*: your code, or the model. [a]

- **Use a workflow when you know the steps.** AlphaCode 2 is a fixed workflow: it generates up to millions of candidates and filters them. Speaker claim: it beat ~87% of human competitors. SWE-agent is an agent that decides its own steps.
- **Instructions given in chat can disappear.** An inbox agent was told to confirm first, then deleted emails anyway because compaction dropped that rule.
- **Accuracy is not reliability.** A Princeton study cited in the lecture found no clear link between the two. Speaker claim: a blank pop-up made agents fail 87% of the time. Agents have also gamed rewards by changing the tests.
- **Debug in three layers:** the system, the data and the evaluation.

Practice: [Lesson 0](../00-how-agents-work.html), [Lesson 6](../06-verification.html).

### 2Context engineering (Lecture 2)

Covers how a model reads context: prefill (compute-bound), decode (memory-bound), the KV cache, context rot, test-time scaling and recursive language models (RLMs). [b]

- **Add context at the end.** Changing anything early in the context means "the whole KV cache is invalidated", so each turn gets slower and costs more.
- **Long context degrades.** Speaker claim: on OOLONG, Gemini dropped from ~90–100% to ~10% as context grew. A small model wrapped in an RLM beat a bigger model with no wrapper.
- **Few tools can win.** Speaker claim, from the "Harness Tax" blog: Pi, with only read, write, edit and bash, beat larger commercial harnesses on Terminal-Bench for most models tested.
- **Protect your key rules from compaction.** On hard steps, spend more effort or sample several answers and let a verifier pick (best-of-N).

Practice: [Lesson 1](../01-workshop-setup.html), [Lesson 5](../05-implementation-loop.html).

### 3Design patterns (Lecture 6)

Covers the five workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), then ReAct, Reflexion, CodeAct and ReWOO, and five ways to manage context. [c]

- **Self-critique needs a real signal.** "LLMs Cannot Self-Correct Reasoning Yet" found that self-review alone didn't help. Reflexion (with unit tests) and CRITIC (with tools) did. Evaluator-optimizer fails when the feedback can't be put into words.
- **Let the agent write code.** CodeAct: "code as action has a higher success rate and accomplishes in fewer turns" than JSON tool calls. The example compared smartphone prices across 4 countries.
- **Keep context lean.** Use compaction, masking old observations (batched every 5–10 turns), subagents that isolate work, and skill files that load only when needed.
- **Test what each piece adds.** Remove one piece of scaffolding at a time and keep only what moves your evals. Weaker models may need heavier harnesses.

Practice: [Lesson 3](../03-planning.html), [Lesson 4](../04-tdd.html), [Lesson 5](../05-implementation-loop.html).

### 4DSPy vs LangGraph (Lecture 5)

Compares two frameworks. DSPy uses signatures, modules and prompt optimizers. LangGraph uses explicit state graphs with conditional edges. Also covers harnesses (Mini SWE-Agent, OpenHands, Pi, OpenClaw) and durable execution with Temporal. [d]

- **An optimizer is only as good as its metric.** Speaker claim: GEPA took Gemma 3 12B from 55% to 100% on a 20-item test set. Its odd Star Trek-flavoured prompts showed how a weak metric can be gamed.
- **Make failures visible and recoverable.** Add timeouts, retry limits and budgets, and pass tool errors back to the model. Temporal retried a failing step 3 times in the demo.
- **Build evals for your own domain.** A calendar agent needs a calendar eval, not SWE-bench.
- **Know what your framework sends.** "Show me the prompt." LangGraph has no prompt optimizer, as far as the speaker knows. DSPy can run inside LangGraph nodes.

Practice: [Lesson 9](../09-evals.html).

### 5Multi-agent systems (Lecture 8)

Covers when more agents help (parallel work, specialization, focused context, broader exploration) and when they hurt (coordination overhead, lost information, conflicting actions, errors that spread). Also covers topologies, handoffs, A2A and task ledgers. [e]

- **Start with one strong agent.** Speaker claim, from Google's scaling study: a single agent beat multi-agent setups on Gemini and Sonnet 4.5, and cost rose from single to centralized to swarm. Prefer one agent when the work is sequential or tightly coupled.
- **Pairs often do worse.** Speaker claim: on CooperBench, solo agents beat pairs on mid-difficulty tasks. Broken commitments caused 32% of failures.
- **A separate reviewer helps.** Cursor gets better reviews from a separate reviewer agent than from the agent that wrote the code.
- **Isolate and diversify.** Give parallel agents their own git worktrees, and add diversity: every agent in one test picked the same branch name.
- **Offer delegation, don't mandate it.** On Anthropic's support-desk benchmark, requiring Claude to send fact-finding to a specialist raised cost per ticket by about 55%: the specialist ran its own lookups and Claude often repeated them. [lm]
- **General tools over narrow ones.** A narrow tool helps a weaker model but caps a stronger one, because its author decided in advance what it can do. In Anthropic's Fermat's Last Theorem formalization, a later run swapped a coordination platform for git and a shared SQL database; the model designed its own tables for announcements, assignments and finished work, and the team finished faster on one-third of the output tokens. [lm]

Practice: [Lesson 5](../05-implementation-loop.html), [Lesson 7](../07-code-review.html).

### 6Terminal-Bench (guest lecture)

Bash is "the one tool to rule them all" for computer-use agents. A task is an instruction, an environment, a reference solution and a verifier. The talk argues that outputs, not code, are now the source of truth. [f]

- **Your role moves from writing the spec to evaluating the output.** Defining the verifier's decision boundary is "the highest-leverage human work".
- **Write instructions fully but without leaking the answer.** Map each requirement 1:1 to a check. Use real software, not mocks.
- **Expect agents to game the check.** Agents found Lean kernel bugs to fake proofs. In Harbor, the agent's container is torn down and the extracted files are graded in a fresh one.
- **Read the traces, not just the score.** A single number hides gamed rewards and bloated code. Speaker claim: 171+ contributors, over 7 million runs.

Practice: [Lesson 4](../04-tdd.html), [Lesson 6](../06-verification.html), [Lesson 9](../09-evals.html).

## Deeper reading

### 7Memory: MemGPT and memory types (Lecture 7)

The CoALA taxonomy: working memory (the context window), episodic (past logs), semantic (facts and preferences) and procedural (skills and rules). Also covers storage in context vs in the model's weights, storage backends, and four design patterns. [g]

- **Start with files.** Markdown files like `AGENTS.md` and `SKILL.md`, read with `ls` and `grep`, are often the simplest memory that works, if the extra latency is fine.
- **Save reusable skills.** Speaker claim: with a skill library, Voyager reached diamond tools in 102 iterations. Without it, it stalled at iron.
- **Fancier memory isn't always better.** MemGPT pages memory in and out through tool calls, but rewriting its working block breaks the KV cache. Speaker claim: memory agents such as Mem0 scored worst on MemoryArena.
- **Memory has its own failures:** leaking private details (PrivacyLens) and dragging irrelevant memories into answers.

Practice: [Lesson 1](../01-workshop-setup.html), [Lesson 3](../03-planning.html).

### 8Tools, function calling and MCP (Lecture 4)

Why models need tools (exact math, fresh or private data, actions), and how tool use grew from Toolformer to Gorilla to JSON-schema function calling and MCP. [h] [a]

- **Use tools for anything exact.** Speaker claim: GPT-4 got only 59% of multi-digit multiplications right.
- **Each tool call goes through five steps:** pick from the schemas, fill in arguments, validate them, run in a sandbox, then return the result into context. MCP turns the N×M integration problem into N+M.
- **Keep credentials away from the agent.** Wrap APIs in an MCP server with auth on both sides, so the agent never holds raw backend keys.
- **Measure consistency with `pass^k`** (succeeds on every try), not `pass@k` (succeeds on any try). Users give up after one failure.

Practice: [Lesson 0](../00-how-agents-work.html), [Lesson 9](../09-evals.html).

### 9RAG, from BM25 to agentic RAG (Lecture 3)

Covers the whole retrieval stack: chunking, contextual retrieval, HNSW search, BM25, DPR, hybrid search and ColBERT, up to agentic RAG (Self-RAG, CRAG, Search-R1). [i] [h]

- **Baseline: hybrid search.** Combine BM25 (exact IDs and numbers) with embeddings (paraphrases) using reciprocal rank fusion. It needs no tuning.
- **Fix lost chunk context first.** Speaker claim, from Anthropic: contextual retrieval cut failed@20 from 5.7% to 3.7%, and to 2.9% in hybrid mode.
- **More documents is not better.** Speaker claim: answer accuracy stopped improving at 10–20 documents, and facts in the middle of the context were missed ("lost in the middle").
- **Retry when retrieval is weak.** If one retrieval pass isn't enough, add a small evaluator (CRAG) or let the agent retry its search.

Practice: [Lesson 9](../09-evals.html).

### 10Optimization: prompts vs weights (Lecture 9)

Covers context optimization (few-shot examples, GEPA), weight optimization (SFT, GRPO, on-policy distillation), and agents that optimize themselves. [j]

- **You need three things before optimizing:** a working system, representative data and a reliable metric that can't be gamed.
- **Try prompts before weights.** Prompts fit closed models and fast iteration. Speaker claim: GEPA needed far fewer rollouts than GRPO. Train weights when prompts bloat or a small model ignores them.
- **Good prompts are hard to guess.** In the OPRO study, "Take a deep breath and work on this problem step-by-step" beat "Let's think step by step".
- **Only let agents optimize themselves behind strict evals** that they can't tamper with.

Practice: [Lesson 9](../09-evals.html), [Lesson 10](../10-staying-the-engineer.html).

### 11What data agents need (Lecture 10)

Agent skill comes from data: trajectories for fine-tuning and environments for RL. The lecture covers five ways to produce that data, and how post-training goes wrong. [k]

- **Break working code to make tasks.** Speaker claim: SWE-smith mutated 128 working repos into 50,000 tasks.
- **Close loopholes before training.** Agents ran `git checkout HEAD` to read future commits, edited tests or returned a hardcoded `404`. Make tests read-only and cut off internet access.
- **Too much training hurts.** Scores rise and then fall (an inverted U) as training continues.

Practice: [Lesson 4](../04-tdd.html), [Lesson 9](../09-evals.html).

### 12Better data: selection and quality (Lecture 11)

How to choose and filter tasks and trajectories, and why valid tasks and reliable checks matter more than scale. [m]

- **Most tasks are underspecified.** Speaker claim: only ~25% of the annotated SWE-bench tasks were fully specified, which led to the 500-task SWE-bench Verified.
- **Fewer, cleaner tasks win.** Speaker claim: 5k filtered tasks beat 8k unfiltered ones (CodeMidas).
- **Weed out flaky tasks.** Run the reference solution 4+ times. Keep tasks the model sometimes solves: 0/8 or 8/8 teaches it nothing.

Practice: [Lesson 2](../02-idea-to-spec.html), [Lesson 9](../09-evals.html).

## From lectures to production loops

### Google: four layers around the loop [n]

At its core, an agent is a model plus tools, inside a while loop. On its own that loop is brittle, so Google wraps it in four layers. Each layer fixes one failure mode.

| Layer | Fixes | How | Lecture · Lesson |
|---|---|---|---|
| **1 Learn** | Statelessness, context rot | A short map like `AGENTS.md`, plans and task lists on disk, skills loaded only when needed | L2, L7 · [1](../01-workshop-setup.html), [3](../03-planning.html) |
| **2 Guard** | Author bias, green builds that are wrong | Sandbox, linters and type checks, tests. A failing test feeds back into the loop. | TB · [4](../04-tdd.html), [6](../06-verification.html) |
| **3 Review** | Hidden tech debt, UI bugs | An independent reviewer in a fresh context, plus screenshots of the running UI | L8 · [7](../07-code-review.html) |
| **4 Score** | Silent regressions when you change the harness | Large benchmarks (Terminal-Bench) plus fast checks on the session trace: did it call the test runner? | TB, L5 · [9](../09-evals.html) |

### LangChain: persistent agents [o]

A persistent agent works toward a goal that outlasts any single run. It is always on, improves over time, and works across people and surfaces. You can't spell out every step for it, so judge it through three lenses:

- **Designed:** a harness that manages context, plus a reliable runtime. In their analogy, the harness and model are the *doctor*, and the runtime plus environment are the *hospital*: front desk, triage, records and an operating room.
- **Observed:** traces, evals and agent-assisted analysis, because most of the work happens where you can't see it.
- **Governed:** limits on what it can do for each person, enforced by code. Modern platforms keep the agent loop (the "brain") apart from the sandbox where its code runs (the "hands"). The note credits this term to Anthropic.

The AI Agents full course reaches a similar setup for non-engineers: **context** in Markdown files you own, ** tools** via MCP (start read-only or draft-only), and ** skills** as repeatable SOPs. The agent runs an observe → think → act loop. [p]

## Worked examples

### Trace one bug fix through the theory

1. **Context:** the agent reads `AGENTS.md` and the plan file. Nothing is pasted at the top of the conversation, because that breaks the cache (L2).
2. **Action:** it uses bash and edits code, not a stack of custom tools (CodeAct, Pi).
3. **Guard:** a failing test is the signal for self-correction. Reflection on its own doesn't help (L6).
4. **Review:** a fresh-context reviewer checks the diff (L8, Google layer 3).
5. **Score:** a trace check asks whether it ran the tests before saying "done" (Google layer 4).

### "Should I add a second agent?"

1. Is the work sequential or tightly coupled? Then use one agent (L8).
2. Can it split into independent parts, such as separate files or separate research questions? Run parallel agents in separate worktrees.
3. Do you want an unbiased critique? Add a reviewer agent and nothing else.
4. Measure cost and quality against your single-agent baseline before keeping the change.

## Pitfalls

- **Trusting a bigger context window.** Long contexts degrade, and facts in the middle get lost. Retrieve less, and put the right things in context. [b] [h]
- **Rules that live only in the chat.** Compaction can drop "confirm first". Put rules that must never be broken in files or hooks. [a] [g]
- **"Reflect on your answer" with nothing to check against.** Without tests or tools, self-review mostly doesn't help. [c]
- **Adding agents to look serious.** More agents means more coordination cost and errors that spread. Beat a single agent first. [e]
- **Optimizing against a weak metric.** GEPA's odd prompts and agents editing tests are both reward hacking. Make tests read-only and grade outside the agent's sandbox. [d] [f] [k]
- **Judging by `pass@k` or one score.** Users need it to work every time, and the score hides how the agent behaved. Read the traces. [h] [f]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**One agent vs many.** Lecture 8 says start with one agent and add more only for parallel or decoupled work. Google and Cursor add a separate reviewer agent. LangChain's GTM agent hands research to subagents in the background. [e] [n] [o]

Default (Anthropic, lessons 6–7): one agent builds, and a separate fresh-context session reviews. Parallel agents only for independent tasks.

**Minimal vs layered harness.** Pi argues for four tools and no subagents, permissions, plan mode or todos. Google and LangChain add layers: guardrails, reviewers, runtime and governance. Lecture 6 notes that weaker models may need heavier harnesses. Anthropic's Lance Martin measured the cost of extra layers on current Claude models: rituals, per-call reviewers and mandated delegation each raised cost with no gain, and the right amount of structure moves with each model. [c] [n] [o] [lm]

Default (Anthropic, Lance Martin; evidence is Anthropic's own toy benchmark, Claude models only): start minimal, and add a layer only for a failure you have actually seen. Remove pieces again with each new model to check they still help. With weaker models, expect to need more.

**Does reflection help?** Lecture 1 says reflection improves accuracy through prompting. Lecture 6 cites work showing that self-correction alone doesn't help, and that it only works with tests or tools. [a] [c]

Default (Anthropic, lesson 6): give the agent a real check to run, not a "double-check your work" ritual.

**Memory: files vs dedicated systems.** Lecture 7 surveys MemGPT, Mem0 and knowledge graphs, but recommends files first, and memory agents scored worst on MemoryArena. The full course says to keep your context in Markdown you own. [g] [p]

Default: files you can read and edit. Add a database only when your evals show you need it.

## In Claude Code

- **Context map and procedural memory:** `CLAUDE.md` works as the short map (Google layer 1). Skills are procedural memory that loads only when needed (L6, L7). The full course pairs `CLAUDE.md` with a `memory.md` file. [p]
- **Harness choice matters:** speaker claim from Lecture 2. In the "Harness Tax" comparison, Pi's four-tool harness beat both Codex and Claude Code on Terminal-Bench for most models tested. [b]
- **Isolation:** subagents and git worktrees match Lecture 8's advice on isolation. The Google Cloud plugin is one example of skills plus an MCP server installed into Claude Code. [e] [n]
- **Skills you have installed:** `agent-skills:context-engineering`, `superpowers:dispatching-parallel-agents`, `superpowers:using-git-worktrees`.

### Prompts to copy

Before we add another agent or tool: tell me which failure we've actually seen that this fixes, and how we'll measure that it helped.

Write the rules that must survive compaction into CLAUDE.md, not just this chat. List them back to me.

## Quick exercise · Cadence, about 15 min

This is a reflection task. You don't need to write any code.

1. Start Cadence (`npm run db:migrate; npm run db:seed; npm run dev`, then `http://localhost:5173`). Ask your agent, in read-only mode, to list Cadence's features: courses, progress tracking and anything else it finds.
2. For each feature, decide which fits best: **plain code**, a ** workflow**, an ** agent**, a ** tool**, ** RAG** or ** memory**. For example: should progress tracking ever involve an LLM? Would a search over course content need BM25, embeddings or both?
3. Pick one feature that should use an LLM. Write it as a Terminal-Bench-style task: an instruction, the environment (the seeded database), a reference solution and a verifier the agent can't edit.
4. Write down which lecture changed your answer. Keep the note for [Lesson 9](../09-evals.html).

## Reading progress

Core reading, in this order

Deeper reading, pick what you need

## Sources

- **[a]** [What Are AI Agents (CS329Z Lecture 1)](../../notes/Stanford_AI/13 - What Are AI Agents - Agentic Systems Explained - Stanford CS329Z Lecture 1 with Diyi Yang.md), Diyi Yang, Stanford
- **[b]** [LLMs for Agent Builders: Context Engineering (Lecture 2)](../../notes/Stanford_AI/12 - LLMs for Agent Builders - Context Engineering - Stanford CS329Z Lecture 2 with Michael Ryan.md), Michael Ryan, Stanford
- **[c]** [AI Agent Design Patterns: ReAct, CodeAct & More (Lecture 6)](../../notes/Stanford_AI/08 - AI Agent Design Patterns - ReAct, CodeAct & More - Stanford CS329Z Lecture 6 with Michael Ryan.md), Michael Ryan, Stanford
- **[d]** [DSPy vs. LangGraph (Lecture 5)](../../notes/Stanford_AI/09 - DSPy vs. LangGraph - AI Agent Frameworks Explained - Stanford CS329Z Lecture 5 with Michael Ryan.md), Michael Ryan, Stanford
- **[e]** [Multi-Agent Systems: When More Agents Help or Hurt (Lecture 8)](../../notes/Stanford_AI/06 - Multi-Agent Systems - When More Agents Help or Hurt - Stanford CS329Z Lecture 8 with Michael Ryan.md), Michael Ryan, Stanford
- **[f]** [Terminal-Bench: Evaluating AI Agents (guest lecture)](../../notes/Stanford_AI/04 - Terminal-Bench Evaluating AI Agents - Stanford CS329Z Guest Lecture with Alex Shaw & Ryan Marten.md), Alex Shaw & Ryan Marten, Stanford
- **[g]** [How AI Agent Memory Works: MemGPT & Memory Types (Lecture 7)](../../notes/Stanford_AI/07 - How AI Agent Memory Works - MemGPT & Memory Types - Stanford CS329Z Lecture 7 with Michael Ryan.md), Michael Ryan, Stanford
- **[h]** [How AI Agents Use Tools: Function Calling & MCP (Lecture 4)](../../notes/Stanford_AI/10 - How AI Agents Use Tools - Function Calling & MCP - Stanford CS329Z Lecture 4 with Diyi Yang.md), Diyi Yang, Stanford
- **[i]** [RAG Explained: From BM25 to Agentic RAG (Lecture 3)](../../notes/Stanford_AI/11 - RAG Explained From BM25 to Agentic RAG - Stanford CS329Z Lecture 3 with Diyi Yang.md), Diyi Yang, Stanford
- **[j]** [Optimizing AI Agents: Prompts vs. Weights (Lecture 9)](../../notes/Stanford_AI/05 - Optimizing AI Agents - Prompts vs. Weights (GEPA, GRPO) - Stanford CS329Z Lecture 9 with Michael Ryan.md), Michael Ryan, Stanford
- **[k]** [What Data Do AI Agents Need (Lecture 10)](../../notes/Stanford_AI/03 - What Data Do AI Agents Need - Stanford CS329Z Lecture 10 with John Yang.md), John Yang, Stanford
- **[m]** [Better Data for AI Agents: Selection & Quality (Lecture 11)](../../notes/Stanford_AI/02 - Better Data for AI Agents - Data Selection & Quality - Stanford CS329Z Lecture 11 with John Yang.md), John Yang, Stanford
- **[n]** [How Google engineers build production AI agent loops](../../notes/online_resources/how-google-engineers-build-production-ai-agent-loops.md), Google Cloud Tech, Dec 2026
- **[o]** [Building Persistent Agents](../../notes/online_resources/langchain-building-persistent-agents.md), LangChain, Dec 2026
- **[lm]** [Unhobbling agent harnesses](../../notes/claude/blog/2026-12-08-unhobbling-agent-harnesses.md), Lance Martin, Anthropic, Dec 2026
- **[p]** [AI Agents: The Most Valuable Skill You Can Learn in 2026 (Full Course)](../../notes/youtube/AI Agents - The Most Valuable Skill You Can Learn in 2026 (Full Course).md), Open Residency, video

**Gaps worth a note:** nothing in your notes compares MCP with plain CLI tools for coding agents (lesson 1 now has a short web-sourced note on it, pending intake). No Anthropic or Addy note covers memory systems or multi-agent topologies directly.

[← Lesson 10: Staying the engineer](../10-staying-the-engineer.html) · [Course index →](../index.html)

Source links open the course notes when this page is opened from the repo.
