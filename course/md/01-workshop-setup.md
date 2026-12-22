<!-- Generated from ../01-workshop-setup.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 1

# Setting up the workshop

- **Harness over model**"A decent model with a great harness consistently beats a great model with a bad harness." Most bad agent output is a setup problem you can fix.
- **Lean rules file** Keep the always-loaded file short: what the repo is, the command that verifies a change, and gotchas the agent can't see by looking. Move the rest behind pointers.
- **Right layer for each job** Facts go in the rules file, procedures in skills, side tasks in subagents. Anything that must never happen goes in a hook or permission, not in prose.
- **The ratchet** Every real mistake becomes a fix in the strongest layer you can afford: structure → machine check → test → rule. Delete a fix once a model no longer needs it.

This lesson ends with a checklist you can tick off ↓

1

**Rules file** short, owned, always loaded

2

**Skills** procedures, loaded on demand

3

**Hooks & permissions** enforced, not requested

4

**Subagents & memory** isolation and what carries over

✓

**Workshop** mistakes stop repeating

**The agent makes a mistake** → push the fix down a layer: structure → machine check → test → rule. Then try again.

Lower in the list is softer. A rule is a request the model can ignore; a lint rule, test or hook is a requirement. Build the workshop by hand, one observed failure at a time, before you try to automate the factory.

## Why it works

### The harness is where your leverage is

"Agent = Model + Harness. If you're not the model, you're the harness." You can't change the model, but you control everything around it: the rules file, tools, hooks and checks. HumanLayer: "It's not a model problem. It's a configuration problem." [h]

### Every always-loaded line costs every turn

The rules file and every skill description are sent on every turn. Noise takes attention away from the lines that matter, so a shorter file steers *better*, not just cheaper. [w] [s]

### Prompts are requests; hooks are requirements

Rules files and skills are requests the model can weigh and choose to act on. Hooks, deny rules and managed settings are always enforced. Under pressure, in a long session or after a prompt injection, a model "can fail to follow a prompted rule". [m] [s]

### Newer models need less telling

Anthropic removed over 80% of its coding agent's system prompt for the newest models "with no measurable loss" on coding evals. Old emphatic rules (`important!`, "never do this") caused more tool calls and worse results. [c] [y] [lh] [lm]

### The codebase is the biggest prompt

Agents copy what they see. Workarounds and anti-patterns spread "like weeds", so structure and checks built into the code steer more than any prose. [l]

### A good workshop compounds

Armin Ronacher's Pi harness kept the same tools for a year. As models improved, his P90 task length went from about 2.5 to 14+ minutes, while his prompts stayed at about 120–190 a day. [r]

### Your attention is the bottleneck

Armin started 141 repos in a year but regularly maintains only 10–15. Setup that saves you a correction saves the scarcest thing you have. [r]

### Mistakes are inputs

"Every line in a good system prompt should trace back to a specific, historical failure." A workshop grows from what actually went wrong, not from a list of best practices. [h]

## Rules files: CLAUDE.md and AGENTS.md

The rules file is the one document the agent reads at the start of every session. Treat it as "a pilot's checklist, not a style guide". [h] Think of it as an overview of the codebase, or "an index pointing to other files". [s]

### What belongs in it

| Put in | Example from your notes |
|---|---|
| **The verify command** | The command that runs your checks is "the single most useful line" in the file. [m] |
| **Gotchas the agent can't see** | "keep types in one monolithic file and nowhere else"; an unreferenced legacy service. [c] [y] |
| **Facts it needs all the time** | Build commands and team conventions. [s] ⚠️ Leave out file layout: Anthropic's 2026 docs list "describe your architecture and file layout in CLAUDE.md" among things you can stop doing, because the agent can read the tree. [wbp] |
| **How much checking you want** | Newer models test, find a failure and test again by default. Fine for a migration, slow for a one-line copy edit. Say when to stop (template below), and put key rules here yourself rather than relying on another agent to pass them on. [op] |
| **Pointers** | "see docs/testing.md when writing tests": one line that says what the material is and when to load it. [w] |

### What doesn't

- **"Every time X, always do Y."** If it must happen reliably, like formatting after every edit, use a hook. "The model choosing to run a formatter is different from the formatter running automatically." [s]
- **"Never do this."** Use a hook or permission. A prose rule is followed most of the time, which isn't enough for things that must not happen. [s]
- **A 30-line procedure.** A deployment runbook or review checklist belongs in a skill, whose body loads only when used. [s]
- **The obvious.** Anything the agent can learn from the file system, `package.json` or `--help`. A copy goes stale; point to the source instead. [c] [w]
- **Personal preferences.** They go in your user-level file, not the shared project file. [s]
- **"Think hard", "be thorough".** That is the effort level's job now. [lh]
- **IMPORTANT and MUST in capitals.** Claude applies them too widely: `IMPORTANT: always use the auth helper` sent it into files where the helper was never wanted. Keep the rule as a plain sentence. [lh]
- **A fix for a mistake from months ago.** That was probably a different model; delete the line and see if the mistake comes back. [lh]

For a rule you keep, say *why*: "use the auth helper in API routes, because it refreshes expired tokens" also tells Claude where it doesn't need the helper. And a "never" or "always" in the file is still up to the model; if it truly can't be broken, make it a deny rule, a hook or a CI check, and keep one plain sentence in `CLAUDE.md` so auto mode and cloud threads still read it. [lh]

### Keep it lean

A shared rules file grows like any unowned config: "every team appends its own instructions and nothing gets deleted." Anthropic's advice: keep it under 200 lines, give it an owner, and review changes to it like code. [s] Your note on the Trip Hub project goes further: pick the 4 to 6 rules you care about most, because long instruction files get diluted. [u]

Every line must pass three tests. If it fails one, delete it or replace it with a pointer. [w]

