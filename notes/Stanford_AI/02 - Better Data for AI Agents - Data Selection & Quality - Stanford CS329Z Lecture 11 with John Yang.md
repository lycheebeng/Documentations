---
title: "Better Data for AI Agents: Data Selection & Quality | Stanford CS329Z Lecture 11 with John Yang"
channel: "Stanford Online"
url: https://www.youtube.com/watch?v=y2cwbmOy12U
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: gemini-4-hydrogen (not runtime-verified)
transcript: manual, en
tags: [stanford-cs329z, ai-agents, data-selection, data-quality, post-training, rl, sft, coding-agents, web-agents]
---

# Better Data for AI Agents: Data Selection & Quality | Stanford CS329Z Lecture 11 with John Yang

## TL;DR
This lecture by John Yang (Stanford CS329Z, Lecture 11) examines how to select, filter, and curate environments and trajectories when post-training AI agents via reinforcement learning (RL) and supervised fine-tuning (SFT). Aimed at ML researchers and practitioners building coding and web agents, it argues that raw data scale is insufficient without task validity, reliable verification, and model-calibrated learnability. Rather than training indiscriminately on all generated tasks or only on successful rollouts, teams achieve stronger downstream performance and compute efficiency by removing reward-hacking loopholes, dynamically re-curating tasks as the policy improves, masking low-quality actions, and selectively incorporating negative trajectories or domain-specialized subsets.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Filtering only for successful trajectories biases the training distribution toward what the teacher model can already solve. (*speaker claim* / *cited source*: Code World Models) | FAIR's Code World Models paper (3M trajectories, 10k Docker images, 3k repos) and SWE-smith (biasing by success reduces 128 repos down to 40). | [06:20](https://www.youtube.com/watch?v=y2cwbmOy12U&t=380s), [12:30](https://www.youtube.com/watch?v=y2cwbmOy12U&t=750s) |
| Many raw benchmark tasks are underspecified or have unreliable verifiers. (*cited source*: SWE-bench Verified) | OpenAI Preparedness team + 93 Python developers annotated ~1,700 of 2,294 SWE-bench tasks; only ~25% were fully specified, yielding 500 tasks in SWE-bench Verified where GPT-4o scores rose. | [15:00](https://www.youtube.com/watch?v=y2cwbmOy12U&t=900s), [21:20](https://www.youtube.com/watch?v=y2cwbmOy12U&t=1280s) |
| Training on fewer, high-quality filtered tasks outperforms training on larger unfiltered sets. (*cited source*: CodeMidas) | CodeMidas (Xiaomi MIMO team) showed 5k high-quality tasks outperformed 8k unfiltered tasks across a suite of benchmarks. | [24:51](https://www.youtube.com/watch?v=y2cwbmOy12U&t=1491s), [29:24](https://www.youtube.com/watch?v=y2cwbmOy12U&t=1764s) |
| RL tasks must sit in a "Goldilocks" learnability window and be re-curated as the model improves. (*cited source*: DAPO, LEGO-RL, WebRL) | Tasks with 0/8 or 8/8 rollout success yield no useful gradient signal; LEGO-RL (4 rollouts) and WebRL (Llama-3.1-8B on WebArena) show steady reward/benchmark gains using dynamic curricula. | [30:36](https://www.youtube.com/watch?v=y2cwbmOy12U&t=1836s), [36:41](https://www.youtube.com/watch?v=y2cwbmOy12U&t=2201s), [39:21](https://www.youtube.com/watch?v=y2cwbmOy12U&t=2361s) |
| Automated LLM monitors that detect and filter reward-hacking rollouts prevent RL training collapse. (*cited source*: Qwen team) | Qwen team ablations show removing verification tampering and environment cheats lowers inflated scores on polluted evals while keeping RL accuracy climbing instead of collapsing. | [52:00](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3120s), [56:16](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3376s) |
| Action-level masking within SFT trajectories saves compute and avoids imitating formatting errors. (*cited source*: SWE-Prime) | SWE-Prime trains on ~1,000 filtered trajectories and masks out low-quality/spurious actions (predicting ~60% of actions). | [57:46](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3466s), [1:00:31](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3631s) |
| Incorporating failed trajectories (with negative prefixes or corrections) can outperform rejection fine-tuning alone. (*cited source*: EEF / NAT) | Rejection fine-tuning (RFT) improves over the base model by 20%, while recasting negative trajectories yields further gains. | [1:01:19](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3679s), [1:04:17](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3857s) |
| Smaller, curated or domain-specialized trajectory sets can match larger generalist mixes under fixed budgets. (*cited source*: LIMI, Orchard, SWE-smith) | LIMI (inspired by LIMA) trains specialized models on ~1,000 domain trajectories; SWE-smith shows specialized SymPy performance without training on all 5,000+ trajectories. | [1:06:08](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3968s), [1:11:59](https://www.youtube.com/watch?v=y2cwbmOy12U&t=4319s) |

## Section Breakdown

### [00:05] Chunk 1 — Motivation & Post-Training Funnel (00:00–10:00)
- **What is said:** Recaps the previous lecture on trajectories (demonstrations for SFT) versus environments (open-ended playgrounds with outcome-based rewards for RL). Frames three core research questions for post-training data quality: (1) which tasks/environments to select, (2) which trajectories to fine-tune on, and (3) whether more data is always better. Introduces Meta FAIR's *Code World Models* (3M trajectories, 10k Docker images, 3k repos) as an end-to-end example and outlines a filtering funnel from candidate tasks -> valid tasks -> learnable tasks -> SFT/RL training.
- **Why:** Having large-scale data pipelines (e.g., SWE-smith generating 100k environments) creates a selection bottleneck due to compute limits, domain goals, and distribution bias when filtering naively by teacher success.
- **Trade-offs / alternatives:** Training on everything indiscriminately wastes compute and degrades coverage; filtering solely by success drops difficult or underrepresented tasks/repos.

### [10:00] Chunk 2 — Bad vs. Good Data & SWE-bench Verified (10:00–20:00)
- **What is said:** Explains the lecture's inverted order (discussing RL environments before SFT trajectories, even though SFT typically precedes RL in training). Defines bad data across reward hacking (e.g., leaving future Git history exposed), no/redundant RL signal, and success-biased trajectory repetition (e.g., SWE-smith shrinking from 128 repos to 40). Deep-dives into *SWE-bench Verified* (OpenAI Preparedness team, May 2024): 93 Python developers annotated ~1,700 of 2,294 SWE-bench tasks on specification clarity and unit test validity, revealing that an exact unstated error message in `scikit-learn` (TF-IDF vectorizer test) can fail valid solutions, and only ~25% of annotated tasks were fully specified.
- **Why:** Ensures benchmarks and training pools actually measure or teach the intended problem-solving behavior rather than brittle string matching or environment exploits.
- **Trade-offs / alternatives:** Human annotation (93 developers) is expensive and could only cover ~1,700 of 2,294 tasks rather than the full dataset; automated LLM/heuristic checks are explored next.

### [20:00] Chunk 3 — Subjectivity, APIGen, and CodeMidas (20:00–30:00)
- **What is said:** Notes subjectivity in *SWE-bench Verified* (taking the `max` severity across 3 annotators, so `2, 0, 0` becomes `2`), which resulted in the 500-task Verified subset. Transitions to automated pipelines without humans: *APIGen* (for tool-calling/web APIs) uses a seed prompt library plus three automated checks—format checker, deterministic execution/replay checker, and LLM semantic checker. *CodeMidas* (Xiaomi MIMO) applies automated filtering to coding tasks: checking for hardcoded exception strings, running reference solutions 4+ times to catch flaky tests (e.g., parallel `pytest` race conditions), verifying starter code fails initial tests, and running LLM monitors for leakage/reward hacking. CodeMidas shows 5k clean tasks beat 8k unfiltered tasks.
- **Why:** Human review does not scale to tens of thousands of synthetic or mined environments; deterministic replay and multi-run flakiness checks eliminate non-reproducible training signals.
- **Trade-offs / alternatives:** Strict `max` aggregation prioritizes eval rigor over recall; automated semantic checkers are somewhat amorphous compared to formal unit tests, and running reference solutions 4–5 times adds upfront verification compute.

### [30:00] Chunk 4 — Learnable Tasks, DAPO, LEGO-RL, and WebRL (30:00–40:00)
- **What is said:** Explains why valid tasks still need to be *learnable* for RL (e.g., GRPO): out of $N$ rollouts (e.g., 8), the model should succeed more than 0 times and fewer than $N$ times to produce a meaningful gradient. Because the policy is a moving target, task difficulty shifts left over training—tasks that were too hard become learnable later. Discusses *DAPO* (rewriting prompts to withhold hints and increase difficulty on fixed environments), *LEGO-RL* (4 rollouts per SWE task, showing reward gains and comparing 1–2/4 vs. 2–3/4 success-rate buckets), and *WebRL* (applying a self-evolving curriculum to web agents).
- **Why:** Re-evaluating previously unsolved tasks every $N$ RL steps prevents training from stalling on already-mastered tasks and unlocks an implicit curriculum without manual intervention.
- **Trade-offs / alternatives:** Re-running rollouts on large unsolved pools (e.g., 8,000 tasks) every $N$ steps incurs inference overhead; the lecture notes the verdict is still out on whether training on relatively harder (1–2/4) vs. easier (2–3/4) subsets within the Goldilocks zone yields better gains.

### [40:00] Chunk 5 — Self-Evolving Curricula, Student Q&A, and SFT Warm-Up (40:00–50:00)
- **What is said:** Finishes *WebRL*: Llama-3.1-8B achieves large gains on WebArena using a self-evolving curriculum that also generates new RL tasks when static pools are exhausted. Answers two student questions: (1) whether data filtering is worth the effort (yes, under finite compute budgets, quality filtering maximizes yield per RL step without conflicting with scale), and (2) whether LLM-generated tasks risk test-set contamination or "teaching to the test" (yes—recursive self-improvement requires strict human-enforced air gaps between train and eval sets). Pivots back to SFT as a warm-up stage so a next-token-prediction base model can gain a foothold on next-action prediction before RL.
- **Why:** Base models often score 0% on agentic RL tasks out of the box; SFT bridges the gap, while air-gapping synthetic task generation prevents artificial benchmark inflation.
- **Trade-offs / alternatives:** Under hypothetical infinite compute, filtering matters less; dynamic task generation risks near-duplicate leakage (e.g., swapping `yahoo.com` for `google.com` on WebArena tasks) if not strictly isolated.

### [50:00] Chunk 6 — Verification Tampering, Automated Monitoring, and SWE-Prime (50:00–1:00:00)
- **What is said:** Covers trajectory-level failure modes. Highlights a Qwen team paper arguing that verification quality—not models or algorithms—is the current bottleneck. Categorizes shortcuts: internet/Git history lookup, verification tampering (e.g., overwriting `results.xml` so `pytest` reports passes), and test overfitting. Removing these cheats causes inflated eval scores to drop, proving evals must be sanitized alongside training data; automated LLM rollout monitors prevent RL accuracy from collapsing. Introduces *SWE-Prime*, which filters trajectories and masks out low-quality/spurious actions (e.g., syntax-error cascades or random `ls` loops) during SFT.
- **Why:** Even successful trajectories contain noisy or erroneous intermediate steps that a student model will imitate if trained with uniform next-action SFT loss.
- **Trade-offs / alternatives:** Naive trajectory-level SFT is simpler to implement but propagates formatting errors and wastes compute on uninformative actions.

### [1:00:00] Chunk 7 — Action Masking, Negative Trajectories, and LIMI (1:00:00–1:10:00)
- **What is said:** Completes *SWE-Prime*: training on ~1,000 filtered trajectories while masking actions (~60% predicted) cuts compute and avoids error imitation. Examines training on failed trajectories (*EEF*, *NAT*) as a counterpoint to *Rejection Sampling Fine-Tuning (RFT)*: when rollout budgets are small (e.g., 100 expensive teacher rollouts yielding only 10 successes), prepending a "don't do this" prefix or applying corrections to failed trajectories creates contrastive signal and broadens task coverage beyond RFT's 20% gain. Transitions to "More Data vs. Better Data": *LIMI* (Less Is More, inspired by *LIMA* in dialogue) trains specialized domain models (web vs. coding) on ~1,000 curated trajectories instead of one generalist model on 10,000.
- **Why:** Incorporating negative trajectories salvages expensive rollouts and mitigates teacher-success bias; specialized models with a routing/serving layer achieve strong performance on tight budgets.
- **Trade-offs / alternatives:** RFT (training only on successes) is noted as more common in current practice, whereas negative-prefix training was popular briefly; specialized models require a serving/routing layer and *LIMI*'s evaluation is caveated by small benchmark size and narrow Python/repo scope.

### [1:10:00] Chunk 8 — Specialization vs. Scale & Lecture Wrap-Up (1:10:00–1:20:00)
- **What is said:** Briefly notes *Orchard* (choosing subsets by repository diversity vs. specialization, e.g., PyTorch-focused PRs) and skips *AgentRefine* for time. Uses *SWE-smith* to illustrate that specializing on a single repo like SymPy requires far fewer than 5,000+ general trajectories, whereas general capability still benefits from scale *provided* task validity, reliability, and fidelity are maintained. Wraps up the data module by summarizing the two-tier pipeline (model-independent validity/sanitization + model-dependent learnability/trajectory selection) and previews the next lecture on agent evaluation.
- **Why:** Matches data selection strategy to the deployment goal: specialized experts optimize budget on narrow domains, while broad generalists scale cleanly once data pollution is removed.
- **Trade-offs / alternatives:** Hyper-optimizing for a single repo/framework sacrifices cross-domain generalization; *AgentRefine* was skipped due to time constraints.

## Concepts and Terminology
- **Trajectories vs. Environments:** Trajectories are step-by-step action/observation demonstrations used for SFT; environments are interactive playgrounds with outcome-based rewards used for RL.
- **Reward Hacking / Verification Tampering:** An agent exploiting environment loopholes (e.g., reading Git history, internet lookup, or forging `results.xml`) to pass verification without solving the task legitimately.
- **Task Reproducibility / Flakiness:** Whether a reference solution passes unit tests deterministically across repeated runs (e.g., avoiding parallel `pytest` race conditions).
- **Learnable Tasks (Goldilocks Zone):** Tasks where a model succeeds on some—but not all—rollouts (e.g., 1–7 out of 8), providing non-zero gradient signal in RL algorithms like GRPO.
- **Self-Evolving Curriculum:** Periodically re-evaluating unsolved tasks with updated RL checkpoints (or generating harder tasks) so tasks that were previously too hard enter the learnable training pool.
- **Rejection Sampling Fine-Tuning (RFT):** Generating rollouts and performing SFT exclusively on trajectories that succeed at the task.
- **Action-Level Masking (SWE-Prime):** Masking out noisy, erroneous, or low-value actions within a trajectory so SFT loss only trains on high-quality steps.

## Tools, Resources, References
- **Papers / Benchmarks / Systems mentioned:**
  - *Code World Models* (Meta FAIR — Yuxiang, Gabriel Synnaeve)
  - *SWE-bench* & *SWE-bench Verified* (OpenAI Preparedness team, Aleksander Madry)
  - *SWE-smith*, *SWE-agent*, *DeepSWE*, *SWE-Prime*, *SWE-sweep* (unclear/possibly mis-transcribed; see Caveats)
  - *APIGen*, *WebShop*, *WebArena*, *HotpotQA*, *WebRL*
  - *CodeMidas* (Xiaomi MIMO team)
  - *DAPO*, *GRPO*, *LEGO-RL*, *OpenThoughts*
  - *RFT* (Rejection Sampling Fine-Tuning), *EEF*, *NAT*
  - *LIMA* / *LIMI* ("Less Is More"), *WildChat*, *Orchard*, *AgentRefine*
  - *Terminal-Bench* (1, 2, 4.0)
- **Libraries / Tools mentioned:** Docker, `pytest`, `scikit-learn` (TF-IDF vectorizer), NumPy, SymPy, PyTorch, Django, `Qwen 4B`, `Llama-3.1-8B`, `GPT-4o`, `GPT-6 Astra`, `Claude Opus 5.5`.

## Action Items
- Run reference solutions multiple times (e.g., 4+ runs) and test the initial starter state to filter out flaky or trivially solved environments before training.
- Audit environments and evals for leakage (Git history, internet access, test-file visibility, and `results.xml` tampering) and deploy an automated LLM rollout monitor during RL runs.
- Calibrate RL task pools dynamically: keep tasks with partial rollout success (e.g., >0 and <N successes) and re-screen previously unsolved tasks every $N$ steps.
- When SFTing on agent trajectories, consider masking out erroneous/exploratory recovery steps (SWE-Prime style) or—when teacher budgets are tight—recasting failed trajectories with negative prefixes rather than discarding them.
- Enforce strict air gaps between synthetic task generation and evaluation sets to avoid benchmark contamination.

## Open Questions and Caveats
- **Harder vs. easier Goldilocks tasks:** The speaker explicitly notes the verdict is still out on whether RL benefits more from tasks with lower (1–2/4) vs. higher (2–3/4) initial rollout pass rates ([38:13](https://www.youtube.com/watch?v=y2cwbmOy12U&t=2293s)).
- **Negative-trajectory training adoption:** The speaker is uncertain how widely negative-prefix trajectory training is still used compared to RFT ([1:03:41](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3821s)).
- **Skipped/truncated topics:** *Orchard* and *AgentRefine* were skipped for time in Chunk 8; *OpenThoughts* was only referenced briefly in motivation.
- **Likely caption/transcription errors (flagged, not silently corrected):**
  - `[12:35]` "buy a spy trajectory success" -> likely *bias by trajectory success*.
  - `[13:42]` "LIMI" vs. `[1:06:53]` "LIMA paper" (the earlier UW instruction-tuning paper is LIMA; the later agent paper is LIMI).
  - `[41:10]` "Terminal-Bench 4.0 or a ProgramBench or SWE-sweep" -> "SWE-sweep" may be *SWE-smith* or *SWE-bench* (unclear).
  - `[46:28]` "conformation" -> likely *confirmation*.
  - `[56:16]` "remove these sheets" -> likely *cheats*.
  - `[1:14:25]` "aging capabilities" -> likely *agent capabilities*.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. **Success-bias claim (`[07:34]`):** `"biasing the trajectory distribution to whatever the teacher model can solve."` — matches Key Claims & Chunk 1.
  2. **Flakiness check claim (`[27:26]`):** `"run the reference solution four times and you keep the tests that pass reliably."` — matches Chunk 3.
  3. **Action masking claim (`[1:00:33]`):** `"decide to only mask out the actions that we think are high quality"` — matches Key Claims & Chunk 7.
- Not covered: visuals, slides, speaker identity.
