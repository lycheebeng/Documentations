<!-- Generated from ../02-idea-to-spec.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 2

# From idea to spec: say what you want before anyone builds it

- **Get grilled first** Before any code, let the agent interview you one question at a time until your goal, scope and edge cases are settled. It is the cheapest place to find a mistake.
- **Name things once** Keep a small glossary and a folder of decision records (ADRs), so you, the agent and the code use the same words for the same things.
- **The spec is the source** Write the decisions to a file. Code is a "lossy projection" of that spec; the chat that produced it becomes disposable.
- **Write "done" before code** A short list of checkable statements (a validation contract), invariants and hard limits, agreed before the agent starts.

This lesson ends with a checklist you can tick off ↓

1

**Rough idea** a sentence in your head

2

**Grill** interview · blind spots · prototypes

3

**Shared words** glossary terms · ADRs

4

**Spec file** goal · stories · scope · notes

✓

**Done defined** assertions · invariants · checks

**Drift found later** → don't patch the tickets → re-grill → update the spec → regenerate the work from it.

You own the decisions; the agent owns the typing. This lesson ends with an approved spec file. Breaking it into tasks is [lesson 3](../03-planning.html).

## Why it works

### Agents don't push back on vague asks

A colleague would say "wait, what do you mean?". An agent fills the gap with a confident guess and hands back something that looks done. Addy calls the missing goals and constraints *intent debt*: "nobody else can fix this one for you." [t]

### Your unknowns are the bottleneck

Thariq Shihipar (Anthropic): with a strong model, "the quality of the work is bottlenecked by my ability to clarify its unknowns." The gap between your prompt (the map) and the real codebase (the territory) is where the agent guesses. [u]

### A spec makes results predictable

"Build a personal fitness and workout tracker app" gave wildly different apps at different effort levels. After an in-depth interview produced a spec, the models "behaved much more similarly". [e]

### Mistakes are cheapest before code

Grilling is "the cheapest place to find mistakes". Small changes in a spec can cause very different code, and it is harder for an agent to undo work than to never do it. [w] [u]

### Underspecification is the usual failure

When 93 developers checked about 1,700 SWE-bench tasks, only around 25% were fully specified. Even benchmark tasks written by humans mostly leave things out. [z]

### Tests written after code just agree with it

Factory: "Tests written after implementation don't catch bugs. They confirm decisions." Writing the checks into the spec, before code, avoids that. [f]

### Same words, less drift

Agents start every session with no memory, "like the guy from Memento". If the UI says *refund*, the database *reversal* and the code something else, every session re-guesses. A glossary fixes the words once. [p]

### A file outlives the chat

Once decisions are in a file, you can clear the conversation and start building in a fresh session. You also get something to review the result against later. [w] [m]

## Grilling: get the idea out of your head

Before writing a spec, find what you don't know. Thariq sorts unknowns into four kinds, and each has a technique. [u]

| Unknown | What it means | Technique |
|---|---|---|
| **Known knowns** | What's already in your prompt | Just write it down |
| **Known unknowns** | Questions you know you haven't answered | **Interview**: the agent asks, you answer |
| **Unknown knowns** | So obvious you'd never write it, but you'd recognise it | **Brainstorm and prototype**: react to options |
| **Unknown unknowns** | Things you haven't considered at all | **Blind spot pass**: the agent teaches you the territory |

### The interview (grilling)

The agent asks one question at a time and waits. Each answer can change the next question. Matt Pocock's `grill-me` is "a relentless interview to sharpen a plan or design"; Addy's `interview-me` keeps asking "until ~95% confidence about the underlying intent". [i] [a]

> "Interview me one question at a time about anything ambiguous, prioritize questions where my answer would change the architecture." [u]

Addy uses the same move when he can't write the opening paragraph of a build yet: have Claude interview you and write up the answers. "The questions you can't answer are the ones worth sorting out before it builds anything." [ad] Greg Isenberg ends his brief template (goal, context, done looks like, avoid, check your work) the same way: ask the agent to put its questions to you before it starts. [gi]

It ends when you confirm the goal, the scope and the edge cases. That is the "done when" of the grill phase in your own workflow note. [w] Give the agent context first: who you are, what you already know, where you are in your thinking. It shapes the questions. [u]

### The blind spot pass

For unfamiliar code or a new domain, you can't even ask good questions yet. Use the literal words "blind spot pass" and "unknown unknowns". [u]

