---
title: "Optimizing AI Agents: Prompts vs. Weights (GEPA, GRPO) | Stanford CS329Z Lecture 9 with Michael Ryan"
channel: "Stanford Online"
url: https://www.youtube.com/watch?v=e_m99aR7_3Q
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: gemini-4-hydrogen (not runtime-verified)
transcript: manual, en
tags: [ai-agents, optimization, prompt-optimization, dspy, gepa, grpo, rl, distillation, stanford-cs329z]
---

# Optimizing AI Agents: Prompts vs. Weights (GEPA, GRPO) | Stanford CS329Z Lecture 9 with Michael Ryan

## TL;DR
This lecture surveys optimization algorithms for AI systems and agents, contrasting **context optimization** (few-shot and reflective prompt optimization) with **weight optimization** (supervised fine-tuning, reinforcement learning, and on-policy distillation) as well as **agent-driven self-optimization**. Aimed at students and practitioners building LLM-based workflows and agents, it argues that optimization lets developers specify intent through data and evaluations rather than hand-crafting every prompt or component. Even as base models improve, context optimization remains essential for "last-mile adaptation," while weight optimization becomes necessary when context grows too long, models are small and prompt-insensitive, or large datasets are available. Ultimately, choosing between prompts, weights, or combining both (e.g., *BetterTogether*) depends on API access, iteration frequency, rollout cost, and data volume.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Prompt effectiveness is unintuitive a priori and model-specific, requiring eval-driven optimization. (*cited source* / *speaker claim*) | OPRO poll on PaLM 2-L Instruction Tuned: `"Take a deep breath and work on this problem step-by-step"` beat `"Let's think step by step"` (71.8% accuracy) and GPT-4's numerical-command prompt. | [01:30](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=90s), [24:20](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1460s) |
| Permuting few-shot example order and selecting by global entropy improves classification accuracy without devset ground-truth labels. (*cited source*) | *Fantastically Ordered Prompts* (2022) tested GPT-3 (2.7B and 175B) on sentiment datasets and achieved lifts (including several ~8% gains) over random ordering. | [11:45](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=705s), [16:02](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=962s) |
| Bootstrapping reasoning traces via rejection sampling outperforms human-written CoT and raw few-shot labels in DSPy. (*cited source* / *speaker claim*) | DSPy (2023) `BootstrapRandomSearch` results showed bootstrapped chain-of-thought achieving the highest performance over vanilla few-shot and human CoT. | [19:16](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1156s), [20:23](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1223s) |
| GEPA with system-aware merging achieves top accuracy across benchmarks and is more sample-efficient than GRPO. (*cited source*) | GEPA benchmark table across multiple tasks and rollout curves showing GEPA (blue) improving much faster per rollout than GRPO, and PAPILLON privacy-preserving inference gaining an 8% boost on the first reflective step. | [48:58](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=2938s), [49:30](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=2970s), [1:19:14](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4754s) |
| Teacher-based SFT scales with dataset size and can lift smaller open models above prompted baselines. (*cited source*) | OpenThoughts-Agent accuracy curves improved monotonically with dataset size; FireAct fine-tuned Llama-2-13B on GPT-4 trajectories to reach 34% vs. 31% for ReAct-prompted GPT-3.5. | [55:44](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3344s), [57:12](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3432s) |
| GRPO reduces memory and compute overhead compared to PPO while achieving stronger math performance in DeepSeek-R1. (*cited source*) | Eliminating the value model reduces stored models from 4 to 3 (or 2 with external rewards) and trained models from 2 to 1; DeepSeek-R1 results showed GRPO outperforming PPO on math tasks. | [1:02:54](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3774s), [1:07:35](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4055s) |
| On-policy distillation outperforms both off-policy SFT and RL at lower compute cost. (*cited source*) | Qwen3 / Thinking Machines comparison on AIME: 55% (off-policy SFT), 67% (RL), and 74% (on-policy distillation) in fewer GPU hours. | [1:14:32](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4472s) |
| Agents can optimize their own harnesses and run autonomous research loops when paired with reliable evals. (*cited source*) | Darwin Gödel Machine self-edits in repo history, Meta-Harness outperforming other evolution strategies on Terminal-Bench, and Karpathy's `autoresearch` tuning nanochat/nanoGPT speedruns. | [1:15:50](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4550s), [1:17:20](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4640s), [1:17:42](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4662s) |

