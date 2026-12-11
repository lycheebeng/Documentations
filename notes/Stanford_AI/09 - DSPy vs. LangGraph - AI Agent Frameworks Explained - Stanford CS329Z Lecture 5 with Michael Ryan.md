---
title: "DSPy vs. LangGraph: AI Agent Frameworks Explained | Stanford CS329Z Lecture 5 with Michael Ryan"
channel: "Stanford Online"
url: https://www.youtube.com/watch?v=q0Q-Hy8TTps
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: allowed model (not runtime-verified)
transcript: manual, en
tags: [stanford-cs329z, ai-agents, dspy, langgraph, temporal, agent-harnesses, observability, frameworks]
---

# DSPy vs. LangGraph: AI Agent Frameworks Explained | Stanford CS329Z Lecture 5 with Michael Ryan

## TL;DR
This Stanford CS329Z lecture for aspiring AI/agent engineers surveys the practical landscape of agent frameworks, contrasting workflows (where program code owns control flow) with agents (where the model decides actions and tool calls). Using a live-coded email-to-calendar demo, the speaker compares DSPy (signatures, modules, and prompt optimizers) and LangGraph (shared state, nodes, and conditional edges), and shows how both can also build ReAct-style agents. It then reviews open-source agent harnesses (Mini SWE-Agent, OpenHands, Pi Agent, OpenClaw, Meta-Harness), durable execution via Temporal, and observability tools (MLflow, LangSmith, Langfuse). The main takeaway is that engineering reliable AI systems—not just building demos—requires pairing simple abstractions with data, rigorous domain-specific evaluations, and failure recovery while still understanding the underlying mechanics.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Engineering an AI system requires three pillars: system, data, and evaluations/metrics, whereas building a quick demo only needs the system (*speaker claim*). | Contrasts building an agent without data/evals in the live demo against engineering a system using labeled emails and exact-match metrics. | [02:54](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=174s) |
| DSPy and LangGraph are practically used in industry, not just toy GitHub projects (*speaker claim*). | Speaker notes both have high GitHub stars and appear as required or recommended skills on agent engineering job listings. | [07:12](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=432s) |
| DSPy's GEPA prompt optimizer can bring a smaller open-weights model up to frontier-level task accuracy (*demonstrated*). | On a 20-email test set, GPT-5.4 Nano scored 100%, Gemma 3 12B scored 55% (11/20) out of the box, and reached 100% after GEPA rewrote the instruction prompt using a 30-example train set. | [30:16](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=1816s) |
| DSPy and LangGraph solve overlapping problems with different abstractions and can be composed (*speaker claim*). | Live-coded the same email-to-calendar extractor in DSPy (modules/Python `if` logic) and LangGraph (`StateGraph` + conditional edges); noted DSPy calls can sit inside a LangGraph node. | [50:12](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3012s) |
| Agent harness design choices—tools, context/memory management, and shell execution—materially affect benchmark success (*cited source*). | Cited Terminal-Bench results from Lecture 2 showing success rates vary across harnesses (Pi, Codex, Claude Code) and models, plus Meta-Harness evolving task-specific tools on TerminalBench-2. | [59:34](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3574s) |
| LLMs are solving longer-horizon tasks, making durable execution and observability essential (*cited source* / *demonstrated*). | Referenced a plot of LLM release dates vs. human task duration, and demonstrated Temporal retrying a flaky `pick_emoji` activity three times before succeeding. | [1:02:30](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3750s) |
| An agent-based observability layer (Shepherd) can intercept bugs and improve coding benchmark performance (*cited source*). | Cited Shepherd research showing a meta-agent intercepting tool-call bugs and forking branches outperformed a baseline without the meta-agent on coding benchmarks. | [1:10:22](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=4222s) |

## Section Breakdown

### [00:05] Introduction, AI Engineering Pillars, and the Spectrum of Agency
- **What is said:** Opens with a PyTorch analogy: frameworks abstract away tedious mechanics (like manual NumPy backpropagation vs. `loss.backward()`), though understanding the underlying system remains essential. Defines three pillars of AI engineering (system, data, evals) and maps the Framework Landscape along a "spectrum of agency": models (OpenAI/Anthropic APIs, LiteLLM) → workflows/compound AI systems where code holds control flow (DSPy, LangGraph) → agents where the model holds control flow, flanked by reliability (Temporal) and observability (Langfuse, MLflow). Clarifies observability surfaces issues for humans to fix, whereas reliability tools automatically recover/heal.
- **Why:** Frameworks reduce boilerplate and speed up development while letting engineers focus on system design, data, and evaluation.
- **Trade-offs / alternatives:** Abstracting too far hides underlying mechanics, which can hurt debugging; writing raw API/Python code is the alternative.