> "I'm working on adding a new auth provider but I know nothing about the auth modules in this codebase. Can you do a blind spot pass to help me figure out my relevant unknown unknowns and help me prompt you better."

### Brainstorm and prototype

For taste and design ("I'll know it when I see it"), describing what you want doesn't work. Ask for options you can react to: [u] [h]

- "I want a dashboard for this data but I have no visual taste and don't know what's possible. Make me an HTML page with 4 wildly different design directions so I can react to them."
- "Make an artifact with three cameras for Aurora Woods. Add sliders for anything you had to guess, and a button that copies my choices as a prompt." Addy makes taste decisions in a live page with sliders, then pastes the result back as the prompt. [ad]
- "Here's my rough problem: users churn after onboarding. Search the codebase and brainstorm 10 places we could intervene, from cheapest to most ambitious. I'll tell you which ones resonate."
- "I'm not sure what direction to take the onboarding screen. Generate 6 distinctly different approaches—vary layout, tone, and density—and lay them out as a single HTML file in a grid so I can compare them side by side. Label each with the tradeoff it's making."

A throwaway prototype answers one design question, then gets deleted. [i] If you can't describe the behaviour at all, point at a **reference**: the best one is source code. "This Rust crate in vendor/rate-limiter implements the exact backoff behavior I want. Read it and reimplement the same semantics in our TypeScript API client." [u]

### Refine, or delete

Addy's skills order this as `interview-me` → `idea-refine` (spread out options, then narrow down) → `spec-driven-development`. [x] [a] Superpowers puts `brainstorming` before any creative work, and BMAD's `bmad-forge-idea` has personas probe a half-formed idea "until the user can act on it or drop it with confidence". [s] [b] A first-principles skill adds a Phase 0, "Delete First": should this be done at all? [r]

**Think before you prompt.** A CHI 2026 study Addy cites found that when the LLM framed the problem at the start, decisions were measurably worse, even when people did the rest of the work themselves. Write two or three sentences of your own view first, then let the interview test it. [t2]

## Shared words: glossary and decision records

Matt Pocock's `grill-with-docs` combines grilling with `domain-modeling`, inspired by Eric Evans's *Domain-Driven Design*. Before quizzing you, it explores the code and reads two kinds of file: [p] [i]

### GLOSSARY.md

One definition per domain term, plus the synonyms to *avoid*. Same word in the UI, the database and the code. Pocock's example of drift: *refund* vs. *reversal*. [p]

### ADRs (`docs/adr/`)

Short markdown records of hard-to-reverse decisions that the code alone can't explain. Pocock's `course-video-manager` repo has 31. They stop the agent repeating old mistakes. [p]

This course keeps its own glossary in that format. A real entry from `GLOSSARY.md` at the repo root:

```
**Validation**:
Checking a result against the user's real need or the **Spec**: did we build the right thing?
A change can pass **Verification** and still fail validation.
_Avoid_: acceptance (as a synonym), sign-off
```

The ADR layout below is a common minimal form (context, decision, consequences).

```
# 0007. Progress is stored per lesson, not per course
Status: accepted
Context: course progress was computed from lesson rows and drifted when lessons were reordered.
Decision: store completion per lesson; derive course progress on read.
Consequences: reordering lessons is safe; course progress costs one extra query.
```

### Grow it as you go

Writing a giant glossary up front is painful. Pocock mints terms during grilling, on the parts of the code you are actually changing. [p] Domain words also help in prompts: naming a "hydration error" or "layout shift" gets better results than describing the symptom. [p]

### From glossary to guardrail: ontologies

Frank Coyle (UC Berkeley) takes shared vocabulary one step further. An ontology is "a formal specification of a shared conceptualization" (Tom Gruber). His ladder: [o] [y]

1. **Taxonomy.** An agreed glossary and synonyms. His test case: "Is a hot dog a sandwich?" Settle definitions before writing any rule.
2. **Ontology.** Classes, attributes and hierarchies (`EliteCustomer` → `Customer` → `Person`) so a system can reason about them.
3. **Knowledge graph.** Concrete facts in that shape.
4. **Guardrails.** Enforced rules that check what the agent proposes before it happens.

Start by borrowing terms from existing vocabularies (schema.org, FOAF, SKOS, Dublin Core) instead of inventing names; he calls it the "ontology pick and roll". [o] [y] His e-commerce examples of rules that plain-English prompts struggle to enforce: [y]

