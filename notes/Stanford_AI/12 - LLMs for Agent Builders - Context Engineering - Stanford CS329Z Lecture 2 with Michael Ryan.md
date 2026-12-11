---
title: "LLMs for Agent Builders: Context Engineering | Stanford CS329Z Lecture 2 with Michael Ryan"
channel: "unavailable"
url: https://www.youtube.com/watch?v=Vr1NzH8bT44
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: gemini-4-hydrogen (requested; not runtime-verified)
transcript: manual, en
tags: [stanford, cs329z, llm, transformers, attention, inference, kv-cache, agents, context-engineering]
---

# Vr1NzH8bT44 (CS329Z Lecture 2: Large Language Models)

## TL;DR
This lecture from Stanford CS329Z (*Engineering AI Agents*, taught by Michael) explains how large language models (LLMs) work under the hood so agent builders can make informed model and harness design decisions. It covers the probabilistic formulation of language models, decoder-only transformer and linear attention architectures, the pre-training/mid-training/post-training pipeline, GPU inference bottlenecks (prefill vs. decode and the KV cache), and test-time scaling. Finally, it connects these mechanics to agent engineering: structured I/O (constrained decoding, DSPy, tool calling), context engineering against "context rot," and recursive language models as an alternative to lossy compaction.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Language models are generative models predicting sequence probabilities via next-token factorization (*speaker claim*) | $P(\text{sequence}) = \prod P(x_i \mid x_{<i})$, computed in log-space for numerical stability | [04:13](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=253s) |
| Transformers enabled massive GPU parallel training via $O(1)$ sequential operations, at the cost of $O(n^2)$ context scaling (*cited source*) | "Attention Is All You Need" (2017) complexity comparison table vs. recurrent $O(n)$ sequential steps | [28:40](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=1720s) |
| Linear attention trades long-context recall for constant memory and $O(n)$ sequence scaling (*cited source*) | Needle-in-a-haystack benchmark showing RWKV and Mamba degrading more on long sequences than Llama | [32:26](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=1946s) |
| Heavy web-data filtering keeps only a tiny fraction of crawled text for pre-training (*cited source*) | DCLM pipeline filters Common Crawl down to 1.4% of processed content | [39:34](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=2374s) |
| Synthetic bug-injection environments in GitHub repos substantially improve coding agents (*cited source*) | Training Qwen 2.5 32B on Dockerized repo tasks raised SWE-bench Verified from ~9% to 40% | [48:27](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=2907s) |
| Prefill is compute-bound while decode is memory-bandwidth-bound due to KV cache loading (*speaker claim*) | Roofline performance model comparing peak FLOPs/s vs. GB/s transfer | [56:52](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=3412s) |
| Speculative decoding accelerates generation more in predictable domains (*cited source*) | Higher draft-token acceptance rate on HumanEval (code) than XSum (summarization) | [59:35](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=3575s) |
| Longer contexts cause "context rot," degrading accuracy even when information is present (*cited source*) | OOLONG benchmark: Gemini drops from ~90–100% accuracy on short contexts to ~10% on long contexts | [1:11:36](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=4296s) |
| Minimal agent toolsets often outperform bloated harnesses (*cited source*) | "Harness Tax" blog: Pi (`read`, `write`, `edit`, `bash`) beat Codex and Claude Code on Terminal-Bench for most tested models | [1:13:05](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=4385s) |
| Recursive Language Models (RLMs) mitigate long-context degradation without compaction (*cited source*) | GPT-5 Mini with RLM outperformed standard GPT-5 on the OOLONG benchmark | [1:17:11](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=4631s) |

## Section Breakdown

