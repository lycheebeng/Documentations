<!-- Generated from ../10-staying-the-engineer.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 10

# Staying the engineer

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. pass@k vs pass^k? — Answer: pass@k: at least one of k tries works ("it can"). pass^k: all k work ("it does, every time"). (Lesson 9)
2. Where does a first eval set come from? — Answer: 20–50 real failures from your bug tracker, support queue and manual checks. (Lesson 9)
3. A feature missed its metric by the kill date. What happens? — Answer: You kill it. (Lesson 8)

- **Posture beats tool** In Anthropic's trial, people learning with AI scored 50% vs 67% without it. Inside the AI group, those who asked conceptual questions scored above 65%, and those who copy-pasted scored under 40%.
- **Expect before you ask** Write down what you think the answer is before the agent gives you one. A mismatch is the moment you actually think.
- **Delegate the work, not the judgment** You can hand off the work and much of the checking. You can't hand off the accountability. Merge only what you can explain.
- **Protect the human** 52% of surveyed developers prompt past their stop time. Fewer parallel agents, real stop times and some no-agent practice keep you sharp.

This lesson ends with a checklist you can tick off ↓

1

**Expect** write your hypothesis first

2

**Delegate** the task, in your own words

3

**Evidence** what did the check prove, and miss?

4

**Explain it back** decisions, assumptions, quiz

✓

**Own it** you'd sign it and get paged for it

**Can't explain it?** Don't merge. Ask for the why, re-derive the hard part yourself, and add one line to your wrong-log.

Lessons 2–9 teach you to get good work out of agents. This lesson is about keeping the skills you need to judge that work.

## Why it matters

### How you use the tool decides what you learn

In Anthropic's randomized trial, engineers learned a new Python library with or without AI. Both groups finished at the same speed. The AI group scored 50% on the follow-up quiz and the manual group 67%, and the gap was widest on debugging. "The tool didn't determine the outcome. The posture did." [l]

### Confidence gets borrowed

In Shaw and Nave's Wharton experiments (1,372 participants), people accepted the AI's wrong answer 73% of the time on trials where it was wrong. Their confidence went *up*, even though half the answers were deliberately incorrect. [s]

### Supervising needs the skills that fade

Anthropic's own report warns that "supervising Claude requires the very coding skills that may atrophy from AI overuse." This is the paradox of supervision. [c] [j]

### Agents took the reps

Juniors used to learn by doing small, well-specified tickets that seniors reviewed. Agents now do that work. Indeed data in the note shows junior titles down 34% against 19% for senior titles. [j] [v]

### Polish is no longer a signal

As models improve, fewer outputs have obvious errors. Most look well-written and mostly correct, so they "won't demand a second look". You have to give them one on purpose. [c]

### The bottleneck moved to you

Voss cites data showing agents write 741% more code, while teams ship only 30% faster. Human review accuracy drops past about 450 lines an hour. What you can understand sets the pace. [v]

## Cognitive surrender and comprehension debt

Addy describes three ways to use an agent [c]:

| Mode | What it means | Fine when |
|---|---|---|
| **Offloading** | The agent does work you could check and would understand. | Boilerplate, throwaway CI scripts. [l] |
| **Deferral** | You go with its answer on a decision that's low-stakes. | Picking one of three similar hotels for a recording session. [c] |
| **Surrender** | Its answer replaces your thinking, and you can't explain the result. | Never for money, careers, or what you ship. |

The drift is gradual. First you read the output carefully, then you skim it, then you only scan the outline, and one day you can't explain a line. "When you can't explain the answer to a question, even by way of your agent, you've ceded ownership." [c]

### Where it shows up

- **Reading the diff.** A 600-line PR. The names look reasonable and the tests are green, so you approve. Somewhere in the middle, the order of steps inside a transaction changed. "You didn't review the code. You ratified it." [s]
- **Debugging.** You paste a stack trace, the fix works, and you move on. Two weeks later a related symptom comes back. You never understood the bug, so all the fix did was remove the visible symptom. [s]
- **Design calls.** Queue or direct call? The agent picks one with a confident paragraph. You never reasoned about throughput, failure modes or replay. [s]
- **Invented numbers.** "We use a debounce of 300ms here to avoid jank" sounds like institutional knowledge, even if the model made the number up. [s]

