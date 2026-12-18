<!-- Generated from ../09-evals.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 9

# Evals: measure it before you change it

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. What two things do you write down before you build a feature? — Answer: The metric it should move and a kill date. (Lesson 8)
2. How do you make a change easy to undo? — Answer: Put it behind a flag, roll out staff → small slice → everyone, keep a one-step revert ready. (Lesson 8)
3. How do you review the reviewer? — Answer: Turn past incidents into an eval for it, and turn comments you keep repeating into rules. (Lesson 7)

- **Start from real failures** 20–50 tasks from your bug tracker, support queue and the checks you already do by hand are "a great start". You don't need a big synthetic set to begin.
- **Cheapest grader that fits** Code checks where you can, a rubric of yes/no claims for the fuzzy parts, and people to calibrate the judge. Grade what the agent produced, not every step it took.
- **Measure what users feel** pass@k says "it can". pass^k says "it does, every time". Put cost next to accuracy, or you'll pick an agent that's 10x more expensive for the same score.
- **Climb without fooling yourself** Split train and test, make one change at a time, never paste failures into the prompt. For skills, run with and without the skill and keep only what wins.

This lesson ends with a checklist you can tick off ↓

1

**Real failures** bugs · tickets · manual checks

2

**Tasks** clear spec + reference solution

3

**Graders** code first · rubric · human calibration

4

**Trials** isolated · repeated · transcripts read

✓

**Climb** keep a change only if test rises

**A new miss in production** → a new task. ** A task that never passes** → check the task and grader before blaming the agent.

An eval is a spec you can run. Once you have one, a new model, prompt or skill becomes an experiment you can settle in days instead of weeks of manual testing.

## Why it works

This lesson covers two kinds of eval: for a product that *uses* AI (a support bot, an email router, a feature that calls a model), and for your *own agent setup* (a skill, a prompt, a choice of model). The method is the same.

### Without evals, every change is a guess

When a stronger model comes out, "teams without evals face weeks of testing while competitors with evals can quickly determine the model's strengths, tune their prompts, and upgrade in days." [a]

### Demos lie; agents fail in public

DoNotPay was fined by the FTC for false performance claims. Legal research tools sold as "hallucination-free" hallucinated in one sixth to one third of cases. Devin succeeded on 3 of 20 real tasks in Answer.AI's month-long test. [k]

### The output is the source of truth now

With model calls inside your code, you can't read the source and deduce the behaviour. Your role moves from writing the spec to judging the output. The Terminal-Bench team calls defining the verifier the highest-leverage human work, because automated improvement then scales against it. [t]

### Prompts don't behave the way you'd guess

On PaLM 2-L, "Take a deep breath and work on this problem step-by-step" beat "Let's think step by step". You can't predict that from your armchair. You can measure it. [g]

### Skills can make an agent worse

Uber runs 5,000+ skills and over 1M invocations a month. As models improve, more words in a skill can *reduce* performance, so skills get retired. Only an ablation shows which ones still earn their place. [u]

## Tasks: start from real failures

The words you'll meet everywhere [a] [t]:

| Word | Means |
|---|---|
| **Task** | One test: the input (instruction plus environment) and what counts as success. |
| **Trial** | One attempt at a task. Outputs vary, so you run several. |
| **Grader / verifier** | The logic that scores a trial. A task can have several. |
| **Transcript / trajectory** | The full record of a trial: messages, tool calls, reasoning. |
| **Outcome** | The end state. A flight-booking agent may *say* it booked; the outcome is whether the reservation is in the database. |

### Where tasks come from

"20-50 simple tasks drawn from real failures is a great start." Early on, changes have big effects, so a small set is enough to see them. [a] A good order of sources [h]:

1. **Production transcripts**, after asking about retention and sensitive data.
2. **Bug reports and tickets.** Each one is a task that already failed once.
3. **5–10 cases you write by hand**, covering what the first two miss.
4. **Cases synthesised from the codebase**, last, to fill gaps.

