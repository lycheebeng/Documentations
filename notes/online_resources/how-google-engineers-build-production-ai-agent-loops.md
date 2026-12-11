---
title: "How Google engineers build production AI agent loops"
author: Google Cloud Tech
date: 2026-12-07
source: https://x.com/GoogleCloudTech/article/2129999268446400616
---

# How Google engineers build production AI agent loops

- Author: Google Cloud Tech
- Published: 2026-12-07
- URL: <https://x.com/GoogleCloudTech/article/2129999268446400616>

---

<img src="media/d036a37bc13c08e3.jpg" alt="" width="300" style="max-width:50%">

A decent model with a great harness consistently beats a great model with a bad harness.

AI has moved from autocompleting single lines of code to acting like an autonomous software engineer. The shift behind that change is loop engineering**.**

Think back to two or three years ago. You typed a prompt in a chat window, copied the code, and pasted it into your editor. When you hit an error, you copied the stack trace and pasted it right back into chat. You repeated that process until the code worked. In other words, you acted as the loop. You were the human middleware copying state between the model and your terminal, running the tools, checking the output, and deciding when to stop.

By itself, a large language model (LLM) is a stateless prediction engine. A prompt goes in, tokens come out, and the state resets. Moving from prompt engineering to loop engineering means replacing yourself as that copy-paste middleman.

In this guide, we’ll walk through the four layers that add up to a production agent system that you can trust.