### Two debts

"Cognitive surrender is how you take on cognitive debt. Comprehension debt is the bill." [s] MIT's "Your Brain on ChatGPT" study found that 83% of LLM users couldn't quote a line from the essay they had just written. [l]

> "The key issue is calibration: knowing when AI is helping you think and when it is quietly doing the thinking for you." Steven Shaw, quoted by Addy [s]

### Structural fixes

- **Small PRs.** "The unit of review is the unit of comprehension." You can read a 50-line change. You can't really read a 600-line one. Google's ~100-line norm helps. [s]
- **Verification as the exit criterion**, and anti-rationalization tables. For example, the excuse "This task is too simple to need a spec" gets the answer "Acceptance criteria still apply". See [Lesson 6](../06-verification.html). [s]
- **Conceptual questions, not just generation**, when you're learning something. [s] [l]

## Learning, taste and judgment

### Don't outsource the learning

Delegating is fine until one of these happens: something breaks, the agent is confidently wrong, the foundation changes, your problem is unusual, or the market shifts. Then you need the understanding you skipped. [l]

### 1Hypothesis first

Write 2–3 sentences on how you think it works, or where the bug is, before you ask. [l]

### 2Explanation before code

Ask it to "explain how this works, what the alternatives are, and what the tradeoffs are" before it writes anything. [l]

### 3Learning modes

Socratic modes that stop and ask you to write the code feel slower. "That's the point." [l]

### 4Re-derive and teach back

Rebuild the key part by hand. Ask the agent to teach you what it just did. Review its output the way you'd review a junior's PR. [l]

A question to end the day with: "did I learn anything today, or did I just close issues?" Addy would rather "ship 80% of what I could have and learn 100% of what I needed to, than the reverse." [l]

### Earning judgment without the old reps

Hanselman's example: an agent puts a `sleep()` over a race condition. A senior spots it and teaches you why it's wrong. A junior who skips review ships it, the race crashes the site, and they do it again. [j] Addy's seven practices [j]:

1. **Read far more code than you generate.**
2. **Keep a wrong log.** "Every mistake an agent makes gets one sentence. After thirty days you get a sense of patterns."
3. **Do a few things the hard way**, such as writing a parser or a small CRM yourself.
4. **Go deep on one system** end to end.
5. **Specify and verify separately.**
6. **Build an eval** with a rubric and run it on fifty AI-written PRs ([Lesson 9](../09-evals.html)).
7. **Calibrate autonomy per task**, not once for everything.

### Taste vs judgment

> "Taste is recognizing quality and greatness in the absence of all the evidence. Judgment is committing to it in the presence of some risk." [t]

Taste can be borrowed, and you have to assume agents will develop it. Judgment can't be copied, "because it isn't a capability. It's a liability": it means attaching your name to the consequences. In 2012 Apple's own Maps had good taste (crisp vector rendering, nice type). It also had bridges melting into rivers, Berlin searches landing in Antarctica, and an Australian town misplaced 70km into the desert. Tim Cook signed a first-person apology. "The signature was what cost something." [t]

"Your taste compounds through exposure and judgment compounds through the consequences." To practise, ask why one version is better than another, compare versions side by side, and write down your expectation so you can check the outcome later. [t]

Greg Isenberg writes taste down in a `taste.md`: five examples you love and five you hate, each with one line on why, plus always, never and the bar. It grows by rejection: each time you turn something down, add a sentence on why. Agents read it before they start, and a reviewer agent can judge work against it. [gi]

## Thinking habits when agents do the work

Questions to ask yourself, from Addy's critical-thinking piece [c]:

- **Did I form a view first?** If you didn't, ask the agent for a blind-spot pass on your own view, not for the answer.
- **Is it helping me think, or am I offloading?**
- **What would have to be true for this to be wrong?** Ask for the counter-argument, from more than one model if it matters.
- **Would I bet on this in front of the person who has to maintain it?** "This is the bar for answerability."
- **What am I no longer practising?**

### Verification surrender

A green check is easy to surrender to. "When a check goes green, ask what it proved. Then ask what it didn't." Define "verified" before you start. "If you can't say what the checks would miss, ask for a real review rather than a quick approval." For a summary of many documents, spot-check a couple of the sources yourself. [c]