| Test | Question | Fails when |
|---|---|---|
| **Single source of truth** | Is this stated in one place only? | The same rule is in two files, or it repeats what config already says. One copy gets updated, the other doesn't. |
| **Sediment** | Is this still true and still relevant? | An old command, a renamed folder, a removed feature. |
| **No-op** | Does it change behaviour compared with the default? | "Be helpful", "write clean code", "be thorough". |

Settle a no-op argument by running the task with and without the line, not by debating it. [w]

### Give judgment, not rules

Anthropic's old system prompt said: *"default to writing no comments. Never write multi-paragraph docstrings…"* The new one says: *"Write code that reads like the surrounding code: match its comment density, naming, and idiom."* One sentence of judgment replaced a list of rules. [c] [lm] Also say what you want rather than what you don't: "Don't do X" puts X in the agent's mind. Keep prohibitions for real guardrails. [w]

### Path-scoped rules

A rule that applies only to some files can load only when those files are touched. Anthropic's example: a rule scoped to `src/api/**` and `**/*.handler.ts` that says "All API handlers must validate input with Zod before processing." "Migrations are append-only" is another good fit. An API rule with no path scope is just more always-loaded text. [s]

### Keep pointers true

A broken pointer is worse than none: the agent trusts it and looks in the wrong place. Matt Pocock calls a router that points at a stale skill "a router that lies". His repo stays accurate in three layers: maintenance rules tied to events in the hub file ("whenever you add, rename, remove a skill… update `ask-matt`"), scripts and CI that check what they can, and a human reviewing pointer changes in the diff. His `AGENTS.md` contains only "CLAUDE.md", so there is one file and no drifting copy. [p]

## Skills: procedures on demand

A skill is a folder of instructions, scripts and resources, not "just a markdown file". Only its name and description load at the start. The body loads when the skill is used, and files inside it load only when the body points to them. That is **progressive disclosure**. [k] [s]

### When a skill is the right tool

- **A repeatable procedure** you want followed the same way each time: a runbook, a review checklist, a scaffold. [s]
- **Knowledge that changes the default.** "A skill that restates what Claude would do by default adds context without adding value." [k]
- **Not** for side tasks you want kept out of your context (use a subagent), and not for things that must happen every time (use a hook). [s]

Anthropic sorted hundreds of internal skills into nine categories, including library reference, product verification, data analysis, scaffolding, code review, CI/CD, runbooks and infrastructure ops. The best skills fit cleanly into one; those that straddle several confuse the agent. Verification skills had the most measurable impact (lesson 6). [k]

### Writing one

### 1The description is a trigger

The agent scans descriptions to decide whether a skill applies, so write for the model, not a human.

Weak: *"A comprehensive tool for monitoring pull request status across the development lifecycle."*
Better: *"Monitors a PR until it merges. Trigger on 'babysit', 'watch CI', 'make sure this lands'."* [k]

### 2Grow a gotchas section

"The highest-signal content in any skill is the Gotchas section." Example: "The `subscriptions` table is append-only. The row you want is the one with the highest version, not the most recent `created_at`." [k]

### 3Hub and spokes

A queue-debugging skill keeps a symptom-to-file table in `SKILL.md` and the detail in `stuck-jobs.md`, `dead-letters.md`, `retry-storms.md`. A pending job sends the agent to `stuck-jobs.md` only. [k]

### 4Don't railroad

Instead of six numbered git commands: "Cherry-pick the commit onto a clean branch. Resolve conflicts preserving intent. If it can't land cleanly, explain why." State the goal and constraints, not every step. [k]

### 5Give it code

Ship helper scripts with the gotchas in their docstrings, so the agent spends turns composing them instead of rebuilding boilerplate. [k]

### 6Plan the setup

A standup skill reads a `config.json`; if it's missing, the skill asks for the Slack channel and saves the answer. [k]

Greg Isenberg's way in: do the job once with the agent, correct it until it's right, then ask it to turn the session into a skill that lists every mistake you corrected. A skill is finished when a fresh session with no earlier chat gets the job right from the skill alone; context you keep adding in chat belongs in the file. [gi]

Start small: "Most of our best skills began as a few lines and a single gotcha, then got better because people kept adding to them." [k]

### Who triggers it

|  | Model-invoked | User-invoked |
|---|---|---|
| **Trigger** | A situation the agent can notice ("a bug is reported") | Your decision about timing ("hand off now") |
| **Cost** | Description loaded every turn | No context cost, but you must remember it |
| **Examples** | `tdd`, `diagnosing-bugs`, `writing-for-agents` | `handoff` |

A model-invoked skill that never fires usually has a weak description: sharpen the trigger words first. Too many model-invoked skills crowd the context and misfire. [w]

### Making sure the right skill runs

On the Trip Hub project, tasks 9–12 were built without a single one of the installed workflow skills. "A workflow that is only 'available' is not 'applied'." There are three levers, from least to most reliable: [u]

1. **Trust the description match.** The agent may also skip a skill it thinks doesn't apply.
2. **Name the skill in your message**, especially at checkpoints: "Use `code-review-and-quality` on the last 4 commits."
3. **Put a rule in the always-loaded file.** "Before a phase checkpoint or a push, run `code-review-and-quality` on the changes."

### Installing plugins

Shared skills usually arrive as plugins from a marketplace (a GitHub repo with a manifest). In Copilot CLI, from your note: [i]

```
copilot plugin marketplace add mattpocock/skills
copilot plugin install mattpocock-skills@mattpocock
copilot plugin marketplace add addyosmani/agent-skills
copilot plugin install agent-skills@addy-agent-skills
```

Updating replaces the plugin folder, so edits you made inside it are lost. Keep your own changes somewhere else. [i] For a team, checking skills into the repo works at small scale, but every checked-in skill adds a little context. A marketplace lets people choose what to install. [k]

## Hooks and permissions: deterministic gates

