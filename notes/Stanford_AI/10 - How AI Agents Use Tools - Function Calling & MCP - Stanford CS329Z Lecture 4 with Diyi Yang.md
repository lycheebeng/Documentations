---
title: "How AI Agents Use Tools: Function Calling & MCP | Stanford CS329Z Lecture 4 with Diyi Yang"
channel: "Stanford Online"
url: https://www.youtube.com/watch?v=s0S38lz6O7M
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: "allowed model (session-inherited; not runtime-verified)"
transcript: manual, en
tags: [ai-agents, tool-use, function-calling, mcp, rag, stanford-cs329z]
---

# How AI Agents Use Tools: Function Calling & MCP | Stanford CS329Z Lecture 4 with Diyi Yang

## TL;DR
This Stanford CS329Z lecture for AI students and practitioners wraps up Retrieval-Augmented Generation (RAG) failure modes before explaining why AI agents need external tools, how models learn to invoke them, and how standardized interfaces make tool ecosystems scalable. The speaker argues that standalone LLMs fail at exact computation, multi-step logic, post-cutoff or private knowledge, and non-text interfaces, making tool use a defining capability of agentic systems. The talk traces the evolution from learning-based tool use (Toolformer, ToolkenGPT, ToolLLM, Gorilla) to runtime-discoverable standard interfaces (REST APIs, JSON-schema Function Calling, and Model Context Protocol / MCP). It concludes with tool-use evaluation benchmarks (BFCL, ToolBench, τ-bench) and why multi-turn agent reliability requires stricter metrics (`pass^k` rather than `pass@k`).

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| RAG suffers from position bias ("lost in the middle"), ignoring relevant context placed mid-prompt (*cited source*) | Closed-book GPT-3-Turbo [sic] scored 56%, rose to 88% with relevant context at the start/end, but degraded to ~closed-book levels when the answer sat in the middle; reader accuracy saturated at 10–20 documents (~50–60%) even as retrieval recall reached ~90% at 50 documents. | [04:54](https://www.youtube.com/watch?v=s0S38lz6O7M&t=294s) |
| LLM-generated citations in RAG are frequently hallucinated despite high perceived user utility (*cited source*) | Original "Lost in the Middle" evaluation of Bing, Perplexity, and YouChat showed ~4.48–4.5/5 user utility, but ~75% citation precision (1 in 4 citations wrong) and low recall. | [08:42](https://www.youtube.com/watch?v=s0S38lz6O7M&t=522s) |
| Citation hallucination affects academic and legal work (*speaker claim* / *cited source*) | Referenced the lawyer court-case incident, at least 100 hallucinated citations found in NeurIPS proceedings, and ICLR desk-rejections for hallucinated references. | [08:26](https://www.youtube.com/watch?v=s0S38lz6O7M&t=506s) |
| Long-context models still fail "Needle in a Haystack" retrieval in the middle of long contexts (*cited source*) | Claude 2.1 (200K) and GPT-4 (128K, degrading around 73K) showed red/yellow failure zones in middle positions as context length increased. | [11:40](https://www.youtube.com/watch?v=s0S38lz6O7M&t=700s) |
| Standalone LLMs struggle with exact multi-digit arithmetic and multi-step problems (*cited source* / *demonstrated*) | GPT-4 achieved 59% accuracy on multiplication (e.g., 999 × 867), and o1 degraded around 4-digit multiplication; puzzle/dynamic programming accuracy also dropped with step count. | [18:22](https://www.youtube.com/watch?v=s0S38lz6O7M&t=1102s) |
| Self-supervised tool-call filtering enables small models to outperform much larger models on tool-intensive tasks (*cited source*) | Toolformer (fine-tuned GPT-J) outperformed GPT-3 on math, temporal QA, fact completion, and multilingual tasks using 5 tools. | [43:12](https://www.youtube.com/watch?v=s0S38lz6O7M&t=2592s) |
| Multi-hop tool sequences remain much harder than single-hop calls in token-embedding approaches (*cited source*) | ToolkenGPT achieved ~0.5–0.7 on one-hop tasks but dropped to ~0.03–0.09 on multi-hop tool sequences. | [48:23](https://www.youtube.com/watch?v=s0S38lz6O7M&t=2903s) |
| Synthetic trace distillation and retrieval-aware training scale tool use to thousands of APIs and reduce hallucinations (*cited source*) | ToolLLM scaled to 16,000+ APIs via ToolBench synthetic traces distilled into ToolLLaMA; Gorilla covered 1,600+ ML APIs and used AST subtree matching to measure and lower API hallucinations. | [50:55](https://www.youtube.com/watch?v=s0S38lz6O7M&t=3055s) |
| Multi-turn agent evaluation requires `pass^k` (consistency) instead of `pass@k` (*cited source*) | On τ-bench (retail/airline), `pass@k` and `pass^k` diverge sharply; users abandon systems that fail on a single attempt rather than retrying 8 times. | [1:17:42](https://www.youtube.com/watch?v=s0S38lz6O7M&t=4662s) |

## Section Breakdown

### [00:05] Chunk 1 (00:00–10:00): Lecture Roadmap & RAG Failure Modes
- **What is said:** Introduces the agenda: wrapping up RAG, then covering why agents need tools, what tools are, how models learn to use and scale them, standard interfaces (REST, Function Calling, MCP), and tool-use evaluation. Reviews RAG failure modes across retrieval (permission leaks), reader ("lost in the middle" position bias, distraction by similar irrelevant text, conflicting knowledge), loop (compounding errors), and security (prompt injection). Details the "Lost in the Middle" U-shaped accuracy curve, reader saturation after 10–20 documents, and hallucinated citations in search engines (Bing, Perplexity, YouChat) and legal filings.
- **Why:** Establishes that even when external retrieval supplies the right text, LLMs still fail to reliably attend to it or cite it faithfully—motivating careful reranking, verification, and broader tool abstractions.
- **Trade-offs / alternatives:** Adding more retrieved documents (e.g., 50+) increases retrieval recall (~90%) but wastes context and degrades or saturates reader accuracy (~50–60%); reranking and careful selection are needed instead of dumping large corpora into context.

### [10:06] Chunk 2 (10:00–20:00): Citation Hallucinations, Needle in a Haystack & Why LLMs Need Tools
- **What is said:** Connects citation hallucinations to research integrity (NeurIPS proceedings, student projects, ICLR desk-rejections). Presents "Needle in a Haystack" tests on Claude 2.1 (200K) and GPT-4 (128K), showing degradation in middle positions at long contexts (e.g., around 73K in GPT-4). Answers student questions on why position bias occurs (attention difficulty over long-range dependencies and human-like recency shortcuts) and whether alternatives to RAG exist (RAG is itself a form of tool use and remains valuable when paired with ablations, validity checks, and injection defenses). Pivots to tool use by showing GPT-4 and o1 failing multi-digit multiplication.
- **Why:** Demonstrates that large context windows do not guarantee reliable reasoning over long contexts, and that even strong reasoning models (o1) fail on simple scalable tasks like 4-digit multiplication.
- **Trade-offs / alternatives:** Rather than relying on parametric memory or raw long-context prompting, delegating specialized tasks to external tools avoids scaling failures—provided retrieval security and position bias are validated.

### [20:01] Chunk 3 (20:00–30:00): Defining Tools & Agentic Tool Interfaces
- **What is said:** Generalizes LLM failure patterns (multi-step logic, puzzles, dynamic programming, post-cutoff/private data, non-language APIs/databases/physical world) and maps them to tools (calculators, code execution, symbolic solvers, web/internal RAG, APIs, MCP, browsers, robots). Defines an LLM tool as a text-based **function interface** to an **external** computer program: the LLM emits a function name and arguments as text, and an external runtime executes it. Categorizes tool domains: knowledge access, computation, real-world interaction (weather, calendar, email), non-text modalities (image generation), and pre-trained specialist models (machine translation, dictionaries). Addresses a student question on lacking static type checking with string-based calls: models can hallucinate arguments/formats and fail external type checks.
- **Why:** Framing tools as textual function interfaces lets text-trained LLMs offload computation, live state, and side effects without performing the underlying work themselves.
- **Trade-offs / alternatives:** String-based invocation removes traditional static type-checking guarantees, shifting reliability burden to runtime validation or structured schemas (covered later). A student also asks if models can write Python tools on the fly.

### [30:02] Chunk 4 (30:00–40:00): On-the-Fly Tools & Toolformer's Self-Supervised Learning
- **What is said:** Confirms models can generate tools on the fly, though novel tools still risk hallucination or memorization errors. Introduces **Toolformer** (5 tools: QA, calculator, search engine, translation, calendar) as a learning-based approach to decide *when* to call an API, *which* API to call, *what* arguments to pass, and *how* to integrate results. Explains Toolformer's 4-stage pipeline on GPT-J: (1) sample candidate insertion positions $i$ by next-token API-prefix probability, (2) sample and externally execute candidate API calls, and (3) filter useful calls using a weighted cross-entropy loss ($L_i^+$ with call + output vs. baselines without call or without output), weighting nearby future tokens higher via distance decay.
- **Why:** Turns tool-call placement and selection into a self-supervised learning problem using real execution feedback rather than manual annotation of every tool position.
- **Trade-offs / alternatives:** Restricted to a fixed, small set of 5 tools; requires executing candidate APIs during dataset construction.

### [40:01] Chunk 5 (40:00–50:00): Toolformer Loss Filtering & ToolkenGPT
- **What is said:** Walks through a concrete Toolformer loss example ("Pittsburgh is known by...": no-call loss 2.5, call-without-output loss 2.1, call-with-output loss 0.8 → usefulness 1.3). Answers a student question on server availability/caching during execution (down servers or malformed calls produce errors that penalize usefulness, highlighting a limitation of learning-based data generation). Shows Toolformer (on GPT-J and GPT-2) outperforming GPT-3 on math, temporal, fact-checking, and multilingual tasks. Explains **ToolkenGPT**, which represents each tool as a learnable token embedding ("toolken"): during generation, predicting a toolken pauses text generation, fills arguments in-context, executes externally, and resumes generation. Notes ToolkenGPT's steep drop from 1-hop (0.5–0.7) to multi-hop (0.03–0.09) due to combinatorial search space and single-hop training bias.
- **Why:** ToolkenGPT avoids fine-tuning the full LLM weights by learning lightweight tool embeddings, while Toolformer's loss comparison filters out unhelpful tool calls.
- **Trade-offs / alternatives:** Token-stream interruption works well for single-hop calls, whereas modern agentic systems often use multi-turn planning trees; multi-hop sequences remain poorly represented in training data and suffer from combinatorial explosion.

### [50:01] Chunk 6 (50:00–1:00:00): Scaling to Thousands of Tools (ToolLLM & Gorilla)
- **What is said:** Shifts to scaling beyond 5 tools. **ToolLLM** crawls 16,000+ online APIs, uses ChatGPT to synthesize user queries and multi-step solution trees (**ToolBench**), and distills those traces via SFT into **ToolLLaMA**. Discusses a student question on distillation when frontier models hide internal thinking traces (prompting models for explicit step-by-step tool-use plans still yields usable synthetic training data). Highlights API hallucination examples in GPT-4 and Claude (e.g., inventing `source='local'` or calling a translation module for speech-to-text). Introduces **Gorilla** (1,600+ ML APIs from HuggingFace, PyTorch Hub, TensorFlow Hub), which uses **retrieval-aware training**—mixing both correct and incorrect retrieved docs during instruction fine-tuning so the model learns not to blindly copy wrong docs.
- **Why:** Crawling real APIs + LLM-generated synthetic traces scales tool use without manual labeling, while retrieval-aware training prevents models from trusting noisy RAG context.
- **Trade-offs / alternatives:** Synthetic data quality can vary, and training-based approaches (ToolLLM, Gorilla, ToolkenGPT) require retraining or updating embeddings whenever new APIs appear.

### [1:00:00] Chunk 7 (1:00:00–1:10:00): AST Evaluation & Standard Interfaces (REST, Function Calling, MCP)
- **What is said:** Explains Gorilla's **Abstract Syntax Tree (AST)** evaluation: parsing generated API calls into syntax trees and checking subtree matches against a real API database to separate *hallucinations* (non-existent APIs) from *errors* (valid API, wrong node/argument), achieving higher accuracy and lower hallucination than zero-shot baselines. Pivots from *changing the model to fit tools* (costly retraining) to *changing how tools are described* via standard interfaces across three generations:
  1. **REST APIs** (human-facing HTTP `GET`/`POST`/`PUT`/`DELETE` over URLs; model must know URL parameters and response shapes).
  2. **Function Calling** (developer/model-facing JSON schemas introduced by OpenAI in 2023; model outputs structured tool name + typed arguments, though schemas must be rewritten per tool/integration).
  3. **MCP (Model Context Protocol)** (ecosystem-facing protocol so any AI app can discover and invoke any tool/data source via `tools/list` and `tools/call` without per-app rewrites).
- **Why:** Standardizing tool descriptions decouples tool evolution from model weights, eliminating constant retraining when APIs change or new tools launch.
- **Trade-offs / alternatives:** REST requires models to memorize/infer brittle URL/response shapes; Function Calling improves structure via JSON schemas but still couples schemas to each integration; MCP adds a protocol layer for cross-app reuse.

### [1:10:09] Chunk 8 (1:10:00–1:20:00): MCP Architecture, Security & Tool-Use Benchmarks
- **What is said:** Breaks down MCP architecture: **Host** (AI app like Claude Desktop), **Server** (tool/data provider like filesystems or databases), and **Client** (1-to-1 connection object inside the host handling handshakes, `tools/list` discovery, and `tools/call` execution). Notes developers write high-level specs (e.g., using `FastMCP` for a course LMS) rather than raw protocol boilerplate. Illustrates MCP access control: an MCP server sits between the agent and REST API with inbound/outbound auth checks so the agent never sees the LMS token and the API never sees the agent token, gating sensitive actions like posting grades. Closes with evaluation datasets: **Berkeley Function-Calling Leaderboard (BFCL)** (AST matching, execution, multi-turn state, and irrelevance/refusal detection), **ToolBench**, and **τ-bench** (simulated customer-agent multi-turn interactions in retail/airline, plus newer τ²-bench, τ-knowledge, τ-voice), emphasizing **`pass^k`** over **`pass@k`** for consistency.
- **Why:** MCP isolates credentials and standardizes discovery/execution across hosts and servers, while `pass^k` measures whether an agent succeeds *every* time rather than *at least once*.
- **Trade-offs / alternatives:** `pass@k` overestimates production readiness for user-facing agents because users expect reliability on the first try (`pass^k`).

## Concepts and Terminology
- **Lost in the Middle (Position Bias):** Phenomenon where LLMs accurately use information at the beginning or end of a long context but fail when the answer appears in the middle.
- **Needle in a Haystack:** Stress test placing a single target fact at varying depths inside long context windows (up to 128K–200K tokens) to measure retrieval-in-context reliability.
- **Tool (LLM context):** An external computer program exposed via a textual function interface (name, signature, arguments) that the LLM invokes rather than executing itself.
- **Toolformer:** Self-supervised framework that augments text with API calls and filters them by whether execution outputs reduce next-token cross-entropy loss.
- **ToolkenGPT:** Method representing each tool as a learnable token embedding ("toolken") that triggers a pause-and-execute loop during generation.
- **Retrieval-Aware Training:** Instruction fine-tuning with both correct and incorrect retrieved documentation so models learn to detect and ignore bad context.
- **AST Subtree Matching:** Parsing a generated tool/API call into an Abstract Syntax Tree and checking it against a database of valid APIs to distinguish hallucinations from argument errors.
- **Function Calling:** Structured JSON-schema interface where models emit a tool name and typed arguments instead of free-form text.
- **MCP (Model Context Protocol):** Standardized client-host-server protocol enabling runtime tool discovery (`tools/list`) and invocation (`tools/call`) across any compatible AI application and data source.
- **`pass@k` vs. `pass^k` ("pass hat k"):** `pass@k` measures whether at least 1 of $k$ attempts succeeds; `pass^k` measures whether all $k$ attempts succeed (reliability/consistency).

## Tools, Resources, References
- **Models & Systems:** GPT-3, GPT-3.5/GPT-3-Turbo, GPT-4, GPT-J, GPT-2, o1, Claude 2.1, Claude, LLaMA / ToolLLaMA, Stable Diffusion, ChatGPT, Claude Desktop, Claude Code.
- **Search & Frameworks:** Bing, Perplexity, YouChat, Torch Hub (PyTorch Hub), HuggingFace Model Hub, TensorFlow Hub, FastMCP.
- **Papers & Methods:** "Lost in the Middle", Toolformer, ToolkenGPT, ToolLLM / ToolBench, Gorilla, Berkeley Function-Calling Leaderboard (BFCL), τ-bench (Tau-bench, τ²-bench, τ-knowledge, τ-voice).

## Action Items
- Run ablations, position-bias checks, and prompt-injection security checks when deploying RAG pipelines rather than assuming more retrieved documents improve accuracy.
- Offload deterministic computation (arithmetic, logic), live/private data, and external actions to structured tools instead of relying on LLM parametric memory.
- When building or exposing tools for multiple AI apps, wrap APIs in an MCP server (e.g., via `FastMCP`) with inbound/outbound auth gating so agents never hold raw backend credentials.
- Evaluate multi-turn tool-using agents with `pass^k` (consistency) and irrelevance/refusal checks (e.g., BFCL, τ-bench) alongside execution accuracy.

## Open Questions and Caveats
- **Multi-hop reliability:** Token-level tool triggering struggles severely on multi-step tool sequences due to combinatorial search spaces and single-hop training bias.
- **Credential & permission boundaries:** Even with MCP token isolation, fine-grained inbound/outbound authorization is required to prevent unauthorized state-changing calls (e.g., posting grades).
- **Likely transcription / caption errors in the manual transcript:**
  - `[05:41]` "GPT-3-Turbo" (likely GPT-3.5-Turbo)
  - `[10:37]` "Europe's proceedings" (likely NeurIPS proceedings)
  - `[17:28]` "precision bias" (likely position bias)
  - `[18:55]` "performance on ME" (likely MMLU or AIME)
  - `[19:57]` "similar bag" (likely trend/bug)
  - `[29:33]` "hallucinate that stream" (likely string)
  - `[31:54]` "earlier from Matlab" (likely Meta)
  - `[42:49]` "The WL will be open" (unclear proper noun)
  - `[1:01:41]` "parental analysis figure" (likely Pareto analysis figure)
  - `[1:09:35]` "Cloud Code" and `[1:10:18]` "Clause Desktop" (likely Claude Code and Claude Desktop)
  - `[1:14:47]` "MS token" (likely LMS token)

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. `[05:57]` *"we actually really just degrade to even without search."* — matches the "Lost in the Middle" claim that mid-context placement drops GPT-3-Turbo [sic] back to closed-book baseline (~56%).
  2. `[48:43]` *"if it's multi-hops, this is literally like 0.03, 0.09, it's pretty bad."* — matches the claim that ToolkenGPT drops sharply on multi-hop tool sequences.
  3. `[1:18:20]` *"if I tried k times out of n, I want all my k times to succeed."* — matches the definition of `pass^k` ("pass hat k") for multi-turn reliability.
- Not covered: visuals, slides, speaker identity.