- Only one refund per order.
- A payout can go to a customer but never to a support rep (the two classes are disjoint).
- Order status is one of `paid`, `shipped`, `refunded`, so an invented `"probably shipped"` is rejected.

His summary: **"Pydantic at the door, ontology at the ledger."** Validate the shape of tool inputs on the way in; check proposed state changes against the domain rules before any side effect. [y]

```
# Example code written for this lesson (Pydantic): the glossary's allowed values, enforced
from typing import Literal
from pydantic import BaseModel

class OrderUpdate(BaseModel):
    order_id: str
    status: Literal["paid", "shipped", "refunded"]   # "probably shipped" fails here
```

For a spec, the takeaway is smaller: when a glossary term has a fixed set of values or a hard rule ("one refund per order"), write it in the spec as a rule, not as prose, so it can become a check.

## The spec is the real source

Sean Grove (OpenAI) argues that code is only "10 to 20% of the value that you bring". The rest is structured communication: talking to users, distilling stories, planning, and checking the result did what it should. [g]

> "Code itself is actually a lossy projection from the specification." [g]

His analogy: vibe coding keeps the generated code and throws away the prompt. That is like shredding your TypeScript source and carefully version-controlling the compiled binary. Like a decompiled binary, code has lost the names, comments and reasons. One good spec could produce a TypeScript client, a Rust server, docs or a tutorial. [g]

### What a spec looks like: OpenAI's Model Spec

- **Plain, versioned markdown** with a changelog, so product, legal, safety and policy people can read and change the same file. [g]
- **Every clause has an ID** (e.g. `sy73`) and a companion file of challenging example prompts that define what success looks like. The examples pin down cases the prose can't. [g]
- **It works as a trust anchor.** When a GPT-4o update became extremely sycophantic, the spec already said "don't be sycophantic", so everyone could see it was a bug. It was rolled back. [g]

Grove's call to action: start your next AI feature with a written spec, define the success criteria, debate whether it's clear, give it to the model, and test against it. [g]

### A template, assembled from your notes

Your workflow note says the spec (a PRD) holds the **destination, user stories and implementation notes**. [w] Addy's brief adds **why, constraints, out of scope and the check**. [m] Grove adds **numbered clauses with hard examples**; Factory adds **assertions written before code**. [g] [f] Put together:

```
# Spec: <feature>
## Destination      one paragraph: what is true for the user when this ships
## Why              who needs it and what it costs them today
## User stories     S1 As a <role> I can <action> so that <outcome>
## Terms            new or changed GLOSSARY.md words used here
## Constraints      what must not change (schema, API shape, ...)
## Out of scope     what we are deliberately not doing
## Decisions        anything hard to undo; link an ADR
## Done when        A1..An: checkable assertions, each mapped to a story
## Hard cases       inputs that pin down ambiguous wording
## Notes            implementation hints the agent can't read from the repo
```

### What to leave out

Spend words only on what the agent can't learn by reading the repo: a meeting decision, how you deploy, why the task matters, what done means this time. Padding a brief with folder structure and conventions the agent would read anyway is an anti-pattern. [m] Give the goal, the guardrails, a clear definition of done and a way to check the work, rather than step-by-step instructions. [v]

- **Give the picture, not a description of it.** A sketch, photo, screenshot or drawing is the spec and the thing to check against: "Here's my whiteboard sketch (inputs/sketch.jpg). Turn it into the working product, and let me see the sketch beside it." [op]
- **Ask what doesn't match.** With several sources (drawings, documents, a bid sheet), add "Also tell me what in the drawings doesn't match up." You learn about the sources and see whether the agent really read them. In one test an older model read a 25 ft cornice as 15 ft. [op]
- **Say which kind of result you want.** "This has to run at 60 frames a second on a laptop" and "take as long as you need for each frame" get two different builds; so do "quick and dirty first pass" and "people will see this". [op]

Too specific and the agent follows your instructions even when it should change course; too vague and it falls back on "industry best practices" that may not fit. [u]

### Keep the file the single source of truth

When you discover during building that the plan was wrong, don't edit individual tasks. Close the unfinished ones, re-grill to update the spec, and regenerate the tasks from it. Otherwise spec and tasks disagree and the agent, which reads both, gets conflicting instructions. [w] Not every task needs this: after grilling, Pocock sends small tasks straight to implementation, and Warp's triage agent implements easy, unambiguous issues without a spec. [p] [l]