### Explain it back, then quiz yourself

A summary that says everything went well won't show you the risky parts. Ask the agent to list the decisions and assumptions it made. Then pick a few lines at random and ask yourself what each one does. One habit for long sessions: have the agent write a report on the change with a quiz at the bottom. "I only merge after I pass the quiz perfectly." [c]

### Intent debt: your prompt shows your understanding

"Your prompt is a reflection of your understanding of the problem." Write the brief in your own words, including who it's for, what's out of scope and what "done" means. If two rounds of corrections fail, don't send a third. Rewrite the prompt. [c] [m]

### Ask what it was missing

When you have to step in, Addy asks "What was Claude missing?" and supplies that next time, so fewer sessions need you at all. When a bug gets past you, ask which check should have caught it and have Claude add that check along with the fix. A prompt you keep sending becomes a scheduled task: "/schedule every night, ride Shred The Halls with every rider in every mode. If anyone gets stuck or a high score doesn't save, open a PR with a repro and a fix. Otherwise stop." If you wake up to a PR you wouldn't merge, add what was missing to that prompt. [ad]

### Prompts to copy

Before writing any code: explain how this works, what the alternatives are, and what the tradeoffs are. I'll tell you which approach to take.

List every decision and assumption you made in this change, including defaults and numbers you picked. Then give me a five-question quiz on the change. Don't give me the answers until I reply.

Here is my view and my reasoning. Don't give me your answer yet. Tell me what would have to be true for my view to be wrong, and what I haven't checked.

## You became a manager of agents

"The job is becoming less about writing the code and more about being the reason good code gets written." Addy's ten habits [m]:

| Habit | In practice |
|---|---|
| **Give it a way to check its work** | A command or test with a definite pass/fail ([Lesson 6](../06-verification.html)). |
| **Set clear context** | Tell it what it can't learn from the repo: the goal and why it matters, constraints, what's out of scope, and how to tell it succeeded. See the prompt below. |
| **Make corrections compound** | If you correct the same thing twice, write it into the project's rules or a shared skill. Check later whether newer models still need it. |
| **Let it decide; enforce only what can't bend** | Hard enforcement (hooks, deny rules) only for what must always or never happen. Andy Grove's "task-relevant maturity": supervise according to its record on *this* kind of task. |
| **Plan before it builds** | Agree a plan and read it for hidden assumptions ([Lesson 3](../03-planning.html)). |
| **Steer early, reset fast** | Watch the first minute. After two failed corrections, start a fresh session with a better prompt. |
| **Delegate the task, never the judgment** | You decide product calls, security boundaries and what ships. "Treat every diff like you're going to get paged for it." |
| **Design the run that doesn't need you** | Before a long autonomous run, define done, self-verification, boundaries, guardrails and the human approval step. |
| **Scale verification, not attention** | Add agents only as fast as checks, goals and fresh reviewers can take over the watching. Measure quality, not just throughput. |
| **Decide what not to build** | Ask who needs it, how you'll know it worked and what would make you stop. Limit work in progress. |

The context prompt from the note [m]:

```
Get p95 load time for the /team dashboard under 2s for orgs with 10k+ members.
Why: enterprise admins open it daily, and slow loads are their top support ticket.
Constraints: no schema changes; keep the API response shape.
Out of scope: UI changes; caching the whole page.
Check: run scripts/perf/team.sh and show before and after numbers.
```

### Where your old jobs went

Anthropic's Claude Code team lists what each job you used to do in a session turned into: steering the next step moved to the model; approving each action to auto mode; saying no to deny rules and the environment; checking the work to tests, hooks, CI and a fresh reviewer; starting the sessions to one main session that starts the others. What's left is to look at where sessions still get stuck, and fix that. [lh]

Those checks only exist if someone writes them down. "A rule that only exists in someone's head is basically non-existent" for an agent. Each time you catch something by hand, turn it into a test or check, because the suite, not the agent, decides how big a change you can safely hand over. [at]

### Where the analogy breaks

- Managing people is harder. Rework with agents is almost free.
- Agents keep a notebook, not experience, and they're eager and confident by default.
- You still have to train junior humans, and the human team still matters. [m]

### The orchestration tax

