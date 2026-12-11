# Making AI Worth Letting Go: Lauren Tan's method, organized, with advice for putting it to work

English translation of 讓 AI 值得放手 (`lauren-tan-let-ai-work.pdf`, 27 pages, Traditional Chinese). Compiled by Cab (CabLate, cablate.com), dated 2026-11-18. The ideas come from Lauren Tan (@poteto): her public writing, talks and the open-source project pstack. The compiler only read the material, reorganized it and rewrote it as rules you can follow.

Two markers are used throughout, as in the original:

- **[Compiler]**: the compiler's inference, analogy or addition, not something she said.
- **[Self-reported]**: a number she reported herself, not checked by a third party.

She did not take part in the document and has not endorsed it. The PDF's clickable source links and video timestamps are kept as citations at the end of each section; the links themselves live in the PDF.

---

## Cover: five ways to stop one mistake, strongest to weakest

*(The compiler merges her four correction levels with her trust pyramid.)*

1. **Change the structure.** Make the mistake impossible to make (data shapes, boundaries, one way to do each thing).
2. **Let machines block it.** Types, lint and CI catch it, and the error message says how to fix it.
3. **Run it and verify.** Write tests, operate the product, use formal verification.
4. **Write a little rule.** Rules and skills are only for things that need judgment.
5. **Human review.** The most expensive. Keep it for routine sampling and the final gate.

## Contents

- Part 1: Method and practical advice (p.3)
  1. One page overview (p.4)
  2. Her ideas, in six groups (p.5)
  3. What pstack is (p.11)
  4. Practical advice (p.12)
  5. Using it for non-coding work (p.18)
  6. What not to copy (p.20)
  7. How this compilation was made (p.21)
- Appendix: sources and key points of each piece (p.22)
- About the compiler (p.27)

**How to read this.** Already coding with Cursor or Claude Code: read chapters 1, 2, 4, then 3. Non-engineering work, organizing your AI workflow: read 1, 5, 6, and rules 0, 1, 4 and 7 when needed.

---

# Part 1: Method and practical advice

## A few terms first

- **agent**: an AI program that reads files, runs commands and makes changes on its own.
- **environment**: everything the agent can touch while working: the project's files and existing patterns, available tools, automated checks and rule documents.
- **lint, types, CI**: all three are automated checks. Lint scans code against rules; types work from the data structure so invalid data can't be written; CI runs checks and tests automatically after every change.
- **token**: the unit models read and write text in. More tokens, more cost.
- **skill**: instructions written for an agent, loaded only when needed.
- **pstack**: her open-source set of skills (chapter 3). "Guide chapter N" means the ten-chapter guide inside pstack; "long post Pt. 1, Pt. 2" means her X posts *The Complete Guide to pstack*. They are different things.

## 01. One page overview

Whether you can let go of AI doesn't depend on how clever the model is. It depends on two things: the environment makes mistakes hard, and the agent can produce its own evidence when it's done.

### Seven core claims

1. **Output comes from trust.** Put your effort into the environment the agent works in. Don't blindly trust the model.
2. **The bottleneck is verification, not writing code.** If the agent can't verify its own work, opening more sessions only produces more unchecked output.
3. **Depth before breadth.** Running an agent you don't trust yet in parallel only wastes tokens and makes more bad code.
4. **Put corrections in the strongest layer.** Change structure or let machines block it first. Written rules come last, because when a rule is skipped no check fails to warn you.
5. **The environment is the memory.** Whatever patterns are left in the project, the agent copies, good and bad alike.
6. **Plan with code.** For forks you can run and look at, build prototypes and compare. Don't argue over abstract plans.
7. **Keep deleting text.** As models get stronger, the detailed instructions older models needed can go. Keep only the process.

### Five ways to stop one mistake (see cover)

1. Change the structure: define data shapes and boundaries, keep one way to do each thing, ban easily misused items.
2. Let machines block it: types, lint and CI, with the error message saying how to fix it.
3. Run it and verify: tests, actually operating the product, or formal verification, handing in before/after evidence.
4. Write a little rule: rules and skills only for things that really need on-the-spot judgment.
5. Human review: most expensive; for routine sampling and the final gate.

### Want to try today? Do these three [Compiler]

1. Before starting, ask two questions: if it's wrong, can it be undone? Can correctness be checked by a program? (Rule 0, chapter 4.)
2. When handing over work, state the done condition and the evidence you want, and build a fixed verification tool early. She calls verification the most important skill in her toolbox.
3. Don't add a rule every time you see a mistake. Start from the strongest of the five layers and work down to find where this mistake should be handled.

*Sources: AI Engineer talk "All Code Is Slop (Except Mine)" [08:43]; "How I Use Cursor"; "Verification is all you need"; long post Pt. 2; pstack /correct, guide ch. 6 and 9, changelog; Matt Pocock interview [16:04], [63:26].*

## 02. Her ideas, in six groups

These six groups are facets of one thing: replacing "a human constantly watching" with "the environment holding it up".

### 2.1 Trust is climbed step by step, and there's no shortcut

*Find where you are acting as a "human relay", then hand those signal-carrying jobs to the environment, one by one.*