## Section Breakdown

### [00:00] Introduction & Motivation (Chunk 1: 00:00–10:00)
- **What is said:** The speaker introduces the lecture on optimization (noting his close work on DSPy optimization), announces a Monday guest lecture on Terminal-Bench, and shares a story about using Codex to reverse-engineer Keynote's file format to convert his older paper slides into the class template. He opens with a poll asking which prompt worked best for PaLM 2-L Instruction Tuned on math problems ("take a deep breath..." won), motivating why prompt behavior is hard to predict without evaluations.
- **Why this approach was chosen:** Optimization lets developers specify intent through data and evals rather than manually guessing prompt wording or hand-tuning complex multi-component systems.
- **Trade-offs / alternatives:** Manual system/prompt engineering is an alternative for specifying intent, but it struggles to capture implicit requirements (e.g., ISO date formatting or multi-event handling in email-to-calendar parsing) and does not automatically adapt when new model generations (e.g., GPT-5.4 to GPT-6.1/7) release.

### [04:31] Conditions & Benefits of Optimization (Chunk 1: 00:00–10:00)
- **What is said:** Optimizing an AI system requires three pillars: (1) **data** (rollouts, demonstrations, human feedback), (2) **the system** (LM, workflow, or agent), and (3) **a metric/eval** (pass rate, exact match, LLM-as-a-judge, cost, latency). The speaker argues context optimization is not obsolete despite stronger models because it handles **last-mile adaptation** to domain-specific requirements. Key benefits include reliability, domain adaptation, lower cost/latency (e.g., matching a large model with a smaller optimized one), learning from experience, and adaptability across model upgrades.
- **Why this approach was chosen:** General-purpose frontier models are trained broadly; eval-driven optimization bridges the remaining gap to a specific application's hidden constraints.
- **Trade-offs / alternatives:** Relying solely on model scale or manual prompt tinkering; not discussed in depth beyond noting manual tuning fails as system complexity grows.

### [10:27] Context Optimization — Few-Shot Optimization (Chunks 2–3: 10:00–30:00)
- **What is said:** Few-shot prompting provides task examples in-context without updating weights. Two optimization strategies are covered:
  1. *Fantastically Ordered Prompts and Where to Find Them* (2022): Permutes few-shot example orderings and evaluates output label distributions on an unlabeled probing set using **global entropy** (avoiding collapse to a single label) and **local entropy** (token log-prob uncertainty), with global entropy performing best aside from an oracle.
  2. *Bootstrap Reasoning*: *STaR* rejection-samples rationales from a model (providing the answer as a "hint" on failures) and fine-tunes on them. *DSPy* (2023) applies the same rejection-sampling intuition without weight updates via **Bootstrap Random Search**—running the program on training examples, keeping high-scoring traces (inputs, reasoning, outputs), and randomly sampling combinations of $k$ few-shot examples to evaluate on a devset.
- **Why this approach was chosen:** Labeled datasets rarely include chain-of-thought reasoning traces; rejection sampling mines valid reasoning traces automatically, and probing-set/devset search finds effective example combinations.
- **Trade-offs / alternatives:** Prompt ordering sensitivity (2022) is less critical on modern models; STaR requires fine-tuning, whereas DSPy's bootstrap random search keeps weights frozen and uses random sampling (later improved by Bayesian search in MIPROv2).

### [21:50] Context Optimization — Reflective Optimization: OPRO & MIPROv2 (Chunks 3–4: 20:00–40:00)
- **What is said:** Reflective optimization runs a program, inspects scores/outcomes, and asks an LLM to propose improved prompts:
  - *OPRO (Large Language Models as Optimizers, 2024)*: Feeds a meta-prompt containing previously tried instructions sorted by ascending score and asks the LLM to generate a higher-scoring instruction. In Q&A, the speaker notes early prompt-fiddling gains likely came from moving prompts closer to the model's training distribution, whereas modern reflective methods target last-mile specification; API non-determinism is handled by running multiple trials.
  - *MIPROv2*: Combines (1) bootstrapping few-shot demonstrations via rejection sampling, (2) grounded instruction proposal using **program-aware grounding** (summarizing the DSPy code), **data-aware grounding** (summarizing training data distributions, never devset), successful traces, and prompting tips, and (3) **Bayesian optimization** (Tree-structured Parzen Estimator / Optuna, framed as a multi-armed bandit) over mini-batches with periodic full devset evaluations to pick the best instruction + demo pair.