This is the gap between what your agents produce and what you'd put your name on. "When you're producing more than you can stand behind, you're no longer reviewing. You're hoping." If finished work piles up, another session won't help. Tighten the checks, or slow down. [c]

## Writing, tools and prompts

### Good writing, with or without an agent

"If all you contribute is the prompt, your content is no different than anyone else's." The typing is the easy part. The hard part is what only you have: your experience, your numbers, your mistakes, your beliefs. [w]

- **The fluff test.** "Could I copy and paste this paragraph into someone else's article about the same topic?" If yes, cut it down to your measurement, your anecdote, your counter-argument. [w]
- **Be checkable.** "You might be wrong, but you can't be unverifiable." Name the study instead of writing "studies show". [w]
- **Connect your sentences.** "The benchmark is saturated. The model still fails in production." Try fitting "because", "although" or "so" between them. If no word fits without inventing a relationship, there isn't one. Here "although" fits. [w]
- **Watch for AI patterns** such as "It's not X, it's Y" and reflexive lists of three. Detectors like Pangram are "a guide, not the end goal". [w]

This matters for engineers because specs, PR descriptions and briefs are writing ([Lesson 2](../02-idea-to-spec.html)). A vague brief is intent debt.

### Is the IDE dead?

No, but it has lost its central place. "The file editor is still there. It's just no longer the front door." The loop is now: specify intent → delegate → observe → review diffs → merge, and "the agent is the unit of work, not the file". You still open the editor for the last 10% the agent got wrong and for refactors across many files. The new cost is review fatigue: "twelve diffs from twelve parallel agents at the end of the day". [i]

### Overprompting

Newer models need less instruction. Give a single prompt with a clear goal and a way to verify it, then let the agent work. If you don't know what you want yet, have it interview you until it could write a spec, then start a new session from that spec. Remove old instructions and add back only the ones the model misses. Parallel sessions only pay off once a single session can finish without you. "Every few months, audit how you work to make sure you aren't building for how older models used to work." [o]

## Wellbeing: the cost to you

Scott Tolinski's Syntax survey had over 4,000 respondents. They chose to answer, so treat it as a signal, not a census. Some figures are percentages and some are raw counts with no denominator. [y]

| Finding | Number |
|---|---|
| Prompted past the time they meant to stop. Those who struggled to stop also reported trouble sleeping. | 52% |
| Feel they must produce more because AI makes it possible (195 said "never") | 71% |
| Say their coding skills are diminishing (120 said sharpening) | 63% |
| Run 5+ agents at once | 314 people |
| Run 4+ agents and have trouble stopping | 569 people |
| Enjoy coding much less (while some senior managers report a renewed "spark") | 57 people |

**Why it's hard to stop.** Prompting gives variable rewards, like a slot machine or a loot box: sometimes it works brilliantly, sometimes not. Parallel agents multiply the decisions you have to make, which leads to decision fatigue (Mark Erikson: 1 → 2 → 4 → 8 → infinity). [y]

**What helps.** Tolinski says willpower isn't enough, and you need habits: treat AI as a tool, not a slot machine; work with one agent at a time; go outside before your body sounds the alarm; take up tactile hobbies (Dr. Sarah Bird does Japanese pottery); don't check agents on your phone during a hockey game. He admits halving your hours isn't realistic for everyone. [y]

**Skill loss, two views.** Tolinski points to neuroplasticity: forgetting IE5 hacks, clearfix or jQuery is fine. Addy's paradox of supervision says some skills are the ones you need to judge the agent. Let go of trivia. Keep what you need to supervise. [y] [c]

## What's left for engineers

### Laurie Voss: essential complexity [v]

He uses Goldratt's Theory of Constraints: fix one bottleneck and the pile-up moves to the next stage. Today that's review, then ops and security, which he expects agents to absorb over 5–10 years. The last bottleneck is essential complexity: talking to users, deciding what to build, defining what "good" means. "Track my orders" means different things to a bakery and an auto-parts store.

Programming and software development are splitting apart, and the role that survives is the **product engineer**. He cites "forward-deployed engineer" postings up 800% in nine months of 2025. He also flags his own bias: he may just be assuming the part he enjoys is the part AI can't do.

### Lauren Tan: all code is slop (except mine) [n]