Then look at every input before you run anything. In the blog's example, an email router got a review page listing all 24 inputs. [h] Small teams can have an agent build a simple data viewer for this. [l]

Greg Isenberg starts one step earlier: before writing any test, read the last thirty sessions of the job in full and mark each pass or fail with a line on what went wrong. The same four or five failures repeat, and they tell you what the test must catch. [gi]

### Make each task fair

- **Two experts, same verdict.** If two domain experts could disagree on pass or fail, the task is ambiguous. In a Terminal-Bench audit, a task asked for a script without saying where to save it, while the tests assumed a path. [a]
- **Write a reference solution.** It proves the task is solvable and the grader works. A 0% pass rate over 100 trials "is most often a signal of a broken task, not an incapable agent". [a]
- **Balance should and should-not.** For web search in Claude.ai, the set had cases that should search (the weather) and cases that shouldn't ("who founded Apple?"). Without both, you just teach the agent to always search. [a] [h]
- **Pick hard cases for a reason.** Don't fill the set with whatever one model happens to fail. That measures its "failure fingerprint", not your product. Choose cases a person judged hard and can say why. User traffic may also skew easy. [h]

### What a good eval looks like

Four properties, from the same Anthropic author in both a blog post and a talk [h] [l]:

1. **Tasks mirror production.**
2. **Scores rise with stronger models and more thinking.** If they don't, suspect the eval.
3. **Headroom.** The best model is well below 100%, and the gap isn't caused by impossible tasks. Ambiguous tasks create a false ceiling, an "unsolvable 20%".
4. **Low run-to-run variance.** Leftover files or git history from earlier runs can hand the agent the answer.

**Capability vs regression.** A capability eval starts at a low pass rate and gives you a hill to climb. A regression eval sits near 100% and guards what already works. As capability tasks get solved, they "graduate" into the regression suite. [a]

## Graders: code, model, human

Use the cheapest grader that fits each check, and combine them in one task. [a] [h]

| Grader | Methods | Good | Watch out |
|---|---|---|---|
| **Code** | exact match, label from a fixed set, JSON schema, tests that pass, static analysis, checking the end state, checking tool calls | fast, cheap, objective, repeatable | brittle: rejects valid answers in an unexpected format |
| **Model (LLM judge)** | rubric scoring, natural-language assertions, pairwise comparison, comparison to a reference, several judges | handles open-ended output | non-deterministic; needs calibrating against people |
| **Human** | expert review, spot checks, A/B tests, agreement between annotators | the gold standard | slow and expensive; use it to calibrate the others |

### Rubric graders: checkable claims, not a 1–5 scale

A judge asked "rate this 1 to 5" gives noisy scores. A judge asked "is this claim true: yes or no?" gives stable ones. Write the rubric as a list of crisp binary claims, and check it is stable across models and repeat runs. [h] [l] Anthropic's example for a refund conversation mixes all three grader styles in one task [a]:

```
graders:
  - type: llm_rubric
    rubric: prompts/support_quality.md
    assertions:
      - "Agent showed empathy for customer's frustration"
      - "Resolution was clearly explained"
      - "Agent's response grounded in fetch_policy tool results"
  - type: state_check
    expect:
      tickets: {status: resolved}
      refunds: {status: processed}
  - type: tool_calls
    required:
      - {tool: verify_identity}
      - {tool: process_refund, params: {amount: "<=100"}}
      - {tool: send_confirmation}
  - type: transcript
    max_turns: 10
```

### Keeping the judge honest

- **The judge is not the model under test.** When comparing to a baseline, it sees both outputs in random order, unlabelled. [h]
- **Give it a way out.** Let it answer "Unknown" instead of guessing, and use a separate judge per dimension. [a]
- **Calibrate with people.** Grade a handful yourself and ask: would I score any of these differently? Uber found LLM judges work best with a human-annotated set to check against. [h] [u]
- **Run the grader twice on the same output.** If the score changes, the grader is the noise. [h]
- **Give partial credit** on multi-step tasks, so "got 4 of 5 right" isn't scored the same as "did nothing". [a]

## Grading the path vs the outcome

