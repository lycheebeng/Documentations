<!-- Generated from ../07-code-review.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 7

# Code review: agents read first, people judge

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. What are the five steps of the debugging loop? — Answer: Reproduce → hypothesise → test the hypothesis → fix → keep the reproduction as a test. (Lesson 6)
2. What makes a check honest? — Answer: The change can't edit it, you've seen it fail, and every escaped bug becomes a new check. (Lesson 6)
3. What decides how much autonomy a loop gets? — Answer: How cheaply you can verify its output. (Lesson 5)

- **Review is the bottleneck** Agents write code faster than people can read it. If you don't redesign review, code starts merging unread. Let agents do the first read, and spend human attention where the risk is.
- **Tier by risk, not by author** The change sets how many people must approve: none for docs, one for normal changes, two for risky ones. A bot's approval never counts as a person's.
- **Make review converge** Use fresh-context reviewers, verifiers that try to disprove each finding, and a cap on rounds. After three rounds, rethink the approach instead of patching again.
- **Review the reviewer** Past incidents become an eval for the reviewer. Comments you keep repeating become rules. And you only merge what you understand.

This lesson ends with a checklist you can tick off ↓

1

**Self-review** proof + fresh-context subagent

2

**AI review** several finders, a vote

3

**Blocking gates** security · checks · template

4

**Human by tier** 0 · 1 · 2 people

✓

**Merge** flags, staged release, rollback

**Same finding round after round** → after three rounds, rethink the approach. **A bug got through** → it becomes a rule in `REVIEW.md` and a case in the reviewer's eval.

No single layer has to be perfect. Each one catches what the others miss, and you can see which layer should have caught a bug that slipped past them all.

## Why it works

### Reading used to be faster than writing

Review worked because reading a change took less time than writing it. Agents flipped that. "The hard part of engineering moved from writing code to deciding whether to trust it." [b]

### Volume broke the old process

Faros AI tracked 22,000 developers on 4,000 teams (March 2026). As AI use grew, code churn rose 861%, incidents per PR rose 242.7%, the per-developer defect rate went from 9% to 54%, median review time rose 441.5%, and PRs merged with zero review rose 31.3%. Faros sells into this market, so read with some caution. GitClear data in the same piece: daily AI users produce about four times the raw code of non-users, but only about 12% more than they did themselves a year earlier, and GitClear says some of that 12% is selection bias. "The gap between those numbers is review work." [b] **[web]** DORA's 2025 report saw the same pattern at scale, with higher throughput but lower delivery stability as AI use rose. [wdor]

### People can only read so fast

Laurie Voss cites a Cisco study: review accuracy drops past about 450 lines an hour, so reviewing a 10,000-line diff properly would take about a week. Agent users write 741% more code but ship only 30% faster (a speaker claim). That is the Theory of Constraints: speeding up anything other than the bottleneck doesn't help. [f]

### "Did a human read it?" is the wrong question

Anthropic's better question: "what could go wrong with this change, and which check—automated or human—is the right one to catch it?" Review becomes continuous, "more like spellcheck while you write". [a] An AI reviewer alone doesn't fix the queue: a study of 655 firms found coding agents raised PR counts while time to approval went *up*, though 79% already used AI review. If a person still approves every change, people are still the limit. [hg]

It can work at scale. Claude writes about 90% of Claude Code. From June to September the team's merged PRs more than doubled, while the share of merges that got reverted fell by more than 40%. [a]

## Layered review

Anthropic's goal: most PRs merge with at most one human (who can be the author) and no rise in reverts or incidents. It gets there with seven layers. [a]

1. **Before the PR.** The author brings runnable proof (lesson 6). Then a subagent with fresh context reviews the diff. If that reviewer keeps flagging the same thing, fix it at the source: a skill, a lint rule, `CLAUDE.md` or `REVIEW.md`.
2. **AI review on every PR.** It reads the diff against the whole repo and the PR's stated intent. Substantive comments rose from 16% to 54%.
3. **Security review that can block.** A PR can't merge while security findings are open.
4. **Automated checks that block.** The PR template asks how the change was tested and how to undo it. The person who asked for the change signs off.
5. **Human approval by risk tier** (see Risk tiers).
6. **Merge queue, feature flags, staged release.** Internal users get it first, then the `latest` channel, then `stable` ([lesson 8](../08-shipping-and-validation.html)).
7. **Fast detection and rollback.** A weekly on-call. Each incident review asks which layer should have caught the problem.

