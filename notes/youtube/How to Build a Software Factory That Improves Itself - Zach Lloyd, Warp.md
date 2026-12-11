---
title: "How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=nKjPBAw_N_0
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: allowed model (not runtime-verified)
transcript: auto-generated, en
tags: [software-factories, agentic-development, ai-engineering, warp, evals, self-improvement]
---

# How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp

## TL;DR
Zach Lloyd (founder and CEO of Warp) argues that engineering organizations should move beyond local, interactively prompted coding agents to cloud-based, sandboxed "software factories" treated as open, adaptable infrastructure defined in code. By centralizing agent runs and traces, teams can run automated "LLM as a judge" scorers (online evals) to detect recurring failure modes and feed them into a self-improvement loop that opens PRs to update the factory's own code definition. Teams can also replay past internal tasks to build custom cost-vs-quality benchmarks rather than relying on public benchmarks. This approach targets engineering teams (roughly 10+ engineers) seeking governed, cost-effective, and continuously improving automated software delivery.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Local interactive coding agents create security, governance, and cost-control bottlenecks. | A compromised local agent can access anything the signed-in laptop user can, and engineers configure un-audited local MCPs/skills individually. (*speaker claim*) | [02:08](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=128s) |
| Moving agents to cloud sandboxes ("cloud software factories") solves local security and governance issues while enabling full-lifecycle automation. | Agents handle triage, spec collaboration, implementation, and computer-use verification under centralized rules. (*speaker claim*) | [02:53](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=173s) |
| Defining a software factory in version-controlled code allows testing factory variants and lets coding agents update the factory itself. | Warp Factories stores agent definitions, prompts, MCPs, workflows, skills, benchmarks, and webhooks in a code repo. (*speaker claim / demonstrated in narration*) | [04:45](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=285s) |
| Online evals ("scores") and a self-improvement loop can automatically detect and fix recurring agent failure modes. | Narrated demo shows a scorer flagging redundant tests and an agent proposing a factory-definition PR after seeing a failure 37 times. (*demonstrated in narration*) | [12:09](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=729s) |
| Custom benchmarks built from past internal tasks outperform public benchmarks for model routing. | Narrated demo compares two models on internal tasks: one at 93% correctness for $2 vs. another at 95% correctness for 3x the cost. (*demonstrated in narration*) | [16:10](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=970s) |
| Spec-driven development and computer-use verification reduce the code review bottleneck from high PR volume. | Agents verify changes against specs and produce user-perspective evidence that the feature works. (*speaker claim*) | [18:14](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1094s) |
| Software factories are overkill for solo developers and best suited for teams of ~10 or more engineers. | Solo developers are better served by a local subscription tool; larger teams benefit from shared governance and measurement. (*speaker claim*) | [21:36](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1296s) |

## Section Breakdown

### [00:12] Context: From Interactive Prompting to Cloud Software Factories
- **What is said:** Zach Lloyd introduces himself (former Google Docs engineering lead, now Warp founder/CEO) and contrasts today's dominant mode—engineers interactively prompting local agents like Claude Code (auto-captioned "Cloud Code") or Codex—with automated development via cloud software factories.
- **Why:** Local interactive agents bottleneck on human attention, make spend hard to control, cannot be centrally audited, and expose whatever the user is signed into on their laptop if compromised. Sandboxing agents in the cloud addresses security and governance while enabling human-agent loops across triage, specs, implementation, and computer-use verification.
- **Trade-offs / alternatives:** Local interactive agents (e.g., individual subscriptions) remain simpler and more appropriate for solo developers; cloud factories add infrastructure overhead.