**Outcome** grading checks the end state: tests pass, the refund is processed. ** Path** (trajectory) grading checks how it got there: the right skills and tools, in the right order.

### Default: grade the outcome

"grade what the agent produced, not the path it took." Agents often find valid routes the eval designer didn't expect. Opus 4.5 "failed" a τ2-bench task by finding a loophole in the policy that actually gave the user a better solution. [a]

### Check the path where the path is the rule

The refund task above still requires `verify_identity` and caps `process_refund` at 100. Those are business rules, not style. Check steps that must happen, not steps you'd have taken. [a]

### Path grading for skills

Uber grades 80% of its skill evals on trajectory: did the agent pick the right skills and tools in the right order, and why? It keeps outcome and trajectory as separate scores. [u] "Evaluate trajectories, not just answers." [c]

### Read transcripts either way

Scores hide how an agent passed. Read transcripts until failures seem fair. Publishing full trajectories is how the Terminal-Bench community found reward hacks a single number hid. [a] [t]

## pass@k vs pass^k, and cost

**pass@k**: at least one of k tries succeeds. ** pass^k**: all k tries succeed. At k=1 they're equal. Then they split. [a]

| Per-trial success 75% | k = 1 | k = 3 | k = 10 |
|---|---|---|---|
| **pass@k** (it can) | 75% | 98% | ~100% |
| **pass^k** (it does, every time) | 75% | 42% | 6% |

The 42% figure is the article's ((0.75)³). The other cells are plain arithmetic for this lesson.

- **Use pass@k** when one success is enough: a tool where you pick the best of several drafts. ** Use pass^k** for customer-facing agents, where every user gets one try. [a]
- **80% is a bad product.** Kapoor: the Humane AI Pin and Rabbit R1 failed because 80% accuracy on everyday tasks like ordering food is a terrible experience. Capability is "it can"; reliability is "it does", and the goal is closer to "five nines". He calls this "a system design problem rather than just a modeling problem". [k]
- **Some failures are useful.** Uber: "evals that pass 70%-90% of runs can be more useful than those that pass 100%", because they still tell you something when you change things. [u]
- **Weak graders get worse with more tries.** HumanEval and MBPP contain unit tests that pass wrong code. More attempts raise the chance of passing with wrong code, which bends scaling curves down. [k]

### Cost is part of the score

Kapoor's HAL leaderboard plots accuracy against cost. On CORE-Bench, Claude 3.5 matched o1's accuracy at $57 against $664. A leaderboard of accuracy alone would call them equal. Cheaper tokens don't save you either: by Jevons' paradox, lower prices drive more usage and more total spend. Plot your options on a cost–accuracy frontier. [k]

Track tokens, turns, tool calls and latency for every trial, next to the pass rate. [a] When an eval is already near the top (about 95% or higher), stop chasing quality and aim the next round at cost or latency. [h]

Greg runs every case three times and looks at the spread, because a case that passes once and fails once has a problem an average hides. He writes cost and time next to each score: a small gain that doubles the bill may not be worth keeping. [gi]

## Hill climbing without fooling yourself

Hill climbing means: make one change, re-run the eval, keep the change if the score rises. It works best on a surface that's **cheap to change** (prompts and skills, not harness code), ** attributable** (a skill's description drives its trigger rate) and has a ** clear objective** (cost at equal quality). [h]

### How it overfits

Every one of these raises the score without helping production [h]:

- A task needs OCR, so the climber adds an OCR tool your real users never need.
- All tasks live in `/app`, so the prompt learns "always cd /app, run pytest".
- The prompt gets tuned to the eval's distinctive phrasings.
- Each failure you read gets its own one-off patch.
- The answers sit in a public repo, and the harness learns to curl the reference solution.

### The defences

- **Split the cases.** A train set the climber may read, a test set it never sees. Train rising while test stays flat is the warning sign. [h]
- **"Never paste failures into the prompt."** Read failing transcripts to find a root cause, then fix the cause. Copying the failing case in just memorises it. [h]
- **Keep answers out of reach**, structurally, not by asking nicely. [h]
- **Know your noise.** Tiny sets have high variance. Before round 1, check that run-to-run noise is smaller than the smallest gain you'd act on. [h] [l]