The codebase is the agent's largest input, so anti-patterns spread like weeds. Engineering becomes gardening. She would rather encode rules as architecture, lint rules and types than add prose to `AGENTS.md`, which goes stale. Code review shrinks to inspecting verification artifacts. Her team reports 11,000 PRs in a month with about 0.5% reverted. These are self-reported figures.

Fix the inner loop before you automate the outer one. Automating a sloppy inner loop only produces expensive slop.

### Mario Zechner: slow down [z]

Armies of agents compound errors with no learning and no natural bottleneck. Humans feel maintenance pain, and that pain forces them to refactor. His advice: say no to features, cap generated code at what you can review, read every line of critical code, and write important logic yourself with the agent assisting. Good fits for agents: boring boilerplate, reproducing bugs from partial reports, rubber-ducking, and tightly scoped tasks with a clear pass/fail check.

### Jev: assistance, not automation [e]

The speaker is a co-author of ChatGPT and RLHF. He argues today's models are trained on human preference, so they aim to please, not to be calibrated. His example is ChatGPT praising a fart sound effect as an "eerie vibe atmosphere piece". On his view, today's coding agents are assistance-era tools that still need a human in the loop. That's another reason to keep your judgment switched on.

Addy's version: "Anything gradeable by someone else is getting automated." What lasts is finishing the last mile, solving the hard version of a problem, building in public, and being T-shaped. [j] For how to ship and validate, see [Lesson 8](../08-shipping-and-validation.html).

## Measuring whether it helps

**[web]** This section draws on outside web sources, the ones tagged [w…].

How fast it feels is a poor guide. In METR's 2025 trial, experienced open-source developers were 19% slower with AI tools while believing they were about 20% faster. [wmet] METR's 2026 follow-up found a possible speed-up, but the confidence interval included zero, and METR calls it very weak evidence. [wmet2] DORA's 2025 report found that AI use raised throughput but lowered delivery stability. [wdor] Anthropic's skill-formation trial adds the learning cost: 50% vs 67% on a later quiz. [wrct]

- **Keep the reflection log** from lesson 0: minutes, corrections, first-pass verify, recall score.
- **Compare like with like.** Take a few similar tasks, do some with the agent and some without, and time both.
- **Count what happens after merge:** reverts, bugs traced to the change, and how long it takes you to explain it a month later.

## Worked examples

### 1The near-miss competitor PRs [m]

Addy asked an agent to research gaps against competitors and open local PRs to close them. He read the research, skimmed the code, and almost pushed changes that added complexity for users for little gain. "I had delegated the work, and almost delegated the decision as well."

**Lesson:** the product call (should this exist?) was never the agent's to make.

### 2Expectation vs answer [s]

Before running the agent, write what you expect: queue or direct call, three lines or fifty, which module the bug is in. If the answer matches, you're calibrated. If it doesn't, "am I wrong, or is it?" Answering that question is the thinking that surrender skips.

### 3The sleep() over a race [j]

An agent patches a flaky failure by adding a `sleep()`. If you've kept a wrong log, this is a one-line entry ("hid a race with a delay"). After thirty days you'll see the pattern and know what to look for in the next diff.

### 4The orphan sentence pair [w]

"The benchmark is saturated. The model still fails in production." On a fast read it sounds like an argument. Add "although" and it becomes a claim someone can test: the benchmark no longer tracks what ships.

## Pitfalls

- **Code ratification.** Approving because the tests are green and the names look reasonable. [s] [m]
- **Borrowed confidence.** You feel surer because the model sounded sure. Ask where your confidence comes from. [s]
- **Fixing the symptom.** Pasting a stack trace and moving on once the error goes away. [s]
- **Measuring throughput.** Closed issues and lines of code reward surrender. Voss suggests tracking shipping speed and the gap between "tests pass" and "a maintainer would merge this" instead. [s] [v]
- **More agents than attention.** Running more sessions than you can stand behind is "hoping", not reviewing. [c] [y]
- **Correcting forever.** A third correction round usually means the prompt was wrong. Rewrite it. [c] [m]
- **Writing that's only a prompt.** Fluent text with nothing only you could have said. [w]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**Shaw and Nave: 73% or "nearly 80%"?** Both of Addy's notes give 1,372 participants. The May note says wrong answers were accepted "73% of the time" on trials where the AI was wrong. The July note says "nearly 80%" over ~10,000 trials, with accuracy ~15 points below the no-AI baseline and confidence up ~12%. These may be different measures, and your notes don't include the paper. [s] [j]