### [09:13] DSPy: Signatures, Adapters, and Typed Outputs
- **What is said:** Introduces DSPy's three core ideas: signatures, modules, and optimizers (noting speaker bias from having worked on DSPy). Demonstrates string signatures (`message -> response`, `message -> sentiment`) and typed signatures (`Literal["positive", "negative", "neutral"]`, `float` confidence), then class-based signatures (`dspy.InputField`/`OutputField` with `datetime` types and `str | None`) to extract event details from emails. Explains that deterministic adapters convert signatures into prompts and validate/parse outputs.
- **Why:** Eliminates brittle, hand-formatted prompt strings and enforces structured input/output contracts deterministically.
- **Trade-offs / alternatives:** String signatures become messy as complexity grows (use class-based signatures instead). Class docstrings act as the system prompt, which blurs the line between documentation and executable code. If an adapter fails, DSPy falls back from chat adapter to JSON adapter (or custom adapters) before erroring.

### [20:15] DSPy: Modules, Composition, and Optimizers (GEPA)
- **What is said:** Demonstrates `dspy.ChainOfThought` (which prepends a `reasoning` output field before other fields) vs. `dspy.Predict`. Composes `extract` and `pick_emoji` modules inside a custom `dspy.Module` (`forward` pass) with standard Python conditionals to add events to a Claude-built `tinycal` calendar app. Then introduces data + metrics (`dspy.Example`, 30 train / 20 test split, exact-match metric with optional plain-text feedback) and runs the GEPA optimizer on Gemma 3 12B, raising test accuracy from 55% to 100% by automatically rewriting the instruction prompt.
- **Why:** Modules compose LLM calls with standard Python logic, and optimizers replace manual prompt tuning by systematically improving prompts (or weights) against an evaluation metric.
- **Trade-offs / alternatives:** Prompt optimization has significant upfront token/compute cost (can run hundreds of times, ~1M tokens depending on budget), risks overfitting if train/dev/test splits aren't respected, and can fail if the eval metric is hackable (e.g., past optimizers generating wacky Star Trek prompts). Hand-writing prompts in the docstring remains an alternative.

### [35:48] DSPy Agents (`ReAct`), Recursive Language Models (`RLM`), and Recap
- **What is said:** Shows how to build an agent in DSPy in one line using `dspy.ReAct` with `tinycal.TOOLS`, successfully scheduling coffee and adding book emojis to lectures. Also demonstrates `dspy.RLM` (Recursive Language Models) to query 50 joined emails ("which events are in the Gates Building?") by placing the inbox into a REPL variable so the model runs code/grep on it instead of stuffing everything into raw context. Summarizes DSPy (`Predict`, `ChainOfThought`, `BestOfN`, optimizers, `ReAct`, `RLM`).
- **Why:** `ReAct` delegates tool-selection control flow to the model; `RLM` handles arbitrarily long inputs without saturating the model's context window.
- **Trade-offs / alternatives:** Using `ReAct` trades deterministic Python control flow for model autonomy; `RLM` requires a code-execution REPL environment rather than direct context ingestion.

### [42:21] LangGraph: Shared State, Nodes, Edges, and Conditional Routing
- **What is said:** Introduces LangGraph as a state-machine/graph orchestration framework positioned between DSPy and heavy orchestration tools. Re-implements the email-to-calendar extractor using `with_structured_output`, a shared `State` object, node functions that read/update state fields, `START`/`END` nodes, and a compiled `StateGraph`. Adds a conditional edge (`route` function checking if event name, date, and start time exist) to branch either to `pick_emoji` → `add_to_calendar` or straight to `END`.
- **Why:** Modeling workflows as explicit state graphs aids orchestration, per-node retries, observability, and distributed execution (different nodes on different machines).
- **Trade-offs / alternatives:** Requires more explicit boilerplate (defining state, nodes, and edges) than DSPy's Pythonic `forward` pass.

