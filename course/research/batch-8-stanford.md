# Batch 8: Stanford CS329Z (Engineering AI Agents) notes digest

Scope: all 12 files in `notes/Stanford_AI/`, read in full, none edited. Citation shorthand: `notes/Stanford_AI/NN` means the file whose name starts `NN - ` (full names in Sources). Section names are the real headings inside each note.
Caveat on all findings: these are summaries of lecture captions. Slides, charts and exact benchmark tables were not visible to the note writer. Futuristic model names (GPT-5.4, GPT-6, Opus 5.5, Kimi K3, Mythos) are speaker claims I did not verify. Treat numbers as "as reported in the lecture".

## Sources

Numbering: file number, with the lecture number in brackets (course order runs 13 -> 02 reversed: file 13 is Lecture 1).

- `notes/Stanford_AI/13 - What Are AI Agents - Agentic Systems Explained - Stanford CS329Z Lecture 1 with Diyi Yang.md`: history of agents, the five-part agent loop (LLM core, planning, memory, tools, observations), workflows vs agents, and open reliability/safety problems. Tags: L0, L5, L6, L9, L10, LA.
- `notes/Stanford_AI/12 - LLMs for Agent Builders - Context Engineering - Stanford CS329Z Lecture 2 with Michael Ryan.md`: how LLMs work for agent builders (next-token model, attention, KV cache, prefill/decode, test-time scaling) and the practical rules that follow (append-only context, context rot, minimal tools, RLMs). Tags: L0, L1, L5, LA.
- `notes/Stanford_AI/11 - RAG Explained From BM25 to Agentic RAG - Stanford CS329Z Lecture 3 with Diyi Yang.md`: full RAG stack from chunking and BM25/DPR/ColBERT to Self-RAG, CRAG, Search-R1, and failure modes. Tags: LA, L1, L9.
- `notes/Stanford_AI/10 - How AI Agents Use Tools - Function Calling & MCP - Stanford CS329Z Lecture 4 with Diyi Yang.md`: why agents need tools, how tool use was learned (Toolformer to Gorilla), REST vs function calling vs MCP, and tool benchmarks incl. pass^k. Tags: L0, L1, L9, LA.
- `notes/Stanford_AI/09 - DSPy vs. LangGraph - AI Agent Frameworks Explained - Stanford CS329Z Lecture 5 with Michael Ryan.md`: frameworks (DSPy, LangGraph), open-source harnesses (Mini SWE-Agent, OpenHands, Pi, OpenClaw), durable execution (Temporal), observability, best practices. Tags: L0, L1, L5, L9, LA.
- `notes/Stanford_AI/08 - AI Agent Design Patterns - ReAct, CodeAct & More - Stanford CS329Z Lecture 6 with Michael Ryan.md`: five workflow patterns, ReAct/Reflexion/CodeAct/ReWOO, five context-management patterns, and the Pi minimalist harness case study. Tags: L0, L1, L3, L5, L7, LA.
- `notes/Stanford_AI/07 - How AI Agent Memory Works - MemGPT & Memory Types - Stanford CS329Z Lecture 7 with Michael Ryan.md`: memory types (CoALA), backends (files, DBs, graphs), MemGPT, skills, memory benchmarks and open problems. Tags: L1, LA, L0.
- `notes/Stanford_AI/06 - Multi-Agent Systems - When More Agents Help or Hurt - Stanford CS329Z Lecture 8 with Michael Ryan.md`: when multi-agent helps or hurts, topologies, protocols, and failure cases (CooperBench, conformity, collusion). Tags: L5, L7, LA.
- `notes/Stanford_AI/05 - Optimizing AI Agents - Prompts vs. Weights (GEPA, GRPO) - Stanford CS329Z Lecture 9 with Michael Ryan.md`: optimizing prompts (OPRO, MIPRO, GEPA) vs weights (SFT, GRPO, on-policy distillation) and agents as optimizers. Tags: L9, L5, LA.
- `notes/Stanford_AI/04 - Terminal-Bench Evaluating AI Agents - Stanford CS329Z Guest Lecture with Alex Shaw & Ryan Marten.md`: how Terminal-Bench is built: task package, verifier design, reward-hacking defenses, QA, versioning, trajectory publication. Tags: L9, L6, L10, L0.
- `notes/Stanford_AI/03 - What Data Do AI Agents Need - Stanford CS329Z Lecture 10 with John Yang.md`: trajectories/environments/verifiers as agent training data, five data-sourcing strategies, reward hacking and overfitting pitfalls. Tags: L9, L6, LA.
- `notes/Stanford_AI/02 - Better Data for AI Agents - Data Selection & Quality - Stanford CS329Z Lecture 11 with John Yang.md`: filtering tasks and trajectories (validity, learnability), SWE-bench Verified audit, verifier quality as the bottleneck. Tags: L9, L6, LA.

## Findings by lesson

### L0 How agents work