### [00:05] Course Context & What Is a Language Model (Chunk 1–2)
- **What is said:** Michael introduces CS329Z Lecture 2 using a 3-layer LLM stack: *LLM engineering* (CS336: distributed compute, GPU kernels, scaling laws, post-training), *LLM adaptation* (CS224N overlap: fine-tuning, distillation, in-context learning, LoRA), and *applications* (CS329Z: agents, chatbots, RAG). A language model models the probability of a token sequence as the product of conditional next-token probabilities (summed in log-space for numerical stability). While the generative/discriminative boundary is fuzzy, LMs are generative because they model the full sequence distribution and can be sampled from. Sampling strategies include greedy decoding, top-k, top-p, temperature $T$ (dividing logits by $T$ before renormalizing), and beam search.
- **Why:** Understanding the underlying mechanics (like KV cache and attention) helps application builders choose the right model and avoid context pitfalls. Log-probabilities prevent numerical underflow on tiny probabilities.
- **Trade-offs / alternatives:** Greedy decoding is deterministic; higher temperature, top-p, and top-k increase diversity (useful for creative writing) at the risk of errors in deterministic domains like math/code. Beam search explores multiple future paths (optionally guided by an external verifier), trading higher time and memory complexity for better sequence selection.

### [16:05] Transformer Architecture & Attention Variants (Chunk 2–4)
- **What is said:** After briefly noting N-grams (pre-2010s), neural LMs (2003), RNNs (2010), and LSTMs (2014), the lecture focuses on decoder-only Transformers ("Attention Is All You Need", 2017). Input tokens are converted to vector embeddings, summed with positional embeddings, normalized (layer norm), and projected into Queries ($Q$), Keys ($K$), and Values ($V$). Scaled dot-product attention computes $\text{softmax}(QK^T / \sqrt{d_k})V$ with a causal mask so tokens cannot attend to future tokens. Multi-head attention stacks multiple $Q/K/V$ projections in parallel, concatenates outputs, and projects back; combined with residual connections and a feed-forward network, this forms a Transformer block. Linear attention drops the softmax to change matrix multiplication order, multiplying $K$ and $V$ first into a fixed $d \times d$ state $S_t$ updated per token. Hybrid models (e.g., DeltaNet + global attention, or Kimi K3) mix linear and global attention layers.
- **Why:** Transformers allow $O(1)$ sequential operations during training (parallelizing across all tokens on GPUs), unlike $O(n)$ recurrent models. Positional embeddings are required despite causal masking because matrix operations alone do not encode token order. Linear attention solves the $O(n^2)$ memory/compute bottleneck of full attention by maintaining constant state memory.
- **Trade-offs / alternatives:** Full softmax attention scales $O(n^2)$ in sequence length and $O(n)$ in KV cache memory, but excels at long-context retrieval. Linear attention (e.g., RWKV, Mamba) is $O(n)$ in sequence length with constant memory, but struggles on needle-in-a-haystack retrieval because all history is compressed into a fixed-size matrix. Hybrid architectures (periodic global or sliding-window attention mixed with linear layers) balance efficiency and recall.

### [36:05] Training Pipeline: Pre-training, Mid-training, and Post-training (Chunk 4–6)
- **What is said:** Models are trained using cross-entropy loss (negative log-probability of the ground-truth next token). Pre-training ingests web scrapes (HTML extracted via tools like Resiliparse or Trafilatura), applies language ID, rule-based filters, quality models, and deduplication (e.g., DCLM keeping 1.4% of Common Crawl; The Pile adding academic/dialogue sources), optimizing dataset weights via small proxy models. Mid-training (cooldown) shifts the data mix toward target domains (e.g., Marin increasing business software or math weights) and extends context length. Post-training includes supervised fine-tuning (SFT) for assistant behavior, RLHF (InstructGPT), and RL with verifiable rewards (RLVR) for math/code. Agentic RLVR pipelines (e.g., Dockerized GitHub repos with procedurally injected bugs) raised Qwen 2.5 32B from ~9% to 40% on SWE-bench Verified.
- **Why:** Raw internet text is noisy and repetitive, requiring aggressive filtering; mid-training bridges general pre-training and specialized downstream behavior; RLVR replaces subjective human preference models with objective ground-truth checks (unit tests, math answers).
- **Trade-offs / alternatives:** Human preference feedback (RLHF) suffers from inconsistent annotator preferences, encourages sycophancy, and raises ethical concerns over low-paid annotation labor. Synthetic data can scale training (trillions of tokens generated daily), though the speaker notes pure synthetic pre-training is not recommended because internet diversity remains valuable.