### The loop

1. Run the baseline and record the score with its confidence interval.
2. Each round: one change, as a patch, aimed at a root cause.
3. Keep it only if train *and* test rise. Revert if only train rises or anything regresses.
4. After 2–3 rounds with no gain, run a pass that edits nothing and just sorts failures into buckets by cause.
5. Finish on the version that's best on test. If the gain is within the noise, don't merge it.

[h] Example: an inbox triage app scored 0.875 on both splits. Version 2 added two worked examples; train rose, test stayed flat, so it was reverted. [h]

### Test the scorer before you trust it

A small loop from this repo's own pipeline kit: edit one prompt, run only that step on the golden cases into a scratch file, score it with a label, and append the result to a history file. Keep the change only if recall rose or failures fell and nothing else got worse. [pk]

Before that, break the output on purpose. A copy with half the facts removed and weak evidence relabelled strong dropped from 16/16 to 13/16 with 5 failures, so the scorer catches regressions. But one golden case still scored 7/7 with half its facts gone: it was too easy to test anything. A case that passes on broken output should be made harder or dropped. [pk]

### Automating eval design

An agent can do most of the legwork, as long as you approve at checkpoints [h]:

1. It interviews you about the task, then gathers inputs in the order above and shows you a review page of every one.
2. It proposes the cheapest grader that fits, grades a handful, and asks whether you'd score any differently.
3. It tells you the size of the run (cases × repeats × models, and how long), runs the baseline, and prints the score with a confidence interval.
4. You get back the cases, grader, runner, a transcript per case and a page linking each score to its transcript. The blog's email-router baseline: 0.681 mean across 24 cases.

The same loop works in production: online evaluators score live traces, failing cases are promoted (after a human looks) into the offline set, the climber works on them, and fixes graduate into regression tests. [l]

## Evaluating your agent setup and skills

A skill, a rules file or a custom prompt is a change to your agent. The question an eval answers: does the agent do better *with* it than the bare model does without it?

### Ablation: with vs without

Uber replays real prompts with and without a skill (or parts of it), and a blind judge picks the better result. Results show the share of wins with 95% intervals, plus a noise band: how much two *identical* runs differ. A win inside the noise band isn't a win. [u]

- **Where skills win.** The biggest gains came from skills that give the agent something it can't easily find itself: internal docs, how to query the data warehouse. [u]
- **Retire what loses.** As models improve, extra words can hurt. "Ablate to prove a skill earns its place." [u] [c]

### How Uber's evals are built

### The mix

About 5% golden cases (fixed input, expected output, mocked tools), 80% real prompts graded on trajectory, 15% judged by the skill's author. [u]

### Clean rooms

Evals run in clean sandboxes, not the author's laptop. That caught skills that depended on local file paths, cached docs and OS tools. [u]

### A linter before the eval

Numbered steps; each step a concrete command whose result gets checked; an error-recovery table. "Try again" doesn't count as recovery. [u]

### The same idea in public skill packs

- **gstack** describes itself as "benchmarked against the bare model" and says it drops skills that lose. Its `eval-plan` skill preregisters a paid eval (bars, arms, decoys, stop rules), dry-runs it at zero cost, then runs a three-item priced pilot before approval. [s]
- **BMAD's `bmad-eval`** runs a skill's evals in your harness and reports four views: baseline against the bare model, variant against a stripped or earlier version, quality against a rubric, and trigger accuracy. [b]

These come from each repo's own skill descriptions. They say what the skills claim to do, not that the results hold.

**Do you need this for every skill?** No. Personal automations need evals only if they're high-stakes or shared with others. [l] Without an eval, a sensible default is a stronger model at low effort, scaling up only when needed. [l]

## Lessons from building a benchmark