### [50:05] LangGraph vs. DSPy, LangGraph Agents, and Workflow Recap
- **What is said:** Compares DSPy (Pythonic control flow + prompt/weight optimization) and LangGraph (robust graph orchestration, distributed/parallel execution, per-node model assignment). Notes LangGraph lacks built-in prompt optimizers (to the speaker's knowledge), though DSPy modules can be called inside LangGraph nodes. Shows LangChain's `create_agent` (two lines, ReAct-style model-tool loop) moving the coffee event 30 minutes later, and mentions "deep agents" for more complex agent graphs.
- **Why:** Teams choose or combine frameworks based on whether they need automated prompt optimization (DSPy) or explicit, scalable graph state machines (LangGraph).
- **Trade-offs / alternatives:** Choosing one isn't mutually exclusive—combining DSPy inside LangGraph nodes is a viable alternative.

### [55:36] Open-Source Agent Harnesses
- **What is said:** Defines an agent harness as everything wrapped around the LLM (planning/reasoning, memory, context management, tools, execution) excluding the external environment. Contrasts four open-source harnesses:
  - **Mini SWE-Agent:** Minimalist; bash tool only, linear append-only context, stateless `subprocess.run` per command (avoids Docker/stateful shell complexity).
  - **OpenHands:** Event-sourced context rebuilt from logged events, persistent stateful terminal, built-in failure-stopping mechanisms.
  - **Pi Agent:** Only 4 tool calls, no permissions system, tree-structured context history.
  - **OpenClaw:** Mainstream personal machine agent running as one long process, waking every 30 minutes, building identity via Markdown files and storing nightly memories.
  Also cites Terminal-Bench results and **Meta-Harness** (an LLM writing/evolving its own harness code and domain tools).
- **Why:** Different use cases (e.g., interactive user control in Claude Code vs. autonomous benchmark solving) require different harness trade-offs across success rate, cost, latency, and safety.
- **Trade-offs / alternatives:** Stateless shells simplify evals vs. persistent terminals preserving state; linear context vs. event-sourced or tree history; Meta-Harness results on TerminalBench-2 are somewhat unfair vs. general-purpose harnesses like Claude Code because Meta-Harness optimizes specifically on TerminalBench tasks.

### [1:02:18] Orchestration (Temporal) and Telemetry/Observability
- **What is said:** Explains that as LLMs tackle longer tasks, infrastructure must survive machine/API failures. Introduces **Temporal**: workflows link failure-prone `activities` executed by `workers`, coordinated by a central server queue that persists execution history and state. Demos Temporal's localhost UI (port 8233) showing a flaky `pick_emoji` activity automatically retried three times before succeeding. Briefly surveys observability tools: **MLflow** (inputs/outputs/execution traces), **LangSmith** (LangGraph ecosystem tracing, tokens, latency, eval scores), and **Langfuse** (reliability and cost tracking over time).
- **Why:** Long-running agents will fail without durable execution (automatic retries/state recovery) and deep trace visibility for debugging.
- **Trade-offs / alternatives:** Skips the Temporal Python code walkthrough due to time; notes observability tools (surfacing errors) complement rather than replace durable execution (auto-recovery).

### [1:08:04] Best Practices, Evals, and Challenges/Limitations
- **What is said:** Shares practical engineering advice:
  1. **Keep it simple:** Prefer workflows over agents when tasks are well-defined (e.g., email-to-calendar); if you have abundant data for narrow tasks (e.g., document extraction), consider fine-tuning a single model instead of multi-step chains.
  2. **Make failures observable and recoverable:** Log model/tool calls and state changes; set timeouts, retry limits, and execution budgets; pass tool errors back to the agent (like Claude Code) or use a meta-agent observer (citing **Shepherd**).
  3. **Ground design in evals:** Build domain-specific evals (e.g., a calendar eval, not SWE-bench, unless building a general coding agent) measuring accuracy, cost, and latency, including edge/failure cases.
  4. **Mind framework limitations:** Abstractions distance you from underlying mechanics, multi-step traces are hard to debug, and external libraries introduce maintenance/longevity risk ("Show me the prompt").
- **Why:** Iterative engineering—*build → run → evaluate → improve*—prevents premature complexity and ensures systems work reliably in production.
- **Trade-offs / alternatives:** General benchmarks vs. custom domain evals; framework velocity vs. long-term dependency risk.

## Concepts and Terminology
- **Spectrum of Agency:** A continuum from standalone *models* → *workflows / compound AI systems* (code controls execution flow) → *agents* (the AI model controls tool selection and execution flow).
- **Signature (DSPy):** A strict, declarative specification of a language model's inputs, outputs, types, and optional task docstring (system prompt).
- **Adapter (DSPy):** The deterministic component that translates a DSPy signature into a formatted prompt (e.g., chat or JSON format) and parses/validates model outputs.
- **Module (DSPy):** A composable, callable unit (like `Predict`, `ChainOfThought`, `ReAct`, `RLM`, or custom subclasses with a `forward` method) specifying how inference is executed on a signature.
- **Optimizer (DSPy):** An algorithm (such as GEPA) that uses training data and an evaluation metric to automatically rewrite prompts or tune model weights.
- **StateGraph / Nodes / Conditional Edges (LangGraph):** A graph abstraction where a shared `State` object is read/updated by `nodes` (functions) connected by fixed or `conditional` routing edges.
- **Agent Harness:** Everything built around an LLM—tools, memory, context management, planning, and execution loop—excluding the external environment.
- **Durable Execution (Temporal):** Infrastructure pattern separating workflows, activities, and workers via a persistent state queue so long-running processes survive and automatically retry after failures.
- **Recursive Language Model (RLM):** An approach that places large inputs (like a full inbox) into a REPL variable and lets the model run code/tools over it rather than stuffing the full text into the prompt context.

## Tools, Resources, References
- **Model & API Layers:** OpenAI API, Anthropic API, LiteLLM, OpenRouter, GPT-5.4 Nano, Gemma 3 12B.
- **Workflow & Agent Frameworks:** PyTorch (analogy), DSPy (`Predict`, `ChainOfThought`, `BestOfN`, `ReAct`, `RLM`, GEPA optimizer), LangGraph (`StateGraph`), LangChain (`create_agent`, "deep agents").
- **Open-Source Agent Harnesses & Coding Agents:** Mini SWE-Agent, OpenHands, Pi Agent, OpenClaw, Claude Code, Codex, Meta-Harness (research paper), Shepherd (research paper).
- **Orchestration & Observability:** Temporal (localhost UI on port 8233), MLflow, LangSmith, Langfuse.
- **Benchmarks & Demo Artifacts:** Terminal-Bench / TerminalBench-2, SWE-bench, `tinycal` (custom Claude-generated calendar app/SDK), course GitHub repository and Jupyter Notebook.

## Action Items
- Clone the CS329Z Lecture 5 GitHub repository and step through the Jupyter Notebook (especially the Temporal code skipped during lecture) using an OpenRouter key.
- Define a custom, domain-specific evaluation dataset and metric (including edge cases, cost, and latency) before iterating on an agent or workflow.
- Start new AI features as deterministic workflows (e.g., DSPy modules or LangGraph graphs) and only escalate to autonomous agents when the task is open-ended.
- Instrument model calls, tool calls, timeouts, and retry budgets with an observability tool (MLflow, LangSmith, or Langfuse) and use durable execution (like Temporal) for long-running jobs.

## Open Questions and Caveats
- **Unresolved questions:** Whether LangGraph has any built-in prompt optimizer (speaker stated "to my knowledge, it does not," without high confidence); how `BestOfN` in DSPy and LangChain's "deep agents" package work in detail (deferred to online docs).
- **Skipped/abbreviated content:** The Temporal Python implementation was not walked through live due to time constraints; GEPA's internal algorithm was deferred to a future lecture.
- **Likely caption/transcription quirks (manual captions):**
  - `[22:45]` "DSPy system prompt" / `stage colon string` — likely illustrating hypothetical field syntax during Q&A.
  - `[36:19]` / `[55:56]` "D introduced" / "DSPy D introduced" — likely referring to an earlier lecturer's name (e.g., Diyi) from Lecture 1.
  - `[49:20]` "goes from extract to the root" — refers to the `route` conditional-edge function.
  - `[54:15]` "agent in long chain" — refers to LangChain.
  - `[1:03:50]` "have a cue" — refers to a task queue in Temporal.
  - `[1:07:16]` "appear behind" — "peer behind".

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Three pillars of AI systems: `"if you want to engineer an AI system, then you need all three."` ([03:44](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=224s))
  2. GEPA optimization on Gemma 3 12B: `"And you see, we got 55%."` → `"our small model, now, is getting 100% accuracy."` ([30:59](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=1859s)–[31:55](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=1915s))
  3. Mini SWE-Agent design: `"It doesn't have any tools, other than bash."` ([57:06](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3426s))
- Not covered: visuals, slides, speaker identity.
