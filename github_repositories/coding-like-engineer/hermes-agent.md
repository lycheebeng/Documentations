# NousResearch/hermes-agent

[https://github.com/NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) · list: [Coding like an engineer](README.md) · captured 2026-12-19

## What it is for

Nous Research's self-improving open-source agent ("the agent that grows with you"). It has a built-in learning loop: it writes skills from experience, improves them during use, keeps curated memory, searches its own past sessions (FTS5 + LLM summaries) and models the user across sessions. It runs as a TUI, a desktop app, or a gateway you talk to from Telegram, Discord, Slack, WhatsApp or Signal, with any model provider, a cron scheduler, subagents and six terminal backends (local, Docker, SSH, Modal, Daytona, Vercel Sandbox). It ships 43 bundled skills and 142 optional ones (agentskills.io format), several of which are ports of skills from other repos (archify, impeccable, hyperframes, humanizer, scrapling).

**Use it when:** You want an always-on personal agent you can reach from chat apps, that remembers you and builds its own skills, or a large catalogue of ready-made skills to borrow from.

## How it works

```mermaid
flowchart LR
  U["You: CLI / TUI / Desktop /<br/>Telegram, Discord, Slack"] --> GW["Hermes gateway"]
  GW --> AG["Agent loop<br/>any model provider"]
  AG --> SK["Skills<br/>bundled + optional"]
  AG --> TB["Terminal backend<br/>local, Docker, SSH, Modal"]
  AG --> SUB["Subagents / cron jobs"]
  AG --> MEM["Memory + session search"]
  MEM --> NEW["Writes & improves skills"]
  NEW --> SK
```

## Skills (185)

| Skill | What it does / when to use |
|---|---|
| [`agent-merge-conflict-arbiter`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/autonomous-ai-agents/agent-merge-conflict-arbiter/SKILL.md) | Neutral arbiter for merge conflicts between two agents. |
| [`antigravity-cli`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/autonomous-ai-agents/antigravity-cli/SKILL.md) | Operate the Antigravity CLI (agy): plugins, auth, sandbox. |
| [`blackbox`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/autonomous-ai-agents/blackbox/SKILL.md) | Delegate coding tasks to the Blackbox AI multi-model CLI. |
| [`dynamic-workflow`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/autonomous-ai-agents/dynamic-workflow/SKILL.md) | Plan-in-code fan-outs, adversarial verification, waves. |
| [`grok`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/autonomous-ai-agents/grok/SKILL.md) | Delegate coding to xAI Grok Build CLI (features, PRs). |
| [`opencode`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/autonomous-ai-agents/opencode/SKILL.md) | Delegate coding to OpenCode CLI (features, PR review). |
| [`openhands`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/autonomous-ai-agents/openhands/SKILL.md) | Delegate coding to OpenHands CLI (model-agnostic, LiteLLM). |
| [`evm`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/blockchain/evm/SKILL.md) | Read-only EVM client: wallets, tokens, gas across 8 chains. |
| [`hyperliquid`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/blockchain/hyperliquid/SKILL.md) | Hyperliquid market data, account history, trade review. |
| [`solana`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/blockchain/solana/SKILL.md) | Query Solana wallets, tokens, txs, and NFTs in USD. |
| [`one-three-one-rule`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/communication/one-three-one-rule/SKILL.md) | 1-3-1 decision briefs: problem, three options, one pick. |
| [`ai-presenter-video`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/ai-presenter-video/SKILL.md) | Make a verified AI presenter video from script + image. |
| [`anatomy`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/anatomy/SKILL.md) | Explain an idea as an interactive isometric machine figure. |
| [`archify`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/archify/SKILL.md) | Validated interactive HTML diagrams, upstream-maintained. |
| [`ascii-art`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/ascii-art/SKILL.md) | ASCII art: pyfiglet, cowsay, boxes, image-to-ascii. |
| [`auteur`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/auteur/SKILL.md) | Design and build cinematic, award-level web pages. |
| [`baoyu-article-illustrator`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/baoyu-article-illustrator/SKILL.md) | Article illustrations: type × style × palette consistency. |
| [`baoyu-comic`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/baoyu-comic/SKILL.md) | Knowledge comics: educational, biography, tutorial. |
| [`brag-slim`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/brag-slim/SKILL.md) | Launch video from a project or URL, upstream-maintained. |
| [`brag`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/brag/SKILL.md) | Project launch video via Hyperframes, upstream-maintained. |
| [`comfyui`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/comfyui/SKILL.md) | Generate images, video, and audio via diffusion workflows. |
| [`concept-diagrams`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/concept-diagrams/SKILL.md) | Generate flat, minimal educational SVG visuals as HTML. |
| [`creative-ideation`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/creative-ideation/SKILL.md) | Generate ideas via named methods from creative practice. |
| [`design-md`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/design-md/SKILL.md) | Author/validate/export Google's DESIGN.md token spec files. |
| [`draw-your-font`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/draw-your-font/SKILL.md) | Turn a handwriting photo into an installable TTF font. |
| [`dream-loop`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/dream-loop/SKILL.md) | Build stunning 3D scenes via a concept-art fidelity loop. |
| [`excalidraw`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/excalidraw/SKILL.md) | Hand-drawn Excalidraw JSON diagrams (arch, flow, seq). |
| [`heartmula`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/heartmula/SKILL.md) | HeartMuLa: Suno-like song generation from lyrics + tags. |
| [`hyperframes`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/hyperframes/SKILL.md) | Render MP4/WebM videos from HTML compositions. |
| [`impeccable`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/impeccable/SKILL.md) | Frontend design guidance, upstream-maintained (impeccable). |
| [`ip-as-logo`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/ip-as-logo/SKILL.md) | Design minimal cute IP mascot marks readable at 32px. |
| [`kanban-video-orchestrator`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/kanban-video-orchestrator/SKILL.md) | Plan and run multi-agent video production pipelines. |
| [`meme-generation`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/meme-generation/SKILL.md) | Create meme PNGs from templates with Pillow text overlay. |
| [`mono-color`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/mono-color/SKILL.md) | Generate one- or two-ink editorial print poster images. |
| [`pixel-art`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/pixel-art/SKILL.md) | Pixel art with era palettes (NES, Game Boy, PICO-8). |
| [`pretext`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/pretext/SKILL.md) | Build creative browser demos with DOM-free text layout. |
| [`simple-english`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/simple-english/SKILL.md) | Rewrite text to ASD-STE100 Simplified Technical English. |
| [`sketch`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/sketch/SKILL.md) | Throwaway HTML mockups: 2-3 design variants to compare. |
| [`social-media-content-calendar`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/social-media-content-calendar/SKILL.md) | Plan multi-platform social campaigns: briefs to posting. |
| [`system-atlas`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/system-atlas/SKILL.md) | Build explorable isometric architecture atlases as HTML. |
| [`tldraw-offline`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/tldraw-offline/SKILL.md) | Drive and script tldraw offline canvases with an agent. |
| [`unreal-mcp`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/creative/unreal-mcp/SKILL.md) | Automate Unreal Engine editor scenes, actors, and renders. |
| [`jupyter-notebook`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/data-science/jupyter-notebook/SKILL.md) | Iterative Python via live Jupyter kernel (hamelnb). |
| [`actual-setup`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/devops/actual-setup/SKILL.md) | Set up Actual Computer (actual.inc) inference in Hermes. |
| [`docker-management`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/devops/docker-management/SKILL.md) | Manage Docker containers, images, volumes, and Compose. |
| [`hermes-s6-container-supervision`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/devops/hermes-s6-container-supervision/SKILL.md) | Modify or debug s6 services in the Hermes Docker image. |
| [`inference-sh-cli`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/devops/inference-sh-cli/SKILL.md) | Run 150+ AI apps (image, video, LLM) via inference.sh CLI. |
| [`pinggy-tunnel`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/devops/pinggy-tunnel/SKILL.md) | Zero-install localhost tunnels over SSH via Pinggy. |
| [`setup-wizard-generator`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/devops/setup-wizard-generator/SKILL.md) | Generate a bash wizard guiding a human through manual setup. |
| [`watchers`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/devops/watchers/SKILL.md) | Poll RSS, JSON APIs, and GitHub with watermark dedup. |
| [`adversarial-ux-test`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/dogfood/adversarial-ux-test/SKILL.md) | Roleplay a hostile user to find and triage UX pain points. |
| [`agentmail`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/email/agentmail/SKILL.md) | Use when an agent needs AgentMail CLI email inboxes. |
| [`3-statement-model`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/3-statement-model/SKILL.md) | Build integrated IS/BS/CF financial workbooks in Excel. |
| [`comps-analysis`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/comps-analysis/SKILL.md) | Build comparable-company valuation workbooks in Excel. |
| [`dcf-model`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/dcf-model/SKILL.md) | Build discounted cash flow valuation workbooks in Excel. |
| [`excel-author`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/excel-author/SKILL.md) | Build auditable financial workbooks headless via openpyxl. |
| [`lbo-model`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/lbo-model/SKILL.md) | Build leveraged buyout workbooks with IRR/MOIC in Excel. |
| [`merger-model`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/merger-model/SKILL.md) | Build M&A accretion/dilution workbooks in Excel. |
| [`polymarket`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/polymarket/SKILL.md) | Query Polymarket: markets, prices, orderbooks, history. |
| [`pptx-author`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/pptx-author/SKILL.md) | Build PowerPoint decks headless with python-pptx. |
| [`stocks`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/finance/stocks/SKILL.md) | Stock quotes, history, search, compare, crypto via Yahoo. |
| [`minecraft-modpack-server`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/gaming/minecraft-modpack-server/SKILL.md) | Host modded Minecraft servers (CurseForge, Modrinth). |
| [`pokemon-player`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/gaming/pokemon-player/SKILL.md) | Play Pokemon via headless emulator + RAM reads. |
| [`fitness-nutrition`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/health/fitness-nutrition/SKILL.md) | Workout planning, macros, and body metrics via wger/USDA. |
| [`neuroskill-bci`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/health/neuroskill-bci/SKILL.md) | Use live BCI cognitive and mood state from NeuroSkill. |
| [`fastmcp`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mcp/fastmcp/SKILL.md) | Build, test, and deploy Python MCP servers. |
| [`mcp-oauth-remote-gateway`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mcp/mcp-oauth-remote-gateway/SKILL.md) | Manual OAuth for remote MCP servers on headless gateways. |
| [`mcporter`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mcp/mcporter/SKILL.md) | List, auth, and call MCP servers/tools from the terminal. |
| [`gif-search`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/media/gif-search/SKILL.md) | Search/download GIFs from Tenor via curl + jq. |
| [`songsee`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/media/songsee/SKILL.md) | Audio spectrograms/features (mel, chroma, MFCC) via CLI. |
| [`accelerate`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/accelerate/SKILL.md) | Run PyTorch training across GPUs with minimal changes. |
| [`chroma`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/chroma/SKILL.md) | Embedding database for RAG and semantic search. |
| [`evaluating-llms-harness`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/evaluation/evaluating-llms-harness/SKILL.md) | lm-eval-harness: benchmark LLMs (MMLU, GSM8K, etc.). |
| [`faiss`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/faiss/SKILL.md) | Fast vector similarity search at billion scale. |
| [`flash-attention`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/flash-attention/SKILL.md) | Speed up long-sequence transformer training and inference. |
| [`llama-cpp`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/inference/llama-cpp/SKILL.md) | llama.cpp local GGUF inference + HF Hub model discovery. |
| [`serving-llms-vllm`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/inference/serving-llms-vllm/SKILL.md) | vLLM: high-throughput LLM serving, OpenAI API, quantization. |
| [`lambda-labs`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/lambda-labs/SKILL.md) | On-demand GPU cloud instances for ML training. |
| [`modal`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/modal/SKILL.md) | Serverless GPU cloud for ML jobs and model APIs. |
| [`segment-anything-model`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/models/segment-anything-model/SKILL.md) | SAM: zero-shot image segmentation via points, boxes, masks. |
| [`nemo-curator`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/nemo-curator/SKILL.md) | Curate LLM training data: dedupe, filter, PII redaction. |
| [`obliteratus`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/obliteratus/SKILL.md) | OBLITERATUS: abliterate LLM refusals (diff-in-means). |
| [`peft`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/peft/SKILL.md) | Fine-tune large LLMs with LoRA on limited GPU memory. |
| [`pytorch-fsdp`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/pytorch-fsdp/SKILL.md) | Fully sharded data-parallel training for large models. |
| [`pytorch-lightning`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/pytorch-lightning/SKILL.md) | Clean training loops with built-in distributed support. |
| [`dspy`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/research/dspy/SKILL.md) | DSPy: declarative LM programs, auto-optimize prompts, RAG. |
| [`saelens`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/saelens/SKILL.md) | Train sparse autoencoders to interpret model features. |
| [`simpo`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/simpo/SKILL.md) | Reference-free preference alignment, simpler than DPO. |
| [`slime`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/slime/SKILL.md) | RL post-training for LLMs with Megatron and SGLang. |
| [`tensorrt-llm`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/tensorrt-llm/SKILL.md) | High-throughput LLM inference on NVIDIA GPUs. |
| [`torchtitan`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/torchtitan/SKILL.md) | Pretrain LLMs at scale with PyTorch 4D parallelism. |
| [`axolotl`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/training/axolotl/SKILL.md) | Axolotl: YAML LLM fine-tuning (LoRA, DPO, GRPO). |
| [`unsloth`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/mlops/training/unsloth/SKILL.md) | Unsloth: 2-5x faster LoRA/QLoRA fine-tuning, less VRAM. |
| [`stripe-link-cli`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/payments/stripe-link-cli/SKILL.md) | Agent payments via Stripe Link — cards, SPT, approvals. |
| [`stripe-projects`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/payments/stripe-projects/SKILL.md) | Provision SaaS services + sync creds via Stripe Projects. |
| [`box`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/box/SKILL.md) | Box manages cloud files, sharing, search, and metadata. |
| [`canvas`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/canvas/SKILL.md) | Fetch Canvas LMS courses and assignments via API token. |
| [`decision-questionnaire`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/decision-questionnaire/SKILL.md) | Turn an unanswerable decision into a questionnaire doc. |
| [`google-workspace`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/google-workspace/SKILL.md) | Gmail, Calendar, Drive, Docs, Sheets via gws CLI or Python. |
| [`here-now`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/here-now/SKILL.md) | Publish sites to {slug}.here.now and store files in Drives. |
| [`live-dashboard`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/live-dashboard/SKILL.md) | Build self-updating dashboards from live sources. |
| [`memento-flashcards`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/memento-flashcards/SKILL.md) | Spaced-repetition flashcards: create, review, quiz, export. |
| [`property-listings`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/property-listings/SKILL.md) | Present property and rental listings as desktop cards. |
| [`shop`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/shop/SKILL.md) | Shop catalog search, checkout, order tracking, returns. |
| [`siyuan`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/siyuan/SKILL.md) | Query and edit a SiYuan knowledge base via its API. |
| [`telephony`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/productivity/telephony/SKILL.md) | Provision Twilio numbers, SMS/MMS, and AI outbound calls. |
| [`bioinformatics`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/bioinformatics/SKILL.md) | Gateway to 400+ genomics and computational biology skills. |
| [`blogwatcher`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/blogwatcher/SKILL.md) | Monitor blogs and RSS/Atom feeds via blogwatcher-cli tool. |
| [`darwinian-evolver`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/darwinian-evolver/SKILL.md) | Evolve prompts/regex/SQL/code with Imbue's evolution loop. |
| [`domain-intel`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/domain-intel/SKILL.md) | Passive recon of subdomains, SSL certs, WHOIS, and DNS. |
| [`drug-discovery`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/drug-discovery/SKILL.md) | Drug discovery: ChEMBL search, drug-likeness, interactions. |
| [`gitnexus-explorer`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/gitnexus-explorer/SKILL.md) | Serve an interactive codebase knowledge graph web UI. |
| [`llm-wiki`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/llm-wiki/SKILL.md) | Karpathy's LLM Wiki: build/query interlinked markdown KB. |
| [`osint-investigation`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/osint-investigation/SKILL.md) | Follow the money via public records and sanctions data. |
| [`parallel-cli`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/parallel-cli/SKILL.md) | Agent-native web search, deep research, and enrichment. |
| [`qmd`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/qmd/SKILL.md) | Hybrid local search over notes, docs, and transcripts. |
| [`research-paper-writing`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/research-paper-writing/SKILL.md) | Write ML papers for NeurIPS/ICML/ICLR: design→submit. |
| [`rss-feeds`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/rss-feeds/SKILL.md) | Read RSS, Atom, JSON feeds; discover feeds behind a page. |
| [`scrapling`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/research/scrapling/SKILL.md) | Scrape sites with stealth browsing and Cloudflare bypass. |
| [`1password`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/security/1password/SKILL.md) | Set up op CLI, sign in, and read or inject secrets. |
| [`godmode`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/security/godmode/SKILL.md) | Jailbreak LLMs: Parseltongue, GODMODE, ULTRAPLINIAN. |
| [`oss-forensics`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/security/oss-forensics/SKILL.md) | GitHub supply-chain forensics: recovery, IOCs, reporting. |
| [`sherlock`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/security/sherlock/SKILL.md) | Find accounts for a username across 400+ platforms. |
| [`unbroker`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/security/unbroker/SKILL.md) | Remove your info from data-broker sites, by name or phone. |
| [`web-pentest`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/security/web-pentest/SKILL.md) | Authorized web pentest: recon, proof-based exploits, report. |
| [`openhue`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/smart-home/openhue/SKILL.md) | Control Philips Hue lights, scenes, rooms via OpenHue CLI. |
| [`reddit-reading`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/social-media/reddit-reading/SKILL.md) | Read Reddit: subreddits, search, threads, users. No browser. |
| [`ast-grep`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/ast-grep/SKILL.md) | AST-aware structural code search and rewrite via ast-grep. |
| [`code-wiki`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/code-wiki/SKILL.md) | Generate wiki docs + Mermaid diagrams for any codebase. |
| [`grill-me`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/grill-me/SKILL.md) | Adversarial plan interview before implementation. |
| [`hermes-agent-skill-authoring`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/hermes-agent-skill-authoring/SKILL.md) | Author in-repo SKILL.md files: frontmatter and structure. |
| [`inspecting-hermes-desktop-dom`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/inspecting-hermes-desktop-dom/SKILL.md) | Read the live Hermes desktop DOM/CSS over CDP. |
| [`node-inspect-debugger`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/node-inspect-debugger/SKILL.md) | Debug Node.js via --inspect + Chrome DevTools Protocol CLI. |
| [`pr-lens`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/pr-lens/SKILL.md) | Draw code changes as animated architecture/data-flow SVGs. |
| [`python-debugpy`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/python-debugpy/SKILL.md) | Debug Python: pdb REPL + debugpy remote (DAP). |
| [`rest-graphql-debug`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/rest-graphql-debug/SKILL.md) | Debug REST/GraphQL APIs: status codes, auth, schemas, repro. |
| [`subagent-driven-development`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/software-development/subagent-driven-development/SKILL.md) | Execute plans via delegate_task subagents (2-stage review). |
| [`cloudflare-temporary-deploy`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/web-development/cloudflare-temporary-deploy/SKILL.md) | Deploy a Worker live, no account, via wrangler --temporary. |
| [`har-derived-api-client`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/web-development/har-derived-api-client/SKILL.md) | Record a site's XHR into a HAR, derive an HTTP client. |
| [`page-agent`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/web-development/page-agent/SKILL.md) | Embed an in-page natural-language GUI copilot in web apps. |
| [`publish-site`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/web-development/publish-site/SKILL.md) | Versioned site deploys to GitHub/Cloudflare/Netlify Pages. |
| [`scrollcraft`](https://github.com/NousResearch/hermes-agent/blob/HEAD/optional-skills/web-development/scrollcraft/SKILL.md) | Premium scroll-driven landing pages; scroll = timeline. |
| [`apple-notes`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/apple/apple-notes/SKILL.md) | Manage Apple Notes via memo CLI: create, search, edit. |
| [`apple-reminders`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/apple/apple-reminders/SKILL.md) | Apple Reminders via remindctl: add, list, complete. |
| [`findmy`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/apple/findmy/SKILL.md) | Track Apple devices/AirTags via FindMy.app on macOS. |
| [`imessage`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/apple/imessage/SKILL.md) | Send and receive iMessages/SMS via the imsg CLI on macOS. |
| [`claude-code`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/autonomous-ai-agents/claude-code/SKILL.md) | Delegate coding to Claude Code CLI (features, PRs). |
| [`codex`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/autonomous-ai-agents/codex/SKILL.md) | Delegate coding to OpenAI Codex CLI (features, PRs). |
| [`computer-use`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/autonomous-ai-agents/computer-use/SKILL.md) | Drive the desktop background-first; escalate on signal. |
| [`hermes-agent`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/autonomous-ai-agents/hermes-agent/SKILL.md) | Use, configure, theme, extend, and orchestrate Hermes Agent. |
| [`architecture-diagram`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/architecture-diagram/SKILL.md) | Dark-themed SVG architecture/cloud/infra diagrams as HTML. |
| [`ascii-video`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/ascii-video/SKILL.md) | ASCII video: convert video/audio to colored ASCII MP4/GIF. |
| [`baoyu-infographic`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/baoyu-infographic/SKILL.md) | Infographics: 21 layouts x 21 styles. |
| [`claude-design`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/claude-design/SKILL.md) | Design one-off HTML artifacts (landing, deck, prototype). |
| [`humanizer`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/humanizer/SKILL.md) | Humanize text: strip AI-isms and add real voice. |
| [`manim-video`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/manim-video/SKILL.md) | Manim CE animations: 3Blue1Brown math/algo videos. |
| [`p5js`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/p5js/SKILL.md) | p5.js sketches: gen art, shaders, interactive, 3D. |
| [`popular-web-designs`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/popular-web-designs/SKILL.md) | 54 real design systems (Stripe, Linear, Vercel) as HTML/CSS. |
| [`songwriting-and-ai-music`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/creative/songwriting-and-ai-music/SKILL.md) | Songwriting craft and Suno AI music prompts. |
| [`sdlc-review`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/devops/sdlc-review/SKILL.md) | Review Kanban handoffs and route verified outcomes. |
| [`email-inbox-triage`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/email/email-inbox-triage/SKILL.md) | Triage an inbox: prioritize threads, draft replies safely. |
| [`himalaya`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/email/himalaya/SKILL.md) | Himalaya CLI: IMAP/SMTP email from terminal. |
| [`youtube-content`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/media/youtube-content/SKILL.md) | YouTube transcripts to summaries, threads, blogs. |
| [`obsidian`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/note-taking/obsidian/SKILL.md) | Read, search, create, and edit notes in the Obsidian vault. |
| [`document-to-action-items`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/document-to-action-items/SKILL.md) | Extract cited obligations, deadlines, tasks from documents. |
| [`maps`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/maps/SKILL.md) | Geocode, POIs, routes, timezones via OpenStreetMap/OSRM. |
| [`meeting-action-items`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/meeting-action-items/SKILL.md) | Turn meeting notes into cited decisions, owners, tickets. |
| [`microsoft-office`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/microsoft-office/SKILL.md) | Create, read, and edit Word, PowerPoint, and Excel files. |
| [`pdf`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/pdf/SKILL.md) | PDF files: create, read, merge, fill, OCR, edit text. |
| [`product-price-monitor`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/product-price-monitor/SKILL.md) | Watch product, flight, or listing prices; alert on target. |
| [`teams-meeting-pipeline`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/teams-meeting-pipeline/SKILL.md) | Teams meeting summaries, job replay, Graph subscriptions. |
| [`weekly-review-planning`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/productivity/weekly-review-planning/SKILL.md) | Weekly reset: commitments, stalled work, next-week plan. |
| [`arxiv`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/research/arxiv/SKILL.md) | Search arXiv papers by keyword, author, category, or ID. |
| [`competitor-news-monitor`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/research/competitor-news-monitor/SKILL.md) | Watch named companies for material news; cited digests. |
| [`grounded-citations`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/research/grounded-citations/SKILL.md) | Ground answers and documents in cited, verifiable sources. |
| [`xurl`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/social-media/xurl/SKILL.md) | X/Twitter via xurl CLI: raw post search, posting, DM, media. |
| [`codebase-inspection`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/codebase-inspection/SKILL.md) | Inspect codebases with pygount: LOC, languages, ratios. |
| [`dogfood`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/dogfood/SKILL.md) | Exploratory QA of web apps: find bugs, evidence, reports. |
| [`github`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/github/SKILL.md) | GitHub via gh CLI: PRs, issues, reviews, repos, auth. |
| [`requesting-code-review`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/requesting-code-review/SKILL.md) | Pre-commit review: security scan, quality gates, auto-fix. |
| [`simplify-code`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/simplify-code/SKILL.md) | Parallel 4-agent cleanup of recent code changes. |
| [`spike`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/spike/SKILL.md) | Throwaway experiments to validate an idea before build. |
| [`systematic-debugging`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/systematic-debugging/SKILL.md) | 4-phase root cause debugging: understand bugs before fixing. |
| [`test-driven-development`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/software-development/test-driven-development/SKILL.md) | TDD: enforce RED-GREEN-REFACTOR, tests before code. |
| [`blocked-page-recovery`](https://github.com/NousResearch/hermes-agent/blob/HEAD/skills/web/blocked-page-recovery/SKILL.md) | Use when a fetch fails: 403/429, paywall, WAF, bot wall. |

## Agents (0)

_No agents found._