The method started when she noticed she had become a human relay between the agent and the debugging tools: she had to look at every output herself and carry every signal by hand.

So she kept asking herself two questions: where am I the bottleneck? Why does the agent need me to answer this?

From constant watching to truly letting go is a long road. At one end you watch 1–5 sessions at a time and look at every output; at the other the agent merges on its own and she looks afterwards.

She says the always-watching stage is the hardest to leave. There's no shortcut, but there are ready-made practices that speed it up. It took her about six months to reach the point where agents merge while she sleeps, and she says others should be much faster. [Self-reported]

She dislikes "software factory" as a description of her role and uses a Michelin kitchen instead: the head chef no longer cooks every dish, but their name is still on the result. The chef runs how the whole kitchen works.

*Sources: Matt Pocock interview [04:53], [11:18], [37:54]; "How I Shipped 2000 PRs" [05:34]; Maven workshop [30:23]; AI Engineer talk [01:26].*

### 2.2 Verification is the bottleneck

*Wrap launch, operation, screenshots and cleanup into one fixed verification tool, and every new check only counts once it has failed on a real bug.*

To her, "it compiles" only means it compiles. It isn't evidence. The done condition must be in the first instruction, and the agent's report must include exactly which command it ran and what the output was. Anything it couldn't run, it must honestly say is unconfirmed. A confident reply with no evidence is a warning sign.

The first skill she built at the company was verification: let the agent start the app like a real person, operate it, take screenshots, record video and capture performance traces. She says that before this tool existed, however good her other skills were, she was still stuck relaying between the agent and the product.

She made verification a fixed tool rather than letting agents rewrite scripts each time. She saw that without a fixed tool, every agent rebuilds its own, different process. To her, a skill is just a short layer of instructions wrapped around a tool.

To help agents find their way, she pairs it with a searchable "feature map" that records what each feature does and how users reach it. She calls it "materialized memory" and suggests maintaining it daily.

But verification makes it at least correct, not good. In her words, verification only ensures correct code, and only within what you can verify. Quality is guarded by what she says elsewhere: structural design, automated checks and sampled review. [Compiler merged] One level up is formal verification, which she has only recently started trying.

Whether it's her formal-verification skill requiring the check to fail first on a deliberately broken version, or /correct requiring every new check to fail on a real past bug, the standard is the same: **a check you haven't seen fail doesn't count.**

This verification process is very token-hungry. She quotes someone else's "70% of tokens go to verification" and says most of hers go there too. In fully automatic mode one change dispatches several verification agents, though that can be turned down to one.

*Sources: pstack guide ch. 6; "Loops You Can Trust"; Matt Pocock interview [16:56], [20:40]–[23:23], [52:31]; "Verification is all you need"; Maven workshop [08:07]; "How I Shipped 2000 PRs" [12:41]; AI Engineer talk [10:45]; pstack /correct.*

### 2.3 The environment is the memory; the engineer becomes a gardener

*Block new bad patterns before cleaning old ones, and put constraints in lint error messages, not in comments.*

Agents learn how to write code straight from the codebase. Leave a workaround in it and the next agent treats it as convention. If a comment explains it, it looks even more like deliberate design.

So she banned almost all comments and moved constraints into lint error messages, so the agent reads them at the moment it breaks the rule. Comments are allowed in only four cases:

- license notices
- public API documentation
- links to external explanations (for things the code itself can't express)
- odd behaviour forced by an external dependency

Coding conventions follow the same logic: keep one way to do each thing, so the laziest path happens to be the right one. Her internal framework puts every feature in a fixed directory, because the earliest version grew a few files tens of thousands of lines long.

She also banned one easily misused API in product code, allowing it only inside the framework.

The order for cleaning the environment is clear: first add a check that blocks new cases, then clean up the old bad examples, and finally make sure verification is strong enough. Many of the large number of changes she ships are this kind of cleanup, not new features.

*Sources: AI Engineer talk [15:20]; pstack guide ch. 5; Matt Pocock interview [30:01]–[31:19], [45:51].*

### 2.4 Corrections belong in the environment

*Daily review is human sampling for repeated patterns. When the same kind of mistake keeps appearing, fix the environment at the strongest layer.*

**Diagram: how daily sampling and later environment fixes divide the work.** Left: the daily rhythm is human sampling, finding the same kind of mistake made by several agents. When it recurs, fix the environment, not just this instance. Right: four places to fix the environment, strongest to weakest: (1) change structure, make it impossible; (2) machine blocks, lint/types/CI; (3) run and verify, tests/fixed verification tool; (4) write a little rule, documents only for judgment calls.

After she finds an agent mistake, the correction can go in four places, strongest to weakest:

- change the structure
- let types, lint and CI block it
- write it into a test
- write it as documentation and rules (only for problems that need judgment)

She doesn't rush to add a rule at the first mistake. A mistake has to happen a second time to count as a kind; one odd session isn't enough to make a rule.

In daily patrols she sends an agent to keep looking for bad patterns but only record them in a list. Looking back a few days later, a long list often turns out to be one underlying thing. Fixing them one by one would have hidden the bigger picture.

To her, review is sampling. When you see a problem, fix the environment; fixing a single agent is pointless. Several agents making the same mistake is the signal to change the environment.

To stop rules piling up, she keeps a table of what enforces each rule. If a rule exists, nothing enforces it, and it keeps being broken, she moves it to a stronger layer in the same change, so structure or a check blocks it. Once the mistake can no longer happen, she deletes the rule.

When an exception is needed, the note goes next to the exception itself, with the reason, an expiry date and who approved it. Never a blanket privilege that lets the whole rule set through.

*Sources: pstack /correct, guide ch. 9; Matt Pocock interview [47:44], [49:14]–[51:19].*

### 2.5 How to give instructions, how to design

*Give a strong model only five things: goal, done check, evidence, known facts and constraints. Don't hard-code steps. For forks you can run, build prototypes.*

When giving instructions she provides only five things: the goal, a done check that clearly passes or fails, the evidence she wants, known facts, and real constraints. She doesn't write steps or state her own guess at the cause, so she doesn't narrow the agent's search to one direction.

**Diagram: briefing a strong model, common mistake vs only five things.**

- Common mistake, guessing the cause and hard-coding steps: "Change line 40 of export.py to UTF-8, it's probably missing the BOM." (Locks the search onto one hypothesis.)
- Her method, five things only (example written by the compiler: exported CSV report shows garbled Chinese):
  1. **Goal:** fix the exported CSV report showing garbled text when opened in Excel.
  2. **Done check** (how it passes): the exported file opens in Excel with Chinese text correct; the original column order and content are unchanged.
  3. **Evidence wanted** (what to hand back): the test output from re-running the export after the fix, and a screenshot of the file actually opened in Excel.
  4. **Known facts:** it opens fine in a plain text editor; only Excel garbles it.
  5. **Real constraints:** fix only the export format; don't touch the column content or the database.

This way of briefing is aimed at today's strong models. She says with older models she used to be very detailed, almost micromanaging, and that's no longer needed.

The most common failure is the agent misreading the intent. When the request is vague or messy, have it restate it in its own words before starting. That's the cheapest moment to fix a misreading.

She has said she doesn't believe in plans. What she means is she plans with code instead:

- for forks you can run and look at, build prototypes and compare them side by side
- for shared things, write the usage docs first
- for cross-module changes, sketch the types and interfaces first

Only once the design is settled and needs splitting into several steps does she write a plan.

She doesn't do adversarial review of plans that have nothing real behind them, because the reviewing agent invents risks that won't happen. To review a design or plan, review a prototype, or probe the existing code directly.

She also says clearly that most everyday changes don't need this heavy process. Small, obvious edits don't need rigorous mode.

*Sources: pstack guide ch. 1, 2, 4; long post Pt. 2; pstack /interrogate.*

### 2.6 The order of letting go, and continually deleting text

*Automation comes last, after four gates. The final version is accepted by a model other than the one that wrote it. And as models improve, keep deleting surplus text.*

She puts automation last. Four gates must be passed before it can start on its own:

- you've done it once by hand, or watched an agent do it once
- the agent has the tools and signals you use
- every stage hands in evidence and stops if it doesn't meet the bar
- you've read several full runs and turned recurring failures into checks

Before unattended work, write down the goal, done condition, permissions and an escape hatch. The done condition can never be quietly loosened, and time spent running never counts as a done condition.

A dispatched agent recognizes only the thresholds written in the task. It doesn't add its own gates and doesn't ask a human back. It stops only in four cases:

- deploying
- deleting data
- force-pushing a shared branch
- messaging anyone outside this piece of work

That's the stop list for her environment, not a complete permission table. You must add your own red lines. [Compiler]

When deciding whether a change can ship, the decider must never be the agent that wrote it. And what's verified must be the final version to be delivered; if it changed partway, earlier verification doesn't count. [Second half: Compiler]

For long-running work she requires a decision log, entry by entry: what was decided, why, where the evidence is, and the result. Before finishing, check it against what actually happened, then hand it to a model from another vendor to review. The report ends with a "things that need your attention" section and states which model reviewed it.

Once the environment is built, the text written for agents still needs continual trimming. A changelog entry from September 2026 records her deleting 19 instructions a model no longer needed; in mid-November two more entries shortened skills again. [Compiler measured] After the November trim, the architecture skill went from about 7,700 characters to about 900. [Compiler] This was tuned to her main model at the time; switch models and you need to retest.

Everyone should build their own environment. She suggests having an agent read your past conversation logs, find the places you correct repeatedly, and turn them into checks or skills.

*Sources: pstack guide ch. 6, 7, worker.md, /show-me-your-work, changelog; Matt Pocock interview [60:04]–[64:42].*

## 03. What pstack is

pstack is her open-source set of skills that encodes these practices. It's built around her own way of working and shouldn't be taken as the standard answer.

### Before installing, check three premises

1. **Don't apply it blindly.** She says to adapt it into your own version, and only add a skill when the same kind of failure happens twice.
2. **Don't swallow the whole thing at once.** For beginners she has given two paths: start from nothing and only record recurring failures (June 2026 post), or install it and first build a verification skill for your project (guide ch. 1). They don't conflict; the point is not to swallow it all at once. [Last sentence: Compiler]
3. **Align the environment premises first.** pstack assumes a GitHub PR workflow, cloud agents and several model vendors. If you don't have all of these, pick and choose. [Compiler]

### Where to get it and what's inside

The original is in the `pstack/` directory of github.com/cursor/plugins; `harness/pstack/claude-code/` in the same repo is the officially generated Claude Code version. There are also community ports, but they may lag behind the official one. [Compiler checked, 2026-11-18]

The kit has five parts: an entry point for rigorous mode, a dozen-plus playbooks (bug fixes, features, refactoring, performance, prototyping, long-running autonomy and so on), twenty-some principles, dozens of skills, and a ten-chapter guide.

The entry point itself does very little: restate the goal and the smallest change, pick a playbook and copy its steps into the to-do list, and in replies name which principle changed which decision.

| Her idea | Matching pstack components |
|---|---|
| Verification is the bottleneck | Create and maintain project verification skill, measurement checklist, formal-verification skill, state diagrams |
| Corrections go in the environment | `/correct`, `/reflect`, principle "encode lessons into structure" |
| Plan with code | Prototype playbook, `/architect`, comparing several solutions to one problem, `/interrogate` |
| Understand before changing | `/how`, `/why`, `/recall`, restating in its own words |
| Letting go and auditing | `worker.md`, long-running autonomy playbook, `/show-me-your-work`, skill blind-test playbook |
| Clean out bad examples | Clean up bad code, clean comments, clean AI-sounding prose |

*Sources: pstack guide ch. 1, 9; June 2026 post (P3).*

## 04. Practical advice

The thirteen rules below are the compiler's synthesis. She never published such a list; the closest she wrote is the steps at the end of "Loops You Can Trust".

The intended reader is one person or a small team who does work through AI agents but doesn't have unlimited tokens.

### First see which stage you're at and what earns the next one [Compiler, combining her four gates and trust curve]

**Diagram: from constant watching to self-starting, four stages and their promotion gates.**

| Stage | What it looks like | Gate to enter |
|---|---|---|
| 0 Always watching | 1–5 sessions at a time | Gate 0: mistakes can be undone; correctness can be checked by a program |
| 1 Verifies itself | Attaches its own evidence when done | Gate 1: has a fixed verification tool; hands in evidence |
| 2 Can be let go | Can start running in parallel | Gate 2: many runs without correction; has isolated workspaces |
| 3 Starts itself | You look afterwards | Gate 3: permission red lines filled in; budget cap set; escape hatch in place |

Stop at any gate that isn't passed. Don't skip stages, and don't quietly loosen done conditions.

- **Stage 0: you still have to watch constantly.** 1–5 sessions at a time, every output seen by you. Do rules 0, 1, 4 and 7 now: ask the two questions before acting, record repeated failures, demand evidence, and brief with the goal, not the method. Use existing commands for verification at this stage; don't open more agents and don't schedule anything.
- **Stage 1: the agent verifies its own work.** When done, it actually runs the product to check and attaches evidence. Now do rules 2, 3, 5 and 6: put each correction at the strongest layer, give it a fixed verification tool, and clean the environment. Checks with evidence attached don't all need re-running; re-run a sample instead, and read a sample of the code too.
- **Stage 2: you can let it work.** Several similar tasks in a row needed no correction, and structure and checks are in place. Now do rules 8 to 11: blind-test changed text, answer design questions with prototypes, push in parallel, and review. If a workspace isn't isolated, don't run several lines in parallel on it.
- **Stage 3: it starts itself, you look afterwards.** An event comes in, the agent starts automatically, you review the result later. Only now do rule 12's automation, keep sampling, and turn new failures into checks. At this stage you still don't loosen done conditions, and you don't stop spot checks.

### Rule 0: Before acting, ask two questions to see if this can be done this way

*[Compiler, based on Matt Pocock interview [55:40]–[59:23]]*

Before starting, ask yourself:

- If it's wrong, can it be undone?
- Can correctness be checked by a program?

In the interview she said whether you can let go depends on how good the verification you can get from the agent is; domains that are hard to verify programmatically have a hard time getting there, and she has no answer for that herself. Turning this into two questions and the gate below is the compiler's doing.

**Acceptance:** if either answer is "no", don't go to rule 12, meaning don't let it start or approve on its own. Other rules apply as normal; if you skip one, write down why.

### Rule 1: Record every correction; only write the repeated ones as text

Give the instruction directly, then open the tool-call log and see where the agent got stuck. Record every correction, and ask yourself at the same time: can I change things right now so it can't happen, or so a machine blocks it? If that's doable and cheap, do it immediately.

To write a text rule or add a skill, wait until the same kind of mistake happens a second time. Normally just add the problem to a list, and after a few entries, work out whether they're the same thing.

**Exception [Compiler]:** if the first mistake already shows it could cause irreversible harm, such as emailing the wrong person, deleting the wrong data or spending money, add protection immediately.

**Acceptance:** for every existing rule, you can say which kind of failure it came from.

### Rule 2: For each correction, search from the strongest layer down

1. Can the structure change so this mistake can't be made?
2. Can a machine block it, with the error message saying how to fix it?
3. Can a behaviour test or verification step catch it?
4. Only when none of the above work and judgment is needed, write one rule, with an example of "what the mistake looks like".

Three disciplines for maintaining these checks:

- before adding a new check, confirm it fails on the original real mistake
- once the mistake can't happen any more, delete the matching text
- when an exception is needed, put the note next to the violation, with reason and expiry date

**Acceptance:** zero rules that are "repeatedly broken with nothing enforcing them", and zero texts where "the mistake can no longer happen but the text is still there". Keeping text for judgment questions is normal; don't force a check just to make the table look good.

### Rule 3: Give the agent a fixed verification tool

The tool bundles launching, checking the environment, operating, gathering evidence and cleaning up, plus a feature map. She suggests beginners use her generator to make one from the start.

With a limited budget, use existing tests and launch commands first. When you see the agent writing throwaway scripts again and again, turn that into a fixed tool. [Compiler]

Before building it, count three costs [Compiler, based on her explanation]:

- the feature map needs ongoing maintenance or it rots
- the verification tool needs its own isolated environment and must not operate on the copy you're using
- verification itself eats a lot of tokens

**Acceptance:** when you point at a feature vaguely (her example: "that thing in the left sidebar"), the agent finds that screen, reproduces the problem and brings back a screenshot without asking.

### Rule 4: Done means handing over something you can check yourself

State the done condition and the evidence you want in the first instruction. The agent's report must do three things:

- include what it ran, what the output was, and before/after comparisons
- back every claim with evidence; anything without tested evidence is labelled as inference or a guess
- not hand back any check it could have run itself

This only proves it did the things you verify, not that the whole job is done well.

**Acceptance:** most of the time you can accept or reject from the report alone, but still re-run a sample regularly to confirm the evidence is real.

### Rule 5: Clean out what you don't want copied

First add a check that blocks new bad patterns, then clean the old ones, leaving one way to do each thing for the agent to follow.

Some reference material shouldn't be treated as a template but is still worth keeping. Don't delete it: label it clearly, or move it somewhere the agent doesn't read by default. [Compiler]

**Acceptance:** you'd be happy for the agent to copy every existing artifact it reads by default.

### Rule 6: Don't leave notes for the next agent inside the product

Comments explaining "why it detours here" in code often get taken by the next agent as a reason to keep detouring. Constraints you want to pass on belong in a check's error message. She keeps four exceptions (see 2.3).

Incident narratives in rule files have the same problem and should go too. [Compiler extension]

The line is who it's written for: this rule covers narrative written for agents. The data's own dates and conditions of use stay. Concrete examples of "what the mistake looks like" can stay; process history like "who said what on which day" doesn't. [Compiler]

### Rule 7: Instructions state the goal, not the method; keep rules short

When briefing, give only five things: goal, done check, evidence wanted, known facts and real constraints. If the request is messy, have the agent restate it first, and don't open with your guess at the cause.

In rules and skills, keep only sentences that change decisions; if you're not sure whether to keep one, delete it. When you switch models, review everything again; which way to adjust is only known by testing. [Second half: Compiler]

### Rule 8: When you change text agents read, blind-test the important changes

Her full blind test has five steps:

- design tasks that look like real requests
- don't let the agent under test know it's being tested
- check from the logs what it actually read and did
- have a model from another vendor act as judge
- read every log yourself

Her writing guide says to add test cases only for structural changes and to skip subjective tweaks, but she herself runs a blind test almost every time she changes a skill. Given a limited budget, this advice tests only important, structural changes. [Compiler trade-off]

To save money, pick one or two real tasks and run each once before and after the change, checking only whether it opened that text and whether its behaviour changed. Without a second vendor's model, judge it yourself and say that you did. [Compiler]

### Rule 9: Answer questions you can run with prototypes

When a design is uncertain, replace talk with concrete output:

- forks you can run and look at: build two or three throwaway small versions and compare side by side
- cross-module changes: sketch the types and interfaces first
- shared things: write the usage docs first

Remember, "it can be undone" only means it's worth trying a prototype; it doesn't mean you're authorized to start. Whether to move, and in which direction, is still a human decision. [Compiler]

### Rule 10: Depth before breadth

Her order is depth first, then breadth. Agents not yet trusted aren't run in parallel; only with independent cloud environments and reliable verification does she push many lines at once. As gates [Compiler]:

- without isolated environments or trusted verification, use parallelism only on the same problem (several solutions, several reviewers, several reproductions)
- only when both are in place, open separate workspaces and push several lines at once

Dispatched agents must keep four disciplines: thresholds are written in the task, they don't add their own gates, they make reversible choices themselves and explain them, and they stop only in her four cases. If you have other red lines, such as spending money, add them to the stop list yourself. [Second half: Compiler]

### Rule 11: Review looks at evidence, the writer doesn't review themselves, and review the final version

When checking behaviour problems, keep only findings that a re-run command can prove. If nothing was found, report "nothing found"; that's a valid result too. For items that shouldn't be re-run on real data, such as permissions, privacy or irreversible actions, the clause plus a check of where the data flows also counts as evidence. [Compiler]

Long-running work must wrap up this way:

- leave a decision log, entry by entry
- before finishing, check it against what actually happened, then hand it to a model from another vendor to review
- end the report with things that need attention, and who the reviewer was

### Rule 12: Automation goes last, and every stage can stop

Follow the order in 2.6:

- do it by hand first, or watch an agent do it, then turn it into repeatable tools and checks
- cut the work into small units and catch mistakes at the earliest, cheapest stage
- write the mid-run escape hatch in advance
- add a budget cap: when tokens or time run out, stop immediately and report [Compiler]

*Sources: "Loops You Can Trust"; "How I Use Cursor"; AI Engineer talk [08:43]; Matt Pocock interview [47:44], [55:40]–[59:23]; Maven workshop; pstack /correct, guide ch. 1, 6, 7, 9.*

## 05. Using it for non-coding work

What carries over to non-coding work is "environment, examples, evidence". What doesn't is "automatic approval", because whether content is good can't be checked by a program.

On non-coding work she has said three things directly:

- Domain expertise matters more than before. The bottleneck becomes stating intent clearly; experts such as doctors and lawyers with a little technical knowledge have a big advantage.
- Whether you can let go depends on whether the domain can be verified. How to handle domains that are hard to verify, she has no answer.
- Her team also lets non-engineers take part in building software products.

The diagram below and the rest of the table are the compiler's analogy for content work. [Compiler]

**Diagram: the same deck or article, what machines check vs what humans judge.**

- **Machines can check true/false (can be automated):** are links alive; does the layout overflow or get cut off; do word count and format comply.
- **Only humans judge good/bad (no automatic approval):** do the numbers support the conclusion; do the argument and logic hold; is the tone right for the audience.
- Boundary: rendered screenshots and checks verify only layout and format. Whether content is good is always approved by a human.

| Her practice in code | Mapping for content, training material, decks, operations [Compiler] | Confidence |
|---|---|---|
| The environment is the memory | Old drafts the agent reads by default are templates. Move rejected versions to an archive with one line on why; put approved versions in a fixed examples location. Keep good/bad example pairs in a samples folder, read only when needed. | Medium. Text isn't auto-referenced like code; watch the real effect yourself. |
| Lint and CI | Only check things that are true/false: links still alive, cited sources exist, layout overflow, word limits and format. Numbers must be checked against sources one by one; machines can only list them. | Medium |
| A fixed verification tool | Use a fixed tool to actually produce the output: render the deck to images, lay the article out as a real page, export video frames. This verifies layout and format only, not whether content is right. | High for layout; not applicable to content |
| Before/after evidence | Report with the rendered screen and before/after comparison. | High |
| Corrections in four places | Most corrections are judgment calls and land in the fourth place, documents or rules; that's normal. The matching practice is to collect example pairs, not force checks. | Medium |
| Reader test | Have a model that hasn't seen the draft read only the final product and answer some questions. Where it's wrong is a lead worth a human look, but doesn't mean a real reader will misread it. This isn't her blind test; hers tests agent behaviour before and after a rule change. | Medium |
| Automatic approval, type systems, formal verification | No equivalent. Don't force it. | Not applicable |

*Sources: Matt Pocock interview [06:46]–[07:31], [55:40]–[59:23]; Maven workshop [37:30].*

## 06. What not to copy

Her working conditions differ from most people's, and she states these premises herself.

- She works at a company with unlimited tokens. She says the upfront refactoring and adding checks cost a lot of tokens and have to be weighed against what's saved later; not everyone should do it her way.
- Her auto-merging rests on a lot of upfront refactoring and a tightly locked internal framework, which isn't open source.
- The high output numbers people often quote are her own [Self-reported]: personally from a thousand to several thousand merges a month, about 11,000 a month for the whole team, with a revert rate of about 0.5%. But the talk organizer's summary notes that problems later fixed by another change aren't counted as reverts.

The system also has clear limits:

- formal verification is still experimental
- she says plainly this is hard to do; installing pstack doesn't give it to you
- a tightly constrained environment is annoying for humans; the agents absorb that friction
- her own approach changed several times in ten months: in January 2026 she still advocated plan mode to gather context first; by September she'd replaced abstract plans with prototypes. At this pace it will change again. [Interpretation: Compiler]

*Sources: MTS interview [24:39]; Maven workshop [51:12]–[53:20]; AI Engineer talk [13:23]–[14:06]; Matt Pocock interview [51:19].*

## 07. How this compilation was made

This wasn't an article thrown at one AI for a summary. After reading the primary material, five models from different vendors found faults in each other over four rounds, then everything was checked against the originals before finalizing.

### The four rounds

1. **Primary material only:** read all 11 of her long posts and posts, 5 talks and interviews (about 3.5 hours of transcript), plus the pstack source and 155 changelog entries. No second-hand retellings from the web.
2. **Five vendors' models find gaps and faults independently:** each read the same source pack, filled in omissions, then attacked the draft: 107 issues in total.
3. **Strip attribution, cross-check, then go back to the source item by item:** the 107 comments were anonymized, checked against each other, and each confirmed against the original before the draft changed, to avoid one model's blind spots or made-up filler.
4. **Spot-check sources and timestamps before finalizing:** after revisions, each of the five models spot-checked dozens of titles, chapters and video times (a spot check, not a full check), then mis-attributed sources were fixed, along with places where the compiler's judgment had been counted as hers.

### Three things this compilation protects for you

- Every claim maps back to a primary source: compiler inferences and her self-reported numbers are marked, no second-hand retellings are mixed in, and other people's posts embedded in her articles are excluded.
- Premises and limits are laid out in full: the differences in her working conditions and the limits for non-coding work are kept, rather than packaging a practice from a specific environment as a cure-all.
- Original text and video seconds are easy to check: 76 source links and 66 video timestamps throughout, so you can click back to her words wherever you are.

Honest limits too: one paid interview and one podcast episode weren't obtained (appendix section 4); some talks use machine transcripts, so individual words may be off. Multi-model cross-checking greatly lowers the chance of misreading but doesn't make it 100% correct.

*(The page ends with an offer from Cab for corporate training, AI consulting or coaching; see "About the compiler".)*

---

# Appendix: sources and key points of each piece

Every piece and talk below is Lauren Tan's (@poteto) work. Only links and the compiler's own restatement of key points are given, not full text; go back to the original when quoting. These points are the compiler's understanding and may be wrong. She did not take part in this document or endorse it. Result numbers are self-reported, not third-party checked. Retrieved 2026-11-18.

For the fastest overview, read A4 "Loops You Can Trust" and watch T1, the AI Engineer talk. To act on it directly, read pstack guide chapters 6 and 9.

## 1. Long posts and posts (X)

| Code | Date | Title |
|---|---|---|
| A0a | 2026-01-22 | deepcoding |
| A0b | 2026-01-23 | Coding is Dead, Long Live Engineering |
| P1 | 2026-04-25 | Post: the value of parallel is depth, not breadth |
| A1 | 2026-05-25 | How I Use Cursor |
| P3 | 2026-06-12 | Post: start with nothing |
| A4 | 2026-06-24 | Loops You Can Trust |
| P2 | 2026-08-20 | Post: every team needs a gardener |
| A2 | 2026-08-31 | The Complete Guide to pstack Pt. 1 (Verification is all you need) |
| A3 | 2026-09-09 | The Complete Guide to pstack Pt. 2 |
| P4 | 2026-09-21 | Post: how i shipped 2,500 PRs (with video, = T4) |
| A5 | 2026-09-25 | Coding is dead, long live Coding |
| L1 | ~2026-08 | LinkedIn post: Cloud Agents and Cursor Harness Improvements |

- **A0a deepcoding:** reverse "write first": put context and guidance in first, then let the model write, because models continue from what's in front of them; letting them search freely reads in the tech debt too. At this point she still advocated plan mode first; compared with nine months later, her approach was clearly changing.
- **A0b Coding is Dead, Long Live Engineering:** the bottleneck is no longer the model but the rules, tools, context and instructions you give it. After automation the work doesn't disappear; it becomes continually reorganizing the factory.
- **P1:** the value of parallelism is pursuing one problem several ways, not handling many unrelated things at once; the limit is how much a person can hold in their head.
- **A1 How I Use Cursor:** treat the agent as a smart new hire who forgets easily but is easy to teach. Without rigour it just pleases you or guesses. The bottleneck is verification; until you can hand over a task from start through verification, there's no automation, and parallelizing untrusted agents is waste. This post also announced pstack as open source and described her maintenance pipeline: collect reports, reproduce, fix, run verification, attach before/after video, open a draft.
- **P3 start with nothing:** don't start with someone else's whole setup. Start from nothing, see where the agent fails, and write down only the repeats.
- **A4 Loops You Can Trust (read first):** the full version of the whole idea. She borrows the "rate-limiting step" from production management: find the slowest step in the process, which is usually waiting for human verification. She tells how her first verification skill came about: an agent confidently saying unfounded things. Her conclusion: agents need to see the signals humans see and use the tools humans use. It also covers the trust curve, being able to stop at every stage, catching mistakes at the earliest stage, and the starting steps at the end.
- **P2 gardener:** every team needs a "gardener" who keeps clearing out bad patterns agents would copy; architecture grows and keeps getting pruned.
- **A2 pstack guide Pt. 1:** the verification skill is infrastructure, not just a skill. Give agents tools, not just text: wrap operating and debugging in a small tool. The feature map is materialized memory; when choosing technology, consider how easy it is for agents to verify.
- **A3 pstack guide Pt. 2:** to supervise an agent that codes better than you, have it explain in terms you can check. The two most common failures are unclear intent and too little context. She does plan, but with code: prototypes, usage docs first, interfaces first. She doesn't do adversarial review on abstract plans.
- **A5 Coding is dead, long live Coding:** as models improve, the hand-holding detail they used to need becomes surplus; human work moves up to clarifying intent and building the environment.
- **L1:** she splits the workflow into an inner loop (agents doing work on your intent) and an outer loop (bringing new information back from everywhere). Joining the two lets it scale.

## 2. Talks and interviews

| Code | Date | Content | Length |
|---|---|---|---|
| T1 | 2026-11 | AI Engineer talk: All Code Is Slop (Except Mine) | 17 min |
| T2 | 2026-08 | MTS interview: Are Agents About to Replace Software Engineering? | 28 min |
| T3 | 2026-10-03 | Matt Pocock live interview | 65 min |
| T4 | 2026-09 | How I Shipped 2000 PRs Last Month | 38 min |
| T5 | 2026-08-12 | Maven workshop: How Cursor Turned AI Agents Into Better Engineers | 59 min |

T5 has two re-edited reposts on YouTube with the same content. Timestamps follow the subtitles the compiler obtained; T1–T3 are machine-transcribed and may be off by a few seconds.

**T1 All Code Is Slop (Except Mine) (watch first):** built around an "inverted trust pyramid". The widest layer is codebase design and static checks, then runtime verification and formal verification, and the narrowest is written rules; human review is the most expensive. A workaround plus a comment becomes convention, so she bans most comments and puts guidance in lint error messages. Cleanup order: block new cases, clean old ones, strengthen verification; scale only once the inner loop is reliable.

- 02:48 the text layer is only for judgment calls
- 08:43 for every correction, first ask whether the codebase can be improved
- 10:03 with a feature map, the agent finds a feature from a vague description
- 15:20 lint first, then clean the old, then make sure of verification

**T2 MTS interview:** mostly a product demo. Worth noting: she admits to unlimited tokens, and whether upfront refactoring is worth it is a return-on-investment question.

- 24:39 on tokens and ROI

**T3 Matt Pocock interview:** the most complete of all the sessions.

- 04:53 she used to be a human relay between agents and debugging tools
- 06:46 domain expertise matters more than before; the bottleneck is stating intent clearly
- 11:18 a Michelin kitchen instead of a software factory metaphor
- 16:04 the most important skill in the toolbox is verification
- 20:40 pull the parts that give the same output for the same input into tools; a skill is just a thin layer of instructions around them
- 26:00 the engineer's new job is tending the environment
- 30:01 the internal framework keeps only one way to do things
- 35:18 inner loop and outer loop
- 45:51 most changes are cleanup, not new features
- 47:44 log problems in a list first, look for patterns a few days later
- 49:14 review is sampling; fix the environment, not a single agent
- 51:19 this is hard; installing pstack doesn't give it to you
- 52:31 look only after merging; verification eats tokens; the count can be turned down
- 55:40 whether you can let go depends on whether the domain is verifiable; she has no answer for hard-to-verify domains
- 60:04 read your own past conversation logs and turn repeated corrections into checks or skills
- 63:26 skills will keep getting shorter

**T4 How I Shipped 2000 PRs Last Month:** walks through the whole trust curve, from watching a few sessions at once to auto-merge. Verification only guarantees correctness; quality comes from structure and checks.

- 05:34 the always-watching stage is the hardest to leave
- 12:41 verification is about correctness

**T5 Maven workshop:** a teaching version of the same material, plus sections on maintaining skills with blind tests, keeping changes small, tokens and ROI, and letting non-engineers contribute.

- 08:07 verification doesn't guarantee it's well written, only that it's at least right
- 30:23 there's no shortcut

## 3. pstack source

- Original: https://github.com/cursor/plugins/tree/main/pstack (version at compilation: 2026-11-16)
- Official Claude Code version: `harness/pstack/claude-code/` in the same repo
- Guide: `pstack/docs/guide/`, ten chapters. Ch. 2 on giving instructions, ch. 4 designing with code, ch. 6 verification, ch. 7 unattended work, ch. 9 making it your own, ch. 10 common traps.
- Files most relevant to this report: `skills/correct` (the four places a correction can go), `skills/poteto-mode/worker.md` (rules for dispatched agents), `skills/show-me-your-work` (decision log), `skills/interrogate` (adversarial review), `skills/create-verification-skill` (building the verification tool).
- Her earlier predecessor projects: github.com/poteto/brainmaxxing, github.com/poteto/noodle.

## 4. Not obtained or not used

- Behind the Craft Podcast (2026-09-27): full episode is paid; not obtained.
- YC Startup Podcast (2026-11-14): no usable audio found.
- pstack guide part 3 wasn't published as of retrieval.
- Her long posts embed three posts by others (@cursor_ai, @systematicls, @ariccio). These aren't her words and weren't quoted.
- Second-hand summaries online were used only as leads to the originals, never as her words.

## 5. Her numbers

All self-reported, not third-party checked: personal output rose from about 1,000 merges a month (2026-08) to about 2,500 (2026-09), then about 3,000; the whole team about 11,000 merges a month with a revert rate of about 0.5% (2026-11). The organizer's summary notes that problems later fixed by another change aren't counted as reverts.

---

# About the compiler

Cab teaches AI adoption on the front line, from farmers' association extension staff to foreign-company engineering teams, and works in Claude Code every day. Offers corporate training, talks, workshops, AI consulting and coaching. Site: https://cablate.com/ · Articles: https://cablate.com/articles/ · GitHub: https://github.com/cablate

Compiled by Cab | CabLate (cablate.com). Material retrieved and compiled 2026-11-18. The ideas and open-source work come from Lauren Tan (@poteto), who did not take part in or endorse this book.
