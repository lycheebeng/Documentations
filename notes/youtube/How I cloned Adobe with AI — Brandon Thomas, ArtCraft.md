---
title: "How I cloned Adobe with AI — Brandon Thomas, ArtCraft"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=UCL4K36SHp0
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-29
model: allowed model per caller (not runtime-verified)
transcript: auto-generated, en
tags: [open-source, ai-agents, rust, mcp, adobe-alternatives, desktop-apps, artcraft]
---

# How I cloned Adobe with AI — Brandon Thomas, ArtCraft

## TL;DR
Brandon Thomas (ArtCraft) argues that AI coding agents make it possible to rebuild proprietary, rent-seeking Web 2.0 software—starting with Adobe's Creative Suite—as fast, native, 100% open-source, MCP- and CLI-compatible applications. Aimed at software engineers, open-source builders, and creative professionals, the talk traces the shift from the open early web to extractive SaaS platforms and shows how ArtCraft and a growing community used AI agents and Rust to clone Photoshop, InDesign, Premiere, Acrobat, and even Microsoft Office apps. The main takeaway is that users and developers can reclaim ownership of their tools, infrastructure, and protocols by letting agents generate immutable desktop applications while humans focus on high-level direction, backend schemas, and API design.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| ArtCraft generated a functional, faster-starting approximation of Adobe Photoshop within 24 hours (*speaker claim*) | Prompted AI with Photoshop's shape, separated UI/UX, added MCP/CLI compatibility, and reached >60% feature parity toward a Pareto 99.99% goal | [09:20](https://www.youtube.com/watch?v=UCL4K36SHp0&t=560s) |
| Non-technical artists already vibe-code custom workflows when given open-source desktop tools and APIs (*speaker claim*) | Micro-drama studios doing $30k–$50k/month in fulfillment used in-house "cloud code" (likely Claude Code) with ArtCraft's APIs to build tailored interfaces | [07:42](https://www.youtube.com/watch?v=UCL4K36SHp0&t=462s) |
| The open-source app-cloning project grew into a massive viral movement (*speaker claim*) | Reports >300,000 GitHub stars, ~4,000 contributors, ~1.7M downloads/day, ~25% Linux users, and ~300 community-developed apps | [13:50](https://www.youtube.com/watch?v=UCL4K36SHp0&t=830s) |
| Open-source clones can extend support beyond vendor lifecycles and language limits (*speaker claim*) | Added Arabic localization to InDesign-like tooling and revived Adobe Animate functionality for animation studios after Adobe put it on life support | [15:00](https://www.youtube.com/watch?v=UCL4K36SHp0&t=900s) |
| Rust is essential for building high-quality, cross-platform native creative apps with AI agents (*speaker claim*, *cited source* for Google defect-rate papers) | Cites Google papers on Rust's low defect rate; apps run natively on Linux, NetBSD, tablets, and web via Wasm, and teams without prior Rust experience can drive it with agents | [16:13](https://www.youtube.com/watch?v=UCL4K36SHp0&t=973s) |
| Agentic development works autonomously for desktop apps/games, whereas humans should own backend schemas and APIs (*speaker claim*) | Community member is reportedly using 40 machines to rebuild Unreal Engine in Rust; ArtCraft is also building Autocraft, an open-source autonomous software factory | [17:36](https://www.youtube.com/watch?v=UCL4K36SHp0&t=1056s) |

## Section Breakdown

### [00:12] Introduction & Viral Context (Chunk 1)
- Thomas opens by noting the talk was assembled hastily amid a sleepless month following his Adobe-cloning project going viral, resulting in constant VC outreach and thousands of open-source developers joining. He frames the mission as open-sourcing software broadly so AI can help developers "take the web back" from closed platforms where open source (like Linux) has been treated as a second-class citizen.
- **Why:** To set the stakes—AI is not just a productivity booster, but a lever to reverse platform lock-in.
- **Trade-offs / alternatives:** Not discussed.

### [01:39] Speaker Background & The Early Open Web (Chunk 1)
- With 15 years in engineering (8 years on heavy payment/auth infrastructure at Square, 7 years in startups serving creatives and filmmakers in Atlanta), Thomas contrasts today's web with the 1990s–early 2000s. Early internet tools featured open protocols (IRC), ubiquitous APIs/data exports (Reddit, Flickr, Twitter mashups), actual media ownership (MP3s), and customizable spaces (MySpace HTML/CSS, PHPBB, Flash).
- **Why:** Establishes both his domain credibility with creative customers and a historical baseline showing that open, user-owned software was once the norm.
- **Trade-offs / alternatives:** Not discussed.

### [04:30] Web 2.0 Consolidation and "Enshittification" (Chunk 1)
- Web 2.0, broadband, and smartphones brought non-technical users online, which required simplifying interfaces—but platforms replaced open protocols, removed APIs, gatekept mobile distribution, and gained pricing power. Thomas highlights Adobe's early-cancellation fee (up to ~$200 if canceling a monthly plan before 12–18 months) as a prime example of extractive rent-seeking.
- **Why:** Explains the exact pain point driving demand for Adobe alternatives—not just price, but punitive lock-in and loss of user agency.
- **Trade-offs / alternatives:** Acknowledges that simplifying UX for non-technical users was necessary for mainstream adoption, even though it enabled platform consolidation.

### [06:51] ArtCraft's Open-Source Pivot & Cloning Photoshop (Chunk 1–2)
- ArtCraft began as a desktop-first, open-source AI tool for filmmakers (contrasted with UGC-focused web tools like "Higuysfield" [Higgsfield] or Open Art) so generated files lived locally beside editors. Seeing artists vibe-code custom interfaces on top of ArtCraft's APIs, the team decided to clone the Adobe Creative Suite—starting with Photoshop—by writing large prompts specifying separated UI/UX, MCP/CLI compatibility, tool plans, data structures, and file importers. Within 24 hours they had a working, faster-starting prototype, now past 60% parity.
- **Why:** Replicating familiar muscle-memory UIs proves agentic engineering works on complex apps while letting artists immediately adopt tools without retraining, before eventually moving to leaner, agentic interfaces.
- **Trade-offs / alternatives:** Chose to match Adobe's UI/UX directly for muscle memory rather than immediately inventing net-new agentic interfaces; full 100% parity is still a work in progress.

### [11:16] Viral Reception & Expanding Beyond Adobe (Chunk 2)
- After leaking on Reddit, the project drew New York Times coverage and a Discord larger than several AI peers, even winning over previously anti-AI artists who began filing bug reports and feature requests. The effort expanded to InDesign, Premiere, CAD ("Solid Craft" with an open engineering kernel for 3D printing), DAWs, Microsoft Office core apps, Google Docs, Figma (including a Raft/Paxos-style collaborative server), and "PDF Craft" (an Acrobat replacement).
- **Why:** Demonstrates that the approach generalizes across creative, CAD, and office suites, and brings professional-grade tools to underserved OSes like Linux (~25% of users) and NetBSD.
- **Trade-offs / alternatives:** Not discussed.

### [16:13] Technical Choices: Rust, CI Scaling, and Autocraft (Chunk 2)
- Thomas explains why Rust was chosen over Electron: native performance, fast startup, low defect rates, and cross-platform reach (desktop, NetBSD, tablets, and web via Wasm), noting that AI agents handle Rust well even for engineers new to the language. Rapid growth broke standard CI, pushing them toward co-located servers for RAM. He draws a boundary for agentic coding—let humans design backend schemas and APIs, while letting agents autonomously build desktop apps and games—and previews **Autocraft**, an upcoming open-source autonomous software factory that ingests issues, triages, codes, and captures decision trees for evals and post-training.
- **Why:** Native speed and safety matter for creative apps, and automating issue-to-PR loops scales maintenance across 300+ community apps.
- **Trade-offs / alternatives:** Rejected Electron due to performance/non-native feel for creative tools; Rust's main drawback is slow compile times.

### [18:59] Closing Call to Action (Chunk 2)
- Thomas urges the audience to rebuild software, infrastructure, protocols, and models in the open, and notes ArtCraft is hiring engineers (100% open source, dedicated time for personal projects) via `hello@storyteller.ai`.
- **Why:** Positions the project as an open-source movement rather than a single company.
- **Trade-offs / alternatives:** Not discussed.

## Concepts and Terminology
- **Enshittification** (auto-captioned as "in shitification"): The progressive degradation of platforms as they shift from serving users to extracting value via lock-in and fees.
- **Vibe coding:** Non-engineers or domain specialists (such as studio staff) using AI coding assistants and existing APIs to generate custom interfaces for their specific workflows.
- **MCP (Model Context Protocol) & CLI compatibility:** Exposing every application tool and action through machine- and command-line-friendly interfaces, separated from the GUI, so AI agents can drive creative projects directly.
- **Pareto parity:** Targeting the high-value ~99.99% of workflows users actually rely on rather than blocking on every legacy edge case.
- **Autocraft:** ArtCraft's planned open-source autonomous software factory that ingests issues, triages them, runs agentic development, and logs decision trees for evals and post-training.

## Tools, Resources, References
- **ArtCraft** (and launcher app) — open-source creative suite and desktop launcher (`hello@storyteller.ai`).
- **PDF Craft** — open-source Acrobat alternative running on Linux and NetBSD.
- **Solid Craft** — community-led open-source CAD tool with MCP support for 3D printing.
- **Autocraft** — upcoming open-source autonomous software factory.
- **Languages & targets:** Rust, WebAssembly (Wasm), Electron (contrasted/rejected), Raft/Paxos (collaborative server architecture).
- **Referenced products/platforms:** Adobe (Photoshop, InDesign, Premiere, Acrobat, Animate), Microsoft Office, Google Docs, Figma, Unreal Engine, Discord, Reddit, Hacker News, IRC, MySpace, PHPBB, Square, "Higuysfield" (likely Higgsfield), Open Art, "cloud code" (likely Claude Code), "open source code rabbit".
- **Cited research:** Google papers on Rust's low defect rate; "Is it GUI yet?" (Rust GUI ecosystem tracker).

## Action Items
- Test **PDF Craft** or the ArtCraft desktop launcher (especially on Linux/NetBSD) to evaluate agent-built native Rust apps.
- Separate UI/UX from core logic and expose **MCP and CLI** interfaces first when building new desktop tools so both humans and agents can operate them.
- Reserve human engineering review for backend schemas, migrations, and API boundaries, while delegating well-defined, immutable desktop/client features to coding agents.
- Watch for the **Autocraft** open-source release to study how issue triage and agentic decision trees are captured for evals.

## Open Questions and Caveats
- **Likely auto-caption errors:**
  - `"Higuysfield"` / `"Higgfield"` ([07:07](https://www.youtube.com/watch?v=UCL4K36SHp0&t=427s), [11:27](https://www.youtube.com/watch?v=UCL4K36SHp0&t=687s)) → likely **Higgsfield**.
  - `"cloud code"` ([08:11](https://www.youtube.com/watch?v=UCL4K36SHp0&t=491s)) → likely **Claude Code**.
  - `"in shitification"` ([06:45](https://www.youtube.com/watch?v=UCL4K36SHp0&t=405s)) → **enshittification**.
  - `"Jev"` ([11:27](https://www.youtube.com/watch?v=UCL4K36SHp0&t=687s)) → unclear/likely mis-transcribed competitor or Discord community name.
  - `"started 10 times than"` ([10:11](https://www.youtube.com/watch?v=UCL4K36SHp0&t=611s)) → missing adjective (likely "faster").
  - `"We're made of that"` ([17:34](https://www.youtube.com/watch?v=UCL4K36SHp0&t=1054s)) → likely mis-transcribed (context: co-located servers / bare metal).
  - `"post-trains any vowels"` ([18:16](https://www.youtube.com/watch?v=UCL4K36SHp0&t=1096s)) → likely **evals** (confirmed by `"evals and post training"` at [18:55](https://www.youtube.com/watch?v=UCL4K36SHp0&t=1135s)).
  - `"injustice issues"` ([18:28](https://www.youtube.com/watch?v=UCL4K36SHp0&t=1108s)) → likely **ingests issues** (matches [18:12](https://www.youtube.com/watch?v=UCL4K36SHp0&t=1092s)).
- **Unverified claims:** GitHub star counts (>300,000), download rates (1.7M/day), contributor counts (4,000), and feature-parity percentages (>60%) are speaker-reported and not independently verified here.
- **Missing technical detail:** Due to time constraints, the talk omits concrete architecture details of how prompts, MCP schemas, and Rust GUI crates are structured, as well as licensing/copyright boundaries when cloning proprietary UIs.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Photoshop prototype speed: `"within 24 hours we were looking at a pretty good approximation of what Photoshop was"` ([09:56](https://www.youtube.com/watch?v=UCL4K36SHp0&t=596s)) — matches Key Claims and Section Breakdown.
  2. Linux user share: `"A quarter of our users are on Linux, which is really fascinating."` ([14:24](https://www.youtube.com/watch?v=UCL4K36SHp0&t=864s)) — matches Key Claims.
  3. Rust vs. Electron choice: `"We'd seen people doing it in Electron before, but for high-quality creative apps"` ([16:16](https://www.youtube.com/watch?v=UCL4K36SHp0&t=976s)) — matches Section Breakdown.
- Not covered: visuals, slides, speaker identity.
