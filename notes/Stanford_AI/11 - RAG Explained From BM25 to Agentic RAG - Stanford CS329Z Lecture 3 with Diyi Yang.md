---
title: "RAG Explained: From BM25 to Agentic RAG | Stanford CS329Z Lecture 3 with Diyi Yang"
channel: "Stanford Online"
url: https://www.youtube.com/watch?v=psLc-46GqY0
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: session model (not runtime-verified)
transcript: manual, en
tags: [rag, retrieval, bm25, dpr, colbert, raptor, graphrag, agentic-rag, stanford-cs329z]
---

# RAG Explained: From BM25 to Agentic RAG | Stanford CS329Z Lecture 3 with Diyi Yang

## TL;DR
This Stanford CS329Z lecture (following brief course project guidelines) provides a comprehensive technical walkthrough of Retrieval-Augmented Generation (RAG) for students and practitioners building agentic AI systems. It argues that RAG shifts models from memorizing facts in weights to dynamically fetching verifiable, updatable evidence at inference time. The lecture traces the full stack—from classic Retriever-Reader pipelines and joint RAG training to modern indexing (chunking, contextual retrieval, late chunking, RAPTOR, GraphRAG), vector search (HNSW), retrieval algorithms (BM25, DPR, hybrid search, ColBERT), and agentic RAG (Self-RAG, CRAG, Search-R1)—while highlighting latency, cost, and failure modes.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| RAG provides verifiable, evidence-backed answers rather than fluent guesses from prior knowledge (*speaker claim / demonstrated*) | Office hours example: without logs, an LLM guesses "Wednesday afternoon"; with queue logs, it cites Tuesday 4 PM (14 waiting) vs. Thursday 9 AM (3 waiting) | [06:46](https://www.youtube.com/watch?v=psLc-46GqY0&t=406s) |
| Classical RAG outperforms standalone DPR and parametric baselines on open-domain QA factuality and specificity (*cited source*) | Results on Natural Questions, TriviaQA, WebQuestions, and CuratedTrec, plus human evaluations preferring RAG for factuality and specificity | [17:24](https://www.youtube.com/watch?v=psLc-46GqY0&t=1044s) |
| Contextual Retrieval significantly lowers retrieval failure rates (*cited source*) | Anthropic results on failed@20: contextual embeddings drop failure rate from 5.7% to 3.7%, and hybrid (contextual embeddings + BM25) drops from 5.0% to 2.9% | [33:11](https://www.youtube.com/watch?v=psLc-46GqY0&t=1991s) |
| Late chunking yields the largest gains when chunk sizes are small (*cited source*) | Comparison of naive vs. late chunking curves shows document-level context adds the most value to small segments | [35:38](https://www.youtube.com/watch?v=psLc-46GqY0&t=2138s) |
| DPR outperforms BM25 on 4 out of 5 datasets and requires relatively few annotated pairs (*cited source*) | Empirical comparison showing DPR trained with 1,000–2,000 pairs beats BM25 and earlier end-to-end systems like REALM without extra pre-training | [58:40](https://www.youtube.com/watch?v=psLc-46GqY0&t=3520s) |
| ColBERT (late interaction) achieves higher recall than BM25 and bi-encoder baselines while keeping document encoding offline (*cited source*) | Recall vs. latency comparison across two cited papers | [1:07:05](https://www.youtube.com/watch?v=psLc-46GqY0&t=4025s) |
| Search-R1 outperforms SFT, standard RAG, and base R1 on multi-step search tasks (*cited source*) | Empirical comparison of Search-R1 against R1, SFT, and RAG baselines | [1:14:09](https://www.youtube.com/watch?v=psLc-46GqY0&t=4449s) |

## Section Breakdown

### [00:05] Course Project Guidelines & Evaluation Rigor (Chunk 1)
- **What is said:** Outlines expectations for CS329Z course projects: choose an exciting topic around agent building (retrieval, tool use, memory, multi-agent systems, optimization harnesses, data, evaluation, safety), secure data/compute/frameworks early, and prioritize rigorous evaluation (LLM-as-judge, rubrics, human ratings, baselines, failure analysis) over one-off demos.
- **Why:** A demo that works once during presentation does not teach anything; structured evaluation and failure analysis reveal how and why an agent works or breaks.
- **Trade-offs / alternatives:** Not discussed.

### [05:55] Motivation for RAG & Classic Retriever-Reader Framework (Chunk 1–2)
- **What is said:** Introduces RAG using an office-hours example: LLMs without retrieval guess fluently from priors, whereas RAG grounds answers in data. Explains two core properties: dynamic updates (update the index, not model weights) and interpretability (citations humans can verify). Traces RAG's roots to two-stage open-domain QA: a fast Retriever (e.g., TF-IDF) narrows millions of documents to top-K passages, and a fine-grained Reader (e.g., neural comprehension model on SQuAD, or zero-shot LLM) extracts the answer.
- **Why:** Models should not memorize everything; dividing labor between coarse retrieval and fine-grained reading makes large-scale QA tractable and verifiable.
- **Trade-offs / alternatives:** Parametric memorization vs. non-parametric retrieval; updating weights is slow and opaque compared to updating an index.

### [11:14] Classic RAG Formulation & Evolution to Modular RAG (Chunk 2)
- **What is said:** Walks through the original RAG paper (Lewis et al., unnamed in audio): query $x$ goes through a query encoder $q(x)$, searches a frozen document index via Maximum Inner Product Search (MIPS) to fetch top-K documents $z$, and feeds them into a sequence-to-sequence generator $p_\theta$ (illustrated with an encoder-decoder model; transcript says "BERT", likely referring to BART). Covers two variants: **RAG-Sequence** (one passage per whole answer) and **RAG-Token** (re-weights passages per generated token), trained jointly via negative log-likelihood. Contrasts Naive RAG with Advanced RAG (pre-retrieval query routing/expansion; post-retrieval reranking/fusion/summarization) and Modular RAG (composable search, routing, rewrite, rerank, memory, and fusion modules).
- **Why:** Jointly training retriever and generator aligns retrieval with downstream generation quality, while modularizing RAG enables iterative retrieve-and-read workflows.
- **Trade-offs / alternatives:** RAG-Sequence vs. RAG-Token; freezing the document index avoids expensive re-indexing during training. Also notes in Q&A ([21:35](https://www.youtube.com/watch?v=psLc-46GqY0&t=1295s)) that even frontier models with built-in web search still need explicit RAG for private/local enterprise databases.

### [23:33] Indexing, Embeddings, and Chunking Strategies (Chunk 3)
- **What is said:** Examines what unit to index and how to embed it: word embeddings (Word2Vec, GloVe), contextual token embeddings, passage embeddings (Sentence-BERT, DPR), multimodal embeddings (CLIP), and graph embeddings (node2vec, GNNs), paired with cosine or inner-product similarity. Compares chunking methods: fixed-size (100–500 tokens), fixed-size with 10–20% overlap, semantic segmentation (sentences, paragraphs, headings), context-enriched chunking (metadata/summaries), and AI-driven dynamic chunking.
- **Why:** Chunk size directly affects retrieval quality: too small lacks context; too large dilutes the vector across multiple topics. Overlap preserves boundary context.
- **Trade-offs / alternatives:** Fixed-size chunking is fast and simple but can split semantic units; AI-driven dynamic chunking produces cleaner boundaries at higher compute cost.

### [29:27] Contextual Retrieval & Late Chunking (Chunk 3–4)
- **What is said:** Uses an ACME Corp Q2 2023 revenue query to show how an isolated chunk ("revenue grew 3%...") lacks company and date context. Introduces Anthropic's **Contextual Retrieval**: prompt an LLM over the whole document to generate 50–100 tokens of situating context, prepend it to each chunk, and index twice (dense embeddings + BM25). Then introduces **Late Chunking**: pass the entire long document through an embedding model first so token representations capture document-level semantics, then segment into chunks.
- **Why:** Both techniques solve the loss of global document context caused by chunking before embedding.
- **Trade-offs / alternatives:** Contextual Retrieval reduces failed@20 (5.7% → 3.7% with embeddings; 5.0% → 2.9% hybrid) but incurs LLM prompting cost per chunk (a smaller, capable LLM suffices rather than a frontier model, per Q&A at [43:09](https://www.youtube.com/watch?v=psLc-46GqY0&t=2589s)). Late chunking avoids per-chunk LLM calls and helps most when chunks are small, though it requires an embedding model supporting long contexts.

### [36:29] Hierarchical & Graph Indexing: RAPTOR and GraphRAG (Chunk 4–5)
- **What is said:** Introduces non-sequential indexing for multi-paragraph or multi-document questions. **RAPTOR** (Stanford) builds a bottom-up tree: embed leaf chunks, cluster, summarize, and re-embed summaries recursively to a root; queries search across all tree levels. **GraphRAG** extracts entities and relationships via LLMs at indexing time, runs graph clustering/community detection, and answers global queries by aggregating partial answers from community summaries.
- **Why:** Single chunks cannot answer thematic or cross-document synthesis questions (e.g., "What is the central theme of Cinderella?" or public perception across 10 documents).
- **Trade-offs / alternatives:** Higher indexing cost and complexity; in Q&A ([40:26](https://www.youtube.com/watch?v=psLc-46GqY0&t=2426s)), the speaker notes that commercial large-scale QA systems still prefer simpler, faster chunking because it covers most queries cheaply, whereas tree/graph structures target high-level synthesis.

### [45:06] Vector Search & Approximate Nearest Neighbor (ANN) (Chunk 5)
- **What is said:** Contrasts brute-force exact search ($O(Nd)$ over millions of records) with ANN methods that trade slight recall for speed: **IVF** (cluster index, probe nearest regions), **Quantization** (compress vectors into shorter codes), and **HNSW** (Hierarchical Navigable Small World—a multi-layer graph where layer 0 holds all nodes and higher layers hold fewer nodes for greedy logarithmic-hop search from top to bottom).
- **Why:** Exact inner-product search is prohibitively slow at million-document scale.
- **Trade-offs / alternatives:** Exact search (100% recall, $O(Nd)$ latency) vs. ANN (slight recall loss, fast query time).

### [48:45] Sparse & Dense Retrieval: BM25, DPR, and Evaluation Metrics (Chunk 5–6)
- **What is said:** Unpacks **BM25** (1990s TF-IDF-based sparse baseline): IDF weights rare query terms positively (and terms in >50% of docs negatively), while term frequency saturation parameter $k_1$ prevents repeated terms from dominating (small $k_1$ is nearly binary). Contrasts with **DPR** (Dense Passage Retrieval): dual BERT/RoBERTa encoders (offline passage encoder, online query encoder) trained with contrastive loss (negative log-softmax) using in-batch negatives and BM25 hard negatives (lexical overlap without the answer). Defines standard retrieval metrics: **hit@k**, **failed@k**, **NDCG@k** (rank-discounted relevance normalized by ideal DCG), **MRR**, and **Recall@k**.
- **Why:** BM25 requires no training and excels at exact term matches; DPR captures semantic paraphrases and beats BM25 on 4/5 datasets with just 1,000–2,000 pairs when trained with hard negatives.
- **Trade-offs / alternatives:** BM25 misses paraphrases; DPR misses exact IDs/code numbers. Combining them via **Hybrid Search** with **Reciprocal Rank Fusion (RRF)** merges rank positions (avoiding incompatible raw score scales) without per-corpus tuning ([1:00:21](https://www.youtube.com/watch?v=psLc-46GqY0&t=3621s)).

### [1:02:20] Encoder Architectures: Bi-Encoder, Cross-Encoder, and ColBERT (Chunk 7)
- **What is said:** Compares four interaction patterns: **Bi-encoder** (encode query and document separately, dot product), **Cross-encoder** (concatenate query and document for full transformer attention), and **Late Interaction / ColBERT** (encode query and document independently into per-token vectors, then compute **MaxSim**—summing the maximum document-token similarity for each query token).
- **Why:** Cross-encoders capture rich token-level interactions but cannot pre-compute document representations offline; ColBERT retains offline document encoding while achieving finer token-level matching than a single pooled vector.
- **Trade-offs / alternatives:** Bi-encoder (fastest, pre-computable, lower expressivity) vs. Cross-encoder (highest accuracy, no offline doc caching, high query latency) vs. ColBERT (middle ground: offline doc encoding with higher storage for per-token vectors and higher recall than BM25/bi-encoders).

### [1:08:22] Agentic RAG: Self-RAG, CRAG, and Search-R1 (Chunk 7–8)
- **What is said:** Shifts from static pipelines to agentic RAG where the model decides (1) whether to retrieve, (2) what query to issue, and (3) when to stop. Covers three systems:
  - **Self-RAG:** Trains the generator with special reflection/critique tokens to retrieve on demand, generate per passage in parallel, critique relevance/support, and rank outputs.
  - **CRAG (Corrective RAG):** Inserts a lightweight evaluator between retriever and generator to grade confidence; keeps/refines correct docs, discards incorrect ones and rewrites queries for web search, or does both when ambiguous.
  - **Search-R1:** Uses RL (PPO/GRPO) instead of hand-crafted workflows so the model learns multi-turn think → search → read → refine loops from outcome rewards alone.
- **Why:** Static RAG cannot recover from bad initial retrievals or decide when external evidence is unnecessary; agentic loops add self-critique, query rewriting, and adaptive search.
- **Trade-offs / alternatives:** Self-RAG requires critique-labeled training data and generator retraining; CRAG is plug-and-play without touching the generator; Search-R1 removes manual workflow engineering via RL but relies on RL rollout infrastructure.

### [1:14:40] RAG Failure Modes (Chunk 8)
- **What is said:** Categorizes where RAG breaks: (1) **Retrieval failures** (missing evidence, stale offline embeddings, retrieving restricted/irrelevant content); (2) **Reader failures** (lost-in-the-middle, distraction, conflicting evidence across retrieved sources); and (3) **Loop failures** (compound cascading errors from early mistakes, prompt injections embedded in retrieved documents).
- **Why:** Understanding failure modes is essential for building reliable systems and designing evaluations.
- **Trade-offs / alternatives:** Not discussed (covered as open challenges/considerations for later lectures).

## Concepts and Terminology
- **RAG (Retrieval-Augmented Generation):** Combining a non-parametric retriever over an external index with a parametric generator to ground outputs in verifiable evidence.
- **RAG-Sequence / RAG-Token:** Generation variants that either condition an entire answer on one retrieved passage (Sequence) or re-weight passages at every generated token (Token).
- **Contextual Retrieval:** Prepending an LLM-generated document-situating summary (50–100 tokens) to each chunk before dense and BM25 indexing.
- **Late Chunking:** Embedding an entire long document first to preserve global context, then splitting token embeddings into chunks.
- **RAPTOR:** Recursive Abstractive Processing for Tree-Organized Retrieval—building a bottom-up tree of clustered chunk summaries for multi-level retrieval.
- **GraphRAG:** Indexing entities and relationships into a knowledge graph, detecting communities, and synthesizing answers across community summaries.
- **HNSW (Hierarchical Navigable Small World):** Multi-layer proximity graph enabling fast approximate nearest neighbor search in $O(\log N)$ hops.
- **BM25:** Classic sparse lexical retrieval scoring function combining Inverse Document Frequency (IDF) and saturated Term Frequency (TF) with length normalization.
- **DPR (Dense Passage Retrieval):** Dual-encoder neural retriever trained with contrastive loss using in-batch and BM25 hard negatives.
- **Reciprocal Rank Fusion (RRF):** Score-free rank aggregation method combining results from multiple retrievers (e.g., BM25 + dense) by rank position.
- **Bi-Encoder / Cross-Encoder / Late Interaction (ColBERT):** Encoder designs trading off offline pre-computation against query-time token-level attention (MaxSim in ColBERT).
- **Self-RAG / CRAG / Search-R1:** Agentic RAG paradigms using learned reflection tokens (Self-RAG), a modular retrieval evaluator (CRAG), or RL-learned search-and-reasoning rollouts (Search-R1).

## Tools, Resources, References
- **Datasets & Benchmarks:** SQuAD (Stanford Question Answering Dataset), Natural Questions (Google), TriviaQA, WebQuestions, CuratedTrec.
- **Models & Architectures:** Word2Vec, GloVe, BERT, RoBERTa, Sentence-BERT, CLIP, GNNs / node2vec, GPT-4 / ChatGPT, REALM (Google), R1.
- **Algorithms & Frameworks:** TF-IDF, BM25, MIPS (Maximum Inner Product Search), ANN (IVF, Quantization, HNSW), DPR, Contextual Retrieval (Anthropic), Late Chunking, RAPTOR (Stanford), GraphRAG, Reciprocal Rank Fusion, ColBERT (MaxSim), Self-RAG, CRAG, Search-R1, PPO / GRPO.
- **Course Reference:** Stanford CS329Z (Homework 1 and course project); CS224N (referenced for Word2Vec/GloVe).

## Action Items
- Combine sparse retrieval (BM25) and dense embeddings via Hybrid Search + Reciprocal Rank Fusion (RRF) as a strong, tuning-free baseline that handles both exact terms (IDs, numbers) and semantic paraphrases.
- Address lost chunk context before scaling complexity: test Contextual Retrieval (with a small, fast LLM) or Late Chunking before adopting heavier tree (RAPTOR) or graph (GraphRAG) indexes.
- Evaluate retrieval and end-to-end quality rigorously using metrics like hit@k, failed@k, NDCG@k, MRR, and Recall@k alongside failure-mode analysis (stale indexes, conflicting evidence, prompt injection).
- Add a lightweight evaluator (CRAG pattern) or agentic retry loop if single-shot retrieval suffers from compound errors.

## Open Questions and Caveats
- **Manual caption transcription errors:** Although marked as manual English CC, several technical terms appear mis-transcribed in the captions:
  - "BERT" at [16:40](https://www.youtube.com/watch?v=psLc-46GqY0&t=1000s) described as an "earlier encoder-decoder architecture" (likely **BART**, as used in the original RAG paper).
  - "agenetic" for **agentic**; "trunk" / "trunking" for **chunk** / **chunking**; "cobalt" ([1:05:56](https://www.youtube.com/watch?v=psLc-46GqY0&t=3956s)) for **ColBERT**; "RPATOR" ([38:16](https://www.youtube.com/watch?v=psLc-46GqY0&t=2296s)) for **RAPTOR**; "graph rank" ([39:51](https://www.youtube.com/watch?v=psLc-46GqY0&t=2391s)) for **GraphRAG**.
  - "maxim" ([1:06:13](https://www.youtube.com/watch?v=psLc-46GqY0&t=3973s)) for **MaxSim**; "reciprocal rank function" ([1:01:04](https://www.youtube.com/watch?v=psLc-46GqY0&t=3664s)) for **Reciprocal Rank Fusion**; "Recalk@k" ([58:15](https://www.youtube.com/watch?v=psLc-46GqY0&t=3495s)) for **Recall@k**; "key" ([10:18](https://www.youtube.com/watch?v=psLc-46GqY0&t=618s)) for **K**.
  - "all N hops here log N" ([47:38](https://www.youtube.com/watch?v=psLc-46GqY0&t=2858s)) for **$O(\log N)$**; "greet the hope" ([47:18](https://www.youtube.com/watch?v=psLc-46GqY0&t=2838s)) for **greedy hop**; "parental analysis" ([43:40](https://www.youtube.com/watch?v=psLc-46GqY0&t=2620s)) for **Pareto analysis**; "in impact negative" ([59:05](https://www.youtube.com/watch?v=psLc-46GqY0&t=3545s)) for **in-batch negatives**; "spatial reflection tokens" ([1:09:35](https://www.youtube.com/watch?v=psLc-46GqY0&t=4175s)) for **special reflection tokens**.
- **Missing visual context:** Slide equations, benchmark tables (e.g., exact dataset scores for DPR, ColBERT, Search-R1), and architectural diagrams are referenced verbally ("this figure", "this line") and cannot be verified from captions alone.
- **Unresolved questions:** Several audience questions had `[INAUDIBLE]` segments, and the speaker deferred deep dives on RL (PPO/GRPO) and agent safety/prompt injection to later lectures.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Dynamic index updates ([08:21](https://www.youtube.com/watch?v=psLc-46GqY0&t=501s)): `"when the facts change, you update the index, not the weights."`
  2. Hybrid contextual retrieval error reduction ([33:47](https://www.youtube.com/watch?v=psLc-46GqY0&t=2027s)): `"the hybrid approach. It also drops from 5 to 2.9."`
  3. BM25 requires no training or vectors ([50:47](https://www.youtube.com/watch?v=psLc-46GqY0&t=3047s)): `"no training, no vector, and it's very hard to beat on exact term representation."`
- Not covered: visuals, slides, speaker identity.