- **Why this approach was chosen:** Random search over instructions and demos is sample-inefficient; grounding proposals in program code and data plus Bayesian search over mini-batches scales better to multi-module programs.
- **Trade-offs / alternatives:** Prompting tips (e.g., "high stakes scenario" / extinction framing) have aged poorly on newer models; reward hacking on the eval metric can occur if reasoning faithfulness is not checked (monitoring reasoning traces with an LLM judge is possible but usually omitted).

### [38:03] Context Optimization — TextGrad & GEPA (Chunks 4–6: 30:00–1:00:00)
- **What is said:**
  - *TextGrad* (briefly): Treats a multi-step LM pipeline like a PyTorch computation graph, computing natural-language "feedback gradients" at the loss/eval and backpropagating textual critiques to earlier stages (no actual embeddings or numeric derivatives are used).
  - *GEPA (Genetic Pareto Prompt Evolution)*: Maintains a candidate pool initialized with baseline prompt $P_0$. On each iteration, it evaluates candidates per task in the devset and filters to the **Pareto frontier** (keeping only candidates that are best on at least one task and not dominated across tasks). It creates new candidates via either **reflective prompt mutation** (running a mini-batch rollout, obtaining metric feedback, and reflecting to rewrite) or **system-aware merge** (combining strong module prompts from two Pareto-optimal multi-module programs). Candidates improving on mini-batches are evaluated on all tasks and added to the pool. Illustrated via *PAPILLON* (privacy-preserving inference using a local PII-rewriting model + remote API LLM + local aggregator).
- **Why this approach was chosen:** GEPA explicitly preserves diverse specialists across tasks via Pareto filtering and recombines module-level strengths in multi-module systems, making it one of the strongest current context optimizers.
- **Trade-offs / alternatives:** Unlike classic genetic algorithms with large populations (e.g., 100), GEPA's pool size is bounded by the number of eval tasks on the Pareto frontier; starting from a single $P_0$ could risk local optima unless seeded with multiple instructions (like MIPRO).

