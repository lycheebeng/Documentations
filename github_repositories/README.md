# GitHub starred repositories: skills & agents overview

Captured 2026-12-03 from 7 GitHub star lists (updated 2026-12-22). Each list has its own folder; each repo note has a summary, a mermaid diagram and every skill/agent with its description (MengTo/Skills and Anthropic-Cybersecurity-Skills, the two very large ones, list names by group only).

Skill counts exclude translated copies, tests and per-tool duplicates. Where a repo's skills/agents only help maintain that repo (archify, REA, career-ops agents), its summary says so.

## Lists

| List | Repos | Skills | Agents |
|---|---|---|---|
| [Writing & video editing](writing-videoediting/README.md) | 10 | 192 | 3 |
| [Coding like an engineer](coding-like-engineer/README.md) | 23 | 1654 | 106 |
| [UI/UX, diagrams & design](uiux-diagram-design/README.md) | 12 | 33 | 9 |
| [Saving tokens & agent workflows](save-tokens/README.md) | 7 | 230 | 46 |
| [Research & understanding](research-and-understanding/README.md) | 13 | 61 | 18 |
| [AI learning](ai-learning/README.md) | 10 | 43 | 0 |
| [Tools](tools/README.md) | 19 | 532 | 4 |

## When to use what

| Situation | Reach for |
|---|---|
| Idea to shipped code, step by step (standard sequence) | [SOP checklist](SOP-build-workflow-checklist.md) / [SOP playbook](SOP-build-workflow-playbook.md) |
| Starting a feature: clarify what to build | mattpocock `grill-me` / `to-spec`, superpowers `brainstorming`, agent-skills `/spec` |
| Turning a spec into an ordered plan | superpowers `writing-plans`, agent-skills `/plan`, mattpocock `to-tickets` |
| Writing code with tests first | superpowers / agent-skills / mattpocock `tdd` |
| Smallest possible change, no bloat | ponytail (`/ponytail lite/full/ultra`), karpathy-guidelines |
| Should this even be built? | first-principles-skill (Phase 0 "Delete First") |
| Agent keeps repeating the same mistakes in a repo | napkin |
| End-to-end tests, driving a real browser | playwright (planner / generator / healer agents, `playwright-cli`) |
| A hard bug | mattpocock `diagnosing-bugs`, superpowers `systematic-debugging`, code-review-graph `debug-issue` |
| Reviewing a diff / PR | ponytail-review, agent-skills `code-reviewer` agent, gstack `/review`, code-review-graph `review-pr`, pstack `interrogate` (adversarial multi-model) |
| Rigorous verified work with playbooks (bug fix, perf, overnight runs) | pstack `/poteto-mode` (cursor/plugins) |
| Auditing a whole repo | ponytail-audit; security: cloudflare `security-audit`, agent-skills `security-auditor` |
| Stack-specific review or build error (Go, Rust, Kotlin...) | ECC `<lang>-reviewer` / `<lang>-build-resolver` agents |
| Big multi-phase project, long sessions | GSD core (fresh-context phases), BMAD (role agents), gstack (team) |
| Running a team of agents with an org chart, budgets and approvals | paperclip |
| Running many agents in parallel worktrees from one app (desktop / mobile) | orca (`orchestration`, `orca-cli`) |
| Cutting token spend in chat | caveman (`/caveman`, `ultracave`), i-have-adhd for terse answers |
| Cutting tokens in your own LLM app | headroom `compress()` |
| Remembering context across sessions | claude-mem, hindsight |
| A step-by-step security procedure (forensics, detection, hunting, authorized testing) | mukul975 Anthropic-Cybersecurity-Skills |
| Structuring a folder, repo or process so an agent can work from it | icm-architect |
| Setting up evals for an agent or LLM feature | awesome-evals |
| Big tool output flooding the context window | context-mode |
| Turning a one-line idea into a /goal brief an agent can run alone | khazix-skills `leader` |
| A second opinion from another local AI CLI (Codex, Gemini...) | khazix-skills `agent-cast` |
| Syncing docs, CLAUDE.md and memory after a work session | khazix-skills `neat-freak` |
| Learning how each Claude Code feature is meant to be used | claude-code-best-practice |
| An always-on personal agent reachable from chat apps | hermes-agent |
| An alternative open-source coding harness (cheaper models, headless) | minimax-code, jcode (many parallel sessions, low memory) |
| Building a game with an agent | awesome-gamedev-agent-skills (`router`, `game-loop`), MengTo Skills (three.js) |
| Pixel art sprites and effects for a game | nb3-pixel-character-craft (characters), pixelfx (effects) |
| Rigging a 2D character for Spine animation | Spine-AI-Generator |
| Image prompts, or layered AI images turned into web pages | Awesome-Nano-Banana-3 library |
| A specific web effect, landing-page style or three.js scene | MengTo Skills |
| Your own industry news site with daily digests | AIHOT |
| A bot for a community or team chat (Discord, Telegram, WeChat, Lark...) | LangBot |
| Understanding a new codebase | Understand-Anything, graphify, code-review-graph, archify |
| Explaining a repo or PR visually | archify / `archify-pr` |
| A polished diagram for docs | diagram-design (HTML/SVG), archify; Mermaid for quick notes |
| A PowerPoint deck | ppt-master (editable PPTX), anthropic `pptx` |
| Word / PDF / Excel files | anthropic `docx` / `pdf` / `xlsx` |
| A website that looks designed | hallmark (new pages), taste-skill, impeccable, ui-ux-pro-max |
| React UI with a component system | meta astryx, ui-ux-pro-max `ui-styling` (shadcn), 21st MCP (ready-made components) |
| Critiquing or polishing a UI | unslop (fix AI-looking screens), impeccable `critique` / `polish`, ui-ux-pro-max `design-review` agent |
| Interactive illustration for a hero | hairline |
| UI in the style of a known brand | awesome-design-md (DESIGN.md files), ui-skills registry |
| Copying an animation from a site or video | reanimate |
| Making AI text sound human | humanizer |
| Marketing copy, SEO, launch, emails | marketingskills |
| Making a video from a prompt | OpenMontage (end-to-end), HyperFrames (HTML to MP4) |
| Editing raw footage into a finished video by chat | video-use |
| Converting, trimming or merging media files | FFmpeg |
| Scheduling posts across social networks | postiz-app |
| Writing a research paper / making its figures and tables | zlab writing-guide / figure-guide |
| Job applications | ai-job-search (CV / cover letter / interview), career-ops (scoring, H-1B) |
| Recent news / trends on a topic | last30days |
| Downloading a video, audio or subtitles from a URL | yt-dlp |
| Downloading Instagram posts, stories or captions | instaloader |
| Transcribing audio or video locally and fast | faster-whisper |
| Dictating text offline into any app | Handy |
| Live world news, conflicts, markets or country risk | worldmonitor (`world-brief`, `country-briefing`) |
| A VRM avatar from one character image | Charakuru |
| Transcript / summary of a Douyin, Bilibili or XHS video | video-to-subtitle-summary-skill |
| Turning a topic into a learning game | Game-Anything |
| Content from social or Chinese platforms | Agent-Reach |
| Scraping a hard website | Scrapling |
| How does this app or binary work inside | REA |
| Learning how LLMs are trained | nanochat; MarkTechStation VideoCode for MCP / A2A / RAG code |
| Learning AI engineering with an agent as tutor | ai-engineering-from-scratch (`start-learning`, `learn`, `check-understanding`), janestreet `socratic-tutor` |
| A beginner AI curriculum or agent tutorials | AI-For-Beginners, GenAI_Agents, awesome-agentic-ai-zh |
| Design checklists for agent context, tools, memory, RAG, eval | ai-agent-book skills |
| Learning agent design from a Stanford course (lectures, field notes) | cs329z-learning-notes |
| Learning Claude Code with exercises | ai-coding-crash-course |
| System design interview prep | system-design-primer |
| Writing a new skill | anthropic `skill-creator`, superpowers `writing-skills`, mattpocock `writing-for-agents` |