### [52:40] LLM Inference & Test-Time Scaling (Chunk 6–7)
- **What is said:** Unlike CPUs (optimized for control/branching), GPUs maximize parallel compute. Using the roofline model (peak FLOPs/s vs. memory bandwidth GB/s), inference splits into two phases: *prefill* (processing the whole prompt in parallel; compute-bound; measured by Time To First Token / TTFT) and *decode* (generating one token at a time while reading/appending $K$ and $V$ activations in the KV cache; memory-bandwidth-bound; measured by Time Per Output Token / TPOT). Speculative decoding uses a small draft model to propose tokens that the larger model verifies in parallel. Test-time scaling spends extra inference tokens to improve accuracy via chain-of-thought prompting, reasoning LLMs trained with RLVR to self-correct ("aha" moments), controllable reasoning budgets (`low`/`medium`/`high` in GPT-OSS, Thinking Machines' Inkling token-length penalties, Kimi K3's +1/0/-1 reward and 9-to-1 multi-teacher distillation), Best-of-N with a verifier, or self-consistency majority voting.
- **Why:** Decode underutilizes GPU compute because each step only processes one new token while transferring the growing KV cache from memory. Speculative decoding batches verification to better saturate compute. Test-time scaling shifts capability gains into user-controllable inference compute.
- **Trade-offs / alternatives:** Reasoning models achieve higher scores on hard tasks at higher token cost and latency. Speculative decoding yields larger speedups in predictable domains (code/HumanEval) than open-ended text (summarization/XSum). When no hard verifier exists for Best-of-N, self-consistency majority voting serves as an alternative.

### [1:05:05] LLMs for Agents: Structured I/O, Context Engineering, and RLMs (Chunk 7–8)
- **What is said:** Compound agent systems need reliable interfaces. Constrained decoding (e.g., SGLang's finite-state machines) forces valid formats like JSON and skips LLM calls for deterministic tokens. DSPy signatures declare typed inputs/outputs backed by prompts and constrained decoding. Classifier heads and "System 1" embedding-action dot-product models (e.g., Stanford Mario blog) score fixed action sets, while tool calling (Toolformer, bash/code execution) requires parseable outputs. Beyond prompt engineering, *context engineering* manages system prompts, history, memories, tool outputs, and files. Because of "context rot" (OOLONG benchmark) and $O(n^2)$ cost, builders should avoid tool bloat (Pi's 4 tools vs. Codex/Claude Code), use retrieval, append sequentially (prepending invalidates the entire KV cache by shifting positional embeddings), evaluate formats empirically, and beware lossy compaction (e.g., an email agent forgetting "confirm before deleting"). Recursive Language Models (RLMs) place the prompt in a code-environment variable so the LLM can slice it and recursively call sub-instances (`llm_query`).
- **Why:** Unconstrained outputs break downstream tool parsers; bloated or poorly ordered contexts degrade accuracy and thrash the KV cache; compaction can silently discard critical safety instructions.
- **Trade-offs / alternatives:** Compaction manages unbounded histories but risks losing crucial instructions; RLMs avoid compaction by delegating sub-chunks to recursive calls (allowing GPT-5 Mini to beat GPT-5 on OOLONG), at the cost of orchestration/sub-call overhead.