**Measure** human approvals and comments per PR and how long a PR waits on a person. Reverts and incidents are the guardrail: "if they rise, we haven't saved human time, we've only moved it." [a]

**Give the reviewer the intent.** The reviewer may be "the first human being to ever lay eyes on this code". Have the agent write a decision log on the PR (what it tried, what it ruled out) next to the test output. [b]

## Making review converge

An agent author answers every comment with a new commit, and an agent reviewer reviews every commit. That loop can go on forever. One of Anthropic's PRs went through more than fifty rounds overnight before its author stopped it. `git blame` showed about 59% of the flags were on code that had been there since the reviewer's first pass. [a]

Addy's version: give the reviewer almost nothing but the diff and the question, and stop after three rounds. [ad]

**The fixes:** cap the rounds (after three, the reviewer asks the author to reconsider the approach); after the first few passes, re-review only the new diff; flag the class of bug once and never repeat a finding; track rounds-to-pass next to recall. [a]

**Noise costs more with an agent author.** A person waves off a nit in seconds. An agent makes another commit, and that starts another round. So Anthropic's reviewer drops style, diagnostics and cleanup findings and tags the rest Important, Nit or Pre-existing. [a]

**Ask for the scope you want.** "If you ask it to find problems, it will always find something. But if you ask it to find correctness issues and ignore style, it will do that." [k]

## Who reviews: fresh eyes, verifiers, and different builds

### Fresh context

The reviewer should not be the session that wrote the code. A subagent that never saw your conversation reviews the diff, "like how authors don't approve their own PRs". [k] An `adversarial-review` skill at Anthropic spawns a fresh-eyes subagent, fixes what it finds, and repeats "until findings degrade to nitpicks". [u]

**For work people will see** (a page, a chart, a game), add a blind comparison. Fresh subagents critique the result; the agent fixes the worst part, then runs a blind test between new and old and keeps the new one only if it wins. Cap the rounds for small work ("two rounds max"). Long runs of this can take hours, so run them overnight. [op]

**Make the follow-up specific.** Not "improve it", but what better looks like: "Make every crop look good enough to eat", "Give each part of the season its own light and mood". Then ask for a pass over every state (each week of a 23-week planner) to fix anything crowded, clipped or repeated, keeping what already works. If a quick first pass is enough, say so up front. [op]

### Verifiers that try to disprove

- **Vote before posting.** In Anthropic's AI review, several agents look for bugs, then a separate group votes. A finding is posted only if enough of them agree. [a]
- **One verifier per rule, then a skeptic.** For rules the agent keeps missing, give each rule its own verifier in a clean context. A skeptic agent then re-reads each flag to weed out false positives. [m]
- **Disprove first.** Cloudflare's security-audit skill has isolated hunter agents per unit of code, then a verifier whose job is to disprove each finding. [p]

### Two reviewers built differently

Addy ran four AI review tools (CodeRabbit, Sentry Seer, Greptile, Cursor BugBot) on 146 PRs for 3.5 weeks. "Of 617 distinct flagged locations, 93.4% were caught by exactly one of the four tools. 6% by two. Almost none by three. None at all by all four." Laurie Voss reports the same shape: four AI reviewers each caught real bugs, but no two agreed on any single bug. [b] [f]

"Four copies of one model is a single reviewer with a larger invoice." On high-stakes code, run two reviewers with deliberately different characters. Working solo, one good reviewer plus real tests is plenty. Either way, "treat every AI review as a sensor, not a verdict". [b]

## Risk-tiered review

Anthropic's tiers. A classifier picks the tier from the change, not the author. A second classifier asks whether this change needs another person anyway. [a]

| Tier | Examples | People who must approve |
|---|---|---|
| **Low** | Docs, copy, internal-only features, additive changes behind a flag | None |
| **Medium** | Ordinary product changes; sensitive areas such as caching, the auto-updater, system prompts | One |
| **High** | The riskiest changes | Two |

