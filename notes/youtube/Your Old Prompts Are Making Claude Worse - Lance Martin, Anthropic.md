---
title: "Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=ys6YQ2yfBpM
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-29
model: "allowed model (gemini-4-hydrogen or gemini-4-neon; not runtime-verified)"
transcript: auto-generated, en
tags: [claude, prompting, evals, hill-climbing, prompt-caching, agents, anthropic]
---

# Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic

## TL;DR
Lance Martin (Member of Technical Staff at Anthropic) argues that many AI applications underperform their cost–quality Pareto frontier because of legacy prompt debt, broken prompt caching, poorly designed evaluations, and fragile agent harnesses. Targeted at developers and teams building with frontier Claude models and the Claude API, the talk outlines five practical themes: auditing prompts to remove outdated anti-patterns, optimizing strict-prefix prompt caching, designing climbable evaluations, using automated hill climbing with train/test splits for quality and cost optimization, and decoupling agent harnesses from sandboxes for long-duration reliability. The main takeaway is that frontier models naturally verify and self-correct, so teams get the best results by removing unnecessary prompt scaffolding, investing upfront in clean evals, and pairing stronger models with lower effort levels.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Legacy prompting patterns ("think step-by-step", verification rituals, thoughtfulness boosters, scratchpads, contradictory rules) increase token cost and can hurt frontier model performance. (*speaker claim*) | Synthetic 50-ticket customer-support eval migrating from Opus 4.8 to Opus 5.5: injecting anti-patterns increased tokens/cost, and running `prompt audit` reduced cost and improved performance. | [01:32](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=92s), [03:54](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=234s) |
| Prompt caching is billed at ~1/10th base token rate, is much faster, and requires a strict prefix match (a single byte change invalidates it). (*speaker claim*) | Internal Anthropic eval harnesses audited by the Claude AI team showed up to 72% cost reduction with no meaningful performance change after fixing prompt-cache usage. | [05:52](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=352s), [07:45](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=465s) |
| Frontier Claude models can autonomously hill-climb on well-scoped text surfaces such as skills and prompts. (*speaker claim*) | On a documentation-grounded eval for the Claude API skill, baseline accuracy was 66% and improved significantly via an autonomous hill-climbing loop modifying the skill text. | [14:58](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=898s) |
| Stronger models at lower effort are often more token-efficient and cheaper than weaker models at higher effort. (*speaker claim*) | On the 50-ticket customer-support eval, hill climbing for cost reduction moved from Opus 4.8 high to Opus 5 low, then Sonnet 5 low (transcribed as "flying at 5 low") plus prompt tuning, achieving a ~90% cost reduction with improved performance. | [16:59](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1019s), [18:23](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1103s) |
| Model autonomous task durations have progressed from ~4 minutes (Opus 3) to 1–2 hours (2025) to 1–2+ days, requiring decoupled, recoverable, and secret-isolated harnesses. (*speaker claim*) | Architecture of Claude Managed Agents (transcribed as "Cloud Manage Agents"): append-only independent session log, recoverable sandboxes, and vault-stored secrets so Claude never sees raw API keys. | [19:25](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1165s), [20:24](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1224s) |

## Section Breakdown

### [00:00] Theme 1: Auditing Prompts for Legacy Debt (Chunk 1)
- **What is said:** Applications often sit inside rather than on the cost–quality Pareto frontier due to minor misconfigurations. Prompts accumulate debt like code: older techniques ("think step-by-step", verification rituals like "double-check your work", thoughtfulness boosters, explicit scratchpads) are unnecessary for frontier models, which naturally decide when to think and verify. Worse, contradictory rules—which older models ignored—now confuse stronger instruction-following frontier models. Anthropic provides `checkup prompt audit` (for Claude Code configs/skills) and `Claude API prompt audit` (for API-using codebases) to detect and remove these anti-patterns.
- **Why:** Solves unnecessary token bloat, higher latency/cost, and instruction-following confusion caused by legacy prompt scaffolding during model upgrades.
- **Trade-offs / alternatives:** Removing boosters is not a strict rule for all older/smaller models; in Q&A ([50:30](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=3030s)), the speaker notes the skill includes model-specific caveats (e.g., smaller models like Haiku may still benefit from some guidance, and the cutoff appears around Opus 4.5).