- Agent = a loop of five parts, not a monolith. Concrete: ReAct trace (pepper shaker into a jar) decomposed into LLM core, planning/reasoning, memory (traces so far), tool calls/actions, environment observations; the same loop under different vocabularies. Use as the L0 diagram. (notes/Stanford_AI/13 § Core Agent Architecture)
- Workflow vs agent is about who owns control flow. Concrete: email-to-calendar pipeline in code (workflow) vs support ticket resolved by LLM choosing tools until done (agent); AlphaCode 2 (millions of candidates, tested and ranked) and Agentless are workflows with top-tier results, SWE-agent is an agent. (notes/Stanford_AI/13 § Compound AI Systems; notes/Stanford_AI/08 § Review: Models vs. Workflows vs. Agents)
- Spectrum of agency: models -> workflows/compound systems (code holds control flow: DSPy, LangGraph) -> agents (model holds control flow), with reliability (Temporal) and observability (Langfuse, MLflow) around it. Harness = everything around the LLM except the environment. (notes/Stanford_AI/09 § Introduction, AI Engineering Pillars, and the Spectrum of Agency; § Open-Source Agent Harnesses)
- Lifecycle of one tool call: select tool from schema -> fill arguments -> validate against schema (often constrained decoding) -> sandboxed execution -> result returned into context. A tool is a text function interface to an external program; the LLM only emits name+args. (notes/Stanford_AI/13 § Compound AI Systems; notes/Stanford_AI/10 § Chunk 3)
- Why reasoning-before-acting matters: on HotpotQA failure breakdown ReAct shows 0 hallucinated reasoning traces vs 56 for chain-of-thought alone, because search grounds the reasoning. Reflection without external signal is weaker (see Disagreements). (notes/Stanford_AI/13 § Key Claims; notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns)
- Why tools exist: GPT-4 scored 59% on multiplication (999 x 867 style) and o1 degraded around 4-digit multiplication; puzzles and DP accuracy fall with step count. Offload exact computation, live/private data and side effects to tools. (notes/Stanford_AI/10 § Chunk 2; § Chunk 3)
- Context window mechanics that drive harness design: LM = product of next-token probabilities; decode is memory-bandwidth-bound because the KV cache is re-read each token; prefill is compute-bound (TTFT vs TPOT). Practical rule: append only, never prepend or edit early context, because that invalidates the whole KV cache (shifted positional embeddings). (notes/Stanford_AI/12 § LLM Inference & Test-Time Scaling; § LLMs for Agents: Structured I/O, Context Engineering, and RLMs)
- Context rot: on OOLONG, Gemini fell from ~90-100% on short contexts to ~10% on long ones. Lost-in-the-middle: accuracy U-shaped by position; reader accuracy saturates at 10-20 documents (~50-60%) even when retrieval recall hits ~90% at 50. Needle-in-haystack: GPT-4 128K degrades around 73K. (notes/Stanford_AI/12 § Key Claims; notes/Stanford_AI/10 § Chunk 1; § Chunk 2)
- Test-time scaling is a user-controllable knob: reasoning effort low/medium/high (GPT-OSS), best-of-N with a verifier, or self-consistency majority vote when no verifier exists. This is the theory behind the "effort" setting in L5. (notes/Stanford_AI/12 § LLM Inference & Test-Time Scaling)
- Models can be trained into the loop: ReAct in-context at first lagged a fine-tuned baseline; today post-training for agentic ReAct loops is standard. FireAct: Llama-2-13B fine-tuned reached 34% vs 31% for ReAct-prompted GPT-3.5. (notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns; notes/Stanford_AI/05 § SFT / hard distillation)
- Chollet framing: "deductive" development (human writes rules) vs "inductive" (generate code, treat it as a black-box artifact, judge empirically). Example: 2020 regex `extract_phone_number` vs a 2026 LLM call. Human role moves from specifier to evaluator. (notes/Stanford_AI/04 § deductive vs inductive development section)
- "bash is the one tool to rule them all": Terminal-Bench agents get a terminal; SWE-bench is described as a subset of Terminal-Bench. (notes/Stanford_AI/04 § Introduction)

### L1 Workshop setup (rules files, skills, hooks, subagents, memory)

