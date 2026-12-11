# Summary: "How Uber Evals 1 Million Agent Skill Invocations a Month"

Source: https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/ (Uber Engineering, Nov 23, 2026)
Note: figures and diagrams were not read; numbers are Uber's own claims.

## 1. Core idea
A **skill** is a directory with a `SKILL.md` file (name, description, instructions) plus optional scripts and references. It packages one workflow. Uber went from 1 skill (Oct 2025) to 5,000+, with 1M+ invocations a month.

**Progressive loading** keeps skills cheap:
- **Always loaded:** name and description, about 100 tokens.
- **Loaded when the skill runs:** the body, under 500 lines.
- **Loaded on demand:** scripts and references.

## 2. Distribution
- **Git repo** as the single marketplace. Version control gives each skill an owner, review and history.
- **Three tiers:**
  - *Domain:* a team publishes after one peer approval and a CI check.
  - *Core:* widely used skills, tested and maintained by a team, with platform-team review of every change.
  - *Always-on:* about 100 skills on for everyone.
- **`aifx` CLI:** one install for Claude Code, Codex and OpenCode. Config merges in six layers (company, team, repo, directory, user, local); later layers add plugins but never remove them. It also handles personas.
- **Discovery:** a `find-skills` skill ranks skills by evals and run counts. A context graph can answer "skills my peers use that I don't."

## 3. Measurement
- OpenTelemetry hooks record the skill, its version and whether the agent chose it or the user typed it. No prompt text or file contents.
- 12 measures per skill: usage, retention, reach, co-use, cost, context, latency, errors, tools, versions, agent, installs.

## 4. Quality
- **Spec-first:** `spec.md` holds the goal, outputs, required or forbidden tool actions, and target models. Skill Workshop compiles `SKILL.md` and test prompts from it, and recompiles when models change.
- **Skill linter:** numbered steps with one objective each; each step gives a concrete command and checks its result; an error-recovery table (not just "try again").
- **Eval mix:** about 5% golden cases, 80% real prompts graded on trajectory, 15% author-judged.
  - *Trajectory* = whether the right skills and tools were used in the right order, rather than just the outcome.
  - Runs happen in clean rooms (Minion, AES, devpods) to catch "works on my machine" problems.
- Eval pass rates of 70-90% can be more informative than 100%.
- **LLM-as-judge** needs a human-annotated set.
- **Ablation:** replay real prompts with and without a skill (or with parts removed); a blind judge picks the better answer. As models improve, extra words can hurt and some skills should retire.
- **Example:** for a warehouse-query skill, sessions without it made 13% more tool calls, had 6x the tool errors, took 31% longer, and lost 87% of comparisons.

## 5. Efficiency
**Cost per skill call** = session running cost total after the call minus the total before it, summed per day and divided by call count.

**Levers:**
1. **Code Mode:** scripts for deterministic steps, via a tool gateway.
   - Inspired by Cloudflare's Code Mode (https://blog.cloudflare.com/code-mode/).
   - Installed MCP servers with 100+ tools cost 50-70K tokens before the user typed anything.
   - Uber blocks `.mcp.json` in skills and plugins.
   - Their figure: 1.4M tokens vs about 900 for a 50-row query (their estimate).
2. **Worker subagent on a cheaper model:** the large tool result stays in the worker's context. A tracing skill's cost fell 46%; a deployment skill showed no drop in week one.
3. **Run the script at skill load time:** one search skill went from 4 turns to 3, with 32% lower cost.
4. **Move polling to a background cheaper agent:** notification turns were about a third of spend in the top 20 sessions.

## 6. Continuous improvement
- **Papercuts:** an always-on `log-papercut` skill lets agents file structured bug reports (what they tried, expected, what happened, suggested fix).
  - Thousands filed in 3 months, hundreds fixed; reports are grouped by skill.
  - Fixes found: shared temp file race between sessions, epoch seconds passed where milliseconds expected, silent wrong-property fallback, endless 404 waits on repos with no CI.
- **Loop:** group, triage, root cause, fix, eval, approve, measure for regressions.
- **Human signals:** rejected or heavily revised PRs from the Fawkes maintenance agents feed back into eval sets.

## 7. Uber's next steps
A/B testing skills, per-model skill compilation, trace indexing, skill recommendations, a task router.

## Teaching takeaways
- Treat skills as **software**: owners, review, tests, telemetry, retirement.
- **Evaluate trajectories**, not just answers.
- **Ablate** to prove a skill earns its place.
- **Deterministic work belongs in code**, not the LLM.
- Let agents report their own friction.
