---
title: "How to Actually Code with AI (ft. Matt Pocock)"
channel: "NetworkChuck"
url: https://www.youtube.com/watch?v=mU8WKII1gpk
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-12-01
model: not runtime-verified
transcript: manual, en
tags: [ai-coding, strategic-programming, claude-code, software-architecture, agent-skills, domain-driven-design, context-management]
---

# How to Actually Code with AI (ft. Matt Pocock)

## TL;DR
In this interview, NetworkChuck speaks with Matt Pocock (creator of Total TypeScript and AI Hero) about moving beyond unguided "vibe coding" to disciplined, strategic software engineering with AI agents. Pocock argues that AI excels at short-term "tactical" coding but fails at long-term "strategic" design, so humans must actively shape the codebase environment using shared domain glossaries, Architectural Decision Records (ADRs), strict automated checks, and deep modules. He walks through his end-to-end agentic workflow—grilling, specs/tickets, parallel subagent implementation, adversarial code review, and retrospectives—while emphasizing small context windows, medium reasoning effort, and deterministic CI/CD over non-deterministic agent actions. The talk is aimed at both developers and non-engineers building with AI who want maintainable, trustworthy software rather than accumulating unmanageable "slop."

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| AI is strong at tactical programming but weak at strategic programming | *Speaker claim*: Benchmarks grade immediate task completion, whereas strategic mistakes surface ~9 months later. | [05:41](https://www.youtube.com/watch?v=mU8WKII1gpk&t=341s) |
| Pure "vibe coding" degrades the codebase environment over time | *Speaker claim*: Agents only solve the immediate prompt without caring about long-term structure, worsening their own operating environment. | [07:23](https://www.youtube.com/watch?v=mU8WKII1gpk&t=443s) |
| Shared domain language (glossaries + ADRs) reduces human-agent communication barriers | *Demonstrated*: Pocock shows his `course-video-manager` glossary and 31 ADRs in his repo, preventing repeated mistakes and inconsistent naming (e.g., refund vs. reversal). | [15:11](https://www.youtube.com/watch?v=mU8WKII1gpk&t=911s) |
| Context quality degrades before the full 1M token limit ("smart zone" vs. "dumb zone") | *Speaker claim* (attributed to Dex Horthy): Quadratic token relationships degrade attention; Pocock gets nervous around 150k tokens and sizes tickets to fit ~150k tokens. | [25:56](https://www.youtube.com/watch?v=mU8WKII1gpk&t=1556s) |
| High reasoning effort on exploration wastes tokens and hurts results | *Speaker claim*: Using Opus 5.5 at `medium` effort (considering `low`) avoids burning tokens early; higher effort is reserved for verification, web research, or debugging. | [30:13](https://www.youtube.com/watch?v=mU8WKII1gpk&t=1813s) |
| Merge risk can be triaged by "one-way vs. two-way doors" and blast radius | *Demonstrated*: Pocock's `PR` skill reports merge danger and execution evidence (e.g., screenshots) so low-risk two-way doors need minimal human review. | [40:52](https://www.youtube.com/watch?v=mU8WKII1gpk&t=2452s) |
| Deterministic checks (types, linters, CI/CD) are preferable to non-deterministic agent checks | *Speaker claim*: Turning retro findings into lint rules and deploying via Vercel/GitHub CI costs zero tokens and behaves identically every run. | [1:24:27](https://www.youtube.com/watch?v=mU8WKII1gpk&t=5067s) |
| Popular open-source repos are closing external PRs due to AI "slop" PRs | *Cited source / speaker claim*: Pocock cites HonoJS closing PRs to non-collaborators and notes he closed PRs on his ~300k-star skills repo. | [1:29:05](https://www.youtube.com/watch?v=mU8WKII1gpk&t=5345s) |
| Coding is more verifiable with AI than knowledge work | *Speaker claim*: Code has deterministic runtime tests and type checks, whereas course planning or script quality lacks automated verification. | [1:58:13](https://www.youtube.com/watch?v=mU8WKII1gpk&t=7093s) |

## Section Breakdown

### [00:00] Tactical vs. Strategic Programming & Limits of Vibe Coding
- Pocock introduces himself (background in TypeScript, XState, Total TypeScript) and frames AI coding around John Ousterhout's distinction between *tactical* programming (solving today's task) and *strategic* programming (investing in long-term maintainability).
- Because AI models are trained and benchmarked on single-task completion, they are 100% tactical and degrade the codebase if left unchecked ("vibe coding" without inspecting or structuring code).
- **Why:** Separating tactical execution (delegated to cheap AI) from strategic stewardship (owned by the human) keeps the codebase healthy so agents can remain effective over months.
- **Trade-offs / alternatives:** Relying purely on vibe coding or avoiding AI altogether; Pocock calls avoiding AI "ridiculous" since tactical coding is now cheaper than minimum wage, while pure vibe coding rots the repo.

### [11:32] Sponsor Break (ThreatLocker) & Strategic Mindset
- Brief sponsor read for ThreatLocker's Zero Trust World event.
- Pocock argues software engineering is easier than outsiders think and that strategic programming boils down to *caring* about code quality and the agent's environment.
- **Why:** Framing strategic skill as attentiveness rather than innate genius makes it accessible to non-engineers like NetworkChuck.
- **Trade-offs / alternatives:** Not discussed.

### [12:38] Domain Modeling, Glossaries, and ADRs (`grill-with-docs`)
- Pocock demonstrates his `course-video-manager` repo and his `grill-with-docs` skill (combining `grilling` and `domain-modeling`), inspired by Eric Evans's *Domain-Driven Design*.
- Instead of letting an agent guess from a vague prompt, the skill explores the codebase, reads a domain glossary and Architectural Decision Records (ADRs—31 markdown files in `docs/adr`), and quizzes the user to close the human-agent communication gap.
- **Why:** Agents start every session with no memory ("like the guy from Memento"); shared terminology across UI, database, and code prevents drift and repeated historical mistakes.
- **Trade-offs / alternatives:** Writing a giant upfront glossary manually (painful); Pocock's alternative is minting terms incrementally during grilling sessions on active hotspots.

### [25:21] Context Management, Reasoning Effort, and the Spec-to-Tickets Loop
- After grilling, small tasks go straight to `implement`; larger tasks become a specification (Markdown file or GitHub issue), broken into sub-issue tickets, implemented in parallel Git worktrees via `implement-spec`, and merged into a mega-PR.
- Pocock cites Dex Horthy's "smart zone vs. dumb zone" concept, keeping sessions under ~150k tokens and running Opus 5.5 at `medium` effort (considering `low`) for most tasks, saving `high`/`xhigh` for web research, debugging, or verification.
- **Why:** Quadratic attention degradation and bloated exploration tokens push models into the "dumb zone" early, hurting quality and increasing latency.
- **Trade-offs / alternatives:** Waiting for smarter/larger-context models or cranking reasoning effort to `max`/`xhigh`; Pocock argues fixing the codebase environment yields more low-hanging fruit than model-hopping.

### [37:30] Adversarial Code Review, Merge Danger, and Retrospectives
- `implement-spec` triggers `code-review` on two axes: *spec review* (did it match scope?) and *standards review* (against `codingstandards.md`, e.g., Effect patterns, no TypeScript `any`).
- A `PR` skill summarizes changes visually, attaches execution evidence (e.g., screenshots), and scores *merge danger* via blast radius and one-way vs. two-way doors; afterward, `retro` inspects the session/PR to turn review comments into tighter constraints.
- **Why:** Assuming agents will make mistakes and catching them with automated adversarial review plus risk-based human review scales quality without reviewing every line.
- **Trade-offs / alternatives:** Letting the agent invent and manage its own standards blindly (which Pocock considers vibe coding) vs. reviewing every line manually.

### [44:52] Trust Ladder, Automated Checks, and Deep Modules
- Referencing Lauren Tan ("Potato" at Grokbot), Pocock explains climbing the "trust ladder" by building feedback loops: strong types (TypeScript over JavaScript), fast runtime unit tests, and strict linters.
- Using his `improve-codebase-architecture` skill, he restructures fragmented shallow code into Ousterhout-style *deep modules* tested through narrow entry points, allowing internals to change without breaking tests.
- **Why:** If tests mirror implementation lines, refactoring causes endless test churn; deep modules with narrow test boundaries let you "dim the lights" on internals safely.
- **Trade-offs / alternatives:** Fine-grained unit tests coupled to implementation details, or "dark factories" with zero human visibility (which Pocock dislikes).

### [1:00:00] Sponsor Break (Coveron), Scheduled Refactoring, and Phone Minimalism
- Brief sponsor read for Coveron.
- Pocock shows an HTML report from `improve-codebase-architecture` flagging 150 duplicate lines and runs daily GitHub Actions cron jobs that open refactoring PRs, sampling every ~5 PRs and running `retro` on them.
- He also explains tearing down his Discord/mobile agent bot because "phones are poison," stripping his phone of browsers and email.
- **Why:** Continuous automated refactoring fights "the wave of slop" asynchronously using free GitHub Actions compute on open-source repos, while phone minimalism protects attention.
- **Trade-offs / alternatives:** Controlling agents via mobile messaging (iMessage/Discord/Telegram) as NetworkChuck enjoys vs. restricting agent work to desktop/scheduled CI.

### [1:08:07] Learning Fundamentals (`teach` skill) & The "Bitter Lesson"
- When users don't understand architectural concepts like *locality* in reports, Pocock's `teach` skill builds interactive HTML lessons and quizzes tailored to their knowledge (tested by learning to solve a Rubik's Cube).
- Discussing the "bitter lesson," he acknowledges future harnesses may make agents care about strategy automatically, but today domain vocabulary (e.g., "hydration error," "layout shift") still gives engineers better results.
- **Why:** Knowing strategic concepts and vocabulary lets non-engineers prompt effectively rather than hoping models guess what is wrong.
- **Trade-offs / alternatives:** Ignoring software fundamentals in expectation that future models will make architecture obsolete.

### [1:14:15] Infrastructure, Deployment, Security, and CI/CD Determinism
- For hosting and databases, Pocock recommends managed platforms (Vercel, Netlify, Supabase, PlanetScale, Postgres, Cloudflare) and standard Git-triggered CI/CD rather than having agents manually manage AWS or deployments.
- For security (not his primary focus on personal apps), he recommends adding a security-review axis to `code-review`; he also explains why he evaluates his skills via real-world user feedback/GitHub issues rather than expensive synthetic evals.
- **Why:** Choosing deterministic CI/CD and lint rules over non-deterministic agent actions saves tokens and guarantees repeatable behavior.
- **Trade-offs / alternatives:** Self-hosting Linux/AWS manually (more "foot guns") or letting agents run deployments directly; building synthetic eval suites for skills vs. triaging user-reported issues via a scheduled agent.

### [1:26:16] Open Source, Career Advice, and Recommended Books
- Pocock shares his lifestyle choice to teach rather than build a SaaS, and mentions open-source projects `S castle` (sandboxed agent orchestration in TypeScript) and `Everlight` (a local visual eval framework).
- He notes open-source repos (HonoJS, his own skills repo) are closing PRs to non-collaborators due to AI slop, so newcomers should submit high-quality bug repros and use `teach` to study repos; he recommends classic books (Ousterhout, Feathers, Fowler, Beck, *The Pragmatic Programmer*) over CS degrees or learning specific languages.
- **Why:** Strategic thinking, domain vocabulary, and shipped projects demonstrate value more than tactical syntax knowledge in an AI-assisted market.
- **Trade-offs / alternatives:** Learning a specific language deeply or relying on a CS degree without caring about strategic design.

### [1:43:15] Software Factories, Video Editor, Audience Wiki, and Knowledge Work
- Pocock describes his upcoming cohort course (Nov 9) on building a *software factory* (loop engineering that removes humans from routine triggers/merges, paired with strategic "brakes" against slop cannons).
- He details his 2,500-commit `course-video-manager` (edit-while-recording, diagram playground, AI scripts/animatics), his Karpathy-style LLM audience wiki fed by a 3-hour cron job, and why he still plans courses offline with physical index cards—concluding that coding is easier to automate than knowledge work because code is deterministic and verifiable.
- **Why:** Agents move too fast for complex human planning, causing context loss; thinking at human speed on paper before dictating via Wispr Flow preserves clarity.
- **Trade-offs / alternatives:** Brainstorming complex plans interactively in chat (which causes waiting/distraction and dense walls of text).

## Concepts and Terminology
- **Tactical vs. Strategic Programming:** From John Ousterhout's *A Philosophy of Software Design*; tactical focuses on solving today's immediate task, while strategic invests in long-term codebase health and ease of change.
- **Semantic Diffusion:** When a coined term (like "vibe coding") drifts in meaning until it covers many unrelated practices.
- **Smart Zone vs. Dumb Zone:** Attributed to Dex Horthy; the idea that model decision quality degrades as context tokens accumulate (Pocock treats ~150k tokens as his threshold).
- **Deep Modules:** Modules that encapsulate substantial complexity behind a simple, narrow interface, allowing internal rewrites without breaking external tests.
- **Locality:** How likely it is that related changes live together in one or a few files rather than scattered across a repo.
- **One-Way vs. Two-Way Doors:** Risk classification for PRs—irreversible changes with data/user impact (one-way) vs. easily reversible changes (two-way)—paired with *blast radius*.
- **Software Factory / Loop Engineering:** Automating triggers, implementation, and merges (e.g., via cron jobs or issue webhooks) to remove humans from routine steps while keeping strategic guardrails.
- **ADRs (Architectural Decision Records):** Short Markdown records capturing hard-to-reverse past decisions that current code alone cannot explain.

## Tools, Resources, References
- **Skills & Sites (Matt Pocock):** `aihero.dev` / `aihero.dev/skills`, AI Coding Dictionary (GitHub), `grill-me`, `grill-with-docs`, `grilling`, `domain-modeling`, `implement`, `implement-spec`, `code-review`, `PR`, `retro`, `improve-codebase-architecture`, `codebase-design`, `teach`.
- **Repos & Open-Source Projects:** `course-video-manager`, `S castle` (TypeScript agent sandbox orchestration), `Everlight` (visual eval framework), `HonoJS`, `Effect` (TypeScript library), `XState`.
- **Harnesses, Models & Tools:** Claude Code, Codex, Opus 5.5, Fable, Gemini Video API, VS Code, Git, GitHub Actions, GitHub Issues, Wispr Flow, Elgato Teleprompter, Adobe Premiere, Frame.io, Gitea, Proxmox, Docker, Podman.
- **Hosting & Infra:** Vercel, Netlify, Supabase, PlanetScale, Postgres, Cloudflare, AWS, Google Cloud, npm.
- **Books & People:** *A Philosophy of Software Design* (John Ousterhout), *Domain-Driven Design* (Eric Evans), *Working Effectively with Legacy Code* (Michael Feathers), *The Pragmatic Programmer* (David Thomas & Andrew Hunt), *Refactoring* (Martin Fowler), *Extreme Programming* (Kent Beck); Dex Horthy, Lauren Tan ("Potato" at Grokbot), Andrej Karpathy, `badass.dev`.
- **Sponsors Mentioned:** ThreatLocker (Zero Trust World, code `ZTW networkchuck 27`), Coveron (`coveron.com/chuckcoveron`), Bitdefender Real Check (`bitdefend.me/realchecknc`).

## Action Items
- Run `grill-with-docs` (or `grilling` + `domain-modeling`) before building new features to establish a shared domain glossary and surface assumptions.
- Document hard-to-reverse technical choices in `docs/adr/` Markdown files and codify project rules in `codingstandards.md`.
- Keep agent sessions in the "smart zone" (< ~150k tokens) by splitting large specs into scoped sub-issue tickets and running exploration/implementation at `medium` reasoning effort.
- Enforce deterministic feedback loops: strict TypeScript (ban `any`), linter rules generated from `retro` findings, Git-triggered CI/CD, and deep-module unit tests.
- Triage PR reviews by blast radius and one-way vs. two-way door risk, requiring execution evidence (screenshots/tests) in PR descriptions.
- Use `teach` (or study classic software design books) to learn strategic vocabulary like *deep modules* and *locality* rather than memorizing language syntax.

## Open Questions and Caveats
- **Likely caption/transcription mishearings:** Even though the transcript is labeled `[Manual]`, several proper nouns and technical terms appear phonetically misspelled in the captions: `Matt PCO` (Matt Pocock), `XATE` (XState), `Johnow` / `John Asterout` (John Ousterhout), `Versell` (Vercel), `Netlefi` (Netlify), `Superbase` (Supabase), `Dex Hy` (Dex Horthy), `llinters` (linters), `codingstandards.mmd` / `agents.mmd` (`.md` files), `slob cannon` (slop cannon), `Everlight` / `Everite` (Evalite), `Kemp Beck` (Kent Beck), `Carpathy` (Andrej Karpathy), `Whisper Flow` (Wispr Flow), `Cloud Code` (Claude Code), `Threat Lucker` (ThreatLocker), and `Gideia` (Gitea).
- **Unverified / evolving claims:** Model names mentioned (`Opus 5.5`, `Fable`) and Pocock's November 9 cohort course timeline are speaker statements within the recording and are not independently verified here.
- **Security scope:** Pocock explicitly notes he does not focus heavily on security in his personal repos, deferring to platform teams or built-in security-review skills for production/regulated apps.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. **Smart zone threshold (~150k tokens):** `"so I get start getting nervous around 150k tokens right"` (`[26:34]`–`[26:39]`).
  2. **Default reasoning effort (`medium`):** `"mostly what I just use for pretty much everything is Opus 5.5 median"` (`[31:06]`–`[31:11]`, "median" likely misheard for "medium").
  3. **Determinism over non-determinism:** `"if you have a choice between determinism and non-determinism, why would you ever pick non-determinism"` (`[1:25:14]`).
- Not covered: visuals, slides, speaker identity.