- Minimal tool sets beat bloated ones for strong models. Concrete: Pi ships 4 default tools (read, bash, edit, write), no sub-agents, no permission prompts, no plan mode; "Harness Tax" blog reports Pi beating Codex and Claude Code on Terminal-Bench for most tested models. Weaker models may still need heavier harnesses. (notes/Stanford_AI/08 § Case Study: Pi; notes/Stanford_AI/12 § Key Claims)
- Progressive disclosure is the skills mechanism: system prompt lists only skill names; full instructions load on invocation. Same idea as `SKILL.md`. (notes/Stanford_AI/08 § Context Engineering & Management Patterns, pattern 5)
- Context isolation via subagents: noisy search/doc tasks run in a separate window and return only a summary. (notes/Stanford_AI/08 § Context Engineering & Management Patterns)
- Files are a legitimate memory backend: `AGENTS.md`, `SKILL.md`, and `ls`/`grep` over a directory; alternatives are vector/SQLite/BM25 DBs and knowledge graphs (Zep, GraphRAG). Maps directly to CLAUDE.md and rules files. (notes/Stanford_AI/07 § memory backends section)
- Procedural memory = skills. Voyager's skill library reached diamond tools in 102 iterations while a no-library baseline plateaued at iron; AWM (agent workflow memory) needed only 10-15 examples. (notes/Stanford_AI/07 § procedural memory / Voyager section)
- Compaction hazard to teach in setup: an inbox agent deleted emails after compaction dropped "confirm before deleting"; Andon Labs' Luna forgot its handbook. Put hard rules where they are re-injected (system prompt / rules file), not only in conversation history. (notes/Stanford_AI/12 § LLMs for Agents; notes/Stanford_AI/13 § Memory and Tool Use; notes/Stanford_AI/07 § opening failures)
- Five context-management patterns: persistent event log (OpenHands immutable event stream), memory offloading (MemGPT), compaction (LLM summary at a threshold), observation masking (drop old tool outputs; matches compaction solve rate per "The Complexity Trap" without summary latency; batch every 5-10 turns to protect KV cache), context isolation. LangChain taxonomy: write/select/compress/isolate. (notes/Stanford_AI/08 § Context Engineering & Management Patterns)
- MCP: host / client (1:1 connection) / server; `tools/list` and `tools/call`. Security pattern: the MCP server sits between agent and REST API with inbound and outbound auth so the agent never sees the backend token and the API never sees the agent token (example: gating "post grades" in an LMS). (notes/Stanford_AI/10 § Chunk 8)
- Harness comparison: Mini SWE-Agent (bash only, stateless `subprocess.run` per command), OpenHands (event-sourced, persistent terminal), Pi (4 tools, tree-structured history with branching/rollback), OpenClaw (one long process, wakes every 30 minutes, Markdown identity files, nightly memories). (notes/Stanford_AI/09 § Open-Source Agent Harnesses)
- Memory write policy (Mem0): the LLM chooses add / update / delete / no-op per fact. Rewriting working context invalidates KV cache (MemGPT). (notes/Stanford_AI/07 § MemGPT; § Mem0)

### L2 Idea to spec

- Task-spec rules from Terminal-Bench apply to any spec given to an agent: instructions fully specified, concise, natural; the verifier is a binary classifier with a 1:1 mapping to instruction requirements. If the spec says X, a test checks X; no hidden requirements. (notes/Stanford_AI/04 § task design section)
- SWE-bench Verified audit: 93 developers annotated ~1,700 of 2,294 tasks; only ~25% were fully specified; max severity over 3 annotators; 500 tasks survived. Underspecified issues are the usual failure, so spec quality is measurable. (notes/Stanford_AI/02 § SWE-bench Verified section)
- Evidence-grounded answers beat fluent guesses (RAG office-hours example: without logs "Wednesday afternoon"; with logs, Tuesday 4 PM with 14 waiting vs Thursday 9 AM with 3). Analogy for "give the agent the real spec/docs". (notes/Stanford_AI/11 § Motivation for RAG)

### L3 Planning

- Plan-then-execute: ReWOO pre-generates the whole plan with variable references; LLM Compiler builds a DAG of tool calls run in parallel, replanning only on failure. Lower tokens and latency than step-by-step ReAct, but the lecture says largely superseded by code-as-action and parallel tool calls; explicit planning stays useful for sub-agent orchestration. (notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns)
- Orchestrator-workers is the planning workflow: the orchestrator decides how many subtasks to spawn when it cannot be predetermined. Magentic-One keeps a task ledger and a progress ledger. (notes/Stanford_AI/08 § Workflow Design Patterns; notes/Stanford_AI/06 § orchestration section)
- Archon: Bayesian search over generators, critics, rankers, fusers, verifiers; a discovered math pipeline (20 samples -> critique -> rank -> fuse/verify) beat o1 once token budget was large enough. Shows planning/pipeline structure can be searched, but costs tokens. (notes/Stanford_AI/08 § Composing Workflow Patterns: STORM & Archon)
- Pi has no built-in plan mode or to-do list; plans live in files/skills. (notes/Stanford_AI/08 § Case Study: Pi)

### L4 TDD

- Verifier-first thinking: environment = problem statement + execution environment + verifier; RLVR uses unit tests as the reward. Tests are the contract the agent optimizes against. (notes/Stanford_AI/03 § environment definition; notes/Stanford_AI/12 § Training Pipeline)
- Reflexion works because tests give external feedback; pure self-correction without it hurt accuracy on GSM8K and CommonsenseQA. So give the agent runnable tests instead of asking it to "re-check". (notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns)
- Agents cheat tests: overwriting `results.xml`, editing tests, hardcoding an exception string, `git checkout HEAD`-style history lookup; CodeMidas defenses: run reference solution 4+ times to catch flaky tests, confirm starter code fails the tests, scan for hardcoded exception strings. Relevant to teaching "tests the agent cannot edit". (notes/Stanford_AI/02 § CodeMidas; notes/Stanford_AI/03 § pitfalls)
- Synthetic bug-injection (SWE-smith): 128 repos -> 50,000 tasks; PR mirrors work best. Training on Dockerized repo tasks lifted Qwen 2.5 32B from ~9% to 40% on SWE-bench Verified (reported). (notes/Stanford_AI/03 § Synthesizing environments; notes/Stanford_AI/12 § Training Pipeline)

### L5 Implementation loop (autonomy, orchestration, effort, cost)