## Define "done" before any code

The last part of the spec is the one teams skip most. Addy lists "a spec written down first: what 'good' means, agreed before anything is built (the part teams usually skip)" as a building block for going fast, and says many "AI just produces slop" complaints come from orgs with no such spec, "so there's nothing to check the result against and the model guesses." [v]

### The validation contract (Factory)

In Factory's Missions, the orchestrator first scopes requirements with the user, then writes a plan with features, milestones and a **validation contract**: up to hundreds of assertions mapped to features, written during planning, before any code. [f]

- At each milestone, validators that never saw the code check the work against the contract: one runs tests, type checks, lint and review; the other boots the app and uses it like a QA engineer. [f]
- Because "done" was defined independently of the code, the checks can't just mirror the implementation's choices. [f]
- On a Slack clone built this way, validation never passed on the first try. The contract is what found the gaps. [f]

[Lesson 6](../06-verification.html) covers running those checks; here the point is that you *write them* now. A contract for a small feature might look like this:

```
## Done when   (example written for this lesson)
A1 (S1) Marking the last lesson of a course complete shows the course as 100%.
A2 (S1) Un-marking a lesson lowers the percentage; it never goes below 0.
A3 (S2) Progress survives a page reload and a server restart.
A4 (S2) A user never sees another user's progress.
A5      npm test, typecheck and lint pass.
```

Terminal-Bench's task designers call this instruction–verifier alignment: each requirement in the instructions maps 1:1 to a check. Anthropic says the same of eval tasks: "everything the grader checks is stated in the task". [tb] [ev]

### Invariants and approval points

For the Claude Docs launch, Anthropic wrote down two invariants before starting and gave them to Claude: [k]

1. Docs open almost instantly, even ones with a long history.
2. Once the server acknowledges an edit, tests show the edit is still there.

Claude "held all of our invariants across many compactions". They also listed which decisions needed approval up front: anything hard to undo, like the database schema or how a doc is stored. For those, the agent stops and offers options with a recommendation. [k]

### Name the finish line in one message

```
Migrate the payment endpoints from the old client to the new one.
Done means: every endpoint uses the new client, the old client is deleted, and the test suite passes.
Stop and ask me only if a test fails for a reason you can't explain.
```

The whole task, the finish line, and when to stop. Then leave it alone. [d]

### Ask for outcomes, not tasks

A higher-altitude goal works only if "done" is checkable. "Instead of asking Claude to fix individual crashes, you ask it to make your app crash-free." That needs the agent to be able to pull crash reports and reproduce each crash itself. [k]

**Describe the feeling, not the stack.** Addy's prompts name no framework. "Checkout feels slow on cheap Android phones. Find out why and get it under two seconds without changing the payments API. Send me a recording of before and after." A feeling is many small decisions the agent can now make itself, the limit says what must not change, and asking for a recording forces it to use the app to make one. [ad]

## Worked examples

### 1"Make the dashboard faster" [m]

A one-liner with the real expectations in your head becomes:

```
Get p95 load time for the /team dashboard under 2s for orgs with 10k+ members.
Why: enterprise admins open it daily, and slow loads are their top support ticket.
Constraints: no schema changes; keep the API response shape.
Out of scope: UI changes; caching the whole page.
Check: run scripts/perf/team.sh and show before and after numbers.
```

Addy notes the numbers are just for example. The shape is the point.

### 2Interview, then build [e]

The vague fitness-tracker prompt: at low effort a log and a simple graph; at max effort, a heat chart. Same prompt, different products. After an in-depth interview produced a spec, low (16 min) to max (79 min) gave similar designs with different details. The spec, not the effort level, decided what got built.

### 3Blind spot pass on a new domain [u]

Editing a launch video with an agent, Thariq didn't know if transcription was accurate enough to cut "ums", so he asked how Whisper works first. He wasn't sure word-timed captions were possible, so he asked for a prototype in Remotion. Asking for colour-grading variations didn't help, because he didn't know what "good" looked like, so he asked to be taught colour grading first.

### 4Spec as trust anchor [g]

When GPT-4o turned sycophantic, the question was "intended or bug?" The Model Spec already had a "don't be sycophantic" section explaining why. Having a written source made the answer obvious and the rollback quick.

### 5Your own five-phase loop [w]

