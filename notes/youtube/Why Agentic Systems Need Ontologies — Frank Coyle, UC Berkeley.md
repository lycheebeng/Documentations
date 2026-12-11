---
title: "Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=Sir59K8ZDPU
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-12-01
model: "caller-asserted allowed model (not runtime-verified)"
transcript: auto-generated, en
tags: [agents, ontologies, neuro-symbolic-ai, knowledge-graphs, rdfs, owl, pydantic, guardrails]
---

# Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley

## TL;DR
Frank Coyle (UC Berkeley) argues that probabilistic LLM-based agents need formal ontologies—explicit representations of domain entities, properties, and relationships—to act as deterministic guardrails inside agentic loops. Combining neural LLMs with symbolic knowledge graphs and rule/constraint systems (neuro-symbolic AI) prevents agents from drifting, hallucinating invalid states, or executing harmful actions. Practically, he recommends pairing Pydantic for input type validation ("at the door") with RDFS/OWL-backed ontology validators ("at the ledger") before allowing side effects. The talk is aimed at AI engineers and developers building tool-using agent loops.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| CS degrees no longer guarantee jobs due to AI, making hands-on building ("making") essential | Speaker's 30–35 years in CS education; cites Sister Corita Kent / John Cage's "there's only make" (*speaker claim*) | [00:32](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=32s) |
| Writing and drawing by hand engages more sensory systems and accelerates learning compared to typing | Speaker's neuroscience background and teaching advice (*speaker claim*) | [01:38](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=98s) |
| An ontology is "a formal specification of a shared conceptualization" that gives agents a shared domain model | Cites Tom Gruber (1993), Aristotle, and Quine (*cited source*) | [03:39](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=219s) |
| Neuro-symbolic AI pairs probabilistic LLMs with symbolic ontologies to keep LLMs on guardrails | Contrasts probabilistic hallucination with formal graph/rule constraints (*speaker claim*) | [04:24](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=264s) |
| Graph databases avoid the rigid schema-migration overhead of relational tables | Adding a new entity, property, or relationship attaches to the graph without redoing tables (*speaker claim*) | [05:42](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=342s) |
| RDFS and OWL enable inference and constraint checking outside the core graph data | Examples: `domain`/`range` inference (`Bob teaches Scooter`), transitive `ancestor`, functional `has father` (*demonstrated* conceptually) | [10:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=602s) |
| Agent loops complete the Turing-completeness triad (sequence, conditionals, iteration) but introduce drift, infinite-loop, and token-cost risks | Cites Böhm and Jacopini (1966) and Alan Turing (*cited source* / *speaker claim*) | [12:42](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=762s) |
| Validating tool inputs with Pydantic and tool outputs against an ontology prevents real-world agent errors | Claude `while True` tool-use loop example; e-commerce errors like double refunds, payouts to support reps, or `"probably shipped"` (*demonstrated* in slides/code) | [14:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=863s) |

## Section Breakdown

### [00:12] Introduction, CS Education Context, and Learning Philosophy
- Frank Coyle introduces himself as a UC Berkeley educator with 30–35 years in computer science and notes that AI has disrupted the traditional CS-degree-to-job pipeline, making AI and agents central.
- He shares an educational philosophy attributed to Sister Corita Kent (popularized by John Cage): *"Nothing is a mistake. There is no win. There's no fail. There's only make."* He also advises writing and drawing in a physical notebook rather than only typing.
- **Why:** To encourage hands-on experimentation ("making") and deeper cognitive/sensory engagement when learning rapidly changing AI tooling.
- **Trade-offs / alternatives:** Contrasts hands-on making and physical note-taking with passive reading and keyboard-only typing.