**by** [**@ljhenne007**](https://x.com/@ljhenne007)**, Senior Developer Relations Engineer, Google Cloud and** [**@smithakolan**](https://x.com/@smithakolan)**, Senior Developer Relations Engineer, Google Cloud**

**What is an agent loop?**

Agent loops live inside the agent harness: the software layer that sits between the raw models underneath (like Gemini or Gemma) and the finished application on top. The harness treats the model as a fixed black box and builds the system around it to make it reliable.

When you look inside the harness, the engine at the center is simple. You take a model like Gemini, equip it with tools (like a command line, file-system access, or Model Context Protocol (MCP) servers), and wrap it in a while loop.

On its own, a raw while loop is brittle. To turn it into a system you can trust in production, you have to engineer four layers around it, where each layer solves a specific failure mode of the engine:

- **Layer 1 (Learn):** Solves statelessness and context rot

- **Layer 2 (Guard)**: Solves author bias and false-positive green builds

- **Layer 3 (Review):** Solves subtle tech debt and visual/UI bugs

- **Layer 4 (Score):** Solves silent regressions when you iterate on the harness

**Layer 1: Managing the context window**

<img src="media/d66e10aa2fa1f04c.jpg" alt="" width="688" style="max-width:50%">

The first failure mode of a raw loop is statelessness and context rot.

Every turn of an agent loop starts by assembling a context window. Give the model too little context, and it guesses invalid CLI flags or outdated SDKs. Dump a thousand-page manual into the prompt, and you blow out the context window while the model loses track of the task.

Layer 1 manages the context window before the agent acts. This happens across three parts:

1. **Concise context maps:** Instead of a massive manual that goes out of date, you give the loop a lightweight map, such as an `AGENTS.md` file, that tells the agent how the repository is structured and where to look next.

1. **Persistent memory:** On its own, the model forgets everything between runs. For long tasks, the loop uses markdown plans and task lists on disk to record what is done, what failed, and what comes next.

1. **Modular agent skills and plugins:** Your agent does not need Cloud Run or IAM instructions on every turn. Instead, you package specialized workflows into agent skills on disk. To make managing these skills effortless, we bundle them into the [Google Cloud Developer Plugin](https://cloud.google.com/blog/topics/developers-practitioners/introducing-the-google-cloud-developer-plugin-for-ai-coding-agents). Installed directly into coding agents (like Claude Code, Antigravity, or Codex), this plugin acts as a single package that equips your agent with official Google Cloud CLI guardrails, authentication patterns, and live access to the Developer Knowledge MCP server. The harness dynamically pulls in these skills and docs only when the loop actually needs them.

That is how an agent learns new domain expertise on the fly without overloading its context window.

**Layer 2: Deterministic guardrails and test-driven development**

<img src="media/741edeafc9af278b.jpg" alt="" width="688" style="max-width:50%">

Layer 1 gave your loop a map, a memory, and skills. Now the agent writes code, runs the build tool, sees zero syntax errors, and stops the loop. Task complete, right? Not quite.

Executing without syntax errors does not mean the code does what you want. Left to its own devices, a raw loop suffers from author bias. If the model that generated the code also decides what counts as good enough, it will declare victory at the first green build.

Layer 2 wraps the loop in fast, deterministic guardrails:

- **A sandboxed execution environment** so a runaway command cannot touch production.

- **Static analysis tools** (linters, type-checkers, SAST, SCA, and structural tests) that enforce your architecture.

- **Automated test suites** that verify the code actually works.

All of those guardrails come together with spec and test-driven development (SDD and TDD). When the loop runs against a real test suite, a failing test does not end the run. It feeds the error right back into the loop so the agent can fix its own mistake. When the agent hits a blind spot, you don’t just tweak the prompt. You update its skills and lock in a regression test so that mistake doesn’t happen again.

**Layer 3: Semantic and multimodal review**

<img src="media/243a344a72658e53.jpg" alt="" width="1024" style="max-width:50%">

Now your code compiles, respects module boundaries, and passes every unit test in Layer 2. Are you ready to merge? Not quite.

Code can pass 100% of your unit tests and still be wrong. Maybe it introduced subtle tech debt that no linter catches. Maybe it is a frontend change where the DOM elements exist so the test passes, but the actual button renders fifty pixels off-screen.

Deterministic tests only catch what you thought to write an assert statement for. Layer 3 adds semantic and multimodal review by decoupling generation and critique. Here’s how:

- **Independent reviewer agent:** Instead of the coding agent grading its own homework, the harness spins up an independent reviewer agent to review the diff against your engineering standards. For example, you could prompt Gemini in a fresh, unbiased context window.

- **Multimodal UI inspection:** Because Gemini is natively multimodal, the loop can spin up the app in a headless browser, capture screenshots or video of the UI, and inspect how the feature actually looks and behaves before a human engineer gives final sign-off.

If that review flags an issue, those diagnostics feed right back into the loop for another pass.

**Layer 4: Evaluate and score the harness itself**

<img src="media/b62fb4c444de71c4.jpg" alt="" width="1024" style="max-width:50%">

With Layers 1, 2, and 3, you have a complete runtime engine for executing a single task. Layer 4 acts as the diagnostic test bench in the garage.

Let’s say you tweak your `AGENTS.md` file, add a new MCP tool, or upgrade models. You test a specific task and notice a clear improvement. How do you know your agent didn’t silently regress on ten other tasks?

Layer 4 evaluates and scores the harness at two levels:

1. **Macro end-to-end benchmarks:** Suites like Terminal-Bench or DeepSWE hand the agent dozens of real containerized repositories and score how many tasks it solves end-to-end.

1. **Fast behavioral evaluations:** A macro benchmark score does not tell you why something regressed. You also run fast, `pytest`-style checks on the session trace (the exact sequence of tool calls the agent made). Did it ask a clarifying question on an ambiguous prompt? Did it actually call the test runner before finishing?

Without Layer 4, iterating on your harness is guesswork. With it, you can systematically score every change and prove your loop is getting better.

**The complete engine: Building your own agent loop**

A decent model with a great harness consistently beats a great model with a bad harness.

When you combine how agents learn through context and skills, how you guard them with deterministic tests, how you review their work, and how you score the harness over time, you stop chasing the perfect single prompt and start loop engineering.

**Is your team using agents in production now? Which of these four layers has been the hardest to get right in production? Drop it in the replies.**
