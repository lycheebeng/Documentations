---
title: "You're probably overprompting Claude"
author: Addy Osmani
date: 2026-10-29
source: https://x.com/addyosmani/article/2115688494865465370
---

# You're probably overprompting Claude

- Author: Addy Osmani
- Published: 2026-10-29
- URL: <https://x.com/addyosmani/article/2115688494865465370>

---

<img src="media/e0eb27dc20bed3eb.jpg" alt="" width="1024" style="max-width:50%">

**Newer models require less prompting than most of us still do.**

For [Opus 5.5](https://claude.dev/blog/getting-the-most-out-of-opus-5-5/), try giving Claude a single prompt with a **clear goal** of what you want to do and how Claude should **verify** it has achieved it, and let Claude work on it. Start with /effort medium and adjust as needed.

<img src="media/94bac1cbd86941e4.jpg" alt="" width="1024" style="max-width:50%">

If you don't know yet what you're trying to do, ask Claude to interview you until it could write a spec. Then start a new session and use that spec to build what you want.

Claude will stop on its own when it believes it's done.

If it can execute something that checks in terms of pass/fail or a number to beat, with reports in a way it can read, Claude can keep going without you having to watch.

For long background tasks, you can use /goal to specify a condition that a separate model to check after every turn.

Recent versions of Claude Code have also adopted [auto mode as the default](https://claude.com/resources/articles/auto-mode-default-in-claude-code) starting mode for interactive terminal sessions. In that mode, a classifier analyzes Claude's actions rather than relying on the usual permission prompts. This is not a guarantee of safe behavior - neither is blindly approving every prompt. When Claude reports back, ask it to show you the command and output or a screenshot.

**For models like Claude Opus 5 and Claude Fable 5, over** [**80% of the Claude Code system prompt**](https://x.com/trq212/status/2080710971228918066) **was removed with no measurable degradation of its coding evals.**

When a new model like Opus 5.5 comes out, you can do the same experiment with your own instructions: remove some, then add back only those that the model misses. The [/doctor prompt-audit](https://code.claude.com/docs/en/commands#:~:text=/doctor%20%5Bprompt%2Daudit%20%5Bpath%5D%5D) command flags those written for older models.

<img src="media/0b3395216a98de50.jpg" alt="" width="1024" style="max-width:50%">

Another area to reduce your own work is [subagents](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop).

Claude delegates to them on its own, so you rarely need to ask. Ask only for substantial, standalone work like long audits or migrations, which Opus 5.5 can split across parallel subagents. For small jobs, subagents multiply cost and latency. Subagents can parallelize work or provide a second opinion, but they don't, by default, make things smarter.

For agents you build, a single agent with skills can outperform a subagent design on quality, often at lower cost and latency from what I’ve seen.

Use [Claude cloud sessions](https://claude.dev/blog/claude-code-in-the-cloud/) when you want to shut your laptop. Start one from [claude.ai/code](https://claude.ai/code), the Claude app or via claude --cloud. Cloud sessions run in a separate VM with a fresh clone of your repo, so be sure to push any commits before you start. Check in from your phone, address any questions the session posed, then review the diff and open the PR. Keep a session local if the task requires resources that are only available on your machine.

Parallel sessions only pay off once a single session can finish without you. If you have [Projects](https://code.claude.com/docs/en/claude-projects) in Claude Code, I think you'd find them very useful. Without a project, you are the manager of multiple sessions and must track what each session is doing, and which ones have completed.

<img src="media/97bdc7f5b71c59aa.jpg" alt="" width="1024" style="max-width:50%">

A project is one long-running chat that does most of the project management for you: as issues and jobs come up, paste them in, and Claude creates a separate thread (usually a cloud session) for each and runs them in parallel. You provide instructions once, and they are applied to all new threads. And the Overview shows which tasks have completed, which PRs are ready and what's pending your input.

Projects are in [public beta](https://x.com/ClaudeDevs/status/2100633571543367691) on Pro and Max, so you may not have them yet, but hopefully soon!

Review still matters. On the Claude Code team, however, most of the reading has become automated: most changes are reviewed and fixed by Claude at least once before a human is asked to look.

You can use [Code Review](https://claude.dev/blog/solving-code-review-at-anthropic/) on Team and Enterprise plans or the lighter /code-review, which reviews your diff in a subagent that hasn't seen the conversation. You can also simply start a new session. If you do, give it the spec and tell it to ignore stylistic stuff.

**Every few months, audit how you work to make sure you aren't building for how older models used to work.**