- **Hard rules on top of the tiers:** owner-listed sensitive paths and CI workflow files always need a person. Only trusted authors get the lighter paths. An agent's approval never counts as a person's. Whoever prompted the change is a required reviewer. An approval covers one commit, so a new commit needs a new approval. [a]
- **Addy's version:** weigh blast radius, how long the code will live, and how many people need to understand it. A config change gets a linter and a glance. Core business logic gets types, tests, two different AI reviewers, a human who owns the system, and a security pass. [b]
- **Start strict** and loosen with evidence. Protect auth, billing, CI, release and installers with CODEOWNERS and branch protection. [a] The author mustn't pick the tier, or a risky change skips review. Try it on your last ten merged PRs: sort each into none, one or two reviewers; the files in the riskiest ones start your CODEOWNERS list. [lh]
- **A risk classifier: describe the system, don't build a decision tree.** Anthropic's first classifier weighed risky files, a general risk analysis, the change and its size. Recall was fine, precision poor: it flagged too many safe changes. What worked was simpler: describe the product, where its risks are and where fixes are costly, and ask the model whether this change needs a person. Tune it on past PRs with a set held out before you switch it on. [hg]
- **Three jobs, three parties.** A fresh agent finds the problems, since it didn't write the code; the PR's own agent fixes them, since it has the context; rules you wrote before the PR existed decide the merge. The agent that wrote the code never approves it. [lh]
- **Triage the tail.** In a study of 33,707 agent PRs, about 28% merged almost instantly, but agents tended to "ghost" once feedback got subjective. Don't sink an hour into a sprawling PR the agent will abandon. [b]

## REVIEW.md: review rules, read from the base branch

`CLAUDE.md` holds code conventions; `REVIEW.md` holds review rules. Code owners write it, and good ones are short. They say what failure looks like ("for docs it's 'it lies,' for config it's 'it misroutes'"), cap nits, list paths to skip, and require a file and line as evidence. [a]

```
# Review instructions

## What Important means here
Wrong results, leaked data or anything that blocks a rollback.
Style and naming are Nit at most.

## Always check
- Database queries are scoped to the caller's tenant.
- New API routes have an integration test.

## Keep it quiet
- Report at most five Nits.
- Skip generated files and lockfiles.
- Behavior claims need a file and line.
```

Example `REVIEW.md` from your notes. [d]

- **Read from the base branch.** The reviewer reads `REVIEW.md` from the base or default branch, "never from the pull request's changes". Otherwise a PR could loosen the rules it is judged by. Lesson 6 covers this rule for all checks. [e] [d]
- **A rule has to earn its place.** Add one only when a pattern shows up in at least 2 PRs. A person approves the PR that adds it, and rules get deleted when they stop paying off. [d] [e]
- **Prose is the weakest layer.** Lauren Tan counts an error as a class only once it happens a second time. Then she fixes it at the strongest level she can, in this order: change the structure so the error can't happen; a machine check whose error message says how to fix it; a behaviour test; and last, a one-line rule with an example of the error. [i] Banning `useEffect` in product code removed a whole class of review comments. [h]

## Incidents become review evals

You can't tune a reviewer you don't measure. [a] [e]

- **Build it from outcomes, not review comments.** Comments are subjective, inconsistent and incomplete, so an eval built on them measures taste. Outcomes have one source of truth: user-facing incidents traced to their change, public issues many users hit, every revert, every fix-forward, and (if you ship a canary) each failed promotion. Tuned on that set, Anthropic's Code Review caught close to 80% of the real incidents in it by late September. [hg]
- **The incident set.** Take past PRs that caused incidents, along with their fix-forwards and reverts, and have engineers confirm them. The reviewer runs against this set every day, and gets rescored whenever its prompts, tools or model change. [a]
- **A clean control.** Also run the reviewer on PRs that were merged and stayed stable. A size-matched clean set catches over-flagging. [a] [e]
- **Noise is measured by what people do** with each comment: fixed it, said it was wrong, said it was intentional, or decided it didn't matter. [a]
- **Eval design.** Recreate the repo as it was at review time, write a one-sentence answer key, score only correct descriptions of the bug, and keep the tuning set apart from the test set. [e]
- **Was the miss detectable?** Replay three bug finders on the incident PR. If at least two find the bug, it was detectable. If it was missed on a small diff, add a rule to `REVIEW.md`. [e]
- **Every few weeks, harvest repeats.** Have Claude go through the review comments and reverts on your last 50 merged PRs, find problems that came up at least twice, and propose a test or lint rule for each, or a `REVIEW.md` line if neither can catch it. [lh]

Writing evals in general is [lesson 9](../09-evals.html).

## Reviewing for comprehension

Agents can find bugs. They can't make *you* understand the change. "Reading the code diffs can only give me a light understanding… I only merge after I pass the quiz perfectly." [j]