Default: quote 73%, because that note says exactly what was measured. Say "roughly three in four" if you need a round figure.

**Anthropic's study: "17% lower" or 50% vs 67%?** The May note says the AI group scored "17% lower". The later note gives 50% vs 67%. That's 17 *points*, which is about 25% lower in relative terms (our arithmetic). [s] [l]

Default: quote 50% vs 67%.

**Read every line, or encode it in checks?** Zechner: read every line of critical code and cap output at what you can review. Lauren Tan: turn every correction into lint rules and verification, then auto-merge. [z] [n]

Default (Addy): read what you'll be paged for, keep PRs small enough to understand, and let checks cover the rest ([Lesson 6](../06-verification.html), [Lesson 7](../07-code-review.html)).

**How many agents at once?** Addy's manager piece describes managing many background sessions. Tolinski says one agent at a time calms the mind. The overprompting note says parallel sessions only pay off once a single session finishes without you. [m] [y] [o]

Default (Addy/Anthropic): add a second agent only when the first reliably finishes on its own, and stop when finished work piles up.

**Is losing skills a problem?** Tolinski: forgetting is normal, and old trivia can go. Addy: supervising needs exactly the skills that fade. [y] [c]

Default (Addy): once a month, list what you've stopped doing and decide which ones you're OK losing. Once a week, do something real without an agent.

## In Claude Code

- **Start lean.** One prompt with a clear goal and how to verify it, at `/effort medium`. Ask to see the command and its output, or a screenshot. [o]
- **Prune old instructions.** For Opus 5 and Fable 5, over 80% of the Claude Code system prompt was removed with no measurable drop in coding evals. `/doctor prompt-audit` flags instructions written for older models. [o] [lh]
- **Learning Mode** uses Socratic questioning and stops to ask you to write code. Turn it on when you're out of your depth. [l]
- **Report plus quiz.** At the end of a long session, have Claude write a report on the change with a quiz at the bottom, and merge only after you pass. [c]
- **Corrections that stick.** If you correct the same thing twice, put it in `CLAUDE.md` or a shared skill. Use hooks or deny rules only for what must always or never happen. [m]

## Quick exercise · Cadence, about 15 min

1. Start Cadence: `npm run db:migrate; npm run db:seed; npm run dev`, then open `http://localhost:5173`.
2. **Hypothesis (3 min, no agent).** In 2–3 sentences, write where you think course progress is stored and how it's calculated. Name a file if you can guess one.
3. **Explanation before code.** Ask your agent how progress tracking works, the alternatives and the tradeoffs. Ask it not to write code yet. Compare its answer with your hypothesis and note one place you were wrong, or it was.
4. **Small change.** Ask for one small progress-related change, such as showing "x of y lessons done" on a course page. Have it list the decisions and assumptions it made. Pick three lines at random and explain each one aloud. Then check the change in the browser yourself.
5. **Close the loop.** Write one thing the agent didn't check. Start a wrong-log file outside the repo and add its first line.

**Agent-off check, 5 min:** Do your next small task with the agent off and time it. Add the time to your log. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

## Checklist

### Before you start

- [ ] **Write your expectation first.** Two or three sentences on what you think the answer, design or bug is, before the agent answers. [c, l, s]
- [ ] **Brief in your own words.** Goal, why, constraints, out of scope, and what "done" means. If you can't write it, you don't understand the task yet. [c, m]
- [ ] **Learning or shipping?** If you're learning something new, ask for the explanation and the alternatives before any code. [l]
- [ ] **Set your limits.** Decide how many agents you'll run and when you'll stop today. [y]

### Before you call it done