A hook is a script the harness runs at a fixed point: before a tool call, after an edit, when the agent says it's finished. It runs whether or not the model remembers. A blocking hook can stop a tool call or send the agent back to fix something, and its error message goes back into the agent's context. [s] [y] [lh]

- **Use hooks for anything that must happen every time:** run the linter after each edit, targeted tests when a task completes, the full suite before finishing. [y]
- **Success is silent; failure is verbose.** If the typecheck passes the agent hears nothing. If it fails, the error goes straight back into the loop. [h]
- **The blocking code matters.** A hook that returns an ordinary failure may still let the agent mark the task done. Use the code that blocks (details in In Claude Code). [y]
- **On-demand hooks.** Some guards are useful only sometimes. `/careful` blocks `rm -rf`, `DROP TABLE`, force-push and `kubectl delete` while you touch prod. "Having it always on would drive you insane." `/freeze` blocks edits outside one directory while you debug. [k]

### What to block: "can I take it back?"

Lydia Hallie's test: "If Claude gets this wrong once, can I take it back?" A code edit can be reverted, so leave it to the model. Discarding uncommitted work or reading secrets like `.env` and SSH keys into a transcript can't, so block it with a deny rule. [y] [lh]

Model judgment alone isn't enough here. In the study she cites, an automatic safety classifier blocked 89% of clearly dangerous commands, so about 1 in 10 still got through. Humans approving prompts caught only about 14%. Deny rules are checked before the classifier sees the call. Those were planted commands, so the numbers say who catches one better, not how often one turns up. [y] [lh]

Permissions don't cover child processes. `npm test` looks safe, but a compromised dependency it runs can still read `.env`. An OS-level sandbox or a disposable cloud machine closes that gap. [y] [lh]

### Old allow rules skip auto mode

Every "Yes, and don't ask again" you clicked before auto mode saved an **allow rule**. Auto mode ignores very broad ones like `Bash(*)`, but a specific one still wins: `Bash(git push *)` also matches `git push --force`, so the force-push runs without the classifier ever seeing it. List them with `/permissions` (or `.claude/settings.local.json`) and delete the ones you don't need. [lh]

Then tell auto mode what you trust, in plain words, in `~/.claude/settings.json`. Keep `"$defaults"` in each list or yours replaces Anthropic's. `/auto-mode-setup` drafts it; `claude auto-mode critique` flags vague or redundant lines. [lh]

```
"autoMode": {
  "environment": ["$defaults", "Source control: my GitHub account and its repos"],
  "allow":       ["$defaults", "Deploying to staging is fine, it resets nightly"],
  "soft_deny":   ["$defaults", "Deploying to production needs an explicit request"],
  "hard_deny":   ["$defaults", "Never send our code to third-party review services"]
}
```

### What a deny rule doesn't catch

Deny rules go in `.claude/settings.json` at the repo root. Their limits: [lh]

- **Start Claude from the root.** The file is only read from the folder you start in; from a subfolder the rules don't apply.
- **A Bash rule matches text, not effect.** `Bash(git checkout -- *)` blocks `git checkout -- .` but not `git checkout .` or `sh -c 'git checkout -- .'`, which throw away the same work.
- **A Read rule covers `cat` or `sed` only when they name the file.** `grep -r`, `source .env` or a script can still print it. `Read(/.env)` covers only the root file; use `Read(.env)` for every folder, and give `.env.production` its own line.