I want to make sure I understand everything that's happened in this change. Give me an HTML report on the changes for me to read and understand with context, intuition, what was done, etc. and a quiz at the bottom on the changes that I must pass.

- **Small PRs.** "The unit of review is the unit of comprehension." Agent PRs are 51% larger on average in the Faros data, so ask the agent for small commits. [k] [b]
- **Ask for an explainer of one slice**, e.g. "How does Claude Code retrieve managed settings?" [a]
- **Read the evidence, not just the diff.** "If you can't say what the checks would miss, ask for a real review rather than a quick approval." [a] Lauren Tan now mostly reviews verification artifacts: videos, screenshots, diagrams. [h]
- **"Read the diff like the AI didn't write it."** Would you merge a junior's PR because "the tests pass"? "'Seems right' is still not a review." [l]

Staying sharp enough to judge the code is [lesson 10](../10-staying-the-engineer.html).

## Agentic code quality: constraints read the code

"Software quality now depends on the constraints you set around your agents." "Once the stakes go up, something has to read the code. If it isn't you on every diff then it has to be the constraints." [c]

- **Constraints decide.** "An agent can propose anything. Your constraints decide whether a proposal is safe enough, correct, scoped, and useful." The gates are tests, mutation testing and metrics such as complexity limits (lesson 6 covers them). They should push back throughout the loop, not once at the end. [c]
- **When the review queue overflows** you have three options: scale verification, slow generation, or lower the bar. Pick one on purpose. [c]
- **Tests passing is not "mergeable".** On Cognition's benchmark, agent PRs passed tests 80–87% of the time, but maintainers would merge only 54%. Maintainers know about style, side effects and history that nobody wrote down. [f]
- **Rewrite instead of polishing slop.** Jarred Sumner's v2 of an agent-written compiler was "slop". Five rewrites later, v5 builds in under 20 seconds. Unshipped agent code is easier to rewrite than to refactor. [g]

## Receiving review feedback

The same rules apply whether you or your agent is on the receiving end.

- **Answer every finding.** Fix it, or resolve it with a reason. Require all threads resolved before merging. A Pre-existing tag marks problems the PR didn't introduce. [a]
- **Rigour, not performative agreement.** Superpowers' `receiving-code-review` skill asks for "technical rigor and verification, not performative agreement or blind implementation", especially when feedback is unclear or seems wrong. [q]
- **Design debates belong to people.** A bot looking after a PR can fix red checks and conflicts. A design debate is "your debate to settle". The bot escalates redesign requests and unresolved security issues, and pushes at most 3 times per issue before reporting back. [d]
- **Change direction early.** Closing a PR isn't a loss, because the code was cheap. [a]

In practice the skill asks you to restate the suggestion, check it against the codebase, push back with reasons when it is wrong, and fix one item at a time, testing each.

## Code review tools from your notes

Descriptions come from each repo's own catalogue: what the tool claims to do, not proof that it works.