### [05:30] Theme 2: Optimizing the Prompt Cache (Chunk 1)
- **What is said:** Multi-turn agents repeat most of their context every turn. Prompt caching bills cached prefixes at roughly a tenth of base token cost and speeds up responses, but relies on a strict prefix match—any byte change invalidates the cache. Prompts should be ordered from most static to most dynamic: global system instructions and tools → project memory (transcribed as "Claude MDM memory", likely `CLAUDE.md`) → per-session state → per-turn messages. Developers can track cache hit rates in the Claude Console and run a diagnostic command in Claude Code to find cache-breaking patterns and effort/prompt issues.
- **Why:** Eliminates redundant token billing and latency in multi-turn agent loops without degrading model quality ("effectively free cost savings").
- **Trade-offs / alternatives:** Requires discipline in structuring prompt prefixes so dynamic values (timestamps, session IDs, mutable state) do not sit ahead of static instructions.

### [09:02] Theme 3: Designing Climbable Evaluations (Chunks 1–2)
- **What is said:** Frontier Claude models are strong at self-correction and autonomous hill climbing if given a well-structured eval. Good evals show four properties: (1) performance rises with model size (Haiku → Sonnet → Opus), (2) performance rises with more thinking, (3) headroom exists at the frontier (not saturated), and (4) low run-to-run variance. Many popular evals fail because ambiguous tasks create a false ceiling (e.g., an unsolvable 20%), causing hill climbers to burn tokens fruitlessly. The `Claude API build eval` skill inspects traces from any tracing tool and walks users through building and sanity-checking an eval and grader.
- **Why:** Prevents wasted compute and stalled optimization loops caused by noisy, saturated, or ambiguous benchmarks.
- **Trade-offs / alternatives:** Requires upfront human effort to review data and define what matters; automated eval-building still benefits from an intermediate human-in-the-loop data-viewing step ([25:32](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1532s)).

### [11:58] Theme 4: Autonomous Hill Climbing for Quality and Cost (Chunk 2)
- **What is said:** Once an eval is sound, `Claude API hill climb` autonomously iterates on prompts, skills, or configs. The primary risk is overfitting to the eval distribution (e.g., adding a bespoke OCR tool or eval-specific phrasing that fails in production). To counter this, the skill splits the eval into `train` and `test` sets, only lets Claude inspect failures on `train`, and monitors `test` for divergence. The same hill climber can optimize for cost (even on a saturated eval) by holding performance fixed and searching model, effort, and prompt combinations—leveraging the pattern that a smarter model at low effort often beats a weaker model at high effort on both cost and quality.
- **Why:** Automates prompt/skill tuning and cost–performance search without manual trial-and-error, while providing an early warning signal for overfitting.
- **Trade-offs / alternatives:** Overfitting remains a risk even with train/test splits, especially on easily "wiggled" text surfaces like prompts; users must still audit changes.

### [19:04] Theme 5: Harnesses for Long-Duration Agents (Chunk 3)
- **What is said:** Autonomous task horizons have grown from ~4 minutes (Opus 3) to 1–2 hours (2025) to 1–2+ days (beyond current "meter" [likely METR] charts). Long-running agents require reliability and security by design. Claude Managed Agents (transcribed as "Cloud Manage Agents") decouples the "brain" (agent harness) from the "hands" (sandboxes) and stores the session log as an independent, append-only, recoverable object—so if either harness or sandbox crashes overnight, work can resume without losing state. Secrets are kept in vaults so the model can reference credentials without ever reading raw keys. A companion blog/tutorial (`Claude API magic sandboard` [likely `managed-agents`]) demonstrates a scheduled Slack context-update agent using these primitives.
- **Why:** Prevents catastrophic state loss and secret exposure during multi-hour or multi-day autonomous runs.
- **Trade-offs / alternatives:** Adds infrastructure complexity compared to simple in-memory message histories, though Managed Agents abstracts this on Anthropic infrastructure.

### [24:27] Q&A: Automating Evals, Choosing Surfaces, and Turning Workflows into Skills (Chunk 3)
- **What is said:** Responding to audience questions (including feedback attributed to Hamel on Twitter), the speaker agrees `build eval` should include an intermediate data-viewer step where humans inspect Claude-annotated traces before promoting them to an eval set. On what surface to hill-climb, text surfaces (prompts, skills) are tightly coupled to output and produce clean, interpretable diffs, whereas modifying agent harness code creates large, harder-to-interpret diffs—though prompts are also easier to overfit. For turning SOPs into skills, users can simply ask Claude to convert a repeated workflow into a skill, or start with a boilerplate skill and hill-climb it against an eval.
- **Why:** Balances automation with human taste and keeps hill-climbing iterations interpretable.
- **Trade-offs / alternatives:** Harness-level hill climbing is possible for broader gains, but text-surface hill climbing is faster and easier to diagnose.