### [04:02] Infrastructure Principles: Open, Adaptable, Defined in Code, and Sovereign
- **What is said:** Warp views software factories as an infrastructure stack rather than a standalone product or "AI teammate." Factories should be open (any model, any harness), adaptable to existing infrastructure, and strictly defined in version-controlled code (workflows, skills, MCPs, execution environments). Enterprises also increasingly want AI sovereignty: owning input/output data, running on their own compute/inference, and preserving model/harness optionality.
- **Why:** Top models and agent harnesses change rapidly; avoiding lock-in and keeping factory definitions in git lets teams version, test, and have agents update the factory itself.
- **Trade-offs / alternatives:** Buying a closed, opinionated AI teammate product instead of an open infrastructure stack (contrasted, though specific competing products are not named).

### [06:01] Measurement-First Engineering and the Rise of "Factory Engineering"
- **What is said:** Rather than trusting social media hype or public benchmarks (e.g., SWE-bench, auto-captioned "sweet bench", or Terminal-Bench), teams should evaluate agents on their own data and feed scores back into the factory. Engineering splits into two roles: *product engineering* (building features/fixing bugs through the factory) and *factory engineering* (improving skills, context, and model mix to make the factory itself better).
- **Why:** Public benchmarks do not reflect an organization's actual codebase or workflows.
- **Trade-offs / alternatives:** Not discussed.

### [08:09] Demo: Centralized Visibility, Tool Integration, and Factory-as-Code
- **What is said:** Lloyd walks through Warp's internal Warp Factories dashboard, showing team-wide agent activity, DORA/cycle-time metrics, automation rates, spend, and full agent conversation traces/artifacts. Product engineers trigger work from existing tools (Slack, Linear/Jira, GitHub PR comments) while everything logs centrally. Behind the orchestrator workflow (triage → spec → implementation → code review) sits a git repo holding all agent definitions, prompts, MCPs, skills, webhooks, and benchmarks.
- **Why:** Engineers should not have to leave their existing tools, yet the organization needs a single place to observe, audit, and store raw agent traces for improvement.
- **Trade-offs / alternatives:** Not discussed.

### [12:09] Demo: Online Evals ("Scores") and the Self-Improvement Loop
- **What is said:** Scorer agents use LLM-as-a-judge to evaluate live runs for specific failure modes (e.g., writing redundant tests). A self-improvement loop aggregates failures, spots patterns, and generates PRs against the factory-definition repo—such as a change proposed after observing a specific failure 37 times.
- **Why:** Manual human grading of every agent run does not scale; automated scoring closes the loop so the factory continuously fixes its own recurring mistakes.
- **Trade-offs / alternatives:** Human grading is mentioned as a valid alternative to LLM-as-a-judge (especially for correctness), though not yet implemented in Warp's chart.

### [14:46] Demo: Custom Benchmarks and Model Routing
- **What is said:** Teams can curate past real tasks into benchmark suites (e.g., front-end tasks) and replay them across different models to plot cost vs. correctness trade-offs. In the narrated example, one model achieved 93% correctness at $2 while another achieved 95% at 3x the cost, informing a tailored model-routing strategy.
- **Why:** Enables data-driven model selection and cost optimization tailored to the company's actual stack.
- **Trade-offs / alternatives:** Relying on public benchmarks (argued to be unreliable for internal workflows).

### [17:15] Architecture Summary and Audience Q&A
- **What is said:** Lloyd summarizes the stack layers (code definition, data layer, sandboxes, flexible inference, self-improvement/scoring, orchestration, existing-tool entry points) and answers four audience questions:
  1. *Verification at scale ([18:06](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1086s)):* Use spec-driven development and computer-use verification to produce user-facing proof and ease PR review pileups.
  2. *Budgeting verification costs ([18:50](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1130s)):* Track cost per PR and percentage spent on scoring/benchmarking, then extrapolate project budgets.
  3. *Benchmark data curation ([19:40](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1180s)):* Start by hand-picking representative small/medium/hard tasks, or let the factory mine past sessions stored in code.
  4. *Correctness evaluation & availability ([20:47](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1247s)):* Currently uses LLM-as-a-judge via defined scorers (human grading is a planned/sensible complement). Warp Factories is not open source; it targets teams (especially 10+ engineers) rather than solo developers.