## Concepts and Terminology
- **KV Cache:** Stored Key ($K$) and Value ($V$) activations from prior tokens reused during autoregressive decode so they do not need to be recomputed; grows $O(n)$ with sequence length.
- **Prefill vs. Decode:** Prefill processes the input prompt in parallel (compute-bound, TTFT); decode generates tokens sequentially (memory-bandwidth-bound, TPOT).
- **Roofline Performance Model:** Hardware analysis plotting peak compute (FLOPs/s) against memory bandwidth (GB/s) to determine whether an operation is compute-bound or memory-bound.
- **Causal Attention Mask:** Lower-triangular mask preventing tokens from attending to future positions during training so training matches autoregressive inference.
- **Linear Attention:** Attention variant removing softmax and reordering matrix multiplications ($K$ with $V$ first) to maintain a constant-size recurrent state $S_t$.
- **Mid-training (Cooldown):** Intermediate training phase shifting the data mixture toward target domains (e.g., math, code, business software) before post-training.
- **RLVR (Reinforcement Learning with Verifiable Rewards):** RL using deterministic ground-truth checks (e.g., unit tests, math answers) rather than learned human-preference reward models.
- **Speculative Decoding:** Using a small draft model to generate candidate tokens verified in parallel by a larger target model.
- **Context Rot:** Degradation in model accuracy as context length grows, even when relevant facts are present in the prompt.
- **Recursive Language Models (RLMs):** Architecture exposing the prompt as a variable in a code environment where the model can slice text and invoke itself recursively on sub-tasks.

## Tools, Resources, References
- **Papers & Benchmarks:** *Attention Is All You Need* (2017); InstructGPT; Toolformer; DCLM (DataComp for Language Models); The Pile; Marin; SWE-bench Verified; HumanEval; XSum; Terminal-Bench; OOLONG; "Harness Tax" blog; Stanford System 1 / Mario blog.
- **Models Mentioned:** Llama, RWKV, Mamba, DeltaNet, Qwen 2.5 32B, Kimi K3, GPT-OSS, Thinking Machines (Inkling), GPT-5, GPT-5 Mini, Codex, Claude Code, Pi (open-source harness), Gemini.
- **Libraries & Tools:** Resiliparse, Trafilatura, SGLang, DSPy, Docker.

## Action Items
- **Match model architecture to context needs:** Prefer full/hybrid global attention models over pure linear-attention models for long-context retrieval tasks.
- **Append context sequentially:** Never prepend new documents or instructions to the front of an active conversation history, as shifting positional embeddings invalidates the KV cache.
- **Keep agent toolsets minimal:** Start with a focused set of general tools (e.g., read, write, edit, bash) rather than adding redundant tool definitions that bloat context.
- **Guard critical instructions against compaction:** Do not rely solely on automatic context compaction to preserve safety rules (e.g., deletion confirmations); consider retrieval or recursive sub-calls (RLMs) for very long inputs.
- **Use constrained decoding / typed signatures:** Enforce schemas with FSM-based decoding (e.g., SGLang) or DSPy signatures to guarantee parseable tool calls and lower latency.

## Open Questions and Caveats
- **Metadata unavailability:** `extract-transcript.py --meta` returned `HTTP Error 401: Unauthorized`, so title, channel, duration, and publication date could not be retrieved from metadata (`Vr1NzH8bT44` used as fallback title).
- **Possible caption / transcription quirks (manual captions):**
  - `[35:12]` "although it does it on latency" — likely refers to *Multi-Head Latent Attention (MLA)* in Kimi K3.
  - `[39:31]` "highest F training data" — likely slang/typo for "highest quality training data" or similar.
  - `[1:02:01]` "agents last exam" and `[1:02:04]` "GPT Astra" — likely *Humanity's Last Exam* (or a course/release benchmark) and a model codename/name.
  - `[1:13:24]` "Claude Fable" — likely a model name or caption substitution; `[1:13:27]` "use pie" refers to the *Pi* agent harness.
- **Visuals not captured:** Slide diagrams (matrix shapes, roofline plots, OOLONG/Harness Tax charts, and Kimi K3 architecture block diagrams) are only inferred from the speaker's verbal walkthrough.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. `[05:18]` `"It's actually just predicting the probability of a sequence of text."`
  2. `[33:43]` `"Full softmax attention is O of n squared in context length,"`
  3. `[1:14:37]` `"So now the whole KV cache is invalidated."`
- Not covered: visuals, slides, speaker identity beyond first name ("Michael").
