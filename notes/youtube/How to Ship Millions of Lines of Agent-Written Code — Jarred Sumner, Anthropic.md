---
title: "How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=TvsF67C2F54
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: gemini-4-hydrogen (not runtime-verified)
transcript: auto-generated, en
tags: [bun, claude-code, aot-compiler, ai-agents, software-engineering, testing, fuzzing]
---

# How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic

## TL;DR
Jarred Sumner (creator of Bun, now at Anthropic) explains how he built and shipped an ahead-of-time (AOT) compiler for Bun—a multi-million-line agent-written codebase—to make Claude Code faster and use significantly less memory without rewriting it in Rust. The central thesis is that shipping large agent-written projects is constrained primarily by how you verify correctness: relying on pre-existing test suites (Bun, WebKit, Test262, Claude Code), differential testing, and fuzzing rather than agent-authored tests. Across five full rewrites in a little over a month, he found that rewriting unshipped agent code is often easier than refactoring it, long-lived sub-agents outperform heavy workflows once the initial code batch exists, and human engineers must actively push models past conservative assumptions with leading questions and hourly metric scorecards.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Bun's AOT compiler reduces Claude Code memory usage by ~4x and speeds startup by ~2x | *Speaker claim* — internal dogfooding of Claude Code compiled with Bun AOT | [05:23](https://www.youtube.com/watch?v=TvsF67C2F54&t=323s) |
| Single-threaded TypeScript compiled with Bun AOT is faster than the single-threaded TypeScript 7 Go port | *Speaker claim* — benchmark comparison cited by speaker | [05:51](https://www.youtube.com/watch?v=TvsF67C2F54&t=351s) |
| Pre-existing test suites prevent agents from gaming verification | *Speaker claim* — running Bun's test suite, WebKit tests, Test262, and Claude Code's tests against AOT mode | [07:05](https://www.youtube.com/watch?v=TvsF67C2F54&t=425s) |
| Differential testing across JIT, AOT, and untyped AOT catches compiler bugs when combined with fuzzing | *Speaker claim* — extending V8's fuzzer ("V8 Zilly", likely Fuzzilli) to also test TypeScript types | [08:19](https://www.youtube.com/watch?v=TvsF67C2F54&t=499s) |
| Rewriting the AOT compiler five times produced clean code and under-20s build times on the fifth attempt | *Speaker claim* — v1 hit 1 GB memory, v2 produced "slop", v4 took 50s to compile Claude Code, v5 built in <20s | [14:19](https://www.youtube.com/watch?v=TvsF67C2F54&t=859s) |
| Bun AOT generally outperforms JIT, except when code relies heavily on `eval` or `new Function` | *Speaker claim* — UglifyJS benchmark falls back to the interpreter and is slower than JIT | [18:07](https://www.youtube.com/watch?v=TvsF67C2F54&t=1087s) |
| Bun AOT outperforms JavaScriptCore's JIT and Node.js (V8 JIT) on most JetStream 3 benchmarks | *Speaker claim* — JetStream 3 benchmark results | [20:23](https://www.youtube.com/watch?v=TvsF67C2F54&t=1223s) |

## Section Breakdown

### [00:12] Introduction and Why an AOT Compiler for Bun
- Jarred Sumner introduces the project: a several-million-line PR adding an ahead-of-time (AOT) compiler to Bun, the JavaScript runtime powering Claude Code.
- **Why** this approach was chosen and the problem it solves: Typical JavaScript applications spend roughly half their CPU time compiling code on demand via a JIT, which hurts memory and CPU usage (e.g., on the Claude Code iOS app where every session compiles code). An AOT compiler shifts compilation ahead of runtime.
- **Trade-offs / alternatives:** Rewriting Claude Code in Rust or Go was considered, especially since the Bun team had previously rewritten Bun from Zig to Rust. However, Bun's tests were in TypeScript (language-independent of Zig/Rust), whereas Claude Code's tests are also in TypeScript—porting the tests would mean you could no longer trust them. Making JavaScript faster via AOT avoided rewriting Claude Code or its test suite.

### [05:14] Type Predictions, Verification Strategy, and Batch Execution
- The AOT compiler treats TypeScript types as predictions rather than guaranteed truth, since TypeScript types can be inaccurate.
- Early AOT results yielded ~4x less memory and ~2x faster startup, with threads for AOT planned in a separate PR.
- **Why** this approach was chosen and the problem it solves: Compilers are well-suited to LLMs because verification is objective—you can run existing suites (Bun, WebKit, Test262, Claude Code) and compare JIT vs. AOT vs. untyped execution, then fuzz edge cases with Claude-generated code generators. During large initial code-writing batches, running only a single build after writing avoids wasting time waiting on repeated build errors.
- **Trade-offs / alternatives:** Two deliberate breaking changes were introduced (notably banning `Object.prototype` property assignment to prevent prototype pollution, which also improves performance), causing a small set of expected test failures. Alternatives to pre-existing tests (relying solely on newly agent-written tests) were rejected as untrustworthy.

### [10:14] Five Rewrites: From "Slop" and Slow Builds to <20s Compilation
- Sumner walks through five rewrites over a little over a month:
  - **v1:** Reused as much of JavaScriptCore's existing code as possible, capping quality and leaving Claude Code at ~1 GB memory.
  - **v2:** Added a TypeScript type checker (`bun check`) into Bun; startup became 2x faster and memory dropped ~3x, but the generated code was "slop" (e.g., assuming any object accessing `.archive` might be `Bun.archive`).
  - **v3:** Launched ~140 agents in parallel to write all the code at once and get Claude Code running, avoiding excessive planning (noting Claude tends to generate ~1,500 unreadable Markdown design docs if left unchecked).
  - **v4:** Code quality was good, but build time was ~50 seconds for Claude Code (single-digit seconds for smaller projects), unacceptable for JS developers expecting instant feedback.
  - **v5:** Rewritten to shrink from ~900,000 lines and bring build time under 20 seconds; scheduled to ship.
- **Why** this approach was chosen and the problem it solves: Each rewrite addressed a structural ceiling (memory, code quality/slop, or compile latency) that was faster to fix via a clean rewrite than incremental refactoring.
- **Trade-offs / alternatives:** Refactoring in place vs. rewriting; Sumner notes it is easier for large unshipped projects to rewrite than refactor, though he cautions that Claude sometimes mis-sizes ideas and talks itself out of promising changes.

### [15:22] Long-Lived Sub-Agents, Compiler Mechanics, and Metric Scorecards
- With newer models, Sumner shifted from structured Claude Code workflows to long-lived sub-agents (after the initial parallel code-generation burst) so agents retain codebase context in their context window.
- When the compiler proves types are monomorphic, property lookups compile to direct field accesses; otherwise, it falls back to runtime checks with limited inline caching.
- To track a multi-million-line project, an automated hourly scorecard posted metrics to Slack comparing the current build against the previous version (or JIT).
- **Why** this approach was chosen and the problem it solves: Long-lived sub-agents reduce wasted context re-reading, and hourly scorecards prevent silent regressions when many changes land concurrently.
- **Trade-offs / alternatives:** Structured workflows vs. long-lived sub-agents; not discussed in detail beyond context retention efficiency.

### [17:19] Fuzzing, Benchmark Caveats, Security, and Steering Agents
- Testing relies on pre-existing suites plus an extended fuzzer ("V8 Zilly", likely Fuzzilli) adapted for TypeScript types, while verifying that tests actually catch real bugs.
- AOT beats JIT on most workloads except heavy `eval`/`new Function` code like UglifyJS (which falls back to the interpreter), and bans `Object.prototype` mutation to block prototype pollution.
- Day-to-day steering consisted mostly of sending "continue", leading questions ("why are we doing this?", "what's taking so long?"), and nudging Claude to aim for 10% gains rather than 0.1% tweaks.
- **Why** this approach was chosen and the problem it solves: Models underestimate what they can achieve and invent arbitrary constraints; leading questions break self-imposed rules and push performance further.
- **Trade-offs / alternatives:** Not discussed.

### [20:23] JetStream 3 Results, Dogfooding, and Core Takeaways
- On JetStream 3, Bun AOT outperforms both JavaScriptCore's JIT and Node.js (V8 JIT) on most benchmarks.
- The team dogfooded continuously: using Claude Code compiled with Bun AOT to build Bun AOT itself.
- Final takeaways: testability and active re-measurement are essential to prevent regressions, rewriting beats refactoring for unshipped large codebases, and ambitious prompting is required. Viewers can try it via `bun upgrade --canary` and `bun compile`.
- **Why** this approach was chosen and the problem it solves: Self-hosting (dogfooding) surfaces real-world memory, speed, and correctness issues immediately.
- **Trade-offs / alternatives:** Not discussed.

## Concepts and Terminology
- **Ahead-of-Time (AOT) Compiler:** Compiles JavaScript/TypeScript into native/lower-level code before execution, avoiding runtime JIT compilation overhead.
- **Monomorphic Field Access:** Optimization where the compiler proves an object's type/shape is consistent and compiles property access to a direct field offset lookup.
- **Prototype Pollution:** A JavaScript vulnerability where attackers assign properties onto `Object.prototype`; Bun AOT bans this for both security and performance.
- **Differential Testing:** Running the same program under JIT, AOT, and untyped AOT modes and verifying identical behavior.

## Tools, Resources, References
- **Bun** (`bun upgrade --canary`, `bun compile`, `bun check`)
- **Claude Code** (Anthropic's coding agent, powered by Bun)
- **JavaScriptCore / WebKit** (underlying JS engine used by Bun)
- **Test262** (ECMAScript conformance test suite)
- **JetStream 3** (JavaScript benchmark suite)
- **UglifyJS** (JavaScript parser/minifier benchmark case)
- **TypeScript 7 Go port** (referenced for single-threaded comparison)
- **Fuzzer:** Spoken as "V8 Zilly" in auto-captions (likely **Fuzzilli**)

## Action Items
- Anchor large agent-written projects on pre-existing, independent test suites and differential/fuzz testing rather than agent-authored tests alone.
- Use parallel agents for initial bulk scaffolding, then switch to long-lived sub-agents that retain architectural context.
- Set up automated periodic metric scorecards (e.g., hourly Slack reports) to catch regressions early.
- Challenge agent assumptions with leading questions when models rationalize slow builds or settle for tiny incremental gains.
- Test Bun's AOT compiler via `bun upgrade --canary` and `bun compile`.

## Open Questions and Caveats
- **Auto-caption transcription errors:** Auto-generated captions repeatedly transcribe "Claude" / "Claude Code" as "Cloud" / "Cloud code" (and once as "Cloudflare Codes tests" at [07:38](https://www.youtube.com/watch?v=TvsF67C2F54&t=458s)), "Jarred" as "Jared", and likely transcribe **Fuzzilli** as "V8 Zilly" ([17:36](https://www.youtube.com/watch?v=TvsF67C2F54&t=1056s)).
- **Unverified claims:** Benchmark numbers (~4x less memory, ~2x faster startup, <20s build time, JetStream 3 and TypeScript 7 Go port comparisons) are speaker claims without visual slide data in the transcript.
- **Unresolved scope:** Multi-threading for Bun AOT is mentioned as a separate pending PR rather than shipped in the described release.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. [05:23](https://www.youtube.com/watch?v=TvsF67C2F54&t=323s): "it uses about 4x less memory. ... it starts about two times faster."
  2. [14:19](https://www.youtube.com/watch?v=TvsF67C2F54&t=859s): "And the code was good. And the build time was under 20 seconds."
  3. [21:31](https://www.youtube.com/watch?v=TvsF67C2F54&t=1291s): "it's easier for large projects like this that haven't shipped yet to rewrite"
- Not covered: visuals, slides, speaker identity.