### [02:18] Historical Lineages: Agents, Ontologies, and Neuro-Symbolic AI
- Traces "agents" (systems that perceive, decide, and act) back to 1956 AI pioneers (John McCarthy, Oliver Selfridge, Marvin Minsky's *Society of Mind*).
- Traces "ontologies" from Aristotle's categories of being through Quine to Tom Gruber (1993), defining an ontology as a formal specification of a shared conceptualization.
- Frames current agentic engineering as **neuro-symbolic AI**: combining probabilistic neural/LLM systems with symbolic AI (rules and knowledge graphs) so hallucinations—which he calls a creative feature of LLMs—stay within domain guardrails.
- **Why:** Purely probabilistic LLMs cannot be trusted to stay within strict domain boundaries on their own; symbolic representations provide formal guardrails.
- **Trade-offs / alternatives:** Pure symbolic expert systems from the 1980s failed to scale and led to an AI winter, while early 1960s neural networks lacked GPU compute until Nvidia's gaming GPUs enabled scaling. Combining both approaches addresses each paradigm's weakness.

### [05:23] Building Ontologies: Graph Databases, Top-Down vs. Bottom-Up, and Existing Taxonomies
- Explains ontologies simply as entities, properties, and relationships, noting that graph databases emerged because relational tables are too rigid when schemas evolve.
- Contrasts two construction approaches: **top-down** (domain experts define entities like purchase orders, customers, and representatives upfront) and **bottom-up** (extracting entities and relationships from ongoing interactions like customer reactions).
- Recommends reusing established taxonomies rather than reinventing the wheel: `schema.org`, `FOAF` (Friend of a Friend), `Dublin Core`, and `DBpedia` (underlying Wikipedia).
- **Why:** Reduces modeling effort and leverages 15–20 years of standardized vocabularies.
- **Trade-offs / alternatives:** Top-down expert modeling echoes 1980s expert systems (which struggled to scale), whereas bottom-up modeling incrementally grows the graph from real interactions; existing ontologies trade custom specificity for immediate interoperability.

### [10:02] Inference and Constraints with RDFS and OWL
- Shows how auxiliary semantic web technologies—**RDFS** and **OWL**—sit alongside a graph to derive new facts and enforce constraints:
  - **RDFS `domain` and `range`:** Defining `teaches` with domain `teacher` and range `student` (plus `teacher` subclass of `person`) lets the system infer from *"Bob teaches Scooter"* that Bob is a teacher and person, and Scooter is a student.
  - **OWL transitive properties:** If `ancestor` is transitive and Sue is ancestor of Mary and Mary of Ann, Sue is inferred as ancestor of Ann.
  - **OWL functional properties:** Properties allowing only one value (e.g., `has father`). If both `Bob` and `BB` are listed as Jim's father, the reasoner infers they refer to the same individual.
- **Why:** Enables automatic knowledge augmentation and entity/constraint validation without hardcoding every derived fact in the graph.
- **Trade-offs / alternatives:** Not discussed.

### [12:18] Agentic Loops, Turing Completeness, and Code Walkthrough
- Connects modern agent loops to Böhm and Jacopini (1966), who showed any language with sequence, conditionals, and loops is Turing-complete. Agent loops give LLMs that computational completeness—along with classic loop hazards: infinite loops, multi-agent drift, and runaway token costs.
- Walks through a Python `while True` Claude agent loop: the LLM cannot execute tools itself; it emits a `stop_reason` of `tool_use` with proposed parameters, and the host program executes the tool.
- Proposes inserting validation around tool execution: **Pydantic** for input parameter typing ("at the door") and an **ontology validator/reasoner** for checking results ("at the ledger"), keeping agents free of direct side effects until validated (or escalating to a human-in-the-loop).
- **Why:** Python is dynamically typed and LLMs are probabilistic; separating proposal from execution and validating both boundaries prevents invalid or costly side effects.
- **Trade-offs / alternatives:** Purely unchecked agent loops or raw English/prompt-based checks are highlighted as error-prone; human-in-the-loop is mentioned as a fallback when ontology validation fails.

### [18:45] Practical OWL Guardrails and Closing
- Gives concrete e-commerce/support examples caught by OWL constraints:
  - Preventing a second refund on the same order (functional/cardinality constraint).
  - Blocking a payout sent to a support desk instead of a buyer (`owl:disjointWith` separating `Customer` and `SupportRep`).
  - Rejecting invented status values like `"probably shipped"` by constraining status to an enumeration (`paid`, `shipped`, `refunded`).
- Closes at `[20:00]`–`[21:17]` by reiterating ontology-based reasoners as LLM guardrails, repeating the *"only make"* motto, and sharing his contact (`coyle@berkeley`, auto-captioned as `coil@burkly`) and site `codesupreme.ai` (named after John Coltrane's *A Love Supreme*).
- **Why:** Illustrates how formal constraints catch subtle business-logic failures that natural-language prompts struggle to enforce reliably.
- **Trade-offs / alternatives:** Enforcing these rules in plain English prompts is described as "very tricky" and unreliable compared to formal OWL constraints.

## Concepts and Terminology
- **Agent:** A system that perceives, decides, and acts; in modern LLM systems, implemented as a loop calling an LLM and executing requested tools.
- **Ontology:** A formal specification of a shared conceptualization (Gruber, 1993), practically modeled as entities, properties, and relationships in a graph.
- **Neuro-symbolic AI:** Combining neural networks/LLMs (probabilistic) with symbolic AI such as rule-based systems and knowledge graphs (deterministic).
- **RDFS (RDF Schema):** Vocabulary/schema layer supporting inferences such as `domain`, `range`, and class hierarchies.
- **OWL (Web Ontology Language):** Logic layer for ontologies supporting transitive, functional, and disjoint properties (speaker refers to it as "web object language").
- **Functional property:** An OWL property that can have at most one value for a given entity (e.g., `has father`, or one refund per order).
- **Disjoint property / classes:** An OWL constraint stating two entity types (e.g., `customer` and `support rep`) cannot overlap.
- **Turing completeness:** Ability of a system with sequence, conditionals, and loops to compute any computable function (citing Böhm & Jacopini, 1966).
- **Pydantic:** Python library used to enforce static-like data types on tool/agent parameters.

## Tools, Resources, References
- **Ontologies / Taxonomies:** `schema.org`, `FOAF` (Friend of a Friend), `Dublin Core`, `DBpedia`
- **Semantic Web Standards:** `RDFS`, `OWL`
- **Libraries / APIs:** `Pydantic`, Claude agent / Anthropic tool-use API (`stop_reason` / `tool_use` loop in Python)
- **Thinkers / Literature Cited:** Sister Corita Kent, John Cage, John McCarthy, Oliver Selfridge, Marvin Minsky (*Society of Mind*), Aristotle, W. V. O. Quine, Tom Gruber (1993), Böhm & Jacopini (1966), Alan Turing, John Coltrane (*A Love Supreme*)
- **Speaker Website:** `codesupreme.ai`

## Action Items
- Define a domain ontology (entities, relationships, and allowed values) or reuse existing vocabularies (`schema.org`, `FOAF`, `Dublin Core`) before deploying tool-using agents in production.
- Add **Pydantic** schemas at the tool-input boundary to enforce strict parameter types in Python agent loops.
- Insert an **ontology/reasoner validation step** after tool/LLM responses and before database writes or external side effects, routing failed validations back to the LLM or to a human-in-the-loop.
- Keep agents side-effect-free ("pure") until proposed state transitions pass ontology constraints (e.g., disjoint roles, valid status enums, single-refund rules).

## Open Questions and Caveats
- **Auto-caption mishearings (flagged, not silently corrected):**
  - `[03:37]` `"Von Quine"` likely refers to philosopher W. V. O. Quine.
  - `[07:06]` `"future world project"` in late-1980s Japan likely refers to Japan's Fifth Generation Computer Systems project.
  - `[10:14]` / `[11:48]` `"Scooter"` and `"BB"` are likely auto-caption transcriptions of example names.
  - `[18:58]` Speaker says `"web object language"` for OWL (standard expansion is Web Ontology Language).
  - `[20:39]` `"coil@burkly"` is an auto-caption rendering of the speaker's UC Berkeley email (`coyle@berkeley...`).
- **Missing implementation detail:** The talk shows a conceptual Python `while True` loop and high-level OWL constraint examples, but does not provide a runnable repository, specific ontology reasoner library (e.g., `owlready2`, `rdflib`), or latency/benchmark numbers.
- **Duration and publication date:** Unavailable from the transcript extractor.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Gruber's definition of ontology ([03:51](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=231s)): *"It is a a formal specification of a shared conceptualization."*
  2. Token cost risk of agent loops ([14:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=842s)): *"Token counts crank up as the loops continue."*
  3. Validation architecture pattern ([18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103s)): *"Pydantic at the door, ontology at the ledger"*
- Not covered: visuals, slides, speaker identity.
