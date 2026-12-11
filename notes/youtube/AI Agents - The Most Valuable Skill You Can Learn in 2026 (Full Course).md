---
title: "AI Agents: The Most Valuable Skill You Can Learn in 2026 (Full Course)"
channel: "Open Residency"
url: https://www.youtube.com/watch?v=5p-sq8v3OXw
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-12-01
model: allowed model (not runtime-verified)
transcript: auto-generated, en
tags: [ai-agents, personal-ai-os, context-engineering, mcp, skills, claude-code, non-technical]
---

# AI Agents: The Most Valuable Skill You Can Learn in 2026 (Full Course)

## TL;DR
This long-form course (hosted by Mark on Open Residency with guest Remi, a non-technical founder) argues that AI usage has shifted from Stage 1 (chat: question-to-answer) to Stage 2 (agents: goal-to-result), and that operators and employees who build a personal AI operating system will dramatically outpace those stuck in chat. Rather than treating agents as magic black boxes or chasing the latest model, Remi teaches a timeless framework modeled on onboarding a real employee: **Context** (Markdown files you own, anchored by `CLAUDE.md` / `AGENTS.md` and `memory.md`), **Tools** (connecting apps via MCPs like Apify, Firecrawl, Composio, Chrome DevTools, Playwright, and Higgsfield), and **Skills** (repeatable Markdown SOPs). He demonstrates live workflows in Claude Code—from Instagram analytics and competitor ad scraping to Beehiiv newsletter subject lines—and explains how to organize a "holding company" OS folder structure, weigh security trade-offs, and roll out AI bottom-up across a team.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Moving from chat to agents multiplies productivity (5–10x+) and cuts manual busywork (*speaker claim*) | Remi delegated finding 1Password credentials, creating a share link, and Slack messaging to an agent (~30s vs ~10 min manual); contrasts copy-pasting a Notion marketing brief through ChatGPT vs. having an agent pull assets and draft Klaviyo/Meta ads end-to-end | [01:42](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=102s), [03:30](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=210s), [07:12](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=432s) |
| Agents work via an **Observe → Think → Act** loop inside a harness (*demonstrated*) | Live Claude Code demo analyzing 60 Instagram reels: searches local files, reads datasets, spawns a subagent for missing spoken hooks, and outputs an HTML report | [10:01](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=601s), [11:45](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=705s) |
| Owning context in local Markdown files beats chat "memory" black boxes (*demonstrated*) | Empty `demo` folder in Claude Code doesn't know who Remi is; adding `CLAUDE.md` and a `context/` folder lets a fresh session immediately know his bio, voice, and offers—and stay portable across harnesses | [28:49](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=1729s), [32:20](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=1940s), [36:31](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=2191s) |
| Composio acts as an "MCP for MCPs" so tool connections aren't trapped in one app (*demonstrated*) | After Claude went down for an hour, Remi couldn't use 50+ tools in Codex; connecting tools once in Composio (including 3 Gmail accounts) exposes them via one custom MCP URL | [1:07:06](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=4026s), [1:08:40](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=4120s) |
| Skills (`SKILL.md`) turn one-off back-and-forth work into repeatable, chainable SOPs (*demonstrated*) | Demonstrates `ads-analyst` (scrapes Meta Ad Library + landing pages into a master report), `product-shoot` (iPhone cabinet photo → editorial shots via Higgsfield), and builds a `subject-lines` skill live using Beehiiv + Notion | [1:23:15](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=4995s), [1:31:05](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=5465s), [1:35:48](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=5748s), [1:40:16](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=6016s) |
| Frontier AI subscriptions heavily subsidize compute (~$300/mo plan ≈ $6,000 token usage) (*speaker claim*) | Remi notes AI labs are currently unprofitable, squeezing usage limits and introducing pay-as-you-go tiers for top models (e.g., "Fable 5" [likely misheard]) | [2:04:00](https://www.youtube.com/watch?v=5p-sq8v3OXw&t=7440s) |

## Section Breakdown

### [00:00] Stage 1 (Chat) vs. Stage 2 (Agents)
- Remi frames AI adoption in two stages: Stage 1 is **chat** (question-to-answer, like a smart consultant who gives advice you still have to execute), and Stage 2 is **agents** (goal-to-result, like an in-house hire who plans and executes end-to-end).
- Chat remains useful for quick one-off lookups (e.g., subway Apple Pay, hotel logistics), while meaningful multi-step work belongs in agents—illustrated by comparing manual campaign assembly (Notion → ChatGPT → Klaviyo → Meta Ads Manager) against an agent pulling assets, generating ad options, and staging drafts.
- **Why:** Chat cannot take meaningful execution work off a founder's or operator's plate; agents cut OPEX/labor bottlenecks and free humans for creative and strategic work.
- **Trade-offs / alternatives:** Using an agent for trivial Q&A is "killing a fly with a bazooka" (overkill); chat is faster for simple questions.

### [10:01] Under the Hood: The Agent Loop & Harnesses
- An agent executes a three-step loop—**Observe → Think → Act**—repeatedly until the exit criteria in your goal are satisfied, which makes defining "what done looks like" critical.
- Live demo in Claude Code: prompted to analyze Remi's top Instagram reels and build an HTML report, the agent searches local files, reads a 60-reel dataset, spawns a subagent for missing spoken hooks, and generates a ranked HTML report (~20–30 loops).
- An **agent harness** (Claude Code, Claude Cowork, Codex, Manus, Perplexity Computer) is simply the application running that loop; Remi compares harnesses to cars—learn the core driving fundamentals (Context, Skills, LLM, Tools) and you can switch cars in minutes.
- **Why:** Demystifies "I built an agent" hype—users aren't coding a new loop; they are tuning four levers (Context, Skills, Model, Tools) inside an existing harness.
- **Trade-offs / alternatives:** Vague goal definitions cause subjective or incomplete loops; model choice matters less than well-tuned context, skills, and tools.

### [20:57] Onboarding an Agent Like an Employee: Context & Markdown
- Raw out-of-the-box agents disappoint because they lack your business context, tools, and SOPs; Remi treats an agent like a capable stranger hired for ~$100/month with infinite bandwidth who still needs onboarding.
- **Context** is everything the agent should know before starting: `about-me`, `business-info`, `offer-catalog`, `brand-voice`, and `ideal-customer-profile` (ICP), stored as **Markdown (`.md`)** files.
- Recommended workflow: open a chat session and have the AI interview you (using voice dictation like Wispr Flow) to extract this knowledge, then review every line yourself so "AI slop" or wrong assumptions (e.g., an invented skincare pain point) don't pollute downstream outputs.
- **Why:** Markdown is plain text with lightweight structure (headings, bullets, bold), making it far faster and cheaper for agents to ingest than PDFs or `.docx` files, and owning `.md` files avoids ChatGPT's opaque, uncontrollable "memory" black box.
- **Trade-offs / alternatives:** PDFs/Word docs require extra parsing; built-in platform memory mixes personal and work context and locks you into one vendor.

### [33:37] `CLAUDE.md` / `AGENTS.md`, Context Rot & `memory.md`
- Demonstrates an empty `demo` folder in Claude Code vs. one containing `CLAUDE.md` (called `AGENTS.md` in Codex/other harnesses), which auto-loads at the start of every session as the "North Star" file pointing to a `context/` folder.
- Explains **context rot**: every session has a finite context window (inspectable via `/context` in Claude Code); bloated files or endless chats push early instructions out of memory and trigger hallucinations.
- Introduces `memory.md` as a self-improvement rules file: when you correct the agent (e.g., "always use dark mode for websites"), it logs the rule to `memory.md` so preferences persist across sessions and across different harnesses, using `@file` tagging to load files directly without extra search loops.
- **Why:** Keeps baseline context lean and high-density while allowing the agent to learn preferences over time without vendor lock-in.
- **Trade-offs / alternatives:** Relying solely on Claude's built-in memory traps preferences in Claude's desktop app; `memory.md` can eventually grow contradictory and require periodic "spring cleaning" audits.

### [52:08] Tools & MCPs (Model Context Protocol)
- **MCP** is a standardized translator sitting between the agent and third-party apps (Slack, Gmail, ClickUp, Stripe, Notion, Beehiiv), replacing brittle custom API glue.
- Shows how to add native connectors in Claude Desktop (`Customize → Connectors`, e.g., ClickUp) and custom connectors via MCP server URLs (e.g., Beehiiv), noting he now chooses SaaS vendors based on whether they ship an MCP and rarely opens app front-ends.
- **Security:** Remi grants full access (`Always allow`) because productivity gains outweigh his perceived risk, though Mark flags connecting payment/credit-card actions as the "last line of defense."
- **Why:** Gives the agent "hands" to read and act in real business systems from one intelligence layer.
- **Trade-offs / alternatives:** If cautious, start with **read-only** access or **draft-only** workflows (require human approval before sending/publishing) rather than full autonomous execution.

### [1:02:44] Top 6 Must-Have Tools / MCPs
- **Apify:** Marketplace of thousands of pre-built scrapers (Instagram, YouTube transcripts, Reddit, LinkedIn, Google Maps, leads); used earlier in the IG reel demo.
- **Firecrawl:** Reads and extracts full webpage structure, branding, and content—unlike default web search, which only fetches surface facts—enabling CRO audits and landing-page teardowns.
- **Composio:** An "MCP for MCPs" bridge supporting thousands of apps and multiple accounts per service (e.g., 3 Gmail accounts), keeping your toolset portable if Claude goes down and you switch to Codex.
- **Chrome DevTools MCP:** Spins up a fresh browser so the agent can visually inspect websites/apps it builds or fill out online forms using your context.
- **Playwright:** Controls your *existing* logged-in browser (solving Chrome DevTools' lack of saved logins), optionally paired with 1Password Touch ID approval.
- **Higgsfield:** Unified MCP for top image/video generation models (Google, OpenAI, etc.); demonstrated generating 20 static Meta ads for Bloom gummies after scraping competitor ads.
- **Why:** Covers scraping, deep web reading, portable app auth, browser automation (clean and logged-in), and visual/video generation.
- **Trade-offs / alternatives:** Chrome DevTools loses logins across sessions; Playwright carries higher account-access risk if paired with logged-in sessions/password managers.

### [1:18:43] Skills (`SKILL.md`): Packaging SOPs & Live Demos
- **Skills** solve the repeatability problem: instead of re-explaining formatting and workflow preferences in every new session, you save the process as a `SKILL.md` folder inside `.claude/skills/`.
- Every skill has three parts—`name`, `description`, and `content`—and uses **progressive disclosure**: only names and descriptions load at session start (like book spines on a shelf), while full instructions load only when triggered (via `/skill-name` or natural language).
- Two ways to build skills: **Goal-first / top-down** (ask the built-in skill creator to turn a PDF/spec into a skill) or **Process-first / bottom-up** (walk the agent through a task step-by-step once, then say "save this as a skill," iterating to V5–V10 over time).
- Live demos: `ads-analyst` (orchestrator skill calling sub-skills to scrape Meta Ad Library + landing pages into Markdown and HTML reports), `product-shoot` (turns raw iPhone cabinet photos into editorial shots via Higgsfield), and building a `subject-lines` skill live from Beehiiv performance data + Notion drafts; also shows chaining skills via an orchestrator (`youtube-publish-workflow`).
- **Why:** Packages proprietary taste, judgment, and multi-step SOPs into reusable assets without bloating the context window.
- **Trade-offs / alternatives:** Putting procedural instructions in `memory.md` creates a messy "de facto skill"; V1 skills are rarely perfect and require iterative refinement.

### [1:47:59] Folder Structure, Personal OS vs. Business Infra, & Team Rollout
- **Holding-company OS structure:** Instead of opening separate siloed folders per role (e.g., "Head of Marketing agent"), Remi works out of one top-level `OS` folder containing business pillars (`AI with Remi`, `Comfort`), `Personal` (`Health` for DEXA scans/bloodwork), and `Active` (one-off projects), using `@folder` tags and global vs. project-level `CLAUDE.md`/skills.
- **Cost & economics:** Remi spends ~$1,000/month across AI tools; notes frontier labs subsidize subscription compute heavily (~$300/mo ≈ $6,000 token value) and are tightening limits / adding pay-as-you-go tiers, pointing toward future open-source/local models on Mac Minis.
- **Two layers of AI:** Layer 1 is the **Personal AI OS** on your laptop; Layer 2 is **AI Business Infrastructure** (e.g., Hermes or OpenClaw running 24/7 on a dedicated Mac Mini for autonomous ops like customer support, still configured with `.md` files like `soul.md`, context, tools, and skills).
- **Team rollout & ownership:** Sharing/syncing skills across teams (GitHub, Google Drive) is still messy. Remi favors **bottom-up** training (make employees AI-literate with incentives/competitions so they automate their own nuanced workflows), while Mark argues for a **hybrid** of top-down discovery questionnaires + bottom-up skill building.
- **Why:** A single OS root scales cleanly as context windows grow, avoids over-engineering early, and separates personal productivity from always-on company infrastructure.
- **Trade-offs / alternatives:** Pure top-down AI consultants lack deep task nuance; pure bottom-up can be slow and triggers employee fear of automating themselves out of a job; Obsidian works for solo second-brains but gets messy for teams.

### [2:16:27] Rapid-Fire Q&A & Where to Start
- **First skill to build:** Email inbox triage running on a schedule 3x/day.
- **Biggest beginner mistake:** Perfectionism and fear of breaking something—just start.
- **Most overrated vs. underrated:** AI app builders (Lovable, Bolt) are overrated when you can build in a Claude Code folder; **Composio** is most underrated, and **Apify** was the game-changing MCP.
- **Never delegate:** Strategic thinking and live phone sales (AI voice sales agents).
- **Favorite skill:** **Claude Council** (inspired by "Ali Lehman" on X)—spins up 5 distinct persona sessions (optimist, contrarian, etc.), 5 anonymous peer-reviewer sessions, and 1 chairman session to stress-test decisions.
- **Action plan to start today:** Create an `OS` folder, have an AI interview you to build core `.md` context files, connect your key tools, and aim to complete one full workday inside your agent harness—turning any repeated task into a skill.

## Concepts and Terminology
- **Agent vs. Chat:** Chat is question-to-answer (you execute); an agent is goal-to-result (it plans, loops, and delivers).
- **Observe → Think → Act Loop:** The iterative cycle an agent runs—inspecting state, choosing the next step, and executing—until the goal's completion criteria are met.
- **Agent Harness:** The application hosting the agent loop (e.g., Claude Code, Claude Cowork, Codex, Manus, Perplexity Computer).
- **`CLAUDE.md` / `AGENTS.md`:** The North Star Markdown file automatically loaded at the start of every session in a project folder.
- **Context Rot:** Degradation in agent accuracy and memory as a session's context window fills up.
- **Progressive Disclosure:** Loading only skill names and descriptions at session start, pulling full `SKILL.md` contents into context only when needed.
- **MCP (Model Context Protocol):** A standardized bridge/translator letting agents read from and act in external tools without custom one-off API integrations.
- **Orchestrator Skill:** A parent skill that calls multiple standalone skills in sequence (e.g., `youtube-publish-workflow`).
- **Holding-Company OS Structure:** Running one top-level `OS` folder with business/personal subfolders and layered global + project-level context/skills.

## Tools, Resources, References
- **Agent Harnesses & Models:** Claude Code, Claude Desktop / Claude Cowork, OpenAI Codex, ChatGPT, Gemini, Manus, Perplexity Computer, Hermes, OpenClaw, Nano Banana Pro (via Higgsfield).
- **MCPs & Integrations:** Apify, Firecrawl, Composio, Chrome DevTools MCP, Playwright, Higgsfield, Beehiiv MCP, Meta Ads connector, 1Password, ClickUp, Notion, Slack, Gmail, Google Calendar, Stripe, Calendly, Klaviyo, Resend, Shopify, Oura, Eight Sleep.
- **Other Tools & References:** Wispr Flow (voice-to-text), Obsidian, GitHub, Google Drive, Lovable / Bolt (cited as overrated vs. Claude Code), Claude Council skill (attributed to "Ali Lehman" on Twitter/X), *The Alchemist* by Paulo Coelho, *My First Million* podcast (Sam Parr, Shaan Puri), "Ask ChatGPT" (creator), Ross Mike (MCP analogy).

## Action Items
- Create a single root `OS` folder on your machine and add a `CLAUDE.md` (or `AGENTS.md`) + `memory.md` file.
- Open a chat session and prompt the AI to interview you (optionally using voice dictation) to draft `about-me.md`, `business.md`, `brand-voice.md`, `icp.md`, and `offer-catalog.md`; review every line manually.
- Connect core tools via native connectors or **Composio**, starting with read-only or draft-only permissions until you trust the workflow; add **Apify** and **Firecrawl** for scraping/web reading.
- Try completing one full workday inside your agent harness; whenever you complete a repeatable workflow, tell the agent to package it as a skill (`SKILL.md`).
- Build an **email inbox triage** skill first and run it on a schedule, then iterate skills to V5+ as you spot formatting or logic gaps.

## Open Questions and Caveats
- **Likely auto-caption mishearings:** "Clavio" = Klaviyo; "Claude code work" / "co-worker" = Claude Cowork; "Manas" = Manus; "code X" = Codex; "Be Highve" / "Behive" / "B Hive" = Beehiiv; "N8" = n8n; "Zapify" / "Appify" = Apify; "MTPs" = MCPs; "MC pair" = MCP; "Hexfield" = Higgsfield; "Flexity Computers" = Perplexity Computer; "simlink" = symlink; "Claude that I'm doing" / "cloud.md" = `CLAUDE.md`; "iOS by me" = OS folder; "Hermez" = Hermes; "open core" = OpenClaw; "Composer" = Composio (`[2:17:48]`); "Fable 5" / "Opus 4.8" = likely misheard or speculative model names; "Teva stones" / "taper" = unclear brand name; "Ali Lehman" = unverified handle spelling.
- **Unverified claims & sponsor reads:** Productivity multipliers (5–10x, 100x employees), subscription compute subsidy figures ($300/mo ≈ $6,000), and ~$1,000/mo spend are speaker claims; episode includes sponsor/promo segments (Remi's OS plugin, Wispr Flow, Ketone-IQ, Momentous).
- **Security & team governance gaps:** Remi recommends full tool access based on personal risk tolerance without detailing enterprise data-privacy controls, and acknowledges there is no clean, standardized solution yet for syncing and governing skills across teams.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. `[04:36]` "chat is just question to answer and an agent is just goal to result." (Verified in Chunk 1 `[04:36-04:41]`)
  2. `[21:00]` "you need to treat setting them up like onboarding a real employee." (Verified in Chunk 3 `[21:00-21:04]`)
  3. `[1:08:30]` "it's like an MCP for It's like a bridge, basically." (Verified in Chunk 7 `[1:08:31-1:08:34]`)
- Not covered: visuals, slides, speaker identity.
