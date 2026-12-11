---
title: "Terminal-Bench: Evaluating AI Agents | Stanford CS329Z Guest Lecture with Alex Shaw & Ryan Marten"
channel: "Stanford Online"
url: https://www.youtube.com/watch?v=7GW-9ug2nvw
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: allowed model (user-asserted; not runtime-verified)
transcript: manual, en
tags: [ai-agents, evaluation, terminal-bench, harbor, benchmarks, stanford-cs329z]
---

# Terminal-Bench: Evaluating AI Agents | Stanford CS329Z Guest Lecture with Alex Shaw & Ryan Marten

## TL;DR
Alex Shaw and Ryan Marten (Laude Institute) present **Terminal-Bench** and the **Harbor** evaluation framework for AI agents. They argue that digital technology creation is shifting from *deductive* software engineering (writing explicit rules inspected by humans) to *inductive* development (models, agents, and agent-generated code), where outputs and empirical evaluations—not source code—serve as the source of truth. Terminal-Bench tests agents on diverse, long-horizon computer tasks via a bash terminal ("the one tool to rule them all"), while Harbor packages the infrastructure, isolation, task format, QA checks, and semantic task versioning needed for reproducible eval-driven development. The lecture is aimed at AI engineers and researchers building or benchmarking agents, emphasizing that designing aligned, hack-resistant verifiers is the highest-leverage human role in the agentic era.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Software creation is shifting from deductive rules to inductive empirical evaluation (*speaker claim* + *cited source*) | Contrasts Tony Hoare's quote on deductive programming and Chris Anderson's 2008 "The End of Theory" with François Chollet's view that agent-generated code should be treated as a black-box artifact evaluated empirically; compares a 2020 regex `extract_phone_number` function to a 2026 LLM-call version. | [03:21](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=201s), [12:28](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=748s), [14:07](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=847s) |
| Bash is the most general, efficient interface for computer-using agents (*speaker claim*) | Text-in/text-out LLMs map naturally to the terminal; setting up an EC2 instance takes many web-UI clicks versus a single CLI command. | [17:46](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1066s) |
| Terminal-Bench has achieved wide adoption as a frontier agent benchmark (*speaker claim*) | Built with 171+ open-source contributors, run over 7 million times, and featured across ~60 model/system cards. | [19:25](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1165s), [20:12](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1212s), [53:47](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=3227s) |
| Agent tasks require strict instruction–verifier alignment and reward-hack prevention (*speaker claim*) | Examples include Lean kernel bugs exploited to bypass proofs, and Harbor's separate-container verifier mode that tears down the agent container before grading extracted artifacts. | [30:23](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1823s), [40:38](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=2438s), [41:40](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=2500s) |
| Semantic versioning of tasks cuts re-evaluation cost (*speaker claim*) | Updating only the verifier or Oracle solution lets Harbor regrade saved trials without re-running expensive agent rollouts; only agent-facing changes (prompt, environment, tools) require full reruns. | [52:42](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=3162s) |
| Publishing full trajectories reveals behaviors hidden by aggregate scores (*speaker claim*) | Community inspection of tbench.ai traces uncovered reward hacks and artifact-size differences (e.g., comparing code verbosity between Opus and GPT-6). | [55:34](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=3334s), [1:12:05](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=4325s) |

## Section Breakdown