- [ ] **Compare with your hypothesis.** Where it differs, decide who was wrong, you or the agent. [s]
- [ ] **Decisions and assumptions listed.** The agent listed the choices it made, and you can explain each one. [c]
- [ ] **Proved and not proved.** You can say what the green checks proved and what they would miss. [c]
- [ ] **Read it like you'll be paged.** You read the diff as if a junior wrote it, and it was small enough to understand. [s, m]
- [ ] **You'd sign it.** You would put your name on it and defend it to the person who maintains it. [c, t]
- [ ] **One line in the wrong-log.** If the agent got something wrong, write one sentence about it. [j]
- [ ] **Measured, not felt.** You logged minutes, corrections and first-pass verify results instead of trusting how fast it felt. [wmet]

Before you start

Before you call it done

## Sources

- **[s]** [Cognitive surrender](../../notes/X/AddyOsmani/2026-05-06-cognitive-surrender.md), Addy Osmani, May 2026
- **[l]** [Don't outsource the learning](../../notes/X/AddyOsmani/2026-05-17-dont-outsource-the-learning.md), Addy Osmani, May 2026
- **[j]** [Earning judgment](../../notes/X/AddyOsmani/2026-07-16-earning-judgment.md), Addy Osmani, Jul 2026
- **[t]** [Taste, judgment and AI](../../notes/X/AddyOsmani/2026-08-03-taste-judgment-and-ai.md), Addy Osmani, Aug 2026
- **[c]** [Critical thinking when agents do the work](../../notes/X/AddyOsmani/2026-11-03-critical-thinking-when-agents-do-the-work.md), Addy Osmani, Nov 2026
- **[m]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[w]** [Good writing, with or without an agent](../../notes/X/AddyOsmani/2026-12-08-good-writing-with-or-without-an-agent.md), Addy Osmani, Dec 2026
- **[i]** [Is the IDE dead?](../../notes/X/AddyOsmani/2026-03-21-is-the-ide-dead.md), Addy Osmani, Mar 2026
- **[o]** [You're probably overprompting Claude](../../notes/X/AddyOsmani/2026-10-29-youre-probably-overprompting-claude.md), Addy Osmani, Oct 2026
- **[y]** [The true cost of AI coding](../../notes/youtube/The True Cost of AI Coding — Scott Tolinski, Syntax.md), Scott Tolinski, Syntax
- **[v]** [AI writes the code. So what's left for engineers?](../../notes/youtube/AI Writes the Code. So What's Left for Engineers - Laurie Voss, Arize AI.md), Laurie Voss, Arize AI
- **[n]** [All code is slop (except mine)](../../notes/youtube/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md), Lauren Tan
- **[z]** [Building pi in a world of slop](../../notes/youtube/Building pi in a World of Slop — Mario Zechner.md), Mario Zechner
- **[e]** [I made ChatGPT, now I'm building what's next](../../notes/youtube/Jev CEO I made ChatGPT, now I'm building what's next.md), Jev CEO
- **[wmet]** [Measuring the impact of early-2025 AI on experienced open-source developer productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), METR, Jul 2025. [web]
- **[wmet2]** [Uplift update](https://metr.org/blog/2026-02-24-uplift-update/), METR, Feb 2026. [web]
- **[wdor]** [State of AI-assisted software development (DORA 2025)](https://dora.dev/dora-report-2025/), Google Cloud DORA. [web]
- **[wrct]** [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills), Anthropic, Jan 2026. [web]
- **[ad]** [How I use Claude Code to build apps](../../notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md), Addy Osmani, Dec 2026
- **[lh]** [Rethinking Claude Code best practices (article)](../../notes/claude/blog/2026-12-16-rethinking-claude-code-best-practices.md), Lydia Hallie, Anthropic, Dec 2026
- **[at]** [Testing for coding agents](../../notes/X/AddyOsmani/2026-12-18-testing-for-coding-agents.md), Addy Osmani, Dec 2026
- **[gi]** [How to get dangerously good with AI agents](../../notes/X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md), Greg Isenberg, Dec 2026

**Gaps worth a note:** the primary Shaw and Nave paper and Anthropic's skill-formation paper (your notes only have Addy's summaries, which disagree on the figures); concrete ways to train junior engineers; any research on parallel agents and productivity (Tolinski mentions a disputed Stanford report but doesn't vouch for it). Anthropic's skill-formation paper is now linked from the web as [wrct].

[← Lesson 9: Evals](../09-evals.html) · [Course index](../index.html) · [Appendix: Agent theory →](../a-agent-theory.html)

Source links open the course notes when this page is opened from the repo.
