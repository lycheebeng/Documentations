# langbot-app/LangBot

[https://github.com/langbot-app/LangBot](https://github.com/langbot-app/LangBot) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

An open-source platform that puts AI agents into the chat apps people already use: Discord, Telegram, Slack, LINE, QQ, WeChat, WeCom, Lark and DingTalk, plus community adapters (WhatsApp, Matrix, KOOK and others). You pick a model (OpenAI, Claude, Gemini, DeepSeek, Ollama and more) or plug in an existing Dify, Coze, n8n or Langflow app, add a knowledge base, plugins, MCP tools and scheduled workflows, and manage it all from a web dashboard. It runs in the cloud, as a desktop app, or self-hosted with Docker. Nine skills help develop and operate LangBot itself; four are used by its built-in Workspace assistant.

**Use it when:** You want a bot that answers questions or runs routine tasks inside a community or team chat app.

## How it works

```mermaid
flowchart LR
  C["Chat apps:<br/>Discord, Telegram, Slack,<br/>WeChat, QQ, Lark"] --> L["LangBot"]
  L --> P["Processor:<br/>Chat / Agent / Workflow"]
  P --> M["Model or Dify / n8n / Coze"]
  P --> K["Knowledge base (RAG)"]
  P --> T["Plugins + MCP tools"]
  M --> R["Reply in the chat"]
  K --> R
  T --> R
```

## Skills (13)

| Skill | What it does / when to use |
|---|---|
| [`langbot-deploy`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-deploy/SKILL.md) | Deploy and configure a LangBot instance — Docker / Docker Compose, Kubernetes, the config.yaml model, the Box sandbox runtime, the plugin runtime, and the global API key. Use when installing, deploying, upgrading, or con… |
| [`langbot-dev`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-dev/SKILL.md) | Develop, test, and debug LangBot Core and WebUI. Use for change-based test selection, pytest fixtures, and single-case regression diagnosis. Use when working inside the LangBot repository — backend (Python/Quart, src/la… |
| [`langbot-eba-adapter-dev`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-eba-adapter-dev/SKILL.md) | Build, refactor, and test LangBot platform adapters for the Event-Based Agents architecture. Use when adding or migrating Telegram, Discord, or other messaging platform adapters to the EBA adapter layout, validating uni… |
| [`langbot-env-setup`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-env-setup/SKILL.md) | Prepare a local LangBot development and testing environment for an AI agent. Use when setting up WSL or Linux development, shared local URL variables, proxy variables, backend/frontend startup, Playwright MCP browser ac… |
| [`langbot-mcp-ops`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-mcp-ops/SKILL.md) | Operate a LangBot instance through its built-in MCP (Model Context Protocol) server. Use when an AI agent needs to manage LangBot — list/create/update/delete bots, agents, Chats, models, knowledge bases, MCP servers, an… |
| [`langbot-plugin-dev`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-plugin-dev/SKILL.md) | Develop, debug, test, and publish LangBot plugins. Use when creating or fixing a LangBot plugin or official plugin under plugins/, choosing component types (EventListener, Command, Tool, Runner, KnowledgeEngine, Knowled… |
| [`langbot-skills-maintenance`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-skills-maintenance/SKILL.md) | Maintain the LangBot skills directory (skills/ in the LangBot repository) with low duplication. Use when adding, editing, or auditing LangBot skills, references, cases, troubleshooting entries, indexes, or periodic entr… |
| [`langbot-space-ops`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-space-ops/SKILL.md) | Browse and search the LangBot Space marketplaces (plugins, MCP servers, skills) through the Space MCP server. Use when an AI agent needs to discover LangBot extensions on space.langbot.app over MCP. |
| [`langbot-testing`](https://github.com/langbot-app/LangBot/blob/HEAD/skills/skills/langbot-testing/SKILL.md) | Verify LangBot Agent and WebUI flows with browser automation, Debug Chat probes, and supporting logs. Use when validating the configured LangBot frontend, pipeline Debug Chat, model provider setup and test buttons, bot… |
| [`im-bot-setup`](https://github.com/langbot-app/LangBot/blob/HEAD/src/langbot/pkg/api/http/service/assistant_skill_catalog/im-bot-setup/SKILL.md) | Playbook for building or changing a bot on an IM platform (QQ, WeChat, WeCom, Feishu/Lark, DingTalk, Telegram, Discord, Slack ...) from a request — the conversation processor, its model, knowledge bases, marketplace pl… |
| [`knowledge-editing`](https://github.com/langbot-app/LangBot/blob/HEAD/src/langbot/pkg/api/http/service/assistant_skill_catalog/knowledge-editing/SKILL.md) | Create, correct or compare Markdown documents in a LangRAG knowledge base, e.g. "change the refund terms in the knowledge base" or "compare document versions". |
| [`langbot-docs`](https://github.com/langbot-app/LangBot/blob/HEAD/src/langbot/pkg/api/http/service/assistant_skill_catalog/langbot-docs/SKILL.md) | Answer LangBot product and usage questions from the bundled official documentation (English-only plain-text snapshot): deploying, connecting a messaging platform, models, pipelines, knowledge bases, MCP, plugins, API… |
| [`langbot-plugin-dev`](https://github.com/langbot-app/LangBot/blob/HEAD/src/langbot/pkg/api/http/service/assistant_skill_catalog/langbot-plugin-dev/SKILL.md) | Build a LangBot plugin for the user in the sandbox and install it into this Workspace — when no marketplace plugin or workflow does what they need. Covers components, plugin APIs, permissions, building the .lbpkg and in… |

## Agents (0)

_No agents found._