### [30:04] Q&A: Open-Ended Verification, Eval Distributions, and Observability (Chunk 4)
- **What is said:** Deterministic/heuristic checks are preferred when available; for open-ended text, LLM-as-judge works if built on a human-reasoned rubric using crisp binary classifiers (or well-defined categories) rather than noisy 0–10 scales, validated across multiple models (Haiku/Sonnet/Opus/Fable) and replicates, or using pairwise comparisons. Eval sets should sample from production or first-principles intuition rather than "adversarial sampling" of one model's jagged failure pockets (which another model may trivially solve). Personal automations only need evals if the output is high-stakes or externally shared. On observability tools, small teams can have Claude build a bespoke data viewer rather than adopting heavy platforms. When hill climbers get stuck, `hill climb` clusters remaining failures to expose faulty graders or ambiguous eval cases; the skill is open source and could potentially be adapted to work with DSPy.
- **Why:** Keeps LLM-judge variance low and ensures evals measure real production needs rather than model-specific quirks.
- **Trade-offs / alternatives:** Multi-category rubrics and pairwise Elo scoring are valid alternatives to binary classifiers if validated for low variance; small-scale teams can roll custom viewers instead of buying observability SaaS.

### [40:01] Q&A: Effort Levels, Budgets, Auto-Research, and Multi-Objective Tuning (Chunk 5)
- **What is said:** Without an eval, the speaker's default recommendation is a stronger model at low effort (e.g., Opus 5.5 low), scaling up only if needed, because smarter models spend fewer thinking tokens than weaker models straining at high effort. The hill-climbing skill accepts a user-defined budget and tracks spend across rounds. Human-in-the-loop remains essential for defining taste and goals, while Claude scans logs like an online evaluator to surface problematic traces. The hill-climbing approach shares its intuition with Karpathy's "auto research" (autonomous long-horizon iteration against a verifiable objective like loss) and can handle multi-objective optimization (cost, performance, speed), though balancing too many objectives simultaneously slows convergence—making serial optimization an option. Finally, the speaker reiterates that `prompt audit` is the simplest high-ROI first step when migrating to frontier models like the 5.5 series.
- **Why:** Maximizes token efficiency and prevents runaway hill-climbing spend.
- **Trade-offs / alternatives:** Joint multi-objective optimization vs. changing one objective serially; starting at low effort vs. max effort.

### [50:01] Q&A: Model Cutoffs, Eval Awareness, Sample Sizes, and Context Engineering (Chunk 6)
- **What is said:** Prompt anti-patterns become less necessary around Opus 4.5 and are definitively unneeded on 5.5, though the audit skill adapts to target models (e.g., Haiku). Effort is a suggested thinking intensity rather than a hard token cap—simple tasks won't waste tokens even at high effort, whereas frontier coding tasks show huge token swings between medium and max effort. Hill climbing resembles runtime training with train/test splits; while "eval awareness" is a known research concern, practical overfitting is the bigger day-to-day issue. For eval size, Claude offers heuristics, but tiny sets risk high variance and non-representative distributions. Long-duration hill climbing is harder because each iteration takes longer, requiring Managed-Agents-grade reliability. For context engineering, the speaker highlights the Recursive Language Model (RLM) pattern of decoupling the context object from the model/harness so compacted history remains backed up and queryable via tools.
- **Why:** Preserves recoverability when context compaction occurs during long-horizon agent runs.
- **Trade-offs / alternatives:** Standard in-memory message compaction (simpler, but permanently discards compacted details) vs. decoupled, queryable context objects.

### [1:00:00] Q&A: Keeping Evals Current and Production Feedback Loops (Chunk 7)
- **What is said:** As models improve, well-structured evals should show upward score trends; flat scores suggest eval flaws rather than model stagnation, though crafting evals hard enough to challenge top models (Fable, Opus 5.5) remains difficult. A common production workflow uses online evaluators (via tracing platforms such as LangChain, Arize [transcribed as "Rises"], or Braintrust) to score live traces, promote failing cases into an offline eval set, hill-climb on them, and graduate passing fixes into regression tests—though defining accurate online evaluators remains an active product challenge.
- **Why:** Closes the loop between production failures and offline regression prevention.
- **Trade-offs / alternatives:** Manual offline eval curation vs. online-evaluator-driven trace promotion (which depends on the quality of the online judge).