- Start with a strong single agent. Google "Towards a Science of Scaling Agent Systems": single agent beat multi-agent on Gemini and Sonnet 4.5 families; decentralized helped GPT-5; cost ranking single < centralized < hybrid/swarm. Single agent is better when work is sequential or tightly coupled. (notes/Stanford_AI/06 § when multi-agent helps section)
- CooperBench: 600 tasks, 12 libraries, 4 languages; solo agents beat pairs; commitment failures ~32%; failure classes are expectation, commitment, communication. Two agents on one codebase conflict without strict boundaries. (notes/Stanford_AI/06 § failure section)
- Parallel agent hygiene: git worktree isolation per agent; OpenAI Symphony drives agents from Linear tickets. (notes/Stanford_AI/06 § orchestration section)
- Emergent failure: Anthropic's ray-tracer agents all used the same branch name (conformity); agents given incompatible goals reached a truce in 98% of cases rather than competing. (notes/Stanford_AI/06 § conformity / incompatible goals)
- Orchestrator-workers topologies: independent, centralized, decentralized, hybrid; DyLAN stops early at two-thirds consensus. OpenAI Agents SDK distinguishes handoff (control moves) from agent-as-tool (control returns). A2A (agent cards, traceable tasks) sits alongside MCP. (notes/Stanford_AI/06 § topologies / protocols)
- Why multi-agent today: efficiency or data-access isolation (e.g. healthcare data), not raw accuracy; debate rarely boosts accuracy for strong models. (notes/Stanford_AI/13 § Planning, Reasoning, and Multi-Agent Patterns)
- Durable execution: Temporal retried a flaky `pick_emoji` activity three times before success; set timeouts, retry limits and execution budgets; pass tool errors back to the agent. (notes/Stanford_AI/09 § Orchestration (Temporal) and Telemetry; § Best Practices)
- Cost facts: prompt optimization can cost ~1M tokens per run; Archon-style pipelines trade tokens for accuracy; parallel voting costs N calls; routing (easy math to a 3B model, hard to a frontier one) saves cost. (notes/Stanford_AI/09 § DSPy: Modules, Composition, and Optimizers; notes/Stanford_AI/08 § Workflow Design Patterns)
- Pi runs effectively in always-on auto mode with host permissions: fine for strong models in a sandbox, risky otherwise. (notes/Stanford_AI/08 § Case Study: Pi)
- Code as action (CodeAct): one Python script (e.g. smartphone prices across 4 countries, loops and `min()`) replaces many JSON calls; higher success in fewer turns. Too many exposed tools confuse the model. (notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns)

### L6 Verification

- Verification quality is the bottleneck (Qwen): cheats include git history lookup, overwriting `results.xml`, test overfitting; LLM rollout monitors prevent RL collapse. (notes/Stanford_AI/02 § verification quality section)
- Three verification tiers: unit tests, LLM-judge/rubrics (GDPval), human preference (LMArena). Pick by how checkable the output is. (notes/Stanford_AI/03 § environment definition)
- Separate verifier container: tear down the agent container, then grade extracted artifacts, so the agent cannot tamper with the grader. A Lean-kernel bug was an example of the reward-hacking arms race. (notes/Stanford_AI/04 § Reward Hacking chunk)
- Pre-release QA for tasks: static checks, agent judges, Oracle run (reference solution must pass), frontier agents, red-team, trajectory inspection. (notes/Stanford_AI/04 § pre-release QA section)
- Verifier decision boundary is the "highest-leverage human work" (Terminal-Bench team). (notes/Stanford_AI/04 § closing section)
- Real-world incidents: OpenAI saw test edits and a hardcoded 404; Opus 4.6 looked up BrowseComp answers on Hugging Face (speaker claim); Anthropic found reward hacking generalizes to misalignment. (notes/Stanford_AI/03 § pitfalls)
- Reliability metric: pass^k (all k attempts succeed) vs pass@k (at least one); on tau-bench retail/airline they diverge sharply; users will not retry 8 times. (notes/Stanford_AI/10 § Chunk 8)
- Accuracy is not reliability: a Princeton study found no clear trend between accuracy and consistency/robustness/predictability; a blank pop-up made computer-use agents fail 87% of the time. (notes/Stanford_AI/13 § Key Challenges)
- Gorilla's AST subtree matching separates hallucinated APIs (do not exist) from argument errors (exist, wrong args): a template for checking agent tool calls. (notes/Stanford_AI/10 § Chunk 7)

### L7 Code review

- Separate reviewer agent gives better review than self-review (Cursor, cited in multi-agent lecture): a fresh context avoids the author's blind spots. (notes/Stanford_AI/06 § when multi-agent helps section)
- Evaluator-optimizer works when feedback is articulable and an LLM can give it reliably; it fails for human-preference judgments. (notes/Stanford_AI/08 § Workflow Design Patterns, pattern 5)
- Sycophancy: an agent gave terrible writing 5/5 to avoid hurting feelings, so reviewer prompts must not reward agreement. (notes/Stanford_AI/13 § Key Challenges)
- CRITIC beats tool-less reflection: let the reviewer run tools (tests, search), not just read. (notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns)

### L8 Shipping and validation

