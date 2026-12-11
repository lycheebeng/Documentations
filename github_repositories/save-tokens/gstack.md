# garrytan/gstack

[https://github.com/garrytan/gstack](https://github.com/garrytan/gstack) · list: [Saving tokens & agent workflows](README.md) · captured 2026-12-03

## What it is for

Garry Tan's (YC) small engineering team inside Claude Code. It has an office-hours partner, CEO, eng and design plan reviews, a diff reviewer, browser-driven QA, safety guards and a release engineer, all run as slash commands. It is benchmarked against the bare model and drops skills that lose.

**Use it when:** Shipping product code fast with built-in review, QA in a real browser and guarded deploys.

## How it works

```mermaid
flowchart LR
  OH["/office-hours"] --> PL["/plan-ceo / eng / design-review"]
  PL --> B["Build"]
  B --> RV["/review"]
  RV --> QA["/qa<br/>real browser"]
  QA --> SH["/ship + land-and-deploy"]
  G["guard / careful / freeze"] -.-> B
  SH --> RT["/retro"]
```

## Skills (66)

| Skill | What it does / when to use |
|---|---|
| [`gstack`](https://github.com/garrytan/gstack/blob/HEAD/SKILL.md) | Picks the gstack skill that fits a request: planning, review, QA, shipping, docs, security or design. Use for: gstack, which gstack skill, route this with gstack. (gstack) |
| [`autoplan`](https://github.com/garrytan/gstack/blob/HEAD/autoplan/SKILL.md) | Auto-review pipeline — runs the CEO, design, eng and DX reviews in order (lean run: one reviewer), auto-deciding. Use for: run all reviews, automatic review pipeline. (gstack) |
| [`benchmark-models`](https://github.com/garrytan/gstack/blob/HEAD/benchmark-models/SKILL.md) | Cross-model benchmark for gstack skills. Use for: cross model benchmark, compare claude gpt gemini. (gstack) |
| [`benchmark`](https://github.com/garrytan/gstack/blob/HEAD/benchmark/SKILL.md) | Web performance regression detection. Use for: web performance benchmark, check page speed. (gstack) |
| [`browse`](https://github.com/garrytan/gstack/blob/HEAD/browse/SKILL.md) | Drive a real browser through Aside: open a page, read it, click through a flow, take screenshots, check console errors. Use for: browse a page, open this url, take page screenshot. (gstack) |
| [`hackernews-frontpage`](https://github.com/garrytan/gstack/blob/HEAD/browser-skills/hackernews-frontpage/SKILL.md) | Scrape the Hacker News front page (titles, points, comment counts). |
| [`build-check`](https://github.com/garrytan/gstack/blob/HEAD/build-check/SKILL.md) | Use when coding: run the checks and tests /gstack-ship picks until green. Use for: run the checks, make the tests pass, make it green. (gstack) |
| [`canary`](https://github.com/garrytan/gstack/blob/HEAD/canary/SKILL.md) | Post-deploy canary monitoring. Use for: monitor after deploy, canary check. (gstack) |
| [`captain`](https://github.com/garrytan/gstack/blob/HEAD/captain/SKILL.md) | Run a crew of coding agents from one controller (also /crew): lanes send READY blocks and never merge; the controller merges through trains, keeps the digest, relays approvals, fixes flakes daily. Use for: captain, crew.… |
| [`careful`](https://github.com/garrytan/gstack/blob/HEAD/careful/SKILL.md) | Safety guardrails for destructive commands. Use for: be careful, warn before destructive, safety mode. (gstack) |
| [`codex`](https://github.com/garrytan/gstack/blob/HEAD/codex/SKILL.md) | OpenAI Codex CLI wrapper — three modes. Use for: codex review, second opinion, outside voice challenge. (gstack) |
| [`context-restore`](https://github.com/garrytan/gstack/blob/HEAD/context-restore/SKILL.md) | Restore working context saved earlier by /context-save. Use for: resume where i left off, restore context, where was i. (gstack) |
| [`context-save`](https://github.com/garrytan/gstack/blob/HEAD/context-save/SKILL.md) | Save working context. Use for: save progress, save state, save my work, context save. (gstack) |
| [`design-consultation`](https://github.com/garrytan/gstack/blob/HEAD/design-consultation/SKILL.md) | Design consultation: understands your product, researches the landscape, proposes a complete design system (aesthetic, typography, color, layout, spacing, motion), and generates font+color preview... (gstack) |
| [`design-html`](https://github.com/garrytan/gstack/blob/HEAD/design-html/SKILL.md) | Design finalization: generates production-quality Pretext-native HTML/CSS. Use for: build the design, code the mockup, make design real. (gstack) |
| [`design-motion`](https://github.com/garrytan/gstack/blob/HEAD/design-motion/SKILL.md) | Design motion: animate UI in code, or loop an approved design as MP4/GIF. Use for: animate this component, animate this design. (gstack) |
| [`design-review`](https://github.com/garrytan/gstack/blob/HEAD/design-review/SKILL.md) | Designer's eye QA: finds visual inconsistency, spacing issues, hierarchy problems, AI slop patterns, and slow interactions — then fixes them; --build checks UI while you build it. Use for: visual design audit, design qa.… |
| [`design-shotgun`](https://github.com/garrytan/gstack/blob/HEAD/design-shotgun/SKILL.md) | Design shotgun: generate multiple AI design variants, open a comparison board, collect structured feedback, and iterate. Use for: explore design variants, build working versions. (gstack) |
| [`deslop-shared-libs`](https://github.com/garrytan/gstack/blob/HEAD/deslop-shared-libs/SKILL.md) | Find worthwhile shared-code extractions in recent work. Use for: find code worth sharing. (gstack) |
| [`devex-review`](https://github.com/garrytan/gstack/blob/HEAD/devex-review/SKILL.md) | Live developer experience audit. Use for: live dx audit, test developer experience. (gstack) |
| [`diagram`](https://github.com/garrytan/gstack/blob/HEAD/diagram/SKILL.md) | Turn an English description (or mermaid source) into a diagram triplet: the source, an editable .excalidraw file you can open on excalidraw.com, and rendered SVG + PNG. Use for: make a diagram, draw a diagram. (gstack) |
| [`document-generate`](https://github.com/garrytan/gstack/blob/HEAD/document-generate/SKILL.md) | Generate missing documentation from scratch for a feature, module, or entire project. Use for: write docs for this, generate documentation. (gstack) |
| [`document-release`](https://github.com/garrytan/gstack/blob/HEAD/document-release/SKILL.md) | Release documentation audit. Use for: update docs after ship, document what changed. (gstack) |
| [`eval-plan`](https://github.com/garrytan/gstack/blob/HEAD/eval-plan/SKILL.md) | Preregister a paid eval (bars, arms, decoys, stop rules), dry-run it at zero cost, then run a three-item priced pilot whose spend table gates approval. (gstack) |
| [`freeze`](https://github.com/garrytan/gstack/blob/HEAD/freeze/SKILL.md) | Restrict file edits to a specific directory for the session. Use for: freeze edits to directory, lock editing scope. (gstack) |
| [`gstack-upgrade`](https://github.com/garrytan/gstack/blob/HEAD/gstack-upgrade/SKILL.md) | Upgrade gstack to the latest version. Use for: upgrade gstack, update gstack version. |
| [`guard`](https://github.com/garrytan/gstack/blob/HEAD/guard/SKILL.md) | Full safety mode: destructive command warnings + directory-scoped edits. Use for: full safety mode, guard against mistakes. (gstack) |
| [`health`](https://github.com/garrytan/gstack/blob/HEAD/health/SKILL.md) | Code quality dashboard. Use for: code health check, quality dashboard. (gstack) |
| [`ios-clean`](https://github.com/garrytan/gstack/blob/HEAD/ios-clean/SKILL.md) | Remove the DebugBridge SPM package and all #if DEBUG wiring from an iOS app. Use for: clean the ios debug bridge, remove debugbridge. (gstack) |
| [`ios-design-review`](https://github.com/garrytan/gstack/blob/HEAD/ios-design-review/SKILL.md) | Visual design audit for iOS apps on real hardware. Use for: review the ios design, audit the iphone app visuals. (gstack) |
| [`ios-fix`](https://github.com/garrytan/gstack/blob/HEAD/ios-fix/SKILL.md) | Autonomous iOS bug fixer. Use for: fix this ios bug, patch the iphone app. (gstack) |
| [`ios-qa`](https://github.com/garrytan/gstack/blob/HEAD/ios-qa/SKILL.md) | Live-device iOS QA for SwiftUI apps. Use for: ios qa, test the iphone app, test the ipad app. (gstack) |
| [`ios-sync`](https://github.com/garrytan/gstack/blob/HEAD/ios-sync/SKILL.md) | Regenerate the iOS debug bridge against the latest upstream gstack templates. Use for: resync the ios debug bridge, regenerate ios accessors. (gstack) |
| [`land-and-deploy`](https://github.com/garrytan/gstack/blob/HEAD/land-and-deploy/SKILL.md) | Land and deploy workflow. Use for: merge and deploy, land the pr, ship to production. (gstack) |
| [`landing-report`](https://github.com/garrytan/gstack/blob/HEAD/landing-report/SKILL.md) | Read-only queue dashboard for workspace-aware ship. Use for: landing report, version queue, ship queue. (gstack) |
| [`learn`](https://github.com/garrytan/gstack/blob/HEAD/learn/SKILL.md) | Manage project learnings. Use for: show learnings, learn my taste. |
| [`make-pdf`](https://github.com/garrytan/gstack/blob/HEAD/make-pdf/SKILL.md) | Always read first before any PDF (letters, essays, reports, resumes); don't hand-code ReportLab, WeasyPrint or fpdf: one command turns markdown into a finished PDF, faster. Use for: create pdf, write pdf, export pdf. (gs… |
| [`modernize`](https://github.com/garrytan/gstack/blob/HEAD/modernize/SKILL.md) | Bring an aging PR onto its current base and decide: MODERNIZE, REWORK or CLOSE. Use for: modernize this pr, rebase this old pr. (gstack) |
| [`office-hours`](https://github.com/garrytan/gstack/blob/HEAD/office-hours/SKILL.md) | YC Office Hours — two modes. Use for: brainstorm this, is this worth building. (gstack) |
| [`open-gstack-browser`](https://github.com/garrytan/gstack/blob/HEAD/open-gstack-browser/SKILL.md) | Launch GStack Browser — AI-controlled Chromium with the sidebar extension baked in. Use for: open gstack browser, launch chromium. |
| [`gstack-openclaw-ceo-review`](https://github.com/garrytan/gstack/blob/HEAD/openclaw/skills/gstack-openclaw-ceo-review/SKILL.md) | Use when asked to review a plan, challenge a proposal, run a CEO review, poke holes in an approach, think bigger about scope, or decide whether to expand or reduce the plan. |
| [`gstack-openclaw-office-hours`](https://github.com/garrytan/gstack/blob/HEAD/openclaw/skills/gstack-openclaw-office-hours/SKILL.md) | Use when asked to brainstorm, evaluate whether an idea is worth building, run office hours, or think through a new product idea or design direction before any code is written. |
| [`gstack-openclaw-retro`](https://github.com/garrytan/gstack/blob/HEAD/openclaw/skills/gstack-openclaw-retro/SKILL.md) | Weekly engineering retrospective. Analyzes commit history, work patterns, and code quality metrics with persistent history and trend tracking. Team-aware with per-person contributions, praise, and growth areas. Use when… |
| [`pair-agent`](https://github.com/garrytan/gstack/blob/HEAD/pair-agent/SKILL.md) | Pair a remote AI agent with your browser. Use for: pair with agent, connect remote agent. (gstack) |
| [`plan-ceo-review`](https://github.com/garrytan/gstack/blob/HEAD/plan-ceo-review/SKILL.md) | CEO/founder-mode plan review. Use for: think bigger, expand scope, strategy review. (gstack) |
| [`plan-design-review`](https://github.com/garrytan/gstack/blob/HEAD/plan-design-review/SKILL.md) | Designer's eye plan review — interactive, like CEO and Eng review. Use for: design plan review, review ux plan. (gstack) |
| [`plan-devex-review`](https://github.com/garrytan/gstack/blob/HEAD/plan-devex-review/SKILL.md) | Interactive developer experience plan review. Use for: developer experience review, dx plan review. (gstack) |
| [`plan-eng-review`](https://github.com/garrytan/gstack/blob/HEAD/plan-eng-review/SKILL.md) | Use when planning a feature or reviewing a plan: locks in architecture, data flow, edge cases, tests and performance. Use for: plan a feature, review architecture, eng plan review. (gstack) |
| [`plan-tune`](https://github.com/garrytan/gstack/blob/HEAD/plan-tune/SKILL.md) | Self-tuning question sensitivity + developer psychographic for gstack (v1: observational). Use for: tune questions, stop asking me that. (gstack) |
| [`qa-only`](https://github.com/garrytan/gstack/blob/HEAD/qa-only/SKILL.md) | Report browser/API/CLI/job/worker/webhook bugs. Use for: qa report only, just report bugs, test but dont fix. (gstack) |
| [`qa`](https://github.com/garrytan/gstack/blob/HEAD/qa/SKILL.md) | Use when you test the site, API or CLI and fix bugs. Use for: qa test this, find bugs on site, test the site. (gstack) |
| [`retro`](https://github.com/garrytan/gstack/blob/HEAD/retro/SKILL.md) | Weekly engineering retrospective. Use for: weekly retro, what did we ship. (gstack) |
| [`review`](https://github.com/garrytan/gstack/blob/HEAD/review/SKILL.md) | Use when you review a diff before it lands: local changes, a branch or a PR. Use for: review my changes, look over my diff, review this pr. (gstack) |
| [`runaway-stopper`](https://github.com/garrytan/gstack/blob/HEAD/runaway-stopper/SKILL.md) | Find runaway Capy threads and subagents, stop or rotate them safely, and prevent repeats. Use for: find runaway threads, stop runaway jobs. (gstack) |
| [`scrape`](https://github.com/garrytan/gstack/blob/HEAD/scrape/SKILL.md) | Pull data from a web page through the Aside browser — your real, already signed-in sessions. Use for: scrape this page, get data from, pull from. (gstack) |
| [`setup-browser-cookies`](https://github.com/garrytan/gstack/blob/HEAD/setup-browser-cookies/SKILL.md) | Import cookies from your real Chromium browser into the headless browse session. Use for: import browser cookies, login to test site. (gstack) |
| [`setup-deploy`](https://github.com/garrytan/gstack/blob/HEAD/setup-deploy/SKILL.md) | Configure deployment settings for /land-and-deploy. Use for: configure deploy, setup deployment. |
| [`setup-gbrain`](https://github.com/garrytan/gstack/blob/HEAD/setup-gbrain/SKILL.md) | Set up gbrain for this coding agent: install the CLI, initialize a local PGLite or Supabase brain, register MCP, capture per-remote trust policy. Use for: setup gbrain, install gbrain, connect gbrain. (gstack) |
| [`gstack-ship`](https://github.com/garrytan/gstack/blob/HEAD/ship/SKILL.md) | Ship it: merge the base, run tests, review the diff, bump VERSION and CHANGELOG, push and create a PR. Use for: ship it, create a pr, push to main. (gstack) |
| [`skillify`](https://github.com/garrytan/gstack/blob/HEAD/skillify/SKILL.md) | Codify the most recent successful /scrape flow into a permanent browser-skill on disk. Use for: skillify, codify this scrape, save this scrape. (gstack) |
| [`spec`](https://github.com/garrytan/gstack/blob/HEAD/spec/SKILL.md) | Turn vague intent into a precise, executable spec in five phases. Use for: spec this out, file an issue, write up a ticket. (gstack) |
| [`sync-gbrain`](https://github.com/garrytan/gstack/blob/HEAD/sync-gbrain/SKILL.md) | Keep gbrain current with this repo's code and refresh agent search guidance in CLAUDE.md and AGENTS.md. Use for: sync gbrain, refresh gbrain, reindex repo. (gstack) |
| [`test-audit`](https://github.com/garrytan/gstack/blob/HEAD/test-audit/SKILL.md) | Find low-value or duplicate tests and the test-only code they keep alive. Use for: audit the test suite, find low-value tests. (gstack) |
| [`ubicloud`](https://github.com/garrytan/gstack/blob/HEAD/ubicloud/SKILL.md) | Run a heavy suite, build or eval on an ephemeral 16-vCPU Ubicloud VM: TTL-named VMs, a reaper, quota preflight and a hang watchdog. Use for: run on ubicloud, ubicloud vm, remote test run. (gstack) |
| [`unfreeze`](https://github.com/garrytan/gstack/blob/HEAD/unfreeze/SKILL.md) | Clear the freeze boundary set by /freeze, allowing edits to all directories again. Use for: unfreeze edits, unlock all directories. (gstack) |
| [`write-skill`](https://github.com/garrytan/gstack/blob/HEAD/write-skill/SKILL.md) | Write a new agent skill or improve one without bloat: the edit ladder, levels, drift and size checks, full diets. Use for: write a skill, improve this skill. (gstack) |

## Agents (0)

_No agents found._

## Slash commands (1)

`/gstack-setup`