### [51:26] Weight Optimization — Supervised Fine-Tuning (SFT) & Hard Distillation (Chunk 6: 50:00–1:00:00)
- **What is said:** Reviews cross-entropy loss over tokens and instruction fine-tuning. For agents, SFT rolls out a capable teacher model on diverse tasks, optionally filters trajectories (e.g., correctness or length), and trains a student model on those traces ("hard distillation"). Examples include *OpenThoughts-Agent* (sourcing/mixing Hugging Face and paper tasks, selecting a teacher not *too* far above the student's capability, and showing accuracy scaling with dataset size) and *FireAct* (collecting GPT-4 trajectories across CoT, ReAct, and Reflection, reformatting into ReAct, and fine-tuning Llama-2-13B to beat ReAct-prompted GPT-3.5).
- **Why this approach was chosen:** When large datasets and strong teachers exist, SFT reliably transfers task execution and implicit reasoning-pattern selection into smaller, cheaper student weights.
- **Trade-offs / alternatives:** Off-policy (student only sees teacher trajectories, not its own mistakes); requires a teacher more capable than the student, though a massive capability gap (e.g., GPT-5.6 teaching a 3B model) can hurt learnability.

### [58:16] Weight Optimization — Reinforcement Learning: PPO & GRPO (Chunks 6–7: 50:00–1:10:00)
- **What is said:** Agentic RL rolls out the student on tasks with varying complexity and **verifiable rewards** (e.g., unit tests, exact file match, or LLM-as-judge). Compares:
  - *PPO*: Uses 4 models in memory (policy, reference for KL regularization, reward, and a trained per-token value model) and computes Generalized Advantage Estimation (GAE) per token, requiring 2 trained models and heavy memory/compute.
  - *GRPO* (introduced in DeepSeekMath): Drops the value model by sampling a **group** of outputs per prompt, scoring each output, and computing group advantage as the **z-score** $((r_i - \mu) / \sigma)$ with clipped policy ratios and token-level KL divergence. Only the policy and reference models need to be in memory (if reward is external), and only 1 model is trained. DeepSeek-R1 used iterative SFT + GRPO (and RL-from-base for R1-Zero) and found GRPO outperformed PPO on math.
- **Why this approach was chosen:** RL enables on-policy learning and frontier training where no stronger teacher exists; GRPO cuts PPO's memory and training overhead while simplifying credit assignment.
- **Trade-offs / alternatives:** Reward signal is sparse (end-of-trajectory only); SFT is typically needed first to bootstrap reasoning before RL, though if SFT already beats RL in a given setting, RL isn't strictly necessary.

### [1:09:38] Weight Optimization — On-Policy Distillation (Chunk 8: 1:10:00–1:20:00)
- **What is said:** Motivated by a Thinking Machines chess analogy (watching grandmasters = SFT; playing games with a coach grading each move = on-policy distillation). The student generates its own rollout (on-policy), and a white-box teacher scores every student token using reverse KL divergence between student and teacher log-probabilities. Unlike sparse RL rewards, this gives a **dense per-token signal** on the student's actual mistakes (e.g., dropping parentheses in arithmetic or missing that ice cubes melt in a hot frying pan). Used in the *Qwen3* series to distill large RL-trained teachers (235B-A22B, 32B) into smaller models, beating both off-policy SFT and RL on AIME with fewer GPU hours.
- **Why this approach was chosen:** Combines the on-policy exploration of RL with the dense per-token supervision of SFT, achieving higher accuracy at lower GPU cost.
- **Trade-offs / alternatives:** Requires white-box access to teacher log-probabilities (impossible for closed API-only teachers, where SFT/hard distillation or context optimization must be used).

### [1:15:43] Optimization with Agents & Strategy Selection (Chunks 8–9: 1:10:00–1:30:00)
- **What is said:** Agents themselves can serve as optimizers:
  - *Self-improvement*: *Darwin Gödel Machine* maintains an archive of git commits where an agent modifies its own harness (e.g., adding context compaction, history-aware patches, granular file viewing), sampling parents by benchmark score and inverse child count for open-ended exploration; *Meta-Harness* similarly iterates on harness code and tops Terminal-Bench.
  - *Auto Research*: Popularized by Andrej Karpathy (`autoresearch` for nanochat/nanoGPT speedruns), where an agent reads a repo, proposes/commits code/hyperparameter edits, runs experiments, keeps improvements or reverts failures, and logs results—making eval design the critical bottleneck.
  - *Choosing a strategy*: *BetterTogether* shows alternating prompt → weight → prompt optimization can outperform either alone. Use **context optimization** for API-only models, frequent/daily re-optimization, or expensive environment rollouts (high sample efficiency). Use **weight optimization** when small models aren't prompt-sensitive, when distilling a strong teacher into a cheaper model, when large datasets are available, or when optimized prompts grow too long.
- **Why this approach was chosen:** Matches the optimization lever (context, weights, or agent code) to operational constraints like API access, sample budget, and context-length limits.
- **Trade-offs / alternatives:** Agentic self-optimization shifts all risk onto metric/eval integrity; weight optimization is data-hungry and slower to re-run than context optimization.

## Concepts and Terminology
- **Context Optimization:** Tuning prompts, few-shot demonstrations, or surrounding system context to achieve last-mile adaptation without modifying model weights.
- **Last-Mile Adaptation:** Specializing a generally capable foundation model to the implicit constraints, formats, and edge cases of a specific task via evals.
- **Global / Local Entropy:** Metrics used in *Fantastically Ordered Prompts* on an unlabeled probing set—global entropy measures label-distribution diversity across examples; local entropy measures token-level log-prob uncertainty.
- **Bootstrap Random Search:** DSPy method that rejection-samples successful reasoning traces and randomly searches combinations of $k$ demonstrations on a devset.
- **MIPROv2:** DSPy optimizer combining bootstrapped demonstrations, program- and data-aware instruction proposal, and Bayesian search (TPE / multi-armed bandit) over instruction-demo pairs.
- **GEPA (Genetic Pareto Prompt Evolution):** Evolutionary reflective prompt optimizer that maintains a Pareto frontier of task-winning candidates and evolves them via reflective mutation and system-aware module merging.
- **Supervised Fine-Tuning (SFT) / Hard Distillation:** Training student weights with cross-entropy loss on teacher-generated trajectories (off-policy, dense per-token loss).
- **GRPO (Group Relative Policy Optimization):** RL algorithm that replaces PPO's learned value model by sampling a group of outputs per prompt and computing z-score advantages relative to the group mean.
- **On-Policy Distillation:** Training a student on its own rollouts using reverse KL divergence against a white-box teacher's per-token log-probabilities (on-policy, dense signal).

## Tools, Resources, References
- **Frameworks & Libraries:** DSPy, Optuna (tree-structured Parzen estimator), TextGrad, Codex, Keynote, scikit-learn (Iris dataset), Terminal-Bench, `autoresearch` (nanochat / nanoGPT speedrun).
- **Papers & Blog Posts Named:**
  - *Language Models are Few-Shot Learners* (GPT-3)
  - *Fantastically Ordered Prompts and Where to Find Them* (2022)
  - *STaR* (Self-Taught Reasoner)
  - *DSPy* (2023)
  - *OPRO / Large Language Models as Optimizers* (Google DeepMind, 2024)
  - *MIPROv2*
  - *PAPILLON* (privacy-preserving inference)
  - *GEPA*
  - *OpenThoughts-Agent*
  - *FireAct*
  - *ReAct*
  - *DeepSeekMath* (GRPO) & *DeepSeek-R1*
  - *Generalized Advantage Estimation* (John Schulman)
  - *Thinking Machines* blog post (on-policy distillation / chess analogy)
  - *Qwen3* technical report / series
  - *The Darwin Gödel Machine*
  - *Meta-Harness*
  - *BetterTogether*

## Action Items
- Define the three optimization prerequisites before tuning: a working system, representative task data, and a reliable eval metric (preventing reward hacking).
- Start with **context optimization** (e.g., DSPy `BootstrapRandomSearch`, `MIPROv2`, or `GEPA`) when using closed API models, iterating frequently, or working with limited/expensive rollouts.
- Move to **weight optimization** (SFT, GRPO, or on-policy distillation if a white-box teacher is available) when prompts bloat, small models ignore prompt tweaks, or abundant training data/verifiable rewards exist.
- For multi-stage pipelines, consider alternating prompt and weight optimization (*BetterTogether*) or setting up an agentic `autoresearch` loop gated by strict, tamper-resistant evals.

## Open Questions and Caveats
- **Likely auto/manual-caption transcription quirks:**
  - `"ISOM8600"` ([27:26](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1646s)) — likely **ISO 8601** date format.
  - `"wait distillation"` ([09:30](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=570s)) — **weight distillation**.
  - `"pedal length"` ([29:17](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1757s)) — **petal length** (Iris dataset).
  - `"Pareto Dominic"` ([46:17](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=2777s)) — **Pareto dominated**.
  - `"Laksha"` ([46:50](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=2810s)) — likely **Lakshya** (Agrawal, first author of GEPA).
  - `"3D model"` ([55:05](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3305s)) — likely **3B model**.
  - `"open source agent paper"` ([58:53](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3533s)) — refers to **OpenThoughts-Agent** (mentioned earlier at [53:33](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3213s)).
  - `"OptoPrime"` ([49:40](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=2980s)) — mentioned as a baseline in the GEPA table without explanation.
- **Unverified or omitted details:**
  - Exact benchmark scores in several tables (e.g., full MIPROv2, GEPA, and Darwin Gödel Machine plots) are shown on slides not visible in the text transcript.
  - Exact hyperparameters (mini-batch sizes, KL coefficients, clipping $\epsilon$) are deferred to the referenced papers.
  - The speaker explicitly leaves open the theoretical convergence question of whether SFT and on-policy distillation converge to the same model given infinite compute ([1:15:17](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4517s)).

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. [03:12](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=192s): `"optimization enables us to specify intent through data and evals"` — confirms optimization is framed as specifying intent via data and evaluations.
  2. [1:03:56](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3836s): `"compute the z-score for every output reward"` — confirms GRPO replaces the value model with group z-score advantage estimation.
  3. [1:12:06](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4326s): `"apply the reward based on the teacher's conditional log probability"` — confirms on-policy distillation scores student rollouts per token using teacher log-probs.
- Not covered: visuals, slides, speaker identity.