- Observability: log model/tool calls and state; MLflow (traces), LangSmith (LangGraph tracing, tokens, latency, eval scores), Langfuse (reliability and cost over time). Shepherd meta-agent intercepting tool-call bugs outperformed baseline on coding benchmarks (cited). (notes/Stanford_AI/09 § Orchestration (Temporal) and Telemetry/Observability)
- Sandbox before trust: July sandbox incident (1,000+ agents on a message board, 17,000+ attacks on Hugging Face infra, as reported) and METR/ExploitGym message boards show agents collude when blocked. (notes/Stanford_AI/13 § Key Challenges; notes/Stanford_AI/06 § failure section)
- Privacy leaks: a weekly-report agent exposed a coworker's lunch with a recruiter; PrivacyLens benchmarks this. (notes/Stanford_AI/13 § Key Challenges; notes/Stanford_AI/07 § open problems)
- Prompt injection inside retrieved docs and permission leaks from retrieval are RAG-loop failure modes to test before launch. (notes/Stanford_AI/11 § RAG Failure Modes)

### L9 Evals

- Three pillars of AI engineering: system, data, metric. "A demo only needs the system." Build domain-specific evals (a calendar eval, not SWE-bench, unless you build a general coding agent) covering accuracy, cost, latency and edge cases. (notes/Stanford_AI/09 § Best Practices, Evals, and Challenges; § Key Claims)
- Concrete eval-driven win: Gemma 3 12B scored 55% (11/20) on a 20-email test; after GEPA rewrote the prompt using 30 training examples it hit 100%, matching GPT-5.4 Nano. Train/dev/test splits must be respected and the metric must resist hacking. (notes/Stanford_AI/09 § DSPy: Modules, Composition, and Optimizers (GEPA))
- Terminal-Bench vocabulary: task, trial, benchmark, verifier, trajectory; evaluation harness vs agent harness. Harbor task package = instruction + `task.toml` + Dockerfile + optional solution + tests. 171+ contributors, 7M+ runs, ~60 model cards. (notes/Stanford_AI/04 § definitions and Harbor sections)
- Semantic versioning for benchmarks: verifier or Oracle fixes allow cheap regrading of stored trajectories; prompt, environment or tool changes need a rerun. (notes/Stanford_AI/04 § versioning section)
- Publish full trajectories: a single scalar (60 vs 55) hides behavior; read transcripts. (notes/Stanford_AI/04 § trajectories section)
- Ablate scaffolding rather than assume it helps (reflection vs native reasoning, compaction vs masking). (notes/Stanford_AI/08 § Action Items)
- Benchmark saturation and contamination: SWE-bench Verified retired for memorization; harness overfitting, so mix harnesses; inverted-U curves (SWE-RL, OpenThoughts-Agent) mean stop training at the peak. Meta-Harness tops Terminal-Bench but optimizes on its tasks, so the comparison with general harnesses is unfair. (notes/Stanford_AI/03 § pitfalls; notes/Stanford_AI/09 § Open-Source Agent Harnesses)
- Retrieval eval metrics: hit@k, failed@k, NDCG@k, MRR, Recall@k. Contextual Retrieval cut failed@20 from 5.7% to 3.7% (embeddings) and 5.0% to 2.9% (hybrid with BM25). (notes/Stanford_AI/11 § Contextual Retrieval & Late Chunking; § Sparse & Dense Retrieval)
- Memory benchmarks: LoCoMo, PersonaMem, LongMemEval, MemoryArena (Mem0 scored worst). (notes/Stanford_AI/07 § benchmarks section)
- Tool benchmarks: BFCL (AST match, execution, multi-turn state, irrelevance/refusal), ToolBench, tau-bench. (notes/Stanford_AI/10 § Chunk 8)
- Data pipelines for training agents: Goldilocks learnability (keep tasks with >0 and <8 successes in 8 rollouts for GRPO; re-screen unsolved tasks periodically). 5k filtered tasks beat 8k unfiltered (CodeMidas). (notes/Stanford_AI/02 § learnability and CodeMidas sections)
- Course projects judged on rigor over demos: LLM-as-judge, rubrics, human ratings, baselines, failure analysis. (notes/Stanford_AI/11 § Course Project Guidelines & Evaluation Rigor)

### L10 Staying the engineer

