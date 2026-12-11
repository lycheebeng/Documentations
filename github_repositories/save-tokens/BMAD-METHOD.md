# bmad-code-org/BMAD-METHOD

[https://github.com/bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) · list: [Saving tokens & agent workflows](README.md) · captured 2026-12-03

## What it is for

An agile, AI-driven development method with persona agents: Mary the analyst, John the PM, Winston the architect, Sally the UX designer, Sofia the PO and Amelia the dev. A `bmad` chief-of-staff routes work. It keeps decisions explicit and sizes the process to the work, so it saves tokens on rework rather than per call.

**Use it when:** A larger product where you want PRD, architecture and stories handled by distinct roles.

## How it works

```mermaid
flowchart LR
  B["bmad<br/>chief of staff"] --> AN["Mary: analyst<br/>brainstorm, research"]
  AN --> PM["John: PM<br/>PRD"]
  PM --> AR["Winston: architect"]
  PM --> UX["Sally: UX"]
  AR --> PO["Sofia: PO<br/>stories"]
  PO --> DEV["Amelia: dev<br/>bmad-build"]
  DEV --> CR["bmad-code-review / retrospective"]
```

## Skills (32)

| Skill | What it does / when to use |
|---|---|
| [`bmad-advanced-elicitation`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-advanced-elicitation/SKILL.md) | Pushes a draft off its first answer with critique methods and proposes one revision. Use when the user or another skill names bmad-advanced-elicitation, or the user says "advanced elicitation". Not for a critique or a na… |
| [`bmad-brainstorming`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-brainstorming/SKILL.md) | Facilitate a brainstorming session using diverse creative techniques. Use when the user says 'help me brainstorm' or 'help me ideate |
| [`bmad-customize`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-customize/SKILL.md) | Authors and edits customization overrides, cross-skill rules, central and module settings, and facilitation templates under _bmad/custom/. Use when the user asks to customize bmad, override a skill, apply a cross-skill r… |
| [`bmad-deep-recon`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-deep-recon/SKILL.md) | Decision-grade research on a topic or this repository. Use when the user says "deep recon", "research this", "draft a research prompt", "process this research report", "market research", "domain research", "technical res… |
| [`bmad-facilitate`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-facilitate/SKILL.md) | Adaptive coaching engine for creating, updating, or validating structured deliverables and visual artifacts from facilitation templates. Use when invoked by skill name only |
| [`bmad-forge-idea`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-forge-idea/SKILL.md) | Test a half-formed idea in a questioning conversation, with different personas probing its weak points, until the user can act on it or drop it with confidence. Leaves a short record of what survived, which planning skil… |
| [`bmad-ingest`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-ingest/SKILL.md) | Turns a transcript, thread, voice memo or long document into a cited note agents can act on. Use when the user says "ingest this", "process this transcript", "make notes from this thread or recording" or "what came out o… |
| [`bmad-party-mode`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-party-mode/SKILL.md) | Orchestrates lively group discussions between installed BMAD agents or custom personas, and helps author custom parties. Use when the user requests party mode, a roundtable, or multiple agent perspectives — or wants to c… |
| [`bmad-review`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-review/SKILL.md) | Runs one or more installed review lenses — adversarial critique, edge cases, verification gaps, structure, prose — and reports triaged findings. Use when, and only when, the user asks you to review a diff, a pull request… |
| [`bmad-shard-pro`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad-shard-pro/SKILL.md) | Makes long documents easy for agents to navigate. Use when the user says "shard this document", "this file is too long for agents", "turn this document into a wiki", "add a table of contents so agents can find things", o… |
| [`bmad`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmad/SKILL.md) | BMad advisor, router, and installation manager across all installed modules. Use when the user addresses BMad directly ("hey bmad", "/bmad", "bmad, ...", "ask bmad", "use bmad help") — always load this skill first — or a… |
| [`bmod-core-tools`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/core-tools/bmod-core-tools/SKILL.md) | Required bmod metadata. Never invoke this skill. |
| [`bmad-creative-agent-director`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/creative/bmad-creative-agent-director/SKILL.md) | Clio, the Creative Director. Use when the user asks for Clio or the creative director, or wants help with creative work and thinking: turn a braindump, raw notes, or a life story into a talk, essay, or script in their ow… |
| [`bmad-founder-agent-advisor`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/founder/bmad-founder-agent-advisor/SKILL.md) | Nadia, the Founder Advisor. Use when the user asks for Nadia, the founder advisor, the startup advisor or the advisor, or wants help with the business side of a startup: runway, pricing, unit economics or a cap table; a… |
| [`bmad-agent-analyst`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-agent-analyst/SKILL.md) | Mary, the Business Analyst. Use when the user asks for Mary, the analyst or the business analyst, wants market or competitive research, needs help analyzing or working through an analysis, or wants a business or strategy… |
| [`bmad-agent-architect`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-agent-architect/SKILL.md) | Winston, the System Architect. Use when the user asks for Winston or the architect, or wants architecture coaching or a technical architecture, architecture spine, enterprise architecture, epic tech design, solution desi… |
| [`bmad-agent-dev`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-agent-dev/SKILL.md) | Amelia, the developer: gets a change built, reviewed and accepted with the development skills. Use when the user asks for Amelia, the developer or the dev agent, or says ''how should I build this'', ''how much review doe… |
| [`bmad-agent-pm`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-agent-pm/SKILL.md) | John, the Product Manager. Use when the user asks for John, the PM or the product manager, or wants product coaching, a PRD, requirements, a pitch, a prototype plan, or a launch plan created, updated, or reviewed. |
| [`bmad-agent-po`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-agent-po/SKILL.md) | Sofia, the Product Owner: turns any input (an idea, brief, PRD, transcript, notes) into a program, initiative, or epic ticket, slices programs into initiatives, initiatives into epics, and epics into stories, writes and… |
| [`bmad-agent-ux-designer`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-agent-ux-designer/SKILL.md) | Sally, the UX Designer. Use when the user asks for Sally or the UX designer, wants to start UX-first with user psychology trigger mapping, build a corporate brand identity, logo kit, or DESIGN.md/EXPERIENCE.md system, ex… |
| [`bmad-build-auto`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-build-auto/SKILL.md) | Implements one story, feature, or bug fix end to end without human interaction: plan, code, review, verify, report status. Use when invoked by name, usually by an orchestrator |
| [`bmad-build`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-build/SKILL.md) | Implements a story, feature, or bug fix end to end: plan, code, review, verify. Use when the user hands one over and leaves the edits to you; a bare ticket id or link counts. Skip obvious, low-risk mechanical maintenance… |
| [`bmad-code-review`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-code-review/SKILL.md) | Review code changes with several independent reviewers in parallel, then triage and present the findings. Use when the user says "run code review" or "review this code |
| [`bmad-project-context`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-project-context/SKILL.md) | Set up, adopt, refresh, or audit a repository''s agent instructions (the AGENTS.md block) so AI agents work well in that repo. Also records observed agent mistakes as pitfalls. Use when invoked by name |
| [`bmad-qa-generate-e2e-tests`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-qa-generate-e2e-tests/SKILL.md) | Add end-to-end and API tests for features that already work, following the project''s existing test harness. Use when the user asks for e2e tests, API tests, or automated coverage of an existing feature, or says "create… |
| [`bmad-retrospective`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-retrospective/SKILL.md) | Review a finished epic folder in the ticket tree against the evidence it left behind — the epic file, each ticket''s story file and plan, diffs, commits — and produce a retrospective with sourced findings, action items,… |
| [`bmad-walkthrough`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmad-walkthrough/SKILL.md) | Guide a human review of a commit, PR, file, or directory. Use when invoked by name |
| [`bmod-method`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/method/bmod-method/SKILL.md) | Required bmod metadata. Never invoke this skill. |
| [`bmad-eval`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/toolsmith/bmad-eval/SKILL.md) | Runs the evals of a BMad skill through the agent harness the user works in and reports what they show: baseline against the bare model, variant against a stripped or prior version, quality against a rubric, trigger accur… |
| [`bmad-toolsmith`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/toolsmith/bmad-toolsmith/SKILL.md) | Smithy the Toolsmith builds and maintains BMad skills, agents and modules. Use when the user asks for Smithy or says "build a skill", "make an agent", "make a new kind of document template", "scaffold a skill", "turn my… |
| [`decision-record`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/toolsmith/bmad-toolsmith/shapes/plain-skill/assets/sample-skill/SKILL.md) | Writes an architecture decision record (ADR). Use when the user says "record this decision", "write an ADR" or "we decided X, capture it". |
| [`bmod-toolsmith`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/skills/toolsmith/bmod-toolsmith/SKILL.md) | Required bmod metadata. Never invoke this skill. |

## Agents (7)

| Agent | What it does / when to use |
|---|---|
| [`agents`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/docs/agents/agents.md) | Meet the BMad Agent and the six BMad Method specialist agents, see who to talk to at each stage of your project, and find agents in optional modules. |
| [`amelia-dev`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/docs/agents/amelia-dev.md) | Use Amelia (bmad-agent-dev) to build changes, run planned stories unattended, review diffs, walk through code, generate tests, and wrap up finished epics. |
| [`john-pm`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/docs/agents/john-pm.md) | Use John (bmad-agent-pm) to shape what to build, plan prototypes or experiments, write product requirements, review existing docs, and coordinate launches. |
| [`mary-analyst`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/docs/agents/mary-analyst.md) | Use Mary (bmad-agent-analyst) to explore ideas, research markets, competitors, and codebases, pressure-test concepts, build business cases, and maintain AGENTS.md. |
| [`sally-ux-designer`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/docs/agents/sally-ux-designer.md) | Use Sally (bmad-agent-ux-designer) to design how your product looks and behaves, build a brand kit, explore visual directions, connect Figma or Stitch, and audit UIs. |
| [`sofia-po`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/docs/agents/sofia-po.md) | Use Sofia (bmad-agent-po) to turn notes or plans into organized build steps, track what is ready next, handle mid-project changes, and sync with issue trackers. |
| [`winston-architect`](https://github.com/bmad-code-org/BMAD-METHOD/blob/HEAD/docs/agents/winston-architect.md) | Use Winston (bmad-agent-architect) to choose a tech stack, align shared architecture across features, design AI systems, plan migrations, and review security or repo readiness. |