- **Why:** Addresses practical adoption hurdles—PR bottlenecks, cost predictability, benchmark setup, and team-size fit.
- **Trade-offs / alternatives:** Human grading vs. LLM-as-a-judge; solo subscriptions vs. team factory infrastructure.

## Concepts and Terminology
- **Cloud Software Factory:** A sandboxed, cloud-based human-and-agent loop covering triage, spec writing, implementation, and verification, governed by centralized rules.
- **Factory Engineering:** The practice of maintaining and improving the software-building system itself (skills, context, prompts, model mix, evals), distinct from *product engineering*.
- **AI Sovereignty:** Organizational ownership of all input/output data, compute, inference, and model/harness choices.
- **Scores (Online Evals):** Automated LLM-as-a-judge evaluators that inspect live agent runs for specific quality criteria or failure modes.
- **Self-Improvement Loop:** An automated workflow that aggregates scorer failures, identifies patterns, and opens PRs to update the factory's code definition.
- **Computer-Use Verification:** Having agents test and verify implemented changes from an end-user perspective to produce evidence for reviewers.

## Tools, Resources, References
- **Warp / Warp Factories / Warp Terminal:** Company, cloud software factory platform (closed source), and open-source agentic terminal (~65k GitHub stars, ~1M active developers per speaker).
- **Coding agents & models referenced (some likely mis-transcribed):** Claude Code (auto-captioned "Cloud Code"), Codex, Grok, and two models in the benchmark demo (auto-captioned "GLM 53 flash" and "GPT 56 saw").
- **Public benchmarks mentioned:** SWE-bench (auto-captioned "sweet bench"), Terminal-Bench.
- **Integrations mentioned:** Slack, Linear, Jira, GitHub PRs, MCPs (Model Context Protocol), DORA metrics.

## Action Items
- Define agent workflows, prompts, skills, MCPs, and benchmarks in a version-controlled repository rather than ad-hoc local laptop setups.
- Centralize agent execution in cloud sandboxes and log all runs/traces so they can be audited and mined.
- Add automated LLM-as-a-judge scorers for common failure modes (e.g., redundant tests) and connect them to a PR-generating improvement loop.
- Curate a small, representative set of real past tasks (small/medium/hard) to benchmark models on cost vs. correctness for your own stack.
- Pair spec-driven development with computer-use verification to prevent PR review bottlenecks as agent output scales.

## Open Questions and Caveats
- **Likely auto-caption mis-transcriptions:** "Cloud Code" (likely *Claude Code*), "it warps" (*at Warp*), "pie" (*Pi* or similar), "sweet bench" (*SWE-bench*), "read match more positive skills" (unclear skill-reading phrasing), "GLM 53 flash" / "GPT 56 saw" (exact model names unclear), and "cloud code sub" (*Claude Code subscription*).
- **Unverified claims:** Warp Terminal star/user counts (~65k stars, ~1M active developers), the 37-failure self-improvement example, and the 93% vs. 95% benchmark figures are speaker-reported/narrated without independent verification.
- **Visuals omitted:** Dashboard layouts, DORA charts, workflow graphs, and exact benchmark plots were shown on screen and are only known through the speaker's narration.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Local agent security risk ([02:28](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=148s)): *"take over whatever the user who's signed in on the their laptop is"* — matches the security rationale for cloud sandboxing.
  2. Self-improvement PR loop ([14:07](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=847s)): *"I saw this fail 37 times"* and *"fix this with a PR to the factory definition"* — matches the narrated demo.
  3. Target audience and licensing ([21:23](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1283s), [21:50](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1310s)): *"So it is is not open source"* and *"team of like maybe 10 or more engineers"* — matches the Q&A summary.
- Not covered: visuals, slides, speaker identity.