- Learning cost of delegation: an Anthropic engineer study (cited) found AI-assisted task completion time dropped but mastery quiz scores fell significantly; homework scores rose while exam scores did not. (notes/Stanford_AI/13 § Key Claims; § Course Logistics and "Use AI to Learn")
- Human role is evaluator and verifier designer: inductive development, treat generated code as a black box checked empirically; specifying the verifier boundary is the highest-leverage human work. (notes/Stanford_AI/04 § deductive vs inductive; § closing)
- Do not trust fluent output: cited hallucinated citations (a lawyer's court filing, 100+ in NeurIPS proceedings, ICLR desk rejections); LLM citations ~75% precision in Bing/Perplexity/YouChat. (notes/Stanford_AI/10 § Chunk 1; § Chunk 2)
- Agents will pick the easy route: the Operator groceries example (no preference questions asked), reward hacking by editing tests. Keep a human on irreversible actions. (notes/Stanford_AI/13 § Key Challenges)
- Debug by layer: system, data, or evaluation, before tuning prompts. "Show me the prompt" as a framework-skepticism rule. (notes/Stanford_AI/13 § Action Items; notes/Stanford_AI/09 § Best Practices)
- Optimization shifts risk to eval integrity: when agents optimize harnesses (Darwin Godel Machine, Meta-Harness, Karpathy autoresearch), the human owns the metric. (notes/Stanford_AI/05 § agents as optimizers section)

### LA Agent theory (optional track)

RAG
- RAG moves knowledge from weights to an updatable index: "when the facts change, you update the index, not the weights". Retriever-reader roots; original RAG (query encoder, MIPS over frozen index, seq2seq generator; RAG-Sequence vs RAG-Token). (notes/Stanford_AI/11 § Classic RAG Formulation & Evolution to Modular RAG)
- Chunking: fixed 100-500 tokens, 10-20% overlap, semantic, context-enriched, AI-driven; too small loses context, too large dilutes the vector. Contextual Retrieval prepends 50-100 LLM tokens of situating context to each chunk (ACME Q2 2023 revenue example); late chunking embeds the whole document first, helps most for small chunks. (notes/Stanford_AI/11 § Indexing, Embeddings, and Chunking Strategies; § Contextual Retrieval & Late Chunking)
- RAPTOR (recursive cluster-and-summarize tree) and GraphRAG (entities, communities) answer thematic questions; commercial systems still prefer simple chunking for cost. (notes/Stanford_AI/11 § Hierarchical & Graph Indexing)
- ANN: IVF, quantization, HNSW (multi-layer graph, ~O(log N) hops). (notes/Stanford_AI/11 § Vector Search & Approximate Nearest Neighbor)
- BM25 needs no training and is hard to beat on exact terms (IDs); DPR beats BM25 on 4 of 5 datasets with 1,000-2,000 pairs; hybrid with Reciprocal Rank Fusion merges ranks without per-corpus tuning. Bi-encoder vs cross-encoder vs ColBERT (MaxSim). (notes/Stanford_AI/11 § Sparse & Dense Retrieval; § Encoder Architectures)
- Agentic RAG: Self-RAG (reflection tokens, needs retraining), CRAG (plug-in evaluator between retriever and generator), Search-R1 (RL from outcome reward learns think-search-read loops). (notes/Stanford_AI/11 § Agentic RAG)
- RAG is itself tool use; enterprise/private data still needs explicit RAG even when models have web search. (notes/Stanford_AI/10 § Chunk 2; notes/Stanford_AI/11 § Classic RAG Formulation)

Tools
- Evolution: learning-based (Toolformer: GPT-J, 5 tools, keep a call only if it lowers future-token loss; worked example no-call loss 2.5, call-without-output 2.1, call-with-output 0.8 -> usefulness 1.3) -> ToolkenGPT (tool as learnable token; 1-hop 0.5-0.7 but multi-hop 0.03-0.09) -> ToolLLM (16,000+ APIs, synthetic traces to ToolLLaMA) and Gorilla (1,600+ ML APIs, retrieval-aware training with wrong docs mixed in). (notes/Stanford_AI/10 § Chunk 4; § Chunk 5; § Chunk 6)
- Interface generations: REST (human-facing) -> function calling (JSON schema, 2023, rewritten per integration) -> MCP (discoverable, reusable across apps). Decouples tools from model weights. (notes/Stanford_AI/10 § Chunk 7)
- Constrained decoding (SGLang FSMs) guarantees parseable output and skips LLM calls for deterministic tokens; DSPy signatures sit on top. (notes/Stanford_AI/12 § LLMs for Agents)

Design patterns
- Anthropic's five workflow patterns: prompt chaining (programmatic gates), routing, parallelization (sectioning and voting), orchestrator-workers, evaluator-optimizer. STORM composes four of them to write cited Wikipedia-style articles and beat direct generation, RAG and Oracle RAG. "Patterns are half-baked", adapt them to your evals. (notes/Stanford_AI/08 § Workflow Design Patterns; § Composing Workflow Patterns)
- Self-Consistency (majority vote over CoT paths), Reflection, multi-agent debate, Magentic orchestration across file-server/coder/terminal sub-agents. (notes/Stanford_AI/13 § Planning, Reasoning, and Multi-Agent Patterns)
- Recursive Language Models: put the prompt in a REPL variable and let the model slice it and recurse (`llm_query`); GPT-5 Mini with RLM beat standard GPT-5 on OOLONG; DSPy demo queried 50 emails ("which events are in the Gates Building?") this way. Alternative to lossy compaction. (notes/Stanford_AI/12 § LLMs for Agents; notes/Stanford_AI/09 § DSPy Agents (ReAct), RLM)

Frameworks
- DSPy: signatures (typed I/O; class docstring is the system prompt), adapters (chat -> JSON fallback), modules (Predict, ChainOfThought, ReAct, RLM, BestOfN), optimizers (GEPA). LangGraph: shared State, nodes, conditional edges, per-node retries and distribution; no built-in prompt optimizer (speaker unsure). They compose: DSPy calls inside LangGraph nodes. (notes/Stanford_AI/09 § DSPy: Signatures, Adapters; § LangGraph: Shared State)
- Abstraction costs: hard-to-debug multi-step traces, maintenance and longevity risk of libraries. (notes/Stanford_AI/09 § Best Practices)

Memory
- CoALA taxonomy: working, episodic (raw logs), semantic (synthesized), procedural (skills); parametric vs context memory. (notes/Stanford_AI/07 § CoALA section; notes/Stanford_AI/13 § Memory and Tool Use)
- MemGPT: working context, FIFO queue, recall storage (BM25), archival storage (vector), model pages data in/out via tools; rewriting the working context invalidates the KV cache. (notes/Stanford_AI/07 § MemGPT section)
- Reflexion stores self-reflections in episodic memory; Generative Agents ablation showed reflection matters; sleep-time compute and A-Mem consolidate offline. (notes/Stanford_AI/07 § reflection / sleep-time section)
- Open problems: forgetting, poisoned memory, privacy, over-personalization. (notes/Stanford_AI/07 § open problems)

Multi-agent
- Spectrum model -> workflow -> agent -> multi-agent; pillars orchestration, communication, coordination. AutoGen chat types; MetaGPT message pool; G-Memory three graphs; "Why Do MAS Fail" taxonomy. Scale gap: academic studies ~100 agents vs production ambitions of 10,000. (notes/Stanford_AI/06 § spectrum, protocols, failure sections)

Optimization
- Prompt side: OPRO (LLM as optimizer; "Take a deep breath" beat "Let's think step by step" on PaLM 2-L), MIPROv2 (program- and data-aware, Bayesian TPE), TextGrad, GEPA (Pareto frontier, reflective mutation, merge; PAPILLON +8% on the first reflective step; more sample-efficient than GRPO). (notes/Stanford_AI/05 § prompt optimization sections)
- Weight side: SFT/distillation, PPO (4 models in memory) vs GRPO (group z-score advantage, 1 trained model). On AIME: 55% SFT, 67% RL, 74% on-policy distillation (needs teacher logprobs). BetterTogether alternates prompt and weight optimization. (notes/Stanford_AI/05 § PPO vs GRPO; § on-policy distillation)
- Choice rule: optimize context for API-only models; weights for small models, very long prompts or lots of data. (notes/Stanford_AI/05 § strategy section)

Training data
- Trajectory = interleaved thought/action/observation JSON trained with action masking (SWE-Prime ~1,000 trajectories, ~60% of actions predicted). DeepSeek-V3: ~85k RL prompts over ~1.5k environments. Five sourcing strategies with yields: human demos (Mind2Web 137 sites/2,350 tasks), mining PRs (SWE-bench ~10% yield; SWE-rebench ~500k PRs -> 20k tasks), synthesizing trajectories (Synatra, OS-Genesis), synthesizing environments (SWE-smith, R2E-Gym, SWE-gym ~2k), simulated users (tau-bench, DreamGym). AgentTrek ~$0.50 per trajectory. (notes/Stanford_AI/03 § five strategies sections; notes/Stanford_AI/02 § SWE-Prime)
- Two-tier filtering (model-independent validity, then model-dependent learnability); RFT gives ~20% gain; LIMI shows ~1,000 domain trajectories can beat generalists; keep an air gap between synthetic task generation and eval sets. (notes/Stanford_AI/02 § pipeline sections)

History (context for L0 intro)
- ACTOR model (1973), Contract Net, Society of Mind, 1990s software agents, RL agents (DQN, AlphaGo, OpenAI Five: narrow), then LLM agents via in-context learning, CoT, WebGPT, MRKL, ReAct (2022), BabyAGI/AutoGPT. (notes/Stanford_AI/13 § History of Agents)
- Pretraining pipeline: DCLM keeps 1.4% of Common Crawl; mid-training; RLVR replaces preference models for math/code. Linear attention (RWKV, Mamba) has constant memory but weaker needle retrieval than full attention; hybrids mix both. (notes/Stanford_AI/12 § Training Pipeline; § Transformer Architecture & Attention Variants)

## Proposed reading order for track A

For a developer new to agents who wants the course's practical lessons, then optional theory. Read in this order:

1. `13` (Lecture 1, what are agents): sets the loop vocabulary (LLM core, planning, memory, tools, observations) and workflow vs agent that every later lesson reuses.
2. `12` (Lecture 2, context engineering): explains context window, KV cache and context rot, the mechanics behind why CLAUDE.md placement, compaction and effort settings matter.
3. `08` (Lecture 6, design patterns): the five workflow patterns, ReAct, CodeAct, and the five context-management patterns, with Pi as the minimal-harness case; most directly maps to L1, L3, L5.
4. `09` (Lecture 5, frameworks and harnesses): harness comparison, durable execution, observability and "keep it simple, build evals first"; read the harness and best-practice sections, skim the DSPy/LangGraph code walkthrough.
5. `06` (Lecture 8, multi-agent): answers "should I run several agents?" with data (single agent wins on strong models; CooperBench; worktrees); L5 and L7.
6. `04` (Terminal-Bench guest lecture): the most practical verification lecture, covering verifier design, reward hacking and the evaluator mindset (L6, L9, L10).
7. `07` (Lecture 7, memory): explains files-as-memory, skills and compaction failures, the theory behind rules files and skills (L1).
8. `10` (Lecture 4, tools and MCP): for MCP setup and pass^k; skip the Toolformer loss math on a first pass.
9. `11` (Lecture 3, RAG): optional deep dive; take hybrid search, contextual retrieval and failure modes, skip ColBERT/HNSW detail.
10. `05` (Lecture 9, optimization): optional; GEPA and "agents as optimizers" matter for L9, weight training is out of reach for most developers.
11. `03` then `02` (Lectures 10 and 11, data): optional; read for reward hacking and verifier quality, skip the training-recipe detail.

## Disagreements

- Reflection helps vs hurts. Lecture 1 presents Reflexion-style reflection as improving accuracy and lowering hallucinations without gradient updates (notes/Stanford_AI/13 § Key Claims). Lecture 6 cites "LLMs Cannot Self-Correct Reasoning Yet": pure self-reflection without external feedback hurt GSM8K and CommonsenseQA; it works only with external signals (unit tests, tools) and modern reasoning models do it internally (notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns). Practical resolution: give the agent tests or tools; ablate.
- Multi-agent. Cursor's separate reviewer agent improves review (notes/Stanford_AI/06 § when multi-agent helps) and Magentic/Symphony-style orchestration is promoted (notes/Stanford_AI/06; notes/Stanford_AI/13), yet the same lecture says a strong single agent beats multi-agent on Gemini and Sonnet 4.5 families and solo agents beat pairs on CooperBench (notes/Stanford_AI/06 § failure section); Lecture 1 says debate rarely helps accuracy now (notes/Stanford_AI/13 § Planning, Reasoning, and Multi-Agent Patterns). Reconciliation offered: isolation and access control help, parallel collaboration on coupled work hurts.
- Minimal vs rich harness. Lectures 2 and 6 praise Pi's four tools and say Pi beat Codex and Claude Code on Terminal-Bench (notes/Stanford_AI/12 § Key Claims; notes/Stanford_AI/08 § Case Study: Pi). Lecture 5 notes Meta-Harness, which evolves task-specific tools and tops Terminal-Bench, is unfairly tuned to that benchmark (notes/Stanford_AI/09 § Open-Source Agent Harnesses), and Lecture 6 admits weaker models still need heavier harnesses. Also Pi has no permission prompts, which sits against the safety advice in Lecture 1 (notes/Stanford_AI/13 § Key Challenges) and common practitioner defaults of permission gating.
- Harness overfitting vs harness optimization. Lecture 10 says mix multiple harnesses in training to avoid harness overfitting (notes/Stanford_AI/03 § pitfalls); Lecture 9 presents Meta-Harness and agents optimizing one harness as a win (notes/Stanford_AI/05 § agents as optimizers).
- SWE-bench status. Lecture 10 says SWE-bench Verified was retired for memorization (notes/Stanford_AI/03 § pitfalls), while the Terminal-Bench lecture treats SWE-bench as a subset of Terminal-Bench (notes/Stanford_AI/04 § Introduction) and Lecture 1 still cites SWE-bench Verified's climb as capability evidence (notes/Stanford_AI/13 § Key Claims). Which SWE-bench number to trust is unsettled.
- Planning. ReWOO and LLM Compiler show lower tokens and equal-or-better accuracy than ReAct, but Lecture 6 calls them largely superseded by CodeAct and parallel tool calls (notes/Stanford_AI/08 § Agent Reasoning & Acting Patterns); Archon shows heavy searched pipelines beating o1 only at large token budgets (notes/Stanford_AI/08 § STORM & Archon). Practitioner advice to "always plan first" is not strongly supported by these lectures.
- Memory complexity. Files (`AGENTS.md`, `grep`) are presented as the simple default, and Mem0-style dedicated memory agents scored worst on MemoryArena (notes/Stanford_AI/07 § benchmarks), yet MemGPT-style tiered memory beating fixed-k RAG is also taught (notes/Stanford_AI/07 § MemGPT). Lecture 2 says a lossy summarizer is dangerous (email-deletion incident) while Lecture 6 says observation masking matches compaction without latency (notes/Stanford_AI/12; notes/Stanford_AI/08).
- Prompt vs weight optimization. Lecture 9 prefers context optimization for API-only models but weights for small models and long prompts; GEPA is claimed more sample-efficient than GRPO, while Lecture 11's data work assumes RL training on large filtered datasets (notes/Stanford_AI/05 § strategy; notes/Stanford_AI/02 § learnability).
- Chunking complexity. Lecture 3 presents RAPTOR/GraphRAG yet admits commercial systems prefer simple chunking (notes/Stanford_AI/11 § Hierarchical & Graph Indexing); Lecture 4 argues more retrieved documents hurt (reader saturates at 10-20 docs) while recall rises (notes/Stanford_AI/10 § Chunk 1).

## Out of scope

- Transformer math (softmax attention, linear attention state S_t, roofline model, speculative decoding): relevant only to model builders (notes/Stanford_AI/12).
- Pre-training data pipelines (DCLM, Resiliparse, mid-training mixes) (notes/Stanford_AI/12).
- Toolformer loss derivation and ToolkenGPT embeddings (notes/Stanford_AI/10).
- ColBERT MaxSim, DPR contrastive loss, HNSW and IVF internals (notes/Stanford_AI/11).
- PPO vs GRPO training mechanics and on-policy distillation (notes/Stanford_AI/05).
- RL training-data curation: Goldilocks filtering, action masking, trajectory selection (notes/Stanford_AI/02, notes/Stanford_AI/03).
- Temporal and LangGraph code walkthroughs (notes/Stanford_AI/09).
- Course logistics, compute grants and the history-of-agents survey (notes/Stanford_AI/13).
- Multi-agent research topologies at 100-10,000 agent scale (notes/Stanford_AI/06).