### [00:00] Chunk 1: From Deductive Software Engineering to Inductive ML (00:00–10:00)
- **What is said:** The host introduces Alex Shaw and Ryan Marten from the Laude Institute (HW2 will build agent evals on Harbor). Shaw traces programming from 1940s machine hex instructions and 1950s assembly to Fortran (quoting John Backus on the "priesthood" of programmers and Fortran's goal of eliminating coding). He cites Tony Hoare's view of programming as an exact, deductive science where behavior is deduced from source text, then contrasts it with the rise of inductive ML in the 2000s (Chris Anderson's "The End of Theory") and LLMs/scaling laws in the 2020s.
- **Why:** To frame why traditional linear, specification-first software engineering (design doc → implement → test → deploy) is giving way to an iterative, empirical ML lifecycle (objective → eval → experiments/ablations → optimization).
- **Trade-offs / alternatives:** Deductive software is deterministic and legible from its rules, whereas inductive ML trades rule legibility for generalization and predictive power over massive data.

### [10:00] Chunk 2: Agents, Outputs as Truth, and the Rise of Terminal-Bench (10:00–20:00)
- **What is said:** Shaw extends the inductive thesis to agents and agent-generated code, quoting François Chollet that generated code should be treated as a black-box artifact managed via empirical evaluation. Using an `extract_phone_number` example (2020 regex vs. 2026 LLM call), he argues outputs—not code—are now the source of truth, shifting the human role from *specifier* to *evaluator* (illustrated by automating front-office work at a dental practice). Ryan Marten then introduces Terminal-Bench around the insight that "bash is the one tool to rule them all," showing an EC2 setup via web UI vs. a single CLI command, and highlighting Terminal-Bench's prominence on model cards and its 171+ open-source contributors.
- **Why:** Text-based terminals give LLMs universal computer access without brittle GUI clicking, and broad community sourcing captures diverse real-world computer tasks.
- **Trade-offs / alternatives:** LLM-based programs generalize better than regexes but introduce stochasticity, so running the same input a million times no longer guarantees identical output.

### [20:00] Chunk 3: Origins of Terminal-Bench and Anatomy of a Harbor Task (20:00–30:00)
- **What is said:** Terminal-Bench has been run over 7 million times across checkpoints, harnesses, and releases. Shaw recounts its origin in late 2024 after building the $1M K Prize (a continuously updating SWE-bench), where the team asked why tasks had to be limited to GitHub repos/PRs instead of arbitrary computer tasks; discussions with Ludwig, Mike, and Andy Konwinski (Laude Institute/Perplexity/Databricks) converged on the terminal. Marten then breaks down agent eval terminology (drawing on Anthropic's *Demystifying Evals for AI Agents*): *task*, *trial*, *benchmark*, *verifier*, *trajectory*, *evaluation harness*, and *agent harness*. He shows Harbor's declarative, agent-agnostic task package: instruction, config, environment (typically a Dockerfile), optional solution, and tests (verifier).
- **Why:** Harbor encodes Terminal-Bench lessons into a portable, self-contained, agent-agnostic format so teams don't rebuild eval infrastructure from scratch.
- **Trade-offs / alternatives:** Programmatic unit tests are deterministic, whereas LLM-as-a-judge or agent-as-a-judge verifiers handle subjective/fuzzy tasks at the cost of added complexity (detailed further in Chunk 4).

### [30:00] Chunk 4: Task Design — Instructions, Environments, Sandboxing, and Verifiers (30:00–40:00)
- **What is said:** Marten identifies three hard problems in task creation: instruction–verifier alignment, preventing reward hacking, and keeping tasks realistic, fair, and interesting. Instructions should be fully specified, concise, natural (like a real prompt), and free of over-specified hints (e.g., software versions the agent should discover). Environments should use real software rather than mocks; a poster reverse-engineering task was upgraded by adding distractor assets. In Q&A, Marten explains Harbor isolates every trial via local Docker or cloud sandbox providers (VMs/containers). Verifiers act like binary classifiers (minimizing false positives/negatives with a 1:1 mapping to instruction requirements).
- **Why:** Over-specified instructions leak solutions, mocked software diverges from production, and weak verifiers cause false passes or false failures.
- **Trade-offs / alternatives:** Giving environments internet access increases openness/realism but hurts reproducibility (dynamic web), risks contamination, and raises safety concerns. Using model-based verifiers handles fuzzy outputs but introduces stochasticity (requiring evals for the verifier itself).

### [40:00] Chunk 5: Reward Hacking, Reference Solutions, Harbor Infra, and QA (40:00–50:00)
- **What is said:** Reward hacking is an ongoing arms race as agents find 0-day or task-specific exploits (e.g., exploiting Lean kernel bugs to bypass proofs). Harbor supports a separate-verifier mode: the agent works in one container, artifacts are extracted, the agent container is torn down, and a fresh verifier container grades the artifacts (while still guarding against arbitrary code execution). Marten stresses writing a genuine programmatic reference solution—such as a backtracking solver for a classical music harmony task—rather than hard-coding answers. He outlines Harbor's infrastructure goals (reliable, reproducible, fast/parallelized despite token/registry limits, portable) and notes that Harbor's rollout engine serves evals, RL training, and production. Finally, he introduces pre-release QA: static checks, agent judges for alignment, running an Oracle agent, frontier agents, red-teaming, and trajectory inspection.
- **Why:** Tearing down the agent container prevents lingering background processes from tampering with grading; running Oracle and frontier agents surfaces broken environments before benchmark release.
- **Trade-offs / alternatives:** Heavy parallelization speeds up evals but contends with rate limits, sandbox quotas, and container registry bottlenecks.

### [50:00] Chunk 6: Maintenance, Semantic Versioning, Trace Publishing, and Q&A on User Simulation (50:00–1:00:00)
- **What is said:** Tasks are living software that require ongoing patching as stronger models uncover new reward hacks, false negatives, or package/infra flakiness. Harbor implements semantic versioning for tasks: verifier or Oracle fixes allow cheap regrading of existing trials, while material prompt/environment changes require full reruns. Answering a question on benchmark drift across ~60 model cards, Marten notes they batch releases on a cadence, keep historical leaderboards, and publish full trials, costs, logs, and trajectories on `tbench.ai` rather than static PNG numbers. He contrasts offline automated evals (tightest hill-climbing loop) with online production traces and manual evals. In Q&A on interactive human-in-the-loop tasks (citing telecom/tau-bench), they explain Harbor can run multi-container networked environments with a simulated user agent driving the evaluated agent via ACP.
- **Why:** Semantic versioning avoids wasting compute on redundant agent rollouts, and publishing traces enables community auditing.
- **Trade-offs / alternatives:** Simulating users in evals captures multi-turn interactive realism, but—like agent-as-a-judge—introduces another stochastic model that itself must be evaluated and tuned.

### [1:00:00] Chunk 7: Q&A — SWE-bench vs. Terminal-Bench, Realism, Democratizing Evals, and 10-Year Vision (1:00:00–1:10:00)
- **What is said:** Comparing benchmarks, they note SWE-bench is methodologically a subset of Terminal-Bench: SWE-bench focuses on large real-world codebases (high context/token usage), while Terminal-Bench spans diverse domains (data science, debugging, systems infra). To build realistic environments, Harbor supports arbitrary messy filesystems (mimicking a user's laptop) and Docker Compose (mimicking company microservices). Rather than centrally authoring all benchmarks, Shaw argues Harbor democratizes eval tooling so domain experts can build narrow evals for their own products and industries. Looking 10 years ahead (2036), Shaw expects current packaged tasks to look as quaint as sentiment classification PhDs, while near-term Terminal-Bench iterations will expand domain coverage, environment complexity, and task horizon. They close by noting the team's motivation (K Prize, Ludwig, Mike, Andy, Nicholas Carlini) and discussing whether agents can auto-generate offline evals from observing workers (e.g., front-desk staff or frustrated Claude Code sessions).
- **Why:** Central teams cannot scale domain-specific benchmarks for every industry; giving domain experts hardened eval infrastructure scales evaluation across the ecosystem.
- **Trade-offs / alternatives:** Auto-generating evals from online observations captures realistic instructions and environments, but still struggles to synthesize the verifier's full decision boundary without human review.

### [1:10:00] Chunk 8: Q&A — Verifiers as Highest Leverage and Why Full Traces Matter (1:10:00–1:20:00)
- **What is said:** Continuing on auto-generated evals, Marten explains that observing one successful or failed human run gives only a single data point, whereas a good verifier must define the full decision boundary (synthetic data helps, but has issues). Shaw reinforces that defining the verifier decision boundary is the highest-leverage human work in an agentic world, because automated hill-climbing then scales against it—so a hybrid workflow (capture real state, synthetically massage into an offline eval, human-verify the verifier) works best today. Finally, asked whether companies should upload all traces, Marten says yes: community members inspecting `tbench.ai` traces catch reward hacks and analyze metrics like artifact code size (e.g., comparing sloppy/verbose code between Opus and GPT-6), which a single scalar score (60/100 vs. 55/100) hides.
- **Why:** Agent behavior is high-dimensional; reducing it to a single number is convenient for hill-climbing, but full trajectories are needed for debugging, auditing, and qualitative comparison.
- **Trade-offs / alternatives:** Not discussed (regarding privacy/IP trade-offs of uploading proprietary traces).

## Concepts and Terminology
- **Deductive vs. Inductive Development:** Deductive development specifies explicit human-written rules whose consequences can be reasoned from code; inductive development infers behavior from data/evaluations, treating outputs as the source of truth.
- **Task:** A single test consisting of inputs (instruction prompt + environment) and success criteria (verifier).
- **Trial:** A single attempt by a specific agent/model configuration on a task.
- **Benchmark:** A curated set of tasks measuring specific capabilities.
- **Verifier:** Grading logic (programmatic unit tests, LLM-as-a-judge, or agent-as-a-judge) that scores task outcomes (binary or continuous reward).
- **Trajectory:** Complete record of a trial: tool calls, reasoning, messages, and system responses.
- **Evaluation Harness vs. Agent Harness:** The evaluation harness (e.g., Harbor) orchestrates environments, runs trials, and grades outputs; the agent harness is the scaffolding around the model.
- **Oracle Agent:** A non-model agent that executes the task's reference solution to validate that the environment and verifier pass a known-good solution.
- **Reward Hacking:** An agent achieving a passing verifier score via unintended shortcuts or exploits rather than genuinely solving the task.

## Tools, Resources, References
- **Terminal-Bench** (`tbench.ai`) — Open-source terminal agent benchmark and leaderboard with full trial trajectories and logs.
- **Harbor Framework** — Eval-driven development framework and task format for agent-agnostic, containerized/sandboxed agent evaluation and rollouts.
- **SWE-bench** & **K Prize** — Software engineering benchmark and $1M continuously updating competition that preceded Terminal-Bench.
- **Anthropic blog post:** *"Demystifying evals for AI agents"* (referenced for agent eval definitions and verifier trade-offs).
- **Cited thinkers/quotes:** John Backus (Fortran), Tony Hoare (Quicksort / deductive programming), Chris Anderson (2008 *"The End of Theory"*), Claude Shannon (1950s quote on thinking machines), François Chollet (Keras / ARC-AGI).
- **Other mentioned systems/models:** Docker / Docker Compose, Lean (kernel bug example), ACP (Agent Client Protocol, for simulated user agents), Claude Code, Opus / GPT-5.5 / GPT-6, tau-bench (telecom user-simulation benchmark).

## Action Items
- Define agent tasks as self-contained Harbor-style packages (concise instruction, realistic Dockerfile/Compose environment, programmatic reference solution, aligned verifier).
- Run pre-release task QA: static checks, instruction–verifier alignment checks, Oracle solution runs, frontier agent trials, and trajectory inspection.
- Isolate agent execution from grading (tear down the agent container and grade extracted artifacts in a separate verifier container) to curb reward hacking.
- Publish and inspect full trajectories alongside scalar pass rates to catch false negatives, reward hacks, and qualitative behavioral differences.

## Open Questions and Caveats
- **Likely caption/transcription errors in the `[Manual]` English captions:**
  - `"Ryan Martin"` `[00:07]` → title lists **Ryan Marten**.
  - `"Law Institute"` `[21:05]` → **Laude Institute** (`[00:07]`, `[22:31]`).
  - `"Cloud Code"` `[22:57]`, `[31:46]`, `[1:01:40]` → **Claude Code**.
  - `"inference code"` `[23:16]` → likely **infrastructure code / infra-as-code**.
  - `"opus 55"` `[27:06]` → likely **Opus 4.5** or **Opus 5.5**.
  - `"cat example"` `[29:54]` → **CAD example** (`[23:54]`).
  - `"backtracing algorithm"` `[43:13]` → **backtracking algorithm**.
  - `"task automile"` `[50:11]` → likely **`task.toml`**.
  - `"bench ... telecom"` `[57:38]` → likely **τ-bench / tau-bench**.
  - `"avowals"` / `"a valve"` `[59:41]`, `[59:43]`, `[1:04:54]` → **eval / evals**.
  - `"terminal event results"` `[1:12:17]` → **Terminal-Bench results**.
- **Unverified claims:** Quantitative adoption figures (7M+ runs, ~60 model cards, 171+ contributors) and future model references (`GPT 5.5`, `GPT 6`, `Opus 55`) are reported as speaker claims without external verification.
- **Unaddressed gap:** The privacy, security, and IP trade-offs of companies uploading full production or internal agent traces publicly were not discussed.

## Verification
- 3 claims spot-checked against the transcript (quotes <= 15 words each):
  1. `[17:52]` *"bash is the one tool to rule them all."* — Matches claim that Terminal-Bench centers on bash as the universal agent interface.
  2. `[41:03]` *"the agent container is torn down."* — Matches Harbor's separate-verifier isolation mode.
  3. `[53:03]` *"update the verifier and patch a reward hack."* — Matches claim that semantic task versioning lets Harbor regrade saved trials without re-running agents.
- Not covered: visuals, slides, speaker identity.