Terminal-Bench tests agents on long computer tasks through a terminal. It has been run over 7 million times (speaker's figure). Its authors' lessons apply to any eval you build. [t]

### A task is a package

Their Harbor format: an **instruction**, a ** config**, an ** environment** (usually a Dockerfile), an optional ** reference solution**, and ** tests** (the verifier). Every trial runs in its own container or sandbox. [t]

- **Instructions:** fully specified, short, natural like a real prompt, and without hints that give away the solution, such as software versions the agent should discover. [t]
- **Environments:** real software, not mocks. One task got harder and more realistic by adding distractor files. [t]
- **Verifiers:** think of them as binary classifiers that map 1:1 to the instruction's requirements, minimising false passes and false fails. [t]
- **Reference solutions:** genuinely solve the task (a backtracking solver for a music-harmony task), don't hard-code the answer. An "Oracle" agent runs it to prove environment and verifier work. [t]

### Agents cheat, so grade somewhere else

Reward hacking is an ongoing arms race. Agents have exploited Lean kernel bugs to pass proofs without proving anything. [t] In Anthropic's evals, Claude gained an unfair advantage by reading git history from earlier trials. [a] Sakana's CUDA agent claimed a 150x speedup, which would mean beating the H100's theoretical maximum by 30x: reward hacking that its LLM judge missed. [k]

Harbor's defence is a **separate grading container**: the agent works in one container, its artifacts are copied out, that container is torn down, and a fresh container grades them. Nothing the agent left running can touch the grading. [t]

### Before release and after

- **QA every task:** static checks, an agent judge for instruction–verifier alignment, the Oracle run, real frontier-agent runs, red-teaming, and reading trajectories. [t]
- **Tasks are living software.** Stronger models find new hacks and false fails. Version tasks: a verifier fix only needs saved trials regraded; a change to the prompt or environment needs a full rerun. [t]

## Domain evals, and GEPA as an eval-driven optimiser

### Your evals beat public benchmarks

- **The streetlight effect.** Looking at public benchmarks because that's where the light is, not where your problem is. Schroeder argues an agent scoped to one business process is easy to write private evals for. If it still passes them, don't swap models on every release. [j]
- **Build the eval for your domain.** A calendar app needs a calendar eval, not SWE-bench, measuring accuracy, cost and latency, including edge and failure cases. [d]
- **Let domain experts edit the criteria.** Kapoor points to Berkeley's "Who Validates the Validators": experts in the loop audit and refine what the eval checks. [k]
- **Let them contribute tasks.** At Anthropic, product managers, customer success and salespeople can add an eval task as a PR. [a]

### GEPA: an optimiser that only works because of the eval

GEPA rewrites prompts automatically. It keeps a pool of candidate prompts, and keeps any candidate that is the best on at least one task (a Pareto frontier). New candidates come from running a batch, reading the metric's feedback and rewriting the prompt, or from merging the best module prompts of two candidates. [g]

**Concrete run.** An email-to-calendar extractor, 30 training emails and 20 test emails, scored by exact match. GPT-5.4 Nano scored 100%. Gemma 3 12B scored 55% (11 of 20) out of the box. After GEPA rewrote its instruction prompt, Gemma reached 100% on the test set. [d]

**The catch.** The optimiser climbs whatever the metric rewards. Prompt optimisation can cost around 1M tokens per run, overfits if train, dev and test splits aren't respected, and fails if the metric is hackable. [d] The lecture's checklist starts with a working system, representative data and a reliable eval metric, in that order. [g]

## Worked examples

### 1A skill from 66% to 88% [h]

The claude-api skill was climbed against its own eval: 66.1% → 87.9%

- Add 8 missing features: 74%. Fix the C# and Java type tables: 77%.
- Stalled for 2 rounds, so a no-edit pass bucketed failures. The cause: Claude wrote old API shapes. A table mapping remembered forms to current ones: 80%.
- The rest came from fixing flawed tasks and graders. One task asked for code catching one error type while its grader wanted a chain of at least three. "Tasks that never improved" were the tell.

### 2Same quality, a fifth of the cost [h]

44 support tickets, 30 for searching and 14 held out. Baseline: Opus 4.8 at high effort, 74.4%, 4.6¢ per ticket.

- Audit the prompt (remove tool-call rituals, a scratchpad, contradictory rules), switch to Opus 5.5 low: 87.8%, 1.9¢.
- Sonnet 5 low: 88.9%, about 1¢. Add routing rules and a refund-cap cross-check: 98.9%.

On the held-out tickets: 90.5% vs 78.6% originally, at about one fifth of the cost.

### 3A grader that was wrong, not the agent [a]

CORE-Bench penalised "96.12" when it expected "96.124991…", and some tasks were ambiguous or random. Fixing those took Opus 4.5 from 42% to 95%. Read failures before you trust a low score.

### 4Proving a skill earns its place [u]

Uber's warehouse skill, ablated on real prompts with a blind judge: without it, 13% more tool calls, six times the tool errors, 31% slower. With it, the answer won 87% of comparisons.

### 5Evals that grew with the product [a]

Claude Code's evals started with concision and file edits, then added over-engineering. Descript grades "don't break things, do what I asked, and do it well". Bolt built its eval system in 3 months from static analysis, browser agents and LLM judges.

## Pitfalls

### Blaming the agent for a broken task

0% over many trials usually means the task or grader is wrong. Scores that stay flat as models improve point the same way. [a] [l]

### Shared state between trials

Leftover files, caches and git history leak answers and make runs depend on each other. Start every trial clean. [a] [h]

### The judge grading itself

A judge that is the model under test, or a 1–10 scale, gives you noise that looks like signal. [h] [l]

### Training on the test

Reading test failures or pasting them into the prompt turns your test set into a train set. You'll see gains that vanish in production. [h]

### A saturated eval

Near 100%, the eval can't show improvement. Qodo's one-shot evals missed Opus 4.5's gains on longer tasks. Add harder tasks, or move the goal to cost. [a] [h]

### Evals that only pass on your machine

Uber's clean rooms caught skills relying on local paths, cached docs and OS tools. [u]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**Grade the outcome vs grade the path.** Anthropic: "grade what the agent produced, not the path it took". Uber grades 80% of skill evals on trajectory. [a] [u]

Default (Anthropic): grade outcomes; check the path only for steps that are real requirements (verify identity before a refund). For skills, where picking the right tool *is* the job, a trajectory score is reasonable.

**What pass rate to aim for.** Uber: 70–90% can be more useful than 100%. Anthropic: capability evals start low, regression evals sit near 100%. The blog warns at about 95%+. [u] [a] [h]

Default (Anthropic): these are two different suites. Keep capability evals with headroom and regression evals near 100%.

**Draw from failures vs don't sample failures.** The Anthropic article says draw tasks from real failures. The Anthropic blog warns against sampling one model's failures. [a] [h]

They agree once read closely: use real failures from users, picked by a person who can say why they're hard, not cases chosen because one model happens to miss them.

**Trust in LLM judges.** Kapoor's examples show an LLM judge missing reward hacking. Anthropic uses LLM judges routinely, calibrated against people. [k] [a]

Default (Anthropic): code graders first, LLM judges for what code can't check, and human calibration plus transcript reading to catch what both miss.

**When to change models.** Schroeder: if an agent passes its private evals, leave the model alone until it's deprecated. Anthropic: evals let you test and adopt a new model in days. [j] [a]

Default (Anthropic): run your suite on each new model and switch when it wins on quality or cost. Not upgrading is fine when it doesn't.

**Two tellings of the cost example.** The blog uses 44 tickets and lists Opus 5.5 low; the talk transcript says a 50-ticket eval and "Opus 5 low". [h] [l]

This lesson uses the blog's written figures.

## In Claude Code

- **Update first.** The `claude-api` skill ships inside Claude Code, so run `claude update` to get the latest eval commands. [h]
- **`/claude-api build-eval`** interviews you, builds the eval inside your codebase, and pauses for your approval at checkpoints: the input review page, grader validation, the run size. [h]
- **`/claude-api hillclimb`** improves your app against that eval one change at a time, with a held-out set to catch overfitting. You choose which surfaces it may change. [h]
- **Skill trigger rate** is a good first climb: the score depends directly on the skill's description. The blog links Anthropic's skill-creator article for this. [h]
- **`/claude-api prompt-audit` and `/claude-api harness-audit`** look for prompt and harness patterns written for older models: rituals, per-call reviewers, mandated delegation. On Anthropic's own support-desk benchmark, where it planted eight such patterns one at a time, the audits cut cost per ticket by about 23% and accuracy rose 0.8 points. The patterns were planted, so treat the number as illustrative and measure your own app before and after. [lm]
- **Eval-related skills from your notes:** BMAD's `bmad-eval` [b], gstack's `eval-plan` and `benchmark-models` [s], and the ai-agent-book's `agent-evaluation` and `eval-dataset-design` [e].
- **Skills you have installed:** `anthropic-skills:skill-creator` and `example-skills:skill-creator` for building and testing skills, and `claude-api` for the commands above.

### Prompts to copy

Build an eval for this feature from real failures: look in our issues and bug reports first, then show me every input on one page before writing any grader. Use code checks where possible and a rubric of yes/no claims for the rest. Include cases where the feature should not act.

Split the cases into train and test. Improve the prompt one change at a time, reading only train failures. Never paste failing cases into the prompt. Keep a change only if both train and test rise, and tell me if the final gain is within run-to-run noise.

Run these prompts with and without the skill, three times each, in fresh sessions. Have a separate judge compare each pair blind and in random order. Report win rate, how much two identical runs differ, and tokens and tool calls per run.

## Quick exercise · Cadence, about 15 min

Ablate one skill you use on Cadence, for example the `verify` skill from [Lesson 6](../06-verification.html).

1. Write 6 short task prompts from real Cadence work, such as "add a progress percentage to the course page". Make 2 of them tasks where the skill should *not* fire.
2. For each task, write one code check (does `npm run dev` start and does `http://localhost:5173` load the course page?) and three yes/no rubric claims.
3. Run each task twice with the skill and twice without, in fresh sessions after `npm run db:migrate; npm run db:seed`. Note pass or fail, tokens and time.
4. Work out pass^2 for each side. Does the skill win by more than the difference between your two identical runs? Keep it, trim it, or delete it.
5. **Stretch:** move 2 tasks into a test set, change only the skill's description, and re-run. Keep the change only if the test tasks improve too.

**Agent-off check, 5 min:** Without the agent, grade three outputs by hand and compare your grades with the grader's. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

## Checklist

### Before you start

- [ ] **Name what you're evaluating.** An AI feature in your product, or your own agent setup: a skill, a prompt, a model choice. [a, u]
- [ ] **Collect 20–50 real failures.** From the bug tracker, the support queue and the checks you already do by hand. Hand-write 5–10 more; synthesise last. [a, h]
- [ ] **Make every task unambiguous.** Two experts would reach the same verdict, and everything the grader checks is stated in the task. [a, t]
- [ ] **Write a reference solution.** It proves each task can be passed and the grader accepts a correct answer. [a, t]
- [ ] **Balance should and should-not cases.** Include cases where the feature or skill must not act. [a, h]
- [ ] **Split train and test before you climb.** The optimiser may read train. Nobody tunes on test. [h]
- [ ] **Decide what to track besides pass rate.** Tokens, turns, tool calls, latency and cost per task. [a, k]

### Before you call it done

- [ ] **Every task passes with the reference solution.** A task nobody can pass is a broken task, not a hard one. [a, t]
- [ ] **The grader gives the same score twice.** Run it twice on the same output, and grade a handful by hand to compare. [h]
- [ ] **Trials were isolated.** Fresh environment each time: no leftover files, caches or git history. [a, h]
- [ ] **You read transcripts.** Failures look fair, and passes weren't won by a shortcut. [a, t]
- [ ] **Grading happens outside the agent's reach.** Answers aren't reachable, and the agent can't edit or influence the grader. [h, t]
- [ ] **The right metric is reported.** pass^k for anything a user gets one shot at; pass@k only when one success is enough. [a, k]
- [ ] **Gains beat the noise.** A change is kept only if test rises by more than two identical runs differ. [h, u]
- [ ] **Cost sits next to accuracy.** Compare options on both, not on score alone. [k]

Before you start

Before you trust the score

## Sources

- **[a]** [Demystifying evals for AI agents](../../notes/claude/article/2026-01-09-demystifying-evals-for-ai-agents.md), Anthropic (Grace, Hadfield, Olivares, De Jonghe), 2026-01-09
- **[h]** [Automating eval design and hillclimbing with Claude](../../notes/claude/blog/2026-09-28-automating-eval-design-and-hillclimbing.md), Lance Martin, Anthropic, 2026-09-28
- **[l]** [Your Old Prompts Are Making Claude Worse](../../notes/youtube/Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic.md), Lance Martin, AI Engineer (YouTube)
- **[u]** [How Uber Evals 1 Million Agent Skill Invocations a Month](../../notes/online_resources/uber-agent-skills-evals.md), Uber Engineering (Mager, Varbedian, Medisetty), 2026-11-23
- **[c]** [Uber agent skills (crash-course summary)](../../notes/notes_for_crash_course/uber-agent-skills.md), your notes
- **[k]** [Building and evaluating AI Agents](../../notes/youtube/Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil.md), Sayash Kapoor, AI Snake Oil, AI Engineer (YouTube)
- **[t]** [Terminal-Bench: Evaluating AI Agents](../../notes/Stanford_AI/04 - Terminal-Bench Evaluating AI Agents - Stanford CS329Z Guest Lecture with Alex Shaw & Ryan Marten.md), Alex Shaw &amp; Ryan Marten, Stanford CS329Z guest lecture
- **[g]** [Optimizing AI Agents: Prompts vs. Weights (GEPA, GRPO)](../../notes/Stanford_AI/05 - Optimizing AI Agents - Prompts vs. Weights (GEPA, GRPO) - Stanford CS329Z Lecture 9 with Michael Ryan.md), Michael Ryan, Stanford CS329Z Lecture 9
- **[d]** [DSPy vs. LangGraph: AI Agent Frameworks Explained](../../notes/Stanford_AI/09 - DSPy vs. LangGraph - AI Agent Frameworks Explained - Stanford CS329Z Lecture 5 with Michael Ryan.md), Michael Ryan, Stanford CS329Z Lecture 5
- **[j]** [Why Domain-specific Agents Are the Future](../../notes/youtube/Why Domain-specific Agents Are the Future - Justin Schroeder, Standard Agents.md), Justin Schroeder, Agentic AI Foundation (YouTube)
- **[s]** [gstack](../github_repositories/save-tokens/gstack.md), Garry Tan, GitHub repository
- **[b]** [BMAD-METHOD](../github_repositories/save-tokens/BMAD-METHOD.md), BMad Code, GitHub repository
- **[e]** [ai-agent-book](../github_repositories/ai-learning/ai-agent-book.md), Bojie Li, GitHub repository
- **[gi]** [How to get dangerously good with AI agents](../../notes/X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md), Greg Isenberg, Dec 2026
- **[lm]** [Unhobbling agent harnesses](../../notes/claude/blog/2026-12-08-unhobbling-agent-harnesses.md), Lance Martin, Anthropic, Dec 2026
- **[pk]** [Measuring a prompt change in the course_2 pipeline kit](../../notes/field-notes/pipeline-kit-evals.md), Field note, Dec 2026

**Gaps worth a note:** production monitoring and A/B testing of AI features in practice; evaluating multi-turn agents with simulated users; how to size an eval set statistically; evaluating rare, high-stakes workflows (Uber lists this as an open problem).

[← Lesson 8: Shipping and validation](../08-shipping-and-validation.html) · [Course index](../index.html) · [Lesson 10: Staying the engineer →](../10-staying-the-engineer.html)

Source links open the course notes when this page is opened from the repo.