## Map

```mermaid
flowchart LR
  subgraph writing_videoediting["Writing & video editing"]
    writing_videoediting_ai_job_search["ai-job-search-dev/ai-job-search"]
    writing_videoediting_anthropics_skills["anthropics/skills"]
    writing_videoediting_i_have_adhd["ayghri/i-have-adhd"]
    writing_videoediting_humanizer["blader/humanizer"]
    writing_videoediting_marketingskills["coreyhaines31/marketingskills"]
    writing_videoediting_hyperframes["heygen-com/hyperframes"]
    writing_videoediting_VideoCode["MarkTechStation/VideoCode"]
    writing_videoediting_OpenMontage["OpenMontageInc/OpenMontage"]
    writing_videoediting_figure_guide["zlab-princeton-internal/figure-guide"]
    writing_videoediting_writing_guide["zlab-princeton-internal/writing-guide"]
  end
  subgraph coding_like_engineer["Coding like an engineer"]
    coding_like_engineer_anthropics_skills["anthropics/skills"]
    coding_like_engineer_agent_skills["addyosmani/agent-skills"]
    coding_like_engineer_ECC["affaan-m/ECC"]
    coding_like_engineer_security_audit_skill["cloudflare/security-audit-skill"]
    coding_like_engineer_ponytail["DietrichGebert/ponytail"]
    coding_like_engineer_mattpocock_skills["mattpocock/skills"]
    coding_like_engineer_astryx["meta/astryx"]
    coding_like_engineer_andrej_karpathy_skills["multica-ai/andrej-karpathy-skills"]
    coding_like_engineer_superpowers["obra/superpowers"]
    coding_like_engineer_code_review_graph["tirth8205/code-review-graph"]
    coding_like_engineer_napkin["blader/napkin"]
    coding_like_engineer_first_principles_skill["danyuchn/first-principles-skill"]
    coding_like_engineer_paperclip["paperclipai/paperclip"]
    coding_like_engineer_cursor_plugins["cursor/plugins (pstack)"]
    coding_like_engineer_orca["stablyai/orca"]
    coding_like_engineer_khazix_skills["KKKKhazix/khazix-skills"]
    coding_like_engineer_claude_code_best_practice["shanraisshan/claude-code-best-practice"]
    coding_like_engineer_hermes_agent["NousResearch/hermes-agent"]
    coding_like_engineer_context_mode["mksglu/context-mode"]
    coding_like_engineer_hindsight["hindsightai/hindsight"]
    coding_like_engineer_Anthropic_Cybersecurity_Skills["mukul975/Anthropic-Cybersecurity-Skills"]
    coding_like_engineer_icm_architect["RinDig/icm-architect"]
    coding_like_engineer_awesome_evals["benchflow-ai/awesome-evals"]
  end
  subgraph uiux_diagram_design["UI/UX, diagrams & design"]
    uiux_diagram_design_diagram_design["cathrynlavery/diagram-design"]
    uiux_diagram_design_ppt_master["hugohe3/ppt-master"]
    uiux_diagram_design_taste_skill["Leonxlnx/taste-skill"]
    uiux_diagram_design_ui_ux_pro_max_skill["nextlevelbuilder/ui-ux-pro-max-skill"]
    uiux_diagram_design_impeccable["pbakaus/impeccable"]
    uiux_diagram_design_archify["tt-a1i/archify"]
    uiux_diagram_design_unslop["heydamir/unslop"]
    uiux_diagram_design_hallmark["Nutlope/hallmark"]
    uiux_diagram_design_magic_mcp["21st-dev/magic-mcp"]
    uiux_diagram_design_hairline["lucasmarkes/hairline"]
    uiux_diagram_design_awesome_design_md["VoltAgent/awesome-design-md"]
    uiux_diagram_design_playwright["microsoft/playwright"]
  end
  subgraph save_tokens["Saving tokens & agent workflows"]
    save_tokens_BMAD_METHOD["bmad-code-org/BMAD-METHOD"]
    save_tokens_gstack["garrytan/gstack"]
    save_tokens_headroom["headroomlabs-ai/headroom"]
    save_tokens_caveman["JuliusBrussee/caveman"]
    save_tokens_nanochat["karpathy/nanochat"]
    save_tokens_gsd_core["open-gsd/gsd-core"]
    save_tokens_claude_mem["thedotmack/claude-mem"]
  end
  subgraph research_and_understanding["Research & understanding"]
    research_and_understanding_career_ops["career-ops-hq/career-ops"]
    research_and_understanding_Scrapling["D4Vinci/Scrapling"]
    research_and_understanding_Understand_Anything["KnowifyLab/Understand-Anything"]
    research_and_understanding_graphify["Graphify-Labs/graphify"]
    research_and_understanding_rea["morluto/rea"]
    research_and_understanding_last30days_skill["mvanhorn/last30days-skill"]
    research_and_understanding_Agent_Reach["Panniantong/Agent-Reach"]
    research_and_understanding_video_to_subtitle_summary_skill["imlewc/video-to-subtitle-summary-skill"]
    research_and_understanding_reanimate["NiazMorshed2007/reanimate"]
    research_and_understanding_ui_skills["ibelick/ui-skills"]
    research_and_understanding_Game_Anything["HKUDS/Game-Anything"]
    research_and_understanding_yt_dlp["yt-dlp/yt-dlp"]
    research_and_understanding_Handy["cjpais/Handy"]
  end
  subgraph ai_learning["AI learning"]
    ai_learning_ai_engineering_from_scratch["rohitg00/ai-engineering-from-scratch"]
    ai_learning_AI_For_Beginners["microsoft/AI-For-Beginners"]
    ai_learning_ai_agent_book["bojieli/ai-agent-book"]
    ai_learning_GenAI_Agents["NirDiamant/GenAI_Agents"]
    ai_learning_awesome_agentic_ai_zh["WenyuChiou/awesome-agentic-ai-zh"]
    ai_learning_ai_coding_crash_course["ai-hero-dev/ai-coding-crash-course"]
    ai_learning_system_design_primer["donnemartin/system-design-primer"]
    ai_learning_agent_skills["janestreet/agent_skills"]
    ai_learning_cs329z_learning_notes["bohr109/cs329z-learning-notes"]
    ai_learning_awesome_evals["benchflow-ai/awesome-evals"]
  end
  subgraph tools["Tools"]
    tools_instaloader["instaloader/instaloader"]
    tools_yt_dlp["yt-dlp/yt-dlp"]
    tools_faster_whisper["SYSTRAN/faster-whisper"]
    tools_video_use["browser-use/video-use"]
    tools_hyperframes["heygen-com/hyperframes"]
    tools_postiz_app["gitroomhq/postiz-app"]
    tools_FFmpeg["FFmpeg/FFmpeg"]
    tools_Charakuru["nanocle/Charakuru"]
    tools_minimax_code["MiniMax-AI/minimax-code"]
    tools_worldmonitor["koala73/worldmonitor"]
    tools_LangBot["langbot-app/LangBot"]
    tools_AIHOT["KKKKhazix/AIHOT"]
    tools_jcode["1jehuang/jcode"]
    tools_MengTo_Skills["MengTo/Skills"]
    tools_nb3_pixel_character_craft["cayden970207/nb3-pixel-character-craft"]
    tools_awesome_gamedev_agent_skills["gamedev-skills/awesome-gamedev-agent-skills"]
    tools_Spine_AI_Generator["funsanity/Spine-AI-Generator"]
    tools_Nano_Banana_3_library["EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library"]
    tools_pixelfx["patch-gg/pixelfx"]
  end
```
