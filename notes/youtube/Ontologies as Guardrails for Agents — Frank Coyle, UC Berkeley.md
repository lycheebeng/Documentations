---
title: "Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=438fSpJ-FjE
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: allowed model (not runtime-verified)
transcript: auto-generated, en
tags: [ontologies, agents, guardrails, neurosymbolic-ai, knowledge-graphs, shacl, sparql, hooks]
---

# Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley

## TL;DR
Frank Coyle argues that because LLMs are probabilistic systems operating in embedding space rather than factual databases, reliable agentic systems require **neurosymbolic AI**: probabilistic reasoning on the inside paired with formal ontological constraints on the outside. By viewing the agent `while` loop as a data flow—exposed in modern agent frameworks via lifecycle hooks—developers can insert validation guardrails before and after tool calls. He walks through a practical ladder from taxonomy to ontology (RDFS, OWL), knowledge graphs, and enforcement tools (Pydantic, SHACL, SPARQL, SWRL, ODRL, PROV-O), advising teams to jump-start ontologies by borrowing terms from established vocabularies like FOAF, schema.org, and SKOS. The talk is aimed at AI engineers building tool-using agents who want deterministic structure and policy enforcement around probabilistic models.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Neurosymbolic AI pairs probabilistic LLMs on the inside with formal ontological constraints on the outside (*speaker claim*) | Contrasts the agentic AI lineage (McCarthy, Minsky) with formal ontologies (Aristotle, Quine, Gruber) | [02:55](https://www.youtube.com/watch?v=438fSpJ-FjE&t=175s) |
| LLMs do not store facts; hallucinations are an inherent property of probabilistic latent-space reasoning (*speaker claim*) | Embeddings (e.g., 4,096 numbers) represent points in multi-dimensional space rather than database lookups | [03:52](https://www.youtube.com/watch?v=438fSpJ-FjE&t=232s) |
| LLMs become powerful—and risky—because they control Turing-complete agent loops (*speaker claim / cited source*) | Cites Böhm–Jacopini theorem (sequence, conditionals, loops) and quotes Boris Cherny and Peter Steinberger on writing agent loops | [06:24](https://www.youtube.com/watch?v=438fSpJ-FjE&t=384s) |
| Modeling the agent loop as a data flow reveals hook points to insert guardrails between steps (*speaker claim*) | Shows `while` loop checking stop reasons (`tool_use`) and frontier model hooks (`UserPromptSubmit`, `PreToolUse`, `PostToolUse`, permission requests) | [09:09](https://www.youtube.com/watch?v=438fSpJ-FjE&t=549s) |
| Agreeing on shared definitions (taxonomy) is the prerequisite before building an ontology or knowledge graph (*speaker claim*) | "Is a hot dog a sandwich?" anecdote from Chicago where missing buns and bread slices sparked a marital debate | [14:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=847s) |
| Unlike relational ER diagrams, knowledge-graph relations are first-class entities that can carry provenance (*speaker claim*) | An `orders` relationship can itself have `creator`, creation time, and source metadata attached | [23:18](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1398s) |
| Existing vocabularies and W3C/Python tools provide ready-made building blocks for agent guardrails (*speaker claim*) | References FOAF, schema.org, SKOS, RDFS, OWL, Pydantic, SHACL, SPARQL, SWRL, ODRL, PROV-O, and Onto Explorer | [18:06](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1086s) |

## Section Breakdown

### [00:13] Two Lineages of AI and Why LLMs Need Guardrails
- Compares the current AI wave to the 1983 West Coast Computer Fair (Intel 8080, Motorola 6502, Apple II), shifting focus from hardware chips to what chips enabled: LLMs.
- Frames AI as merging two lineages: **agentic AI** (John McCarthy, Marvin Minsky's *Society of Mind*) and **ontologies** (Aristotle's theory of being, Quine, Tom Gruber's "formal specification of a shared conceptualization").
- Explains that LLMs are "brains in a box" (tokens in, tokens out) operating over multi-dimensional embedding spaces rather than fact databases, so hallucination is structural rather than a bug.
- **Why** this approach was chosen and the problem it solves: Neurosymbolic AI addresses the unreliability of purely probabilistic outputs by wrapping them in logical constraints.
- **Trade-offs / alternatives:** Not discussed.

### [05:44] Agent Loops as Data Flows and Hook Guardrails
- Explains why LLMs trigger concern despite being "brains in a box": they control loops. Cites the Böhm–Jacopini theorem (sequence, conditionals, and loops suffice for Turing computability) and notes practitioners like Boris Cherny and Peter Steinberger frame agent engineering as designing loops.
- Walks through the Python agent loop: user prompt + available tool definitions are tokenized and sent to the LLM; the LLM returns a `stop_reason` (e.g., `tool_use` with tool name and parameters); host code executes the tool and feeds results back.
- Reframing the `while` loop as a 1960s-style data flow diagram exposes insertion points to validate tool inputs and output semantics.
- Points out that frontier agent harnesses (such as Claude) expose this via **hooks** (`SessionStart`, `SessionEnd`, `UserPromptSubmit`, `PermissionRequest`, `PreToolUse`, `PostToolUse`) without modifying core loop code.
- **Why** this approach was chosen and the problem it solves: Hooks let engineers enforce input/output checks and policies at exact loop boundaries without rewriting the underlying agent runtime.
- **Trade-offs / alternatives:** Notes that hook APIs (e.g., Anthropic/Claude) change over time, so teams must be careful about version drift.

### [13:23] The Ontology Ladder and the "Ontology Pick and Roll"
- Uses the "Is a hot dog a sandwich?" question (and a Chicago barbecue anecdote) to show that teams must first agree on definitions and synonyms before encoding rules.
- Presents a four-step ladder:
  1. **Taxonomy** (agreed glossary and synonyms)
  2. **Ontology** (classes, attributes, and hierarchies enabling reasoning)
  3. **Knowledge Graph** (concrete domain facts/triples)
  4. **Guardrails** (enforced constraints and rules)
- Introduces the **"ontology pick and roll"**: pick established terms from existing ontologies (FOAF, schema.org, SKOS, provenance) rather than inventing names from scratch, combining top-down domain experts and bottom-up customer terminology.
- Demos/mentions **Onto Explorer** (on Code Supreme AI), a tool that accepts a domain description or documents and surfaces matching existing ontologies and term counts.
- **Why** this approach was chosen and the problem it solves: Naming and starting from a blank slate are major adoption barriers; reusing standard vocabularies accelerates ontology creation and avoids the scaling limits of 1980s expert systems (since organizations only encode their own domain rules).
- **Trade-offs / alternatives:** Contrasts with legacy expert systems that failed to scale when trying to encode broad general expertise; not discussed further for alternative schema formats.

### [20:31] Formal Reasoning, Guardrail Tools, and Governance
- Explains ontology mechanics: class hierarchies (`EliteCustomer` -> `Customer` -> `Person`), **RDFS** (`domain` and `range` on `orders` infer types to generate RDF triples), and **OWL** (`transitive` properties like geographic containment, `inverse` properties like `orders`/`orderedBy`, `functional` properties, and `owl:sameAs` for entity merging).
- Highlights that in knowledge graphs, relationships are first-class entities that can hold their own metadata (creator, timestamp, source) for provenance.
- Summarizes the guardrail tooling stack:
  - **Pydantic**: input/output structure and regex validation (e.g., refund field formatting).
  - **SHACL**: shape validation for JSON/graph data (`minCount`, `maxCount`, structural constraints).
  - **SPARQL**: querying the knowledge graph to verify whether a claim holds.
  - **SWRL**: logical rules for policy enforcement.
  - **ODRL** and **PROV-O**: policy/rights governance and provenance tracking.
- Closes with Sister Corita Kent's rule ("There's no win and no fail, only make," popularized by John Cage).
- **Why** this approach was chosen and the problem it solves: Combines schema validation, shape constraints, graph queries, and logical rules to catch malformed or policy-violating LLM outputs before execution.
- **Trade-offs / alternatives:** Contrasts knowledge-graph relations with traditional relational ER diagrams where relations merely link two entities and cannot carry their own attributes; alternatives to W3C stack not discussed.

## Concepts and Terminology
- **Neurosymbolic AI:** Combining probabilistic neural/LLM reasoning on the inside with formal logical/ontological constraints on the outside.
- **Ontology (Gruber's definition):** A formal specification of a shared conceptualization (classes, hierarchies, properties, and rules enabling reasoning).
- **Taxonomy:** The foundational glossary layer defining domain terms and synonyms before formalizing classes.
- **Knowledge Graph:** The layer of concrete domain facts (subject–predicate–object triples) structured by an ontology.
- **Hooks:** Event callbacks in an agent loop (e.g., `PreToolUse`, `PostToolUse`, `UserPromptSubmit`) where guardrails can intercept and validate behavior.
- **RDFS (RDF Schema):** Vocabulary for defining class hierarchies and property `domain`/`range` to infer new triples.
- **OWL (Web Ontology Language):** Ontology language supporting richer logical properties such as transitivity, inverses, functional properties, and `owl:sameAs`.
- **Provenance:** Tracking the origin, creator, activity, and timestamp of entities and relationships.

## Tools, Resources, References
- **Onto Explorer / Code Supreme AI:** Speaker's web tool for matching domain descriptions/documents to existing ontologies.
- **Existing Ontologies:** `schema.org`, **FOAF** (Friend of a Friend), **SKOS** (auto-captioned as "SCOs"), **PROV-O**, **ODRL**.
- **Validation & Reasoning Stack:** **Pydantic**, **SHACL** (auto-captioned as "Shackle"), **SPARQL** (auto-captioned as "Sparkle"), **SWRL** (auto-captioned as "Swirl"), **RDFS**, **OWL**.
- **References:** Aristotle (*theory of being*), W. V. O. Quine, Tom Gruber, John McCarthy, Marvin Minsky (*Society of Mind*), Böhm–Jacopini theorem (auto-captioned as "Beam and Jacopini"), Boris Cherny, Peter Steinberger, Sister Corita Kent / John Cage, John Coltrane (*A Love Supreme*).

## Action Items
- Model your agent's `while` loop as a data flow and attach validation logic to lifecycle hooks (`UserPromptSubmit`, `PreToolUse`, `PostToolUse`) rather than hardcoding checks inside the core loop.
- Start a domain glossary/taxonomy with stakeholders (and customer queries) to resolve ambiguous terms before writing agent rules.
- Reuse standard terms from `schema.org`, FOAF, SKOS, or PROV-O (e.g., via Onto Explorer) instead of inventing a custom vocabulary from scratch.
- Enforce deterministic boundaries around LLM tool calls using Pydantic (field/regex validation), SHACL (shape/cardinality constraints), SPARQL (fact verification), and SWRL/ODRL (policy rules).

## Open Questions and Caveats
- **Likely auto-caption mis-transcriptions:**
  - `[06:24]` "Beam and Jacopini" → **Böhm and Jacopini** (structured program theorem).
  - `[07:14]` "Open Law" → likely **OpenClaw** (Peter Steinberger).
  - `[11:27]`, `[24:27]`, `[25:01]` "Sparkle" → **SPARQL**; "Shackle" → **SHACL**.
  - `[15:33]` "technology" → speaker self-corrected to **taxonomy**.
  - `[18:27]`, `[19:47]` "SCOs" → **SKOS**.
  - `[18:40]`, `[26:07]` "TO Explorer" / "Anto Explorer" → **Onto Explorer**.
  - `[18:53]` "JS people" → likely **jazz people** (reference to John Coltrane's *A Love Supreme*).
  - `[24:33]` "Swirl" → **SWRL**; `[24:46]` "pedantic" → **Pydantic**.
- **Unresolved / not covered:** No concrete latency benchmarks, code-level integration demos of SHACL/SPARQL inside an agent hook, or failure-recovery strategies when a guardrail rejects a tool call are shown in the transcript.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. `[03:13]` "probabilistic reasoning on the inside, logical constraints on the outside."
  2. `[04:41]` "Hallucinations are not a flaw. They're part of the system because they're probabilistic."
  3. `[09:38]` "the opportunity to put your guard rails between the steps of the loop."
- Not covered: visuals, slides, speaker identity.