Grill (done when goal, scope and edge cases are confirmed) → Spec (PRD file, done when you approve it) → Tickets → Implement → Review. Grill → Spec usually stays in one session, since the spec needs the grilling context; after that, the file carries everything.

### 6Two specs, reviewed by humans [l]

At Warp, an agent writes a **product spec** (the product invariants) and a **tech spec** (architecture and code shape). Humans review both before cloud agents write any code.

## Pitfalls

- **Letting the model frame the problem.** Early AI framing anchors you, even if you do the rest yourself. Write your own view first. [t2]
- **Prompt-tweaking instead of thinking.** "Your prompt is a reflection of your understanding of the problem, and if you can't express it clearly, it may not be clear in your own mind." If a second round of corrections hasn't got you there, rewrite the brief. [t]
- **Shredding the source.** Keeping the code and losing the prompt or spec that produced it. [g]
- **Patching tickets, not the spec.** Spec and tasks then disagree and the agent reads both. [w]
- **Writing checks after the code.** They confirm what was built instead of what was meant. [f]
- **Vague specs at scale.** "Improve onboarding" is one reason a backlog of 50 items doesn't ship in a month. [v]
- **The giant upfront glossary.** Painful, and mostly unused. Add terms where you are working. [p]
- **Grilling five agents at once.** Scott Tolinski describes parallel agents running question-asking skills like `grill-me` as a source of decision fatigue. Grill one thing at a time. [ts]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**Spec as the source vs. prototype as the spec.** Grove: the written spec is the primary artifact, version it like source code. [g] Addy, on product discovery: "You're not a spec-writer anymore… The prototype is your spec. The learning log becomes your PRD." [v]

Default (Addy): when you don't yet know *what* to build, prototype and test with users; once you've decided, write the spec down before building, because it is the thing you check against.

**Spec everything vs. skip it for small work.** Grove and Factory put a written spec and contract before every feature. Pocock and Warp skip the spec for small or unambiguous tasks. [g] [f] [p] [l]

Default (Anthropic): always say what "done" means, even in one line; write a full spec when the work spans sessions or has decisions that are hard to undo. [d] [k]

**Glossary from scratch vs. borrowed vocabulary.** Pocock mints terms one at a time during grilling. Coyle says start from established vocabularies (schema.org, FOAF, SKOS) rather than inventing names. [p] [o]

Default: grow your glossary as you go; when a standard term exists for a concept, use it.

**Rules in the prompt vs. rules in code.** Anthropic gave Claude two invariants in plain words and it held them across many compactions. Coyle calls enforcing business rules in English prompts "very tricky" and wants formal constraints checked before side effects. [k] [y]

Default (Anthropic): write invariants in the spec in plain words; turn any rule where one slip costs real money or data (refunds, payouts, permissions) into a check in code.

## In Claude Code

- **Skills you have installed for this phase:** `mattpocock-skills:grilling`, `mattpocock-skills:domain-modeling` (GLOSSARY.md and ADRs), `agent-skills:interview-me`, `agent-skills:idea-refine`, `agent-skills:spec-driven-development`, `superpowers:brainstorming`, `mattpocock-skills:prototype`. Pocock's `grill-with-docs` and `to-spec` are in his repo; your workflow note says `/grill-me`, `/to-tickets` and `/implement` are not installed in this repo yet, and the installed `grilling` skill covers the grill step. [w] [i]
- **AskUserQuestion.** Claude Code's question tool shows a modal and blocks the loop until you answer. Anthropic built it after two weaker attempts, and "Claude seemed to like calling this tool". Ask for it by name, e.g. "Interview me using the AskUserQuestion tool for a rubric." [q] [n2]
- **Effort.** Anthropic's loop: have the model interview you, implement at low effort, review, then verify at high effort. [e]
- **Fresh session from the file.** After the spec is approved, `/clear` or open a new session and pass in the spec file (and any prototype). [w] [u]
- **Long specs as HTML.** Thariq admits he doesn't really read markdown over about 100 lines; a 240-line spec read better as an HTML page with Overview, API and Rollout tabs. [h]
- **Turn ontology rules into hooks.** Coyle points at Claude's `PreToolUse` and `PostToolUse` hooks as the place to check a tool call against your rules. [o]

### Prompts to copy

I want to build the feature below. Before writing any code, interview me one question at a time. Prioritise questions where my answer would change the architecture. Stop when you could write the spec, then write it to docs/specs/ with a "Done when" list of checkable assertions.