| Tool | What it does | Use when |
|---|---|---|
| **code-review-graph** | A local code graph that gives the reviewer callers, dependents, tests and blast radius over MCP. Skills include `review-pr` and `review-delta`. [o] | Big repos, when you want fewer tokens and an impact analysis |
| **security-audit-skill** (Cloudflare) | Six phases: recon (`architecture.md`, a coverage ledger), isolated hunters per unit, a verifier that tries to disprove, structured findings, an independent record check, a report. [p] | A real security review, not a quick scan |
| **Matt Pocock `code-review`** | Two parallel sub-agents: **Standards** (does it follow the repo's documented standards?) and **Spec** (does it match the issue or spec?). [s] | You have a spec and written standards |
| **agent-skills** (Addy) | `code-reviewer` agent on five axes (correctness, readability, architecture, security, performance); `security-auditor`; `doubt-driven-development`. [r] | A thorough pre-merge review |
| **Superpowers** | `requesting-code-review` before merging; `receiving-code-review` when feedback arrives. [q] | Inside the Superpowers workflow |
| **ponytail** | `ponytail-review`: right, safe, tested, fast, and is every line needed? `ponytail-audit` for a whole repo. [t] | Hunting bloat and over-engineering |

## Worked examples

### 1Fifty rounds overnight [a]

An agent author and an agent reviewer traded commits and comments more than fifty times on one PR. Most flags were on code that had been there since round one. The fix wasn't a smarter reviewer. It was a round cap, diff-only re-review, and "after three rounds, reconsider the approach".

### 2The tenant check [d]

A reviewer asked for the same tenant check on two PRs. Two PRs is the bar, so it went into `REVIEW.md` as "Database queries are scoped to the caller's tenant", in a small PR a person approved. Now every review checks it.

### 3A first pass over a batch [b]

Addy points a coding agent at a batch of PRs and asks it to sort them: safe to merge, needs more work, or high-risk. Nothing is auto-merged. It's "a way to allocate attention".

### 4Proof from suites the agent didn't write [g]

Jarred Sumner's multi-million-line compiler PR wasn't reviewed line by line. It was judged by test suites that already existed, differential testing and fuzzing. Agent-written tests weren't trusted.

## Pitfalls

- **⚠️ Trusting new packages.** In one study about 1 in 5 packages that AI tools recommended didn't exist, and 43% of the made-up names came back on every run, so attackers register them ("slopsquatting"). In January 2026 a malicious package spread through agent skills. Check that each new dependency exists, is the one you meant, and is pinned. [wslo]
- **Code ratification.** Approving a large diff because the tests are green and the names look reasonable. "This is not code review, this is code ratification." [k]
- **Borrowed confidence.** Several AI reviewers agreeing can feel like proof, but they share blind spots. None of them knows the requirement nobody wrote down. [b]
- **Endless, noisy loops.** No round cap, whole-file re-reviews, style nits that make an agent author churn. [a]
- **Bot approval as human approval**, or an approval that survives new commits. [a]
- **Cutting people because "AI made us faster".** Simon Willison: "your job is to deliver code you have proven to work". [b]
- **One-off rules.** One odd session doesn't justify a rule. A rule that is broken by several agents means you should fix the environment, not the agent. "Review is sampling." [i]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**One tuned reviewer vs. two different ones.** Anthropic: "Adding a second, more expensive, reviewer on top of the primary one is often a worse approach than tuning the primary"; rounds that build on each other are "cheaper and find more". Addy's four-tool data and Voss argue for reviewers built differently. [e] [b] [f]

Default (Anthropic and Addy agree on this split): one tuned reviewer plus real tests for most work; add a second, differently built reviewer for high-stakes code.

**Prose rules vs. enforced checks.** Anthropic moves repeated comments into `REVIEW.md`. Lauren Tan says prose goes stale and every correction should become a deterministic check. [a] [h]

Default (Anthropic): write the rule in `REVIEW.md` first; turn a rule that keeps being broken into a lint rule or structural fix.

**Humans in the loop vs. on the loop.** Addy's code-quality piece: a human check in a system moving at machine speed hurts productivity, so pull people in when guardrails break. The same piece notes Dex Horthy now argues human review belongs back in the loop; Voss says Horthy retracted "don't read code" after six months. [c] [f]

Default (Anthropic): people review by risk tier; at least one person owns every change that isn't low-risk.

**Is open-ended review worth the tokens?** Lauren Tan (Nov 2026): "i now consider adversarial reviews mostly a waste of tokens. far better to use those tokens on empirical combined with formal verification"; she is cutting the review step in pstack. Mori and Addy keep a separate reviewer, but give it one narrow question and little context. [mo] [ad]

Default unchanged: a fresh-context reviewer with a narrow question. Spend tokens on tests and checks first (lesson 6); a reviewer is for what a script can't check.

## In Claude Code

- **`/code-review`** sends the diff to a fresh subagent. Variants: `/code-review high 1234` for a PR at a set effort, `--fix` to apply findings, `--comment 1234` to post them, `ultra` for a deep cloud review. Run it a few times to learn what it catches. Locally it reads `CLAUDE.md` but *not* `REVIEW.md`. [d]
- **`/security-review`** locally before you push. [a]
- **Code Review** (the GitHub product) posts findings, not approvals. It reads `REVIEW.md` from the default branch. Path exclusions and nit limits are only respected when that branch is protected. [a] [d] [lh]
- **`/ship`** commits as if `git add -A`, pushes, opens the PR, runs `/code-review`, fixes valid issues and watches for up to 7 days. Run `git status` first; on Windows the watch doesn't start. [d]
- **Approvals policy.** `.claude/approvals.yml` starts in observe mode. To always require a person who isn't a PR author: `seats: [{ count: 1, from: [humans, "!pr/authors"] }]`. [d]
- **Skills you have installed:** `mattpocock-skills:code-review`, `agent-skills:code-review-and-quality`, `agent-skills:doubt-driven-development`, `superpowers:requesting-code-review`, `superpowers:receiving-code-review`, `ponytail:ponytail-review`.

### Prompts to copy

The first prompt is from your notes [n], the third from Alex Albert via [op]; the second is written for this lesson.

Review the diff on this branch against main. List only problems you'd block the merge for. For each one, give the file and line, why it's wrong, and how to show it fails.

Before I review this PR, write a short decision log for it: what the change is for, what you tried, what you ruled out and why, and the test output that proves it runs.

Get a rough version working end to end. Then spend most of your time looking at what you made and improving it. Render it, zoom in, and fix whatever looks worst. If it's interactive, play with it like I would. When you think you're done, treat that as your first draft. Have a fresh subagent critique it like a picky expert would, and then take another full pass. At the end, tell me what's still weak or what you couldn't check.

## Quick exercise · Cadence, about 15 min

1. Make a small change in Cadence on a branch, e.g. show "x of y lessons done" on a course card. Run `npm run db:migrate; npm run db:seed; npm run dev` and check it at `http://localhost:5173`.
2. Open a fresh session and review the diff with the "block the merge" prompt above. For each finding, write down whether you'd fix it, call it wrong, or call it intentional.
3. Write a `REVIEW.md` of three lines or fewer for Cadence: what "Important" means here (e.g. progress shown wrong or lost), one thing to always check, one thing to keep quiet about.
4. Run the quiz prompt from Comprehension. Merge only if you pass.

**Agent-off check, 5 min:** Without the agent, find one issue the reviewer missed, or say why each finding is right or wrong. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

### Capstone, stage 6 of 7 · weekly study streak

Review the streak branch and triage every finding. The exercise above is the warm-up; this stage adds to one feature that runs from lesson 2 to lesson 8.

**Rubric, all yes to pass.** Grade it yourself, or give the artifact and this rubric to a fresh Claude session and ask for yes or no with one line of evidence each.

1. A fresh-context reviewer did the first read.
2. Each finding is marked fix, won't fix or wrong, with a reason.
3. It finished within three rounds.
4. Every new package exists, is the intended one, and is pinned.

## Checklist

### Before you start

- [ ] **Write down your risk tiers.** Which changes need no person, one, or two? Protect auth, billing, CI and release paths. Start strict. [a b]
- [ ] **Have a short REVIEW.md on the base branch.** What Important means here, what to always check, what to keep quiet about. [a d]
- [ ] **Pick your reviewer.** One tuned reviewer plus real tests for most work; a second, differently built one for high-stakes code. [b e]
- [ ] **Set a round cap.** After three review rounds, rethink the approach instead of patching again. [a]
- [ ] **Keep the change small.** The unit of review is the unit of comprehension. [k]

### Before you call it done

- [ ] **A fresh-context reviewer has read the diff.** Not the session that wrote it. [a k]
- [ ] **The PR says what it is for.** Purpose, what was tried and ruled out, test output, how to undo it. [a b]
- [ ] **Every finding is answered.** Fixed, or resolved with a reason. [a]
- [ ] **You read the test changes.** Agents rewrite assertions to make tests pass. [b]
- [ ] **You can say what the checks would miss.** If you can't, ask for a real review rather than a quick approval. [a]
- [ ] **You passed the quiz.** An explainer and a quiz on the change, before you merge. [j]
- [ ] **The right number of people approved this commit.** A bot's approval doesn't count, and a new commit needs a new approval. [a]
- [ ] **A repeated comment became a rule.** Only if it showed up on at least two PRs. [d e]
- [ ] **Dependencies real.** Each new package exists, is the one you meant, and is pinned in the lockfile. [wslo]

Before you start

Before you call a change done

## Sources

- **[a]** [How the Claude Code team does code review](../../notes/claude/blog/2026-10-15-solving-code-review-at-anthropic.md), Addy Osmani, Morgan Westlee Lunt, Qing Wang (Anthropic), Oct 2026. ../../notes/X/AddyOsmani/2026-10-26-how-the-claude-code-team-does-code-review.md
- **[b]** [Agentic code review](../../notes/X/AddyOsmani/2026-06-15-agentic-code-review.md), Addy Osmani, Jun 2026
- **[c]** [Agentic code quality](../../notes/X/AddyOsmani/2026-08-12-agentic-code-quality.md), Addy Osmani, Aug 2026
- **[d]** [A practical guide to shipping with Claude Code](../../notes/claude/blog/2026-11-24-the-work-after-you-open-a-pr.md), Addy Osmani (Anthropic), Nov 2026
- **[e]** [How the Claude Code team thinks about verification](../../notes/claude/blog/2026-11-16-how-the-claude-code-team-thinks-about-verification.md), Addy Osmani (Anthropic), Nov 2026
- **[f]** [AI writes the code. So what's left for engineers?](../../notes/youtube/AI Writes the Code. So What's Left for Engineers - Laurie Voss, Arize AI.md), Laurie Voss, Arize AI
- **[g]** [How to ship millions of lines of agent-written code](../../notes/youtube/How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic.md), Jarred Sumner, Anthropic
- **[h]** [All code is slop (except mine)](../../notes/youtube/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md), Lauren Tan
- **[i]** [Making AI worth letting go (English translation)](../../notes/X/Lauren/2026-11-18-lauren-tan-let-ai-work.md), Lauren Tan, compiled by Cab
- **[j]** [A field guide to Claude Fable 5: finding your unknowns](../../notes/claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md), Thariq Shihipar (Anthropic), Jul 2026
- **[k]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[l]** [Cognitive surrender](../../notes/X/AddyOsmani/2026-05-06-cognitive-surrender.md), Addy Osmani, May 2026
- **[m]** [A harness for every task: dynamic workflows](../../notes/claude/blog/2026-06-02-a-harness-for-every-task-dynamic-workflows-in-claude-code.md), Anthropic, Jun 2026
- **[n]** [Getting the most out of Opus 5.5](../../notes/claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md), Anthropic, Sep 2026
- **[o]** [code-review-graph](../github_repositories/coding-like-engineer/code-review-graph.md), tirth8205 (GitHub)
- **[p]** [security-audit-skill](../github_repositories/coding-like-engineer/security-audit-skill.md), Cloudflare (GitHub)
- **[q]** [superpowers](../github_repositories/coding-like-engineer/superpowers.md), Jesse Vincent (GitHub)
- **[r]** [agent-skills](../github_repositories/coding-like-engineer/agent-skills.md), Addy Osmani (GitHub)
- **[s]** [skills](../github_repositories/coding-like-engineer/mattpocock-skills.md), Matt Pocock (GitHub)
- **[t]** [ponytail](../github_repositories/coding-like-engineer/ponytail.md), DietrichGebert (GitHub)
- **[u]** [Lessons from building Claude Code: how we use skills](../../notes/claude/blog/2026-06-03-lessons-from-building-claude-code-how-we-use-skills.md), Anthropic, Jun 2026
- **[lh]** [Rethinking Claude Code best practices (article)](../../notes/claude/blog/2026-12-16-rethinking-claude-code-best-practices.md), Lydia Hallie, Anthropic, Dec 2026
- **[hg]** [Our PRs doubled every 45 days. Here's how code review kept up.](../../notes/claude/blog/2026-12-08-our-prs-doubled-every-45-days.md), Mohamed Hegazy, Anthropic, Dec 2026
- **[wdor]** [State of AI-assisted software development (DORA 2025)](https://dora.dev/dora-report-2025/), Google Cloud DORA. [web]
- **[wslo]** [Slopsquatting: when AI agents hallucinate malicious packages](https://www.trendmicro.com/vinfo/tr/security/news/cybercrime-and-digital-threats/slopsquatting-when-ai-agents-hallucinate-malicious-packages), Trend Micro. [web]
- **[ad]** [How I use Claude Code to build apps](../../notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md), Addy Osmani, Dec 2026
- **[mo]** [Harness, loop and graph: how to build AI agents that actually finish the job](../../notes/X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md), Mori, Dec 2026
- **[op]** [Getting the most out of Opus 5.6](../../notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md), Addy Osmani, Dec 2026

**Gaps worth a note:** how to set up a second, differently built reviewer in practice; a worked incident-eval example with its answer key; how the `receiving-code-review` skill works step by step.

[← Lesson 6: Verification](../06-verification.html) · [Course index](../index.html) · [Lesson 8: Shipping and validation →](../08-shipping-and-validation.html)

Source links open the course notes when this page is opened from the repo.
