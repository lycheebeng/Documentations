# Comparable courses and curricula on building software with AI coding agents (as of Dec 2026)

Baseline (user's course, from D:/AI/pokedex/course/README.md): 0 How agents work (harness vs model, context, cost/effort) → 1 Workshop setup (CLAUDE.md, skills, hooks, memory, subagents) → 2 Idea to spec → 3 Planning → 4 TDD → 5 Implementation loop (autonomy, loops, parallel agents) → 6 Verification/debugging → 7 Code review → 8 Shipping and validation → 9 Evals → 10 Staying the engineer → A Agent theory. Ordered by project stage; each lesson is a reference with TL;DR, worked examples, a short "Quick exercise (Cadence)" and a checklist. No graded work, no quizzes, no shared running project named in the README. Note: the README lesson titles do not name MCP, permissions/security, headless/CI, plugins or team rollout; I did not check whether lesson bodies mention them in passing.

## Q1. What public courses exist, and what is their syllabus?

### Takeaway
There are six or so solid, current (2025–2026) public curricula: Anthropic Academy (several short Claude Code courses plus an advanced "Claude Code in Action"), DeepLearning.AI's Claude Code short course, Stanford CS146S, Matt Pocock's AI Hero cohort, Microsoft Learn / GitHub Copilot coding-agent modules, and Addy Osmani's material (LinkedIn Learning course plus the free "Agent Engineer" course, which is about building agents rather than coding with them). Most are tool- or feature-organised; the user's course is unusual in being organised by project stage.

### Cited Findings

**Anthropic Academy (Skilljar)**
- Claude Code 101: listed as 12 lectures, about 1 hour of video; modules cover CLAUDE.md, subagents, skills, MCP and hooks — [Skilljar Claude Code 101](https://anthropic.skilljar.com/claude-code-101/469797) (via search snippet; the page returned 403 to direct fetch).
- Separate short courses: "Introduction to agent skills" (6 lectures, ~30 min; build, configure and share skills), "Introduction to subagents" (4 lectures, ~20 min; context management and delegation), "Introduction to Model Context Protocol" (16 lectures, ~1 h; build MCP servers/clients in Python), "MCP: Advanced Topics" (sampling, notifications, transports) — [Skilljar intro to agent skills](https://anthropic.skilljar.com/introduction-to-agent-skills); [Anthropic Academy catalog](https://anthropic.skilljar.com/) (search snippets).
- Catalog size reported inconsistently: 21 courses per one guide, 17 public courses per another (as of May 5, 2026) — [Tutorials Dojo guide](https://tutorialsdojo.com/claude-skills-unlocked-a-practical-guide-to-anthropic-academys-21-free-courses/); conflicting count from a now-404 Intercom article. Treat counts as unverified.
- "Claude Code in Action" (current version) is positioned as advanced: running Claude Code for long, hands-off sessions; scoping and steering long sessions, CLAUDE.md, enforcing rules with hooks, scheduled runs, verifying results "when no one is watching." Skilljar lessons include Permission Modes, Hooks, Automate Repeat Work, Routines and Headless, GitHub Actions and Code Review, Verify and Share, Plugins, plus a quiz per section and a course quiz; it ends with packaging the setup as a team-installable plugin. Prerequisite: already used Claude Code and edited a CLAUDE.md — [Skilljar Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action) (via search snippet).
- DataCamp's syndicated version organises it into four chapters: Steer the Work, Configure Claude, Automate Repeat Work, Verify and Share; Coursera lists 5 modules — [DataCamp](https://www.datacamp.com/courses/claude-code-in-action); [Coursera](https://www.coursera.org/learn/claude-code-in-action?authMode=login).

**DeepLearning.AI — "Claude Code: A Highly Agentic Coding Assistant"** (with Anthropic, taught by Elie Schoppik; intermediate, ~2 h; page shows "Updated Aug 17, 2026")
- Lessons: What is Claude Code → Setup & Codebase Understanding (13m) → Adding Features (17m) → Testing, Error Debugging and Code Refactoring (12m) → Adding Multiple Features Simultaneously (git worktrees, 11m) → GitHub Integration & Hooks (10m) → Refactoring a Jupyter Notebook & Creating a Dashboard (12m) → Web App from a Figma Mockup (9m) → graded quiz + "Prompts & Summaries" reading — [DeepLearning.AI course page](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant).
- Course-level outcomes include extending Claude Code with MCP servers (Playwright, Figma), CLAUDE.md, plan-before-code, and parallel sessions — [same](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant).
- Example projects: an existing RAG chatbot codebase (lessons 4–8), an e-commerce notebook (9), a Figma-to-web-app on FRED data (10) — [same](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant).

**Stanford CS146S "The Modern Software Developer"** (Mihail Eric; 3 units; weekly lectures, hands-on coding sessions, industry guests, final project) — [course site](https://themodernsoftware.dev/)
- Fall 2026 description names MCP, agent skills, spec-driven development, loop engineering and "the software factory" — [course site](https://themodernsoftware.dev/).
- Fall 2026 schedule (third-party pull of the official site data, Sep 11, 2026): W1 course intro, build Claude Code in 200 lines; how SOTA coding agents are designed (system prompts) · W2 advanced prompting, RePPIT, spec-driven development; MCP and tool calling · W3 agent skills (guest Lee Robinson, Cursor) · W4 customising your setup: CLAUDE.md, AGENTS.md, hooks (guest Boris Cherny, Anthropic) · W5 agent readiness in your repos (Eno Reyes, Factory) · W6 agentic code review (Silas Alberti, Cognition) · W7 security in AI codebases (Isaac Evans, Semgrep) · W8 background agents, async task launching (Cloudflare) · W9 guests (Elad Gil, Amjad Masad) · W10 coding agents in big teams (MCP portals, gateways, routing); the software factory — [heyuan110 follow-along](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/).
- Fall 2026 grading: final project 50%, open-source contributions 30%, assignments 15%, participation 5% — [same](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/).
- Fall 2025 (older edition): weekly topics as summarised by that author: LLM basics/prompting, agent anatomy and MCP, AI IDE and context, agent patterns, Warp terminal, testing and security, code review, one-prompt app building, post-deployment ops, future of SE; assignments included "Build a coding agent from scratch", "Build a Custom MCP Server" (+ design-doc template), "Coding with Claude Code", "Writing Secure AI Code", "Code Review Reps"; final project 80% — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/); public assignments repo week1–week6/8 — [GitHub](https://github.com/mihail911/modern-software-dev-assignments). The week mapping for 2025 is the blogger's reconstruction.

**Matt Pocock — AI Hero "Claude Code for Real Engineers"** (2-week cohort starting March 30; year not stated on page, likely 2026) — [AI Hero teaser](https://www.aihero.dev/my-claude-code-cohort-a-teaser)
- Order: Fundamentals (LLM constraints, sub-agents, before the tool) → Day 1 core loop: explore, build, clear (plan mode, compaction; ship a feature) → Day 2 steering: AGENTS.md, custom skills → Day 3 multi-phase plans: PRDs, phases with context clears, tracer bullets → Day 4 feedback loops: a "do work" skill, TDD → autonomous agents ("Ralph", committing from a GitHub issue backlog) → final day human-in-the-loop: research, prototyping, QA plans, architecting codebases agents work well in — [same](https://www.aihero.dev/my-claude-code-cohort-a-teaser).
- Format: self-paced drops over two weeks, live office hours, Discord; learners apply it to their own codebase; no exercises or running project mentioned — [same](https://www.aihero.dev/my-claude-code-cohort-a-teaser).

**Addy Osmani**
- LinkedIn Learning "AI-Native Engineering Foundations" (May 27, 2026; 1h51m; 1 exercise file, 5 quizzes): AI-native mindset (vibe coding vs agentic engineering, the 70% problem) → tools and modalities (IDE, CLI, choosing modality, cloud agents in a sandbox) → first session (review-iterate workflow, when AI gets it wrong) → prompt engineering → context engineering → building your personal workflow — [LinkedIn Learning](https://www.linkedin.com/learning/ai-native-engineering-foundations).
- "Agent Engineer" (free, 19 lessons, 2026): building agents with Google ADK; Part 3 deep-dives on AGENTS.md, MCP (incl. MCP vs CLI tools, security), agent skills, orchestrators; only lesson 13 explicitly hands-on; no running project — [addyosmani.com/agents](https://addyosmani.com/agents/). Different scope (agent building, not coding with agents).

**Microsoft Learn / GitHub**
- Module "Accelerate development with Copilot in the cloud" (formerly "Copilot coding agent"; updated Oct 28, 2026; 8 units): cloud vs IDE agent; enable, monitor usage and manage costs; safeguards, risks, limitations; assign issues and track PR sessions; @copilot change requests and troubleshooting; configure environment and extend with MCP; test and validate before merging; responsible use. Hands-on exercise (assign an issue in your own repo) plus a module assessment — [Microsoft Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent).
- Related: "Building applications with GitHub Copilot agent mode" module (IDE agent mode, Codespaces) and the 10-hour "Mastering GitHub Copilot for Paired Programming" repo course — [MS Learn agent mode](https://learn.microsoft.com/training/modules/github-copilot-agent-mode); [GitHub repo](https://github.com/microsoft/Mastering-GitHub-Copilot-for-Paired-Programming).

**O'Reilly "Agentic Engineering" intensive** (Ben O'Mahony, Thoughtworks; five weekly sessions from Jan 26): architecture choice → evaluation suite (task success, tool use, safety, latency, cost) → agent runtime (failure analysis, regression, sandboxing, shell gating, secret handling) → production readiness (observability, security, cost, governance, red teaming) → capstone review; team capstone of five, weekly deliverables, certificate — [O'Reilly](https://www.oreilly.com/live/intensive-agentic-engineering.html). Building agent systems rather than coding with agents, but relevant for lesson 9 (evals).

### Inferences
- Closest peers to the user's course in scope and audience: Anthropic Claude Code 101 + Claude Code in Action, DeepLearning.AI, AI Hero, CS146S. Copilot and Osmani's LinkedIn course are the tool-agnostic/other-vendor comparators.
- The user's course covers the "engineering discipline" arc (spec, plan, TDD, verify, review, ship, evals, judgment) more deeply than any of the short courses; only AI Hero and CS146S approach it.

### Gaps
- Could not fetch Anthropic Skilljar pages directly (403), so Claude Code 101 and Claude Code in Action lesson lists come from search snippets and DataCamp/Coursera mirrors.
- Did not find a Cursor or Google official learning path with a syllabus in the searches run; not researched further.
- CS146S Fall 2026 assignments and final-project brief were not posted as of the Sep 2026 snapshot.

## Q2. Topics common in peer courses but missing (or thin) in this course

### Takeaway
The clearest gaps against the field are MCP, permissions/security, headless/CI/background agents (GitHub Actions, scheduled runs), packaging and sharing setups for a team (plugins), and making an existing repo "agent-ready". Cost appears in peers as budgeting/usage monitoring, which the course touches only in lesson 0.

### Cited Findings
- **MCP**: taught in Claude Code 101, a dedicated Anthropic MCP course, DeepLearning.AI (Playwright and Figma MCP), CS146S W2 and W10, Microsoft Learn ("extend its capabilities with MCP"), Osmani's Agent Engineer — [Skilljar 101](https://anthropic.skilljar.com/claude-code-101/469797); [DeepLearning.AI](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant); [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/); [MS Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent); [Agent Engineer](https://addyosmani.com/agents/).
- **Security / permissions / sandboxing**: Claude Code in Action has a Permission Modes lesson and quiz — [Skilljar](https://anthropic.skilljar.com/claude-code-in-action); CS146S W7 "Security in AI codebases" (Semgrep) and 2025 "Writing Secure AI Code" — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/); Microsoft Learn unit on security, risks and limitations — [MS Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent); O'Reilly covers sandboxing, shell gating, secret handling — [O'Reilly](https://www.oreilly.com/live/intensive-agentic-engineering.html).
- **Headless / CI / background agents**: Claude Code in Action "Routines and Headless", "GitHub Actions and Code Review", scheduled runs — [Skilljar](https://anthropic.skilljar.com/claude-code-in-action); CS146S W8 background agents — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/); DeepLearning.AI GitHub integration lesson — [DeepLearning.AI](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant); the whole Copilot cloud-agent module (issue → PR) — [MS Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent); AI Hero's Ralph agents from an issue backlog — [AI Hero](https://www.aihero.dev/my-claude-code-cohort-a-teaser).
- **Team sharing / adoption**: Claude Code in Action ends by packaging a setup as a team plugin — [Skilljar](https://anthropic.skilljar.com/claude-code-in-action); CS146S W10 "coding agents in big teams (MCP portals, gateways, routing)" — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/); Microsoft Learn "responsible use" and admin/cost controls — [MS Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent).
- **Existing codebases / agent readiness**: DeepLearning.AI opens with understanding an existing codebase — [DeepLearning.AI](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant); CS146S W5 "agent readiness in your repos" — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/); AI Hero "architecting codebases that AI agents work well with", "explore" as Day 1 — [AI Hero](https://www.aihero.dev/my-claude-code-cohort-a-teaser).
- **Cost**: Microsoft Learn objective "monitor its usage, and manage costs" — [MS Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent); O'Reilly evals include latency and cost — [O'Reilly](https://www.oreilly.com/live/intensive-agentic-engineering.html).
- **Build-an-agent-from-scratch**: CS146S W1 "build Claude Code in 200 lines" and 2025 assignment "Building a coding agent from scratch" — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/).
- **Modality choice (IDE vs CLI vs cloud agent)**: Osmani LinkedIn chapter 2 — [LinkedIn Learning](https://www.linkedin.com/learning/ai-native-engineering-foundations).
- **Non-code inputs**: Figma mockups, notebooks/dashboards — [DeepLearning.AI](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant).

### Inferences
- Topics the user's course has that peers mostly lack or treat lightly: idea-to-spec "grilling", TDD as its own lesson (only AI Hero matches), evidence-before-claims verification, post-PR validation against the spec, evals for AI features, and "staying the engineer" (only Osmani's mindset chapter and AI Hero's human-in-the-loop day are comparable).
- Highest-value additions given a Claude Code focus: (1) MCP + permissions/sandboxing in lesson 1 or a new security lesson; (2) a headless/GitHub Actions/scheduled-run section in lesson 5 or 8; (3) an "existing codebase / agent-readiness" section, since the stage-ordered syllabus implicitly assumes greenfield; (4) a short team-sharing section (plugins, shared CLAUDE.md/settings).

### Gaps
- No source found quantifying how often these topics appear across a larger sample of courses (Udemy/Coursera masterclasses were not examined).

## Q3. How do they sequence material, and do they use a running project?

### Takeaway
Most peers are tool-first (what it is → setup/config → features → automation). AI Hero is concept-first then workflow-stacked; CS146S is concept/theory-first and broadens to teams; only the user's course is strictly project-stage-ordered. Running projects are rare: DeepLearning.AI reuses one codebase for most lessons; university and O'Reilly use capstones; AI Hero uses the learner's own repo.

### Cited Findings
- DeepLearning.AI: tool intro → setup and codebase understanding → features → testing/debugging → parallel work → GitHub/hooks → two extra mini-projects; a RAG chatbot codebase runs through lessons 4–8 — [DeepLearning.AI](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant).
- Anthropic splits beginner (Claude Code 101 feature tour) from advanced (Claude Code in Action: steer → configure → automate → verify and share), ending in a plugin capstone — [Skilljar](https://anthropic.skilljar.com/claude-code-in-action); [DataCamp](https://www.datacamp.com/courses/claude-code-in-action).
- AI Hero teaches LLM constraints before the tool, stacks modules so each depends on the previous, puts autonomy after steering and feedback loops, and ends with human-in-the-loop as a counterweight — [AI Hero](https://www.aihero.dev/my-claude-code-cohort-a-teaser).
- CS146S starts by building a mini coding agent and agent internals, then prompting/spec → MCP → skills → setup → repo readiness → review → security → background agents → teams; final project 50% — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/).
- Microsoft Learn: concept → security/risks → workflow → customise/validate → responsible use → exercise → assessment — [MS Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent).
- O'Reilly: one team capstone carried across all five weeks with a deliverable each week — [O'Reilly](https://www.oreilly.com/live/intensive-agentic-engineering.html).

### Inferences
- The user's course already shares AI Hero's "theory before tool" (lesson 0) and "autonomy after feedback loops" ordering. Its lesson 1 front-loads all configuration (CLAUDE.md, skills, hooks, memory, subagents) before any building; AI Hero and DeepLearning.AI instead ship a first feature on day 1 and introduce steering files afterwards. Worth considering a "first win" before the workshop-setup lesson.
- Security/risk is placed early in Microsoft Learn (unit 2) and as a full week in CS146S; the user's course has no slot for it.
- A single running project (e.g. the repo's own pokedex) carried through lessons 2–8 would match the stage-based structure better than per-lesson Quick exercises; this is the strongest format peers use (DeepLearning.AI, O'Reilly, CS146S final project).

### Gaps
- Could not confirm whether CS146S Fall 2026 uses one project across assignments.

## Q4. Hands-on formats

### Takeaway
Peers use short video + quizzes (Anthropic, DeepLearning.AI, LinkedIn, Microsoft), one guided exercise on the learner's repo (Microsoft), cohort office hours and community (AI Hero, O'Reilly), and graded projects and open-source contributions (CS146S). The user's course is text-reference with ungraded quick exercises and checklists, which no peer emphasises as much.

### Cited Findings
- Anthropic Claude Code in Action: a quiz per section plus a course quiz; plugin capstone — [Skilljar](https://anthropic.skilljar.com/claude-code-in-action).
- DeepLearning.AI: 10 video lessons, a 7-minute graded quiz, a "Prompts & Summaries of Lessons" reading — [DeepLearning.AI](https://www.deeplearning.ai/courses/claude-code-a-highly-agentic-coding-assistant).
- LinkedIn (Osmani): 1 exercise file and 5 quizzes — [LinkedIn Learning](https://www.linkedin.com/learning/ai-native-engineering-foundations).
- Microsoft Learn: hands-on exercise in your own GitHub repo, module assessment for a profile pass — [MS Learn](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent).
- CS146S: final project 50%, open-source contributions 30%, assignments 15% (Fall 2026); 2025 assignments include "Code Review Reps" and building an MCP server — [heyuan110](https://www.heyuan110.com/posts/ai/2026-09-11-cs146s-fall-2026-follow-along/).
- AI Hero: self-paced drops, live office hours, Discord, apply to own codebase — [AI Hero](https://www.aihero.dev/my-claude-code-cohort-a-teaser).
- O'Reilly: weekly team deliverables, breakouts, certificate — [O'Reilly](https://www.oreilly.com/live/intensive-agentic-engineering.html).

### Inferences
- Cheap format additions for the user's course: a 5-question self-check per lesson (most peers have quizzes); "reps" drills such as CS146S's code-review reps (e.g. review three agent PRs with planted bugs) for lessons 6–7; a capstone that produces a shareable artifact (Anthropic's plugin capstone maps well to the course's lesson-1 skills/hooks).
- The checklist-as-working-reference format is a differentiator; peers mostly provide "prompt summaries" (DeepLearning.AI) rather than stage checklists.

### Gaps
- No public completion or learning-outcome data for any of these courses was found, so format effectiveness cannot be compared.