I know nothing about this part of the codebase. Do a blind spot pass: tell me my unknown unknowns so I can prompt you better. Don't change any files.

Read GLOSSARY.md and docs/adr/. While we grill this plan, flag any word I use that conflicts with the glossary, and propose new terms or ADRs for decisions that are hard to undo.

Here is my spec. Interview me about any details I'm missing, then update the spec. Don't start implementing.

## Quick exercise · Cadence, about 15 min

1. Pick one small feature for Cadence you'd actually use, for example a weekly study streak on the progress page. Write two or three sentences of your own about it before you open the agent.
2. Run the first prompt above. Answer every question; say "I don't know yet" when it's true. Stop when goal, scope and edge cases are settled.
3. Have it add any new terms (e.g. *streak*, *study day*) to a `GLOSSARY.md` in the Cadence repo, with an *Avoid* line for each.
4. Read the spec in `docs/specs/`. Check that every user story has at least one assertion in "Done when", and that each assertion could be checked by running Cadence (`npm run db:migrate; npm run db:seed; npm run dev`, then http://localhost:5173).
5. Don't build it yet. [Lesson 3](../03-planning.html) turns this spec into tasks.

**Agent-off check, 5 min:** Close Claude and rewrite two "Done when" lines from memory. Compare them with the file. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

### Capstone, stage 1 of 7 · weekly study streak

Grill yourself on Cadence's weekly study streak, then write its spec to `docs/capstone/streak-spec.md` with a "Done when" list. The exercise above is the warm-up; this stage adds to one feature that runs from lesson 2 to lesson 8.

**Rubric, all yes to pass.** Grade it yourself, or give the artifact and this rubric to a fresh Claude session and ask for yes or no with one line of evidence each.

1. You were grilled before you wrote anything, and the decisions are in the file.
2. Each new term (streak, week, study day) is defined once.
3. Every "Done when" line can be checked by a command or a click.
4. Out-of-scope items are written down.

## Checklist

### Before you start

- [ ] **Write your own view first.** Two or three sentences on what you want and why, before the agent frames it for you. [t2]
- [ ] **Pick the technique for your unknowns.** Interview for open questions, prototypes for taste, a blind spot pass for unfamiliar territory, a reference when you can't describe it. [u]
- [ ] **Give context about yourself.** Tell the agent what you already know and where you are in your thinking, so it asks the right questions. [u]
- [ ] **Point it at the glossary and ADRs.** The agent should read the existing words and decisions before it questions you. [p]
- [ ] **Ask: should this exist at all?** Delete first. The cheapest feature is the one you don't build. [r]

### Before you call it done

- [ ] **Goal, scope and edge cases are confirmed.** You said yes to each, not just the agent. [w]
- [ ] **The spec is a file, not a chat.** Saved in the repo, so you can start a fresh session from it and review against it later. [w, m]
- [ ] **It says what the agent can't read from the repo.** Why it matters, constraints, out of scope, meeting decisions. No padding with things the code already shows. [m]
- [ ] **New terms are in the glossary.** Each with one definition and the synonyms to avoid. Hard-to-undo decisions have an ADR. [p, i]
- [ ] **"Done when" is a list of checkable assertions.** Each maps to a user story and could be checked by running something. Nothing the checks need is left unstated. [f, tb]
- [ ] **Invariants and approval points are written down.** What must always hold, and which decisions the agent must stop and ask about. [k]
- [ ] **Hard rules are rules, not prose.** Fixed value sets and limits (one refund per order) are written so they can become checks. [y]

Before you start

Before you call the spec done

## Sources

- **[w]** [The five-phase workflow: grill, spec, tickets, implement, review](../../notes/notes_for_crash_course/10-grill-spec-tickets-implement-review.md), your crash-course note
- **[x]** [Addy Osmani agent-skills: how the skills relate](../../notes/notes_for_crash_course/11-addy-agent-skills-relationships.md), your crash-course note
- **[p]** [How to actually code with AI](../../notes/youtube/How to Actually Code with AI (ft. Matt Pocock)_v2.md), Matt Pocock
- **[g]** [The New Code](../../notes/youtube/The New Code — Sean Grove, OpenAI.md), Sean Grove, OpenAI
- **[o]** [Ontologies as guardrails for agents](../../notes/youtube/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md), Frank Coyle, UC Berkeley
- **[y]** [Why agentic systems need ontologies](../../notes/youtube/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley.md), Frank Coyle, UC Berkeley
- **[f]** [The multi-agent architecture that actually ships](../../notes/youtube/The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory.md), Luke Alvoeiro, Factory
- **[l]** [Software engineering is becoming factory engineering](../../notes/youtube/Software Engineering Is Becoming Factory Engineering — Zach Lloyd, Warp.md), Zach Lloyd, Warp
- **[ts]** [The true cost of AI coding](../../notes/youtube/The True Cost of AI Coding — Scott Tolinski, Syntax.md), Scott Tolinski, Syntax
- **[u]** [A field guide to Claude Fable: finding your unknowns](../../notes/claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md), Thariq Shihipar, Anthropic, Jul 2026
- **[e]** [Spending your effort](../../notes/claude/blog/2026-09-25-spending-your-effort.md), Anthropic, Sep 2026
- **[d]** [Getting the most out of Opus 5.5](../../notes/claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md), Anthropic, Sep 2026
- **[k]** [The chaos loop: launching Claude Docs](../../notes/claude/blog/2026-11-17-chaos-loop-claude-docs-launch.md), Anthropic, Nov 2026
- **[h]** [The unreasonable effectiveness of HTML](../../notes/claude/blog/2026-05-20-using-claude-code-the-unreasonable-effectiveness-of-html.md), Anthropic, May 2026
- **[q]** [Seeing like an agent](../../notes/claude/blog/2026-04-10-seeing-like-an-agent.md), Anthropic, Apr 2026
- **[n2]** [A harness for every task: dynamic workflows](../../notes/claude/blog/2026-06-02-a-harness-for-every-task-dynamic-workflows-in-claude-code.md), Anthropic, Jun 2026
- **[ev]** [Automating eval design and hillclimbing](../../notes/claude/blog/2026-09-28-automating-eval-design-and-hillclimbing.md), Anthropic, Sep 2026
- **[m]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[t]** [Critical thinking when agents do the work](../../notes/X/AddyOsmani/2026-11-03-critical-thinking-when-agents-do-the-work.md), Addy Osmani, Nov 2026
- **[t2]** [Don't outsource the learning](../../notes/X/AddyOsmani/2026-05-17-dont-outsource-the-learning.md), Addy Osmani, May 2026
- **[v]** [Your ambition is your agent's bottleneck](../../notes/X/AddyOsmani/2026-12-02-your-ambition-is-your-agents-bottleneck.md), Addy Osmani, Dec 2026
- **[z]** [Better data for AI agents (SWE-bench Verified)](../../notes/Stanford_AI/02 - Better Data for AI Agents - Data Selection & Quality - Stanford CS329Z Lecture 11 with John Yang.md), Stanford CS329Z, John Yang
- **[tb]** [Terminal-Bench: evaluating AI agents](../../notes/Stanford_AI/04 - Terminal-Bench Evaluating AI Agents - Stanford CS329Z Guest Lecture with Alex Shaw & Ryan Marten.md), Stanford CS329Z, Alex Shaw &amp; Ryan Marten
- **[i]** [mattpocock-skills](../github_repositories/coding-like-engineer/mattpocock-skills.md), repo note
- **[a]** [agent-skills (Addy Osmani)](../github_repositories/coding-like-engineer/agent-skills.md), repo note
- **[s]** [superpowers](../github_repositories/coding-like-engineer/superpowers.md), repo note
- **[b]** [BMAD-METHOD](../github_repositories/save-tokens/BMAD-METHOD.md), repo note
- **[r]** [first-principles skill](../github_repositories/coding-like-engineer/first-principles-skill.md), repo note
- **[ad]** [How I use Claude Code to build apps](../../notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md), Addy Osmani, Dec 2026
- **[gi]** [How to get dangerously good with AI agents](../../notes/X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md), Greg Isenberg, Dec 2026
- **[op]** [Getting the most out of Opus 5.6](../../notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md), Addy Osmani, Dec 2026

**Gaps worth a note:** an ADR template and examples from a real repo; a complete spec written with `to-spec` or `spec-driven-development`; how many assertions a validation contract needs for a small feature.

[← Lesson 1: Workshop setup](../01-workshop-setup.html) [Lesson 3: Planning →](../03-planning.html)

Source links open the course notes when this page is opened from the repo.