To find what to protect, list the files git ignores (that's usually where secrets live) and add a Read rule for each one that holds a secret: `git ls-files --others --ignored --exclude-standard --directory`. Put `Read(~/.ssh/**)` and `Read(~/.aws/**)` in your own user file so they count everywhere, then check they appear in `/permissions` in a new session. [lh]

### Turn on the sandbox

The sandbox (`/sandbox`) makes the operating system enforce limits on everything a command starts, so your `.env` deny rule now also stops the dependency that `npm test` runs. [lh]

| A dependency tries to | Without the sandbox | With it |
|---|---|---|
| Open your `.env` | Works | Blocked by your deny rule |
| Write outside the project | Works | Blocked, except a temp folder |
| Send data to a server | Works | Blocked unless the host is allowed |
| Read your SSH keys | Works | Blocked by default |
| Read tokens exported in your shell | Works | Still works until you list them |

```
"sandbox": {
  "enabled": true,
  "autoAllowBashIfSandboxed": false,
  "allowUnsandboxedCommands": false,
  "failIfUnavailable": true,
  "credentials": { "envVars": [{ "name": "YOUR_TOKEN_NAME", "mode": "deny" }] }
}
```

In `~/.claude/settings.json`: commands still go through your rules and the classifier, can't be retried outside the sandbox, Claude Code won't start if the sandbox can't, and the listed tokens are removed before a command runs. [lh]

- **It catches mistakes; it isn't a security boundary.** Malicious code can still find a way out. [lh]
- **A cloned repo's own `.claude/settings.json` can loosen it or turn it off.** Read that file before you start Claude in someone else's repo. [lh]
- **Native Windows has no sandbox.** On Windows use WSL2 (install `bubblewrap` and `socat`, as on Linux) or a cloud session. [lh]
- **Git over SSH stops working inside it.** Push yourself, or use a token scoped to that one repo. Test it with `touch ../hello.txt`, which should fail. [lh]

### Fewer, sharper tools

"Ten highly focused tools will always outperform fifty overlapping ones." Unverified tool servers can also inject bad instructions into your agent. Install what you can name a job for. [h]

### MCP or a CLI?

**[web]** When a tool has a good CLI (`gh`, a database client), let the agent use it. Add an MCP server only when there is no CLI. Every connected server's tool definitions cost context: Anthropic reported 134K tokens of tool definitions in one setup before optimising. [wtu] Turn off servers you aren't using, connect only to providers you trust, and approve a project's `.mcp.json` only after reading it. [wsec]

## Security: what the agent can reach

**[web]** This section draws on outside web sources, the ones tagged [w…].

### The lethal trifecta

Simon Willison's test: an agent can be turned against you when it has all three of **private data**, **untrusted content** and **a way to send data out**. Any text the model reads can carry instructions, so remove one leg. [wwil] OWASP's Top 10 for agentic applications ranks agent goal hijack first. [wowa]

**Untrusted content** is anything you didn't write: issues, PR comments, web pages, dependency READMEs, MCP tool output, and third-party skills and plugins.

### Rules match tool calls, not intent

A deny rule on reading `.env` stops the Read tool. It doesn't stop a script the agent writes that opens `.env`. The sandbox does. Deny rules hold in every permission mode, so put the must-nevers there. [wbp]

- **Secrets.** Deny reads of `.env` and keys, turn the sandbox on, and add a pre-commit secret-scan hook that fails closed: if the scanner errors, the commit is blocked.
- **Vet skills, plugins and MCP servers like dependencies.** Read them before you install, and prefer publishers you know. Anthropic does not audit MCP servers. [wsec]
- **Don't pipe untrusted content straight in.** When the agent has to work with outside web services, run it in a VM. [wsec]

### What leaves your machine

On consumer plans, your chats and code can be used for training if that setting is on, and opted-in data is kept for up to 5 years. Commercial plans don't train on it. Claude Code also keeps session transcripts on your machine in plain text for 30 days, so a secret the agent read stays on disk. [wdu]

## Subagents and memory

### Subagents: isolation for side tasks

A subagent runs in its own context window. Only its final message comes back, so its search results and logs never fill your main session. Use one for side work like a deep search, log analysis or a dependency audit. Use a skill instead when you want to see and steer each step in the main thread. [s]

- **Put them on smaller models** for work where a mistake is cheap to spot: finding files, running tests, reading logs. Keep code edits and judgment calls on the main model. [b]
- **Split planner and executor** when the agent gets lost in a 40-step task. [h]
- **Use them as a context boundary.** If later steps tempt the agent to rush the current one, hide them behind a subagent or a handoff. [w]

### Memory: what carries over between sessions

Agents start each session fresh. Your options for carrying lessons forward differ in *who writes them* and *who reviews them*.

| Option | Written by | How it works |
|---|---|---|
| **Rules file** | You, reviewed in git | Add a line when the agent makes the same mistake twice or you repeat the same correction. [n] |
| **Auto memory** | The agent, unreviewed | An index loaded every session plus topic files read on demand. Local to one machine. [n] [m] |
| **napkin** | The agent, in the repo | A per-repo runbook in `.claude/napkin.md` of its own mistakes and your corrections, read every session and curated to the top 10 per category. [x] |
| **claude-mem** | Hooks, automatically | Hooks capture what happened, compress it into a local database, and inject relevant parts into the next session. Searchable with `mem-search`. [z] |

napkin keeps a small, curated, readable file; claude-mem keeps a large searchable store with no curation step. The first is easier to review, the second captures more without effort.

**The real risk of auto memory is steering, not tokens.** The few hundred tokens are cheap. The problems are a second source of truth that can conflict with your rules file, sediment nobody reviews, behaviour shaped by a file you may not know exists, and notes a teammate or CI never sees. [n] Addy: "Agents don't have experience, just a notebook." Lessons the whole team needs must be written down where the team will see them. [m] If you keep it on, audit and prune it regularly. [n]

## The ratchet: every mistake moves down a layer

When the agent makes a mistake, don't just correct it in chat. Ask: where is the strongest place this fix can live? Lauren Tan's "inverse pyramid" orders the layers from most to least reliable: [l]

1. **Structure.** Code, API design and directory layout that make the mistake impossible. Example: `useEffect` banned in product code, allowed only inside framework APIs.
2. **Machine check.** Lint rules, types, compilers. Example: explicit `electron-main` and `electron-renderer` directories plus a dependency-graph lint rule that forbids cross-imports. Write lint messages that tell the agent to fix the root cause.
3. **Test.** Tests, runtime checks and formal verification that catch the behaviour (lessons 4 and 6).
4. **Rule.** A small layer of prose in the rules file or a skill, kept for judgment calls that can't be checked.

Addy calls this the Ratchet. If an agent's PR with a commented-out test gets merged, that is an input. The rules file gets "Never comment out tests; delete or fix them.", a pre-commit hook flags `.skip(` in the diff, and the reviewer subagent learns to block commented-out tests. One failure, three layers. [h]

### Mistake → layer

| Failure | Fix |
|---|---|
| Agent ignores a convention | A line in the rules file [h] |
| Agent runs a destructive command | A hook that blocks it [h] |
| Agent gets lost in a 40-step task | A planner/executor split [h] |
| Agent declares broken code finished | Type-check back-pressure in the loop [h] |
| Agent keeps justifying hacks in comments | Ban ~99% of code comments; refuse comments as an escape hatch [l] |

### Write every rule twice

A prose rule gets followed for a while and then skipped. Mori's fix: write each important rule once as guidance the agent reads, and once as a check it can't argue with. The guide says why; the check holds on the day the model skims the guide. [mo]

```
GUIDE  (CLAUDE.md / AGENTS.md)   UI code never queries the database directly
CHECK  (CI)                      lint fails if src/ui/** imports src/db/**
```

### The ratchet turns both ways

Add a constraint only after a real failure. Remove it once a capable model makes it redundant: "Harnesses don't shrink, they move." [h] "If you cannot name the specific behavior a component exists to deliver, it should be removed." [h] Lydia Hallie suggests running a prompt audit after model upgrades to find rules and skills that no longer earn their place. [y] Addy names the command: `/doctor prompt-audit` when a new model comes out. [ad]

Mori calls this "harnesses rot": every rule was added for a weakness some model had. On each model upgrade, run a decay check: for each rule, hook, skill and check, name the weakness it was added for, remove it on a branch and rerun your test tasks. Same or better: delete it. Worse: keep it and write down why. [mo]

## Build the workshop before the factory

Armin Ronacher's argument: before you build a fully automated software factory, build an atelier, a workshop with craft and human oversight. [r]

- **Human attention doesn't scale.** Starting projects is now easy; maintaining them isn't. A friend automated an open-source repo with agents and eventually turned it off because he had stopped caring.
- **Push back on shortcuts.** Agents are rewarded for finishing the goal, which can produce a "Simpson car" of bolted-on features with exploding internal complexity.
- **Keep your understanding.** At about 70% completion, before verification, he asks the agent for a short executive summary as a typeset HTML page, so he understands the change without reading every line.
- **Moderate speed** to stay within what you can still comprehend.

Lauren Tan reaches the same point from the other side: fix the inner loop first, because "automating a sloppy inner loop only produces expensive slop". [l] Lesson 10 returns to keeping your own judgment.

## Skill packs map

Ready-made packs from your `github_repositories` notes, grouped by the job each skill does. You don't need all of them. Pick one per job and see whether it beats your own prompt.

| Job | Skills to look at |
|---|---|
| **Guardrails and gates** | mattpocock `git-guardrails-claude-code` (blocks push, `reset --hard`, `clean`…); ECC `gateguard`, `delivery-gate`; gstack `careful`, `freeze` [q] [e] [t] |
| **Memory** | napkin; claude-mem; ECC `continuous-learning-v2` [x] [z] [e] |
| **Writing skills and rules files** | mattpocock `writing-for-agents`; superpowers `writing-skills`; anthropics `skill-creator` [w] [o] [g] |
| **Planning** (lesson 3) | superpowers `writing-plans`; agent-skills `planning-and-task-breakdown` [o] [a] |
| **TDD** (lesson 4) | superpowers / agent-skills `test-driven-development`; mattpocock `tdd` [o] [a] [q] |
| **Debugging** | mattpocock `diagnosing-bugs`; superpowers `systematic-debugging`; agent-skills `debugging-and-error-recovery` [q] [o] [a] |
| **Verification** (lesson 6) | superpowers `verification-before-completion`; paperclip `create-verification-skill` (writes a project's `verify` skill); ECC `verification-loop`; caveman `verify-and-stop`; archify `test-value` (are these tests worth keeping?) [o] [pc] [e] [cv] [ar] |
| **Browser checks** (lesson 6) | agent-skills `browser-testing-with-devtools`; anthropics `webapp-testing`; playwright `playwright-cli` and the `playwright-test-generator` agent [a] [g] [pw] |
| **Quality bar** | agent-skills `constraint-driven-development` (writes the bar down so agents can't quietly lower it) [a] |
| **Code review** (lesson 7) | mattpocock `code-review`; agent-skills `code-review-and-quality`; Understand-Anything `understand-diff`; Cloudflare `security-audit` [q] [a] [ua] [sa] |
| **Shipping** (lesson 8) | agent-skills `git-workflow-and-versioning`, `ci-cd-and-automation`, `shipping-and-launch`; mattpocock `pr`; superpowers `finishing-a-development-branch`; claude-mem `babysit` (watches a PR until it can merge); gstack `ship` [a] [q] [o] [z] [t] |
| **Validation and evals** (lessons 8–9) | GSD `gsd-verify-work` (acceptance testing with the user), `gsd-eval-review`; ECC `eval-harness`; ai-agent-book `agent-evaluation`, `eval-dataset-design`; anthropics `claude-api` [gs] [e] [ab] [g] |
| **Minimal change** | ponytail; karpathy-guidelines [v] [d] |
| **Routing** | agent-skills `using-agent-skills`; superpowers `using-superpowers`; ECC `agent-sort` [u] [o] [e] |
| **Playbooks** | pstack `/poteto-mode` (Lauren Tan): matches a task to one of 22 playbooks and calls 24 one-rule `principle-*` skills; installable in Claude Code as `pstack@cursor-plugins` [ps] |

Sizes vary a lot: superpowers has 15 skills, agent-skills 26 skills and 5 agents, mattpocock-skills 40, ECC 330 skills and 77 agents. [o] [a] [q] [e] A big pack means many descriptions competing for the agent's attention every turn.

## Worked examples

### 1One commented-out test, three fixes [h]

An agent's PR with a commented-out test got merged. The fix went into three layers: a rules line ("Never comment out tests; delete or fix them."), a pre-commit hook that flags `.skip(`, and an update to the reviewer subagent. The hook is the part that can't be ignored.

### 2Structure instead of review comments [l]

Agents misused `useEffect` and crossed Electron thread boundaries. Lauren Tan's team banned `useEffect` in product code, named top-level directories `electron-main` and `electron-renderer`, and added a dependency-graph lint rule. Those checks replaced manual review. PRs went from ~3 a day to ~300 a day.

### 3One hub file, maintained by the agent [p]

Matt Pocock's skills repo: `CLAUDE.md` is short and points to `.agents/invocation.md` and `.agents/writing-docs.md`. `AGENTS.md` just says "CLAUDE.md". Rules tied to events ("every promoted skill must have a reference in README.md and an entry in plugin.json") tell the agent when to update which pointer, and CI checks versions.

### 4Installed is not applied [u]

On Trip Hub, a full workflow skill pack was installed but never used for tasks 9–12. The fix was a short "Skills to apply" block in the instruction file, including "Do not state a result as verified unless it was run. Write 'Not yet verified' otherwise." The note's advice: keep only 4 to 6 rules.

### 5Memory leaking into the wrong repo [n]

A VS Code Copilot user memory held notes from an AI course (OpenAI SDK, guardrails, Lab 4). They were loaded on every turn of an unrelated repo: always-loaded, irrelevant context. Fix: prune it, scope it, or turn user memory off.

### 6A skill that grows from one gotcha [k]

A `billing-lib` skill starts on day 1 with one gotcha ("proration rounds down"). By month 3 its Gotchas section has four, each added when the agent hit a new edge case. That's the ratchet inside a skill.

## Pitfalls

- **The unowned rules file.** Everyone appends, nobody deletes. Give it an owner and review it like code. [s]
- **Shouting.** `important!` and "never do this" in the rules file made newer models do worse, not better. [y]
- **Guardrails written as prose.** "Never force-push" in markdown is a request. Put it in a hook or deny rule. [s]
- **Stating the obvious.** Lines that repeat the file system or the model's defaults cost attention every turn and change nothing. [w] [k]
- **Railroading.** Step-by-step scripts in a reusable skill break when the situation differs. [k]
- **Weak descriptions.** A skill described for humans never fires. [k] [w]
- **Pack hoarding.** Fifty overlapping tools lose to ten focused ones, and each model-invoked skill adds a description to every turn. [h] [w]
- **A router that lies.** Renaming or removing a skill without updating the files that point to it. [p]
- **Unreviewed memory.** Stale or conflicting notes the agent wrote and nobody checked. [n]
- **Automating too early.** Outer-loop automation on top of a sloppy inner loop produces expensive slop. [l]
- **Editing installed packs in place.** The next update overwrites your changes. [i]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**Prose rules vs. enforcement.** Anthropic keeps facts and conventions in the rules file and turns misses into lines there. Lauren Tan rejects adding lines to AGENTS.md as inferior, because prose goes stale and can't be enforced; she converts every repeated correction into a lint rule, type or boundary. [s] [l]

Default (Anthropic and Addy): facts in the rules file, must-nevers in hooks or permissions. A rule that keeps getting broken moves down to a check.

**Judgment vs. explicit rules.** Anthropic now gives the model judgment ("match the surrounding code") instead of rules. Lauren Tan bans patterns outright. Addy: "In most cases, you want the agent to make the call"; use enforcement only for hard requirements. [c] [l] [m]

Default (Anthropic and Addy): judgment first, then a hard gate once you've seen the agent get it wrong.

**Auto memory on or off.** Anthropic replaced manual memory with automatic memory. Your note 09 argues for turning it off, or auditing it, because it is unreviewed steering. Addy: it is a per-machine notebook, so team lessons must be written down. [c] [n] [m]

Default (Anthropic and Addy): it can stay on, but anything the team needs goes into the reviewed rules file. Audit what the agent saved.

**Forced skills vs. selective install.** superpowers' `using-superpowers` requires a skill check before any response. Your note 12 and ECC's `agent-sort` pick only the pieces a repo needs. [o] [u] [e]

Default (Addy): fewer, focused tools. Install what you can name a job for.

**Router skill or not.** Your note 07 suggests a user-invoked router skill when you have too many skills to remember. Note 12 says you don't need a new one: `using-agent-skills` already routes, and the instruction file is the enforcer. [w] [u]

Default: no new router until you actually forget skills; then keep it in sync like any pointer.

**Minimal harness vs. big packs.** Armin's Pi kept the same small set of tools for a year. ECC ships 330 skills. [r] [e]

Default (Addy): every component needs a named job, or it goes.

## In Claude Code

Claude Code has seven ways to steer it. Each differs in when it loads, whether it survives compaction, and how much it costs. [s]

| Method | Loads | After compaction |
|---|---|---|
| **Root CLAUDE.md** | Session start | Re-read |
| **Subdirectory CLAUDE.md** | When Claude works in that directory | Reloads on demand |
| **Rules** (`paths:`) | Start, or only when matching files are touched | Re-injected |
| **Skills** | Name + description at start; body when invoked | Re-injected up to a shared budget, oldest dropped first |
| **Subagents** | Name, description, tools at start; body when called | Only the final message ever returns |
| **Hooks** | On their event | Not in context, so unaffected |
| **Output styles / append** | Replace or extend the system prompt | Global |

- **CLAUDE.md:** under 200 lines. In monorepos, give each team a subdirectory `CLAUDE.md`; developers can skip other teams' files with `claudeMdExcludes`. Org-wide policy can be deployed as a managed `CLAUDE.md` via MDM. [s]
- **Skills** live in `.claude/skills/<name>/SKILL.md`. Add `disable-model-invocation: true` for a skill only you should trigger. Persistent skill data can go in `${CLAUDE_PLUGIN_DATA}`. [k] [w]
- **Hooks** are registered in `settings.json`, managed settings, or skill/agent frontmatter. A `PreToolUse` hook can inspect any tool call and exit with code **2** to deny it. Exit code 1 is read as a broken hook, so Claude carries on and finishes; turn a failing check into exit 2 with the output on stderr (full Stop-hook script in lesson 6). [s] [y] [lh]
- **Permissions:** commit deny rules for irreversible actions (reading `.env` or keys, force-push). Auto mode can be configured in plain English with trusted repos, buckets and domains. Enable the sandbox so deny rules also apply to child processes. [y]
- **Subagents** are markdown files in `.claude/agents/`; they can nest up to five levels deep. [s]
- **Auto memory** replaced the old `#` hotkey. Toggle it in `/memory`, per project with `{ "autoMemoryEnabled": false }` in `.claude/settings.json`, or with `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`. See what's loaded with `/context all`. [c] [n]
- **Output styles:** check the built-in Proactive, Explanatory and Learning before writing your own. A custom style replaces the default prompt unless you set `keep-coding-instructions: true`. [s]
- **Prune after upgrades:** `/doctor prompt-audit` checks your `CLAUDE.md` and skills against the model you run and proposes cuts; it changes nothing until you approve. Run it again with every new model: an old style rule like "sacrifice grammar" makes a newer model's replies hard to read. [lh] [lm] [op]
- **A safe task got blocked:** a new model's safeguards occasionally block legitimate work. Claude Code usually switches model and carries on; report a wrong block with `/feedback`. [op]

### Templates

Cap the checking, in `CLAUDE.md` [op]. The third line keeps the agent on the task; drop it for looser runs. The last line opens the cap again where you want thoroughness:

```
Run the tests for what you changed, once. Run the full suite once at the end.
Don't benchmark, compare old and new, or re-run passing tests unless I ask.
Do what I asked. If you notice other work worth doing, list it at the end and leave it alone.
For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.
```

A path-scoped rule (from the steering article) [s]:

```
---
paths:
  - "src/api/**"
  - "**/*.handler.ts"
---
All API handlers must validate input with Zod before processing.
```

A subagent on a small model, saved as `.claude/agents/log-reader.md` [b]:

```
---
name: log-reader
description: Reads test output and logs, and reports each failing case. Use after a test run.
tools: Read, Grep, Glob, Bash
model: haiku
---

Read the logs you're given. For each failure, report the file, the test name and the first error line. Don't edit any files.
```

**[web]** The config shape below follows the Claude Code hooks docs; check it against `/hooks` before relying on it.

```
// .claude/settings.json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "node .claude/hooks/block-db-reset.js" }] }
    ]
  }
}

// .claude/hooks/block-db-reset.js — reads the tool call as JSON on stdin
let s = ""; process.stdin.on("data", d => s += d).on("end", () => {
  const cmd = JSON.parse(s).tool_input?.command ?? "";
  if (/rm\s+-rf|drop\s+table|--force/i.test(cmd)) {
    console.error("Blocked: destructive command. Ask the user first.");
    process.exit(2); // 2 blocks; 1 would not
  }
});
```

### Prompts to copy

Review CLAUDE.md line by line. For each line, say whether it is a duplicate of something in the repo, stale, or a no-op the model would do anyway. Propose deletions and pointers. Don't change anything yet.

I want to enforce my hard rules. Go through my CLAUDE.md files, rules, skills and subagents, and list every line that says never, always, must or don't. For each, tell me if it could be a deny rule, a hook or a CI check, or if it needs judgment and should stay. Keep one plain sentence in CLAUDE.md for each, because auto mode and cloud threads read it. Just give me the list for now.

You just made this mistake: [describe it]. Propose the strongest fix in this order: a structural change that makes it impossible, a lint rule or type, a test, a hook, and only last a line in CLAUDE.md. Say which you recommend and why.

Open my auto memory and list each saved note. For each, say whether it belongs in CLAUDE.md (team-wide and still true), should be deleted (stale or irrelevant), or can stay.

- **Skills you have installed for this:** `mattpocock-skills:writing-for-agents`, `superpowers:writing-skills`, `agent-skills:context-engineering`, and the `update-config` skill for hooks and permissions.

## Quick exercise · Cadence, about 15 min

1. **Rules file (5 min).** Ask the agent to draft a `CLAUDE.md` for Cadence in under 30 lines: one sentence on what the app is (courses and progress tracking), how to run it (`npm run db:migrate; npm run db:seed; npm run dev`, then `http://localhost:5173`), the command that verifies a change, and only gotchas it can't see by reading the code. Then run the three pruning tests on every line and delete what fails.
2. **One path-scoped rule (3 min).** Scope a rule to Cadence's migrations folder: "Migrations are append-only. Add a new migration instead of editing an old one."
3. **One hook (5 min).** Add a `PreToolUse` hook that blocks reading `.env` or a destructive database command. Test it: ask the agent to do the blocked thing and confirm it is stopped and told why.
4. **One ratchet turn (2 min).** Recall one mistake an agent made in Cadence. Write which layer its fix belongs in, and why not a lower one.
5. **Stretch:** write a small skill for "add a new course" with a trigger-style description and one Gotchas line. Start a fresh session, ask for a new course without naming the skill, and see whether it fires.

**Agent-off check, 5 min:** Without the agent, write from memory the rule you added and say why it belongs in that layer. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

## Checklist

### Before you start

- [ ] **Write down the verify command.** Know the one command that tells you a change works (tests, types, lint). It is the most useful line in the rules file. [m]
- [ ] **Sort what you want into layers.** For each instruction ask: is it a fact (rules file), a procedure (skill), a side task (subagent) or a must-never (hook or permission)? [s]
- [ ] **Start small.** A rules file of a few lines and a skill of a few lines plus one gotcha. Grow them from real failures. [k, h]
- [ ] **Install packs selectively.** Pick the skills you can name a job for, not a whole pack. [u, e]
- [ ] **Untrusted input fenced.** If the agent reads issues, web pages or MCP output, it can't also reach secrets and send data out. Remove one leg of the trifecta. [wwil, wsec]

### Before you call it done

- [ ] **Rules file is short and owned.** Under 200 lines, one owner, changes reviewed like code. [s]
- [ ] **Every line passes the three tests.** Single source of truth, not sediment, not a no-op. [w]
- [ ] **Every line traces to a failure.** If you can't name what a line or tool is for, remove it. [h]
- [ ] **Pointers resolve.** Every file or skill the rules file points to exists and says what the pointer claims. [p]
- [ ] **Skill descriptions are triggers.** Each says when to use it, in words the agent will see in the task. [k, w]
- [ ] **Irreversible actions are blocked and tested.** A deny rule or blocking hook exists, and you watched it stop the agent. [s, y]
- [ ] **Hooks are silent on success.** Only failures put text into the agent's context. [h]
- [ ] **Memory is audited.** You know what auto memory holds; team lessons live in the reviewed rules file. [n, m]
- [ ] **Repeated mistakes moved down a layer.** A mistake seen twice became a structure change, lint rule, test or hook where possible. [h, l]

Before you start

Before you call the setup done

## Sources

- **[s]** [Steering Claude Code: skills, hooks, rules, subagents and more](../../notes/claude/article/2026-06-18-steering-claude-code-skills-hooks-rules-subagents-and-more.md), Anthropic, Jun 2026
- **[k]** [Lessons from building Claude Code: how we use skills](../../notes/claude/blog/2026-06-03-lessons-from-building-claude-code-how-we-use-skills.md), Thariq Shihipar, Jun 2026
- **[c]** [The new rules of context engineering for Claude 5 generation models](../../notes/claude/blog/2026-07-24-the-new-rules-of-context-engineering-for-claude-5-generation-models.md), Thariq Shihipar, Jul 2026
- **[b]** [Which Claude model should you build with?](../../notes/claude/blog/2026-11-09-which-claude-model-should-you-build-with.md), Anthropic, Nov 2026
- **[h]** [Agent harness engineering](../../notes/X/AddyOsmani/2026-05-09-agent-harness-engineering.md), Addy Osmani, May 2026
- **[m]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[y]** [Rethinking Claude Code best practices](../../notes/youtube/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic.md), Lydia Hallie
- **[r]** [Build the workshop before the software factory](../../notes/youtube/Build the Workshop Before the Software Factory — Armin Ronacher, Earendil.md), Armin Ronacher
- **[l]** [All code is slop (except mine)](../../notes/youtube/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md), Lauren Tan
- **[i]** [Installing skill plugins](../../notes/notes_for_crash_course/05-installing-skill-plugins.md), Crash course notes
- **[w]** [Writing for agents (skill)](../../notes/notes_for_crash_course/07-writing-for-agents-skill.md), Crash course notes
- **[p]** [Maintaining pointers](../../notes/notes_for_crash_course/08-maintaining-pointers.md), Crash course notes
- **[n]** [Auto memory](../../notes/notes_for_crash_course/09-auto-memory.md), Crash course notes
- **[u]** [When to use skills](../../notes/notes_for_crash_course/12-when-to-use-skills.md), Crash course notes
- **[x]** [napkin](../github_repositories/coding-like-engineer/napkin.md), Repo note
- **[z]** [claude-mem](../github_repositories/save-tokens/claude-mem.md), Repo note
- **[e]** [Everything Claude Code (ECC)](../github_repositories/coding-like-engineer/ECC.md), Repo note
- **[o]** [superpowers](../github_repositories/coding-like-engineer/superpowers.md), Repo note
- **[q]** [mattpocock/skills](../github_repositories/coding-like-engineer/mattpocock-skills.md), Repo note
- **[a]** [agent-skills](../github_repositories/coding-like-engineer/agent-skills.md), Repo note
- **[t]** [gstack](../github_repositories/save-tokens/gstack.md), Repo note
- **[g]** [anthropics/skills](../github_repositories/coding-like-engineer/anthropics-skills.md), Repo note
- **[v]** [ponytail](../github_repositories/coding-like-engineer/ponytail.md), Repo note
- **[d]** [andrej-karpathy-skills](../github_repositories/coding-like-engineer/andrej-karpathy-skills.md), Repo note
- **[pc]** [paperclip](../github_repositories/coding-like-engineer/paperclip.md), Repo note
- **[cv]** [caveman](../github_repositories/save-tokens/caveman.md), Repo note
- **[ar]** [archify](../github_repositories/uiux-diagram-design/archify.md), Repo note
- **[pw]** [playwright](../github_repositories/uiux-diagram-design/playwright.md), Repo note
- **[ua]** [Understand-Anything](../github_repositories/research-and-understanding/Understand-Anything.md), Repo note
- **[sa]** [security-audit-skill (Cloudflare)](../github_repositories/coding-like-engineer/security-audit-skill.md), Repo note
- **[gs]** [gsd-core](../github_repositories/save-tokens/gsd-core.md), Repo note
- **[ab]** [ai-agent-book](../github_repositories/ai-learning/ai-agent-book.md), Repo note
- **[lh]** [Rethinking Claude Code best practices (article)](../../notes/claude/blog/2026-12-16-rethinking-claude-code-best-practices.md), Lydia Hallie, Anthropic, Dec 2026
- **[lm]** [Unhobbling agent harnesses](../../notes/claude/blog/2026-12-08-unhobbling-agent-harnesses.md), Lance Martin, Anthropic, Dec 2026
- **[wbp]** [Claude Code best practices](https://code.claude.com/docs/en/best-practices), Anthropic docs. [web]
- **[wsec]** [Claude Code security](https://code.claude.com/docs/en/security), Anthropic docs. [web]
- **[wwil]** [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), Simon Willison, Jun 2025. [web]
- **[wowa]** [OWASP Top 10 for agentic applications (summary)](https://paloaltonetworks.com/blog/cloud-security/owasp-agentic-ai-security/), Palo Alto Networks. [web]
- **[wdu]** [Data usage](https://code.claude.com/docs/en/data-usage), Anthropic docs. [web]
- **[wtu]** [Introducing advanced tool use](https://anthropic.com/engineering/advanced-tool-use), Anthropic engineering. [web]
- **[ad]** [How I use Claude Code to build apps](../../notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md), Addy Osmani, Dec 2026
- **[mo]** [Harness, loop and graph: how to build AI agents that actually finish the job](../../notes/X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md), Mori, Dec 2026
- **[gi]** [How to get dangerously good with AI agents](../../notes/X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md), Greg Isenberg, Dec 2026
- **[ps]** [pstack (cursor/plugins)](../github_repositories/coding-like-engineer/cursor-plugins.md), Repo note
- **[op]** [Getting the most out of Opus 5.6](../../notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md), Addy Osmani, Dec 2026

**Gaps worth a note:** the exact hook config format (taken from Claude Code docs, not your notes); Lauren Tan's method is cited in later lessons from an English translation of a third-party Chinese summary, which she has not endorsed; a measured comparison of napkin vs. claude-mem.

[← Lesson 0: How coding agents work](../00-how-agents-work.html) · [Course index](../index.html) · [Lesson 2: From idea to spec →](../02-idea-to-spec.html)

Source links open the course notes when this page is opened from the repo.