## Concepts and Terminology
- **Pareto Frontier (Cost–Quality):** The curve of optimal cost vs. performance across model tiers (Haiku → Sonnet → Opus → Fable); misconfigured prompts/caches leave apps inside the frontier.
- **Prompt Debt / Anti-patterns:** Legacy instructions ("think step-by-step", verification rituals, thoughtfulness boosters, scratchpads, contradictory rules) that waste tokens or confuse frontier models.
- **Prompt Cache (Strict Prefix Match):** Caching static prompt prefixes at ~1/10th token cost; invalidated by any single-byte change earlier in the prefix.
- **Hill Climbing:** Autonomous iterative loop where Claude inspects eval failures, edits a target surface (prompt, skill, config), and re-evaluates against a verifiable signal.
- **Adversarial Sampling (Eval Pitfall):** Building an eval solely from one model's failures, creating a benchmark shaped to that model's "jagged" intelligence valleys rather than production reality.
- **Effort Level:** Suggested thinking intensity (`low`, `medium`, `high`, `max`) rather than a hard token cap; affects token spend most on hard frontier tasks.
- **Brain–Hands Decoupling & RLM Pattern:** Separating the agent harness ("brain") from execution sandboxes ("hands") and storing session logs/context independently so state is recoverable and queryable after crashes or compaction.

## Tools, Resources, References
- **Claude Code skills mentioned:** `checkup prompt audit`, `Claude API prompt audit`, `Claude API build eval`, `Claude API hill climb`, and a managed-agents tutorial command (transcribed as `Claude API magic sandboard`).
- **Anthropic products/features:** Claude Console (prompt cache diagnostics), Claude Managed Agents (transcribed as "Cloud Manage Agents"), Anthropic models (Haiku 4.5/5.5, Sonnet 5, Opus 3/4.5/4.8/5/5.5, Fable).
- **External references/tools named:** METR charts (transcribed as "meter"), Hamel (Husain, referenced for `build eval` feedback), DSPy (and Omar), Andrej Karpathy's `auto research` (and `nanoGPT`), Recursive Language Models (RLM) paper/work, and observability platforms (LangChain, Arize [transcribed as "Rises"], Braintrust).

## Action Items
- Run `checkup prompt audit` or `Claude API prompt audit` in Claude Code when migrating prompts/skills to frontier models to strip legacy boosters, verification rituals, and contradictory rules.
- Audit multi-turn API applications in Claude Console (or via Claude Code diagnostics) and order prompts from global/static → project memory (`CLAUDE.md`) → session state → turn messages to maximize prompt cache hit rates.
- Default to a stronger model at `low` effort (e.g., Opus 5.5 low) when tuning cost–performance, scaling effort up only when verified necessary.
- Build evals with binary or low-variance rubrics, headroom at the frontier, and `train`/`test` splits before running autonomous hill-climbing loops.
- For multi-hour/multi-day agents, decouple the harness, sandbox, and append-only session log, and isolate secrets in vaults.

## Open Questions and Caveats
- **Likely auto-caption mishearings (flagged, not silently corrected):** "Cloud code / Cloud API / Cloud Manage Agents" (*Claude Code / Claude API / Claude Managed Agents*), "Claude MDM memory" (*`CLAUDE.md` memory*), "thought from this boosters" (*thoughtfulness boosters*), "flying at 5 low" and "Sonic 5" (*Sonnet 5*), "meter charts" (*METR*), "engine blog" (*engineering blog*), "Claude API magic sandboard" (exact skill/command name unclear), "the greater" (*the grader*), "unhambling" (*unhobbling*), "Rises" (*Arize*), "spoop or super" (speaker stumble).
- **Unverified / incomplete details:** Exact URLs to the referenced Anthropic engineering blogs, exact CLI syntax/flags for the Claude Code skills, and exact pricing ratios (speaker notes ~1/10th for prompt cache and defers to the pricing page).
- **Empirical limits:** All benchmark numbers (50-ticket support eval, 66% baseline on the Claude API skill eval, 72% cache cost reduction, 90% cost reduction) are speaker-reported internal/synthetic results without independent verification in the transcript.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Prompt debt claim ([01:37](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=97s)): `"prompts accumulate debt just like code."`
  2. Prompt cache prefix sensitivity ([06:18](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=378s)): `"prompt cache are a strict prefix match."`
  3. Stronger model + low effort efficiency ([18:25](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1105s)): `"moving to higher models at lower effort is often cheaper and more performant"`
- Not covered: visuals, slides, speaker identity.
