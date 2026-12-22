<!-- Generated from ../00-how-agents-work.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 0

# How coding agents work

- **The model forgets; the harness remembers** The model turns text into text and keeps nothing. The harness resends the whole conversation every turn and runs the tools the model asks for.
- **Fix the environment first** Better instructions, fast tests and smaller tasks usually beat switching to a bigger model.
- **Context is a budget** Every token in the window is paid for on every turn, and quality drops as it fills. Pick your phase boundaries on purpose.
- **Effort before model** Start on the default model at medium effort. Raise effort one level before you change models.

This lesson ends with a checklist you can tick off ↓

1

**You** give a goal

2

**Harness** sends system prompt + tools + whole history

3

**Model** answers, or asks for a tool

4

**Harness** runs the tool, adds the result

✓

**Done** model answers with no tool call

**Tool call** → result added → whole conversation sent again. The context grows every turn. At a phase boundary: continue · clear · handoff · subagent · compact.

Everything else in this course (specs, tests, skills, review) is a way to feed this loop better input or give it a better way to check itself.

## Why it matters

### You can't steer what you can't see

A request logger sits between the agent and the API and saves every request. Reading it shows the system prompt, the tool definitions and the full history going out every single turn. [g] [h]

### Most failures are input failures

Did the model have the right context? Could it check its work? Was the task small and clear? Only after three yeses is the model the problem. [e]

### Long sessions get worse and cost more

On the OOLONG benchmark, Gemini drops from about 90–100% accuracy on short contexts to about 10% on long ones. A turn at 150K tokens costs about $0.03; at 20K about $0.004. [r] [t]

### Cost is mostly turns and cache

A 40-turn Opus 5.5 task reads about 2.8M input tokens. Uncached that is $11.20; 90% cached, about $1.62. "The cheapest turn is the one you don't need." [t]

### The scaffolding is shrinking

Anthropic removed over 80% of Claude Code's system prompt for newer models with no measurable loss. Old rules and rituals now cost tokens and can confuse the model. The right amount of structure moves with each model: what fitted an older one over-constrains a newer one, so the fix is often to remove a piece, not add one. [x] [l] [lm]

### Tools shape what the model can do

"Even the best designed tool doesn't work if Claude doesn't understand how to call it." You learn which tools work by reading what the model does with them. [s]

## How to learn with this course

**[web]** This section draws on outside web sources, the ones tagged [w…].

How you use the agent decides whether you learn. In Anthropic's trial, 52 developers learned a new Python library. The AI group scored 50% on a quiz afterwards and the hand-coders 67%. The gap was widest on debugging, and the AI group was not significantly faster. People who handed the whole job over scored lowest. People who generated code and then asked questions until they understood it scored well. [wrct] In a study of about 1,000 high-school students, unrestricted GPT-4 raised practice scores by 48%, but exam scores without AI came out 17% lower. A tutor version with guardrails removed most of the harm. [wbas] Novices also tend to overrate how well they understand code the AI wrote. [wpra]

- **Get a first win before lesson 1.** Open plain Claude Code in Cadence, with no rules file or skills, and ship one tiny change, such as a label fix or one test. Lesson 1 then fixes problems you have already seen.
- **Recall before you read.** From lesson 3 on, each lesson opens with three questions on earlier lessons. A review of ten study techniques rated only practice testing and spaced practice "high utility". [wdun] Testing yourself beat rereading after two days and after a week. [wrk]
- **Predict, then run.** Before each command or prompt, write down what you expect. A wrong guess is the lesson.
- **Try before the worked example.** Struggling with a problem first and then studying the solution helps transfer more than instruction first. [wsk] If you already know a topic, skim it and go to the exercise: detail that helps a beginner can slow down someone who knows it. [wkal]
- **Learning output style.** `/output-style learning` makes Claude leave `TODO(human)` markers for you to fill in and add "Insight" notes. It uses more tokens and drops some defaults, such as checking code with tests, so switch back for real work. [wos]
- **Agent-off check.** Every exercise ends with a five-minute task you do without the agent: explain the change, or find a planted bug.
- **Keep a reflection log.** One line per exercise: date, minutes, corrections you gave, whether verify passed first time, recall score. After three lessons, look for trends.

### The capstone

Lessons 2–8 carry one Cadence feature, a **weekly study streak**, from spec to ship. Each stage leaves an artifact (spec, tickets, red test, verify skill, triaged review, PR) and a yes/no rubric taken from that lesson's checklist. The short exercises stay as warm-ups. After stage 7, build a second, smaller feature using only the [combined checklists](../checklists.html).

## The agent loop: model, tools, loop

An agent is a model in a loop with tools. The model reads the conversation and replies with text or a tool call ("read this file", "run this command"). The harness runs the tool and puts the result into the next request. The loop ends when the model replies without asking for a tool. [h]

Each trip round the loop is one API request, and each request resends the whole conversation: system prompt, tool definitions, every message and every tool result so far. [h]

### Five parts in one trace

Stanford's agents lecture takes a ReAct trace for "put a pepper shaker in a jar" and splits it into five parts: **the LLM core**, **planning and reasoning**, **memory** (the trace so far), **tool calls / actions**, and **observations** from the environment. [y]

- **Why the loop beats one big answer.** On HotpotQA, ReAct (think → act → observe) had 0 hallucinated reasoning traces; Chain-of-Thought alone had 56. Looking things up grounds the reasoning. [y]
- **Workflow or agent?** A workflow runs fixed steps; an agent picks its own path. Prefer a workflow when the steps are known and predictability matters. AlphaCode 2 is a fixed workflow and still beat about 87% of human competitors. [y]

## Harness vs model

The **model** is a function: text in, text out. It has no memory between requests and its weights never change while you use it. The **harness** is the program around it. It keeps the history, builds each request, runs tools, reads instruction files and stores session logs. [h]

> "The model is like a brilliant expert with no memory: every time, you hand them the complete file and they answer from it. The harness is the assistant who keeps that file up to date." [h]

| What you notice | Why, in harness terms |
|---|---|
| A new chat knows nothing | The harness starts a new, empty history. The model never knew anything to forget. [h] |
| You can switch models mid-task | The history belongs to the harness, so any model can read it. [h] |
| The agent "forgot" a detail after compaction | The harness replaced history with a summary and the detail wasn't in it. [h] |
| Long chats cost more per message | Every request carries the whole history. Prompt caching makes it cheaper, but it is not memory. [h] |

### Two layers of a harness

Jediah Katz (ex-Cursor) splits the harness into the **runtime** (where the loop runs and how resumable state is stored, ordinary software engineering) and the **context and orchestration layer** (model routing, prompts, tools, compaction: the "wild west"). [j]

- **The data flywheel.** Harnesses make harder tasks possible → people attempt them → labs get the data → models learn the skill → harnesses delete the scaffolding. Cursor deleted its edit-application models; Anthropic cut Claude Code's system prompt. [j]
- **What models can't absorb:** a runtime that survives a sleeping laptop, scoped permissions and spend limits, and cost and latency (cache hit rate, token efficiency, model mix). [j]
- **Brain and hands.** For runs of hours or days, Lance Martin describes keeping the harness (brain) apart from the sandbox (hands), with the session log stored as a separate append-only object, so either can crash and the work resumes. [l]

### Environment over model

"It's usually better to improve the environment and harness than to switch to a different model." The notes rate this **mostly true**: environment fixes carry over to every model, errors become clear, and cost drops. [e]

| Lever | Example |
|---|---|
| **Feedback loops** | A fast, focused test the agent can run itself: `npx vitest run app/services/couponService.test.ts` [e] |
| **Small tasks** | One clear change per session, not a vague, sprawling one [e] |
| **Instructions and structure** | Project instruction files and a codebase that is easy to navigate (set up in [lesson 1](../01-workshop-setup.html)) [e] |
| **Observability and sandboxing** | Logs the agent can read; a sandbox so it can try things safely [e] |

Switching *is* right when the task needs more reasoning, a bigger context, a missing capability, a cheaper or faster model, or when you've already fixed the environment. Rule: **fix the environment first, then the model.** [e]

### Which layer is broken?

Mori splits an agent system into three layers: the **harness** (the space it works in: tools, memory, walls), the **loop** (how long it keeps trying, and the check that says done) and the **graph** (the route work follows across steps). Before changing anything, find the first symptom from the top of this list. That is your next fix, not the one below it. [mo]

| Symptom | Fix the |
|---|---|
| You copy-paste between the chat and the terminal | Harness (tools) |
| It retries things it already tried | Harness (memory) |
| It touched something you told it not to | Harness (walls) |
| "Done" means nothing until you check it | Loop (the check) |
| Retries burn budget on the same error | Loop (exits) |
| Every step is right, the whole thing is slow | Graph (shape) |
| One failure reruns everything | Graph (freeze finished steps) |
| The same mistake comes back every week | All three: file the lesson |

Most people need the first two layers only. Lesson 1 builds the harness, lesson 5 the loop. [mo]

## The context window

The context window is everything the model sees in one request. "Tokens in the context window are paid for on every turn." [w]

| What fills it | Notes |
|---|---|
| **System prompt and tool definitions** | Fixed cost, sent every request. MCP tools are often the biggest avoidable cost. [w] |
| **Instruction files** | Loaded every session, so keep them short. [w] |
| **Skills** | Only name and description until used. [w] |
| **Conversation history** | Grows fastest. Large tool outputs (logs, test runs, whole files) are the usual culprit. [w] |

### Context rot: the smart zone and the dumb zone

Models do worse as the window fills, even when the answer is in there. The phase-boundary notes call the early part of a session the **smart zone** and the late part the **dumb zone**; there is no exact cutoff. [p] On OOLONG, accuracy fell from about 90–100% on short contexts to about 10% on long ones. [r]

**[web]** With 1M-token windows and auto-compaction, running out of room is now rare. Anthropic's 2026 best-practices page lists "manage the context window aggressively" among things you can stop doing. Keep the smart-zone idea, but clear between tasks for focus and cost, not because the window is full. [wbp]

### Less, and later: progressive disclosure

Anthropic's newer approach is to load context when it's needed, not all up front. [x]

- **Rules → judgement.** Transcripts showed one request carrying "leave documentation as appropriate", "DO NOT add comments" and "just make it work like the old one". The model has to think its way through the conflict. [x]
- **Examples → interfaces.** The TodoWrite tool description went from about 9,100 characters of when-to-use lists and examples to a short description with an enum. [x]
- **Rarely needed help goes elsewhere.** Help about Claude Code itself lives in a separate guide subagent, because putting it in the system prompt "would have added context rot". [s]

### Keep the window lean

1. **Check the baseline** at the start of a session: how much is used before you type anything.
2. **Turn off tools and servers** you won't use this session.
3. **One task per session.**
4. **Check again mid-task**, and filter big outputs (run one test file, not the whole suite). [w] [p]

## Prompt caching

Because every request resends the same beginning, the provider caches it. A cache hit needs a **strict prefix match**: one changed byte early on and everything after it is a miss. [l] [c] Anthropic's team runs alerts on cache hit rate and declares incidents when it drops. [c]

### Order context from static to dynamic

1. **System prompt and tools**: the same for everyone.
2. **Project instructions**: the same for the project.
3. **Session context**: the same for this session.
4. **Messages**: new every turn. [c] [l]

- **How they broke it:** a timestamp in the system prompt, tools listed in a non-deterministic order, changed tool parameters. [c]
- **Append, don't edit.** Send updates as a new message, not an edit to the system prompt. Never add or remove tools mid-session; Plan Mode is itself built as tools so entering it doesn't change the tool list. [c] Prepending to the front of a conversation invalidates the whole KV cache. [r]
- **Don't switch models mid-session.** The cache belongs to the model. 100K tokens into an Opus session, switching to Haiku for an easy question costs *more*, because Haiku must rebuild the cache. [c] [m]
- **Pauses cost money.** A cache read is 5% of the input price; a write is 1.25× (5-minute cache) or 2× (1-hour cache). Subscriptions get the 1-hour cache, API keys the 5-minute one. [t]

## Phase boundaries: continue, clear, handoff, subagent, compact

A task runs in phases, for example grilling → implementation → QA → human review. Between phases you choose what happens to the context. Ask these in order and take the first yes. [p]

1. **Can you continue?** Still in the smart zone and the context helps the next phase → **continue**.
2. **Is the context disposable?** Everything that matters is in files or commits → **clear**. Cheapest option.
3. **Does the work need to move?** To another tool, another directory or repo, or a colleague → **handoff** file.
4. **Can it run unattended?** Exploration, log reading, a side task → **subagent**, which gets its own window and returns a short result.
5. **Otherwise → compact.** The lossy default. [p]

- **The order is deliberate.** It starts with options that lose nothing. [p]
- **Make clearing safe by writing first.** Grill the idea → write the spec to a file → clear → implement from the spec. [p]
- **Handoff is for portability, not compression.** Matt Pocock's handoff skill writes one markdown file to a temp folder, points to existing docs instead of copying them, redacts secrets, and lists suggested skills. Use it in only four cases: switching tools, another directory, a colleague, or forking a side task. [o]
- **Before the next session reads a handoff, read it yourself.** The next agent will trust "X is done" as fact, so turn anything that wasn't verified back into an assumption. Start the new session with `Read <path>, then continue.` Point to the file; don't paste it into a shell command, where backticks and `$()` can silently cut it short. [o]
- **CLAUDE.md or handoff?** Ask "Will this still be true next month?" Yes → `CLAUDE.md`, loaded every session. No → a handoff or task file for this piece of work. [o]
- **Compaction can drop a safety rule.** Michael Ryan tells of an email agent whose context was compacted: it lost the instruction "confirm before deleting" and deleted emails. Keep must-not-break rules in `CLAUDE.md` or a hook, not only in the chat. [r]
- **Avoid compacting mid-phase.** If you run out mid-phase: write the state to a file, commit, clear, then have the agent read the file and correct it. [p]
- **Subagents are underused.** Keep the expensive model's context for decisions and let cheaper subagents do the verbose reading. (Running many agents in parallel is [lesson 5](../05-implementation-loop.html).) [p] [m]

## Effort, model and cost

### What a task costs

A task is a loop, so its cost comes from four things: **how many turns**, **how much is cached**, **how many output tokens** (5× the input price; thinking counts as output), and **which model**. [t]

- **Turns.** A context growing from 20K to 120K over 40 turns averages ~70K, so ~2.8M input tokens: about $1.62 at 90% cached. Finishing in 25 turns: ~1.75M tokens, about $1.02. [t]
- **Output.** One output token costs 100× a cache read. 60K output tokens on Opus 5.5 is $1.20. [t]
- **Averages.** About $13 per developer per active day; under $30 for 90% of developers. [t]

### Effort: how hard the model works

Effort sets roughly how much compute the model spends: low, medium, high, xhigh and max. Medium is the default. [f] [t] [op] The levels don't carry over between models: a level you settled on for one model has to be retested on the next. [op] On "build a personal fitness tracker", low took 1.5 min, medium 4, high 11 and max 67. [f]

- **It fixes missed edge cases, not a wrong approach.** On a storage-engine bug fix (`mvcc-lsm-compaction`) Opus 5.5 went from 0/5 at low to 4/5 at xhigh. More effort won't give a model knowledge it lacks. [f] [m]
- **Mix levels in one task:** interview → implement at low → review → verify at high. [f]
- **High costs about one retry loop.** It adds ~20K thinking tokens, about $0.40, roughly a ten-turn retry loop. [t]

### Picking a model

| Model | Price per M tokens (in / out) | Use for |
|---|---|---|
| **Haiku 5.5** | $0.10 / $0.50 (≤100K) | High volume, subagents, lookups |
| **Sonnet 5.5** | $2 / $10 | Well-scoped tasks |
| **Opus 5.5** | $4 / $20 | Prompts already tuned on it; compare with Opus 5.6 before switching |
| **Fable 5.2** | $8 / $40 | The hardest problems; leading other agents; days of unattended work |

Prices and roles from [m], Nov 2026. All four have a 1M-token context. Opus 5.6 and Sonnet 5.6 came out in Dec 2026 [op]; check their prices on the provider's pricing page.

Where to start, by task, as of Opus 5.6 [op]:

| Task | Start with | Why |
|---|---|---|
| Drawings, screenshots, 3D or a mouse | Opus 5.6 | Its clearest lead: it got all 31 quantities right from 12 repair drawings, five times out of five |
| Open problems with a score to beat | Opus 5.6 | Finds approaches nobody suggested |
| Common features and bug fixes | Opus 5.6 at medium | Cap its testing in `CLAUDE.md` if you're waiting on it (lesson 1) |
| Fast back-and-forth, reading every reply | Opus 5.6 or Sonnet 5.6, low effort | You are doing the checking |
| A large team of agents, or days unattended | Fable 5.2 | Still the one to lead other agents |
| A prompt that already works on Opus 5.5 | Run both | Compare time and cost on your own tasks first |

When the model isn't good enough, in this order: **1.** make sure it can verify its own work; **2.** raise effort one level; **3.** move to the next model up at a lower effort. [m] On SWE-bench Pro, medium scores ~2.5 points below high for ~70% of the cost. [m]

## Seeing like an agent

"One of the hardest parts about building an agent harness is constructing its tools." Thariq Shihipar's analogy: you'd solve a hard maths problem differently with paper, a calculator or a computer. The tools decide the approach. You find the right ones by watching: "You pay attention, read its outputs, experiment. You learn to see like an agent." [s]

- **Let it find context, don't hand it over.** Claude Code started with RAG: a vector database pre-indexed the code and the harness handed snippets over. A Grep tool worked better, because Claude could search and build context itself. [s]
- **Tools age with the model.** A todo tool plus reminders every 5 turns helped early models stay on track. Newer models found the reminders limiting, and it became a Task tool. [s]
- **Every tool is one more choice.** Claude Code has about 20 tools and the bar for adding one is high. [s]

You use this even if you never build a harness: when an agent keeps misusing a command or a skill, read what it actually did before blaming the model. The fix is often a clearer tool or description. [s] [e]

## Worked examples

### 1The coffee break [t]

At 120K tokens of context on Opus 5.5, reading from cache costs about $0.02 a turn. Writing the cache costs about $0.60. With a 5-minute cache, "a six-minute coffee break turns the next $0.02 read into a $0.60 write".

Same for compaction: at 150K it costs ~$0.25 and pays back in ~10 turns. Compact *before* the break; afterwards it costs ~$0.75.

### 2Three tries at one tool [s]

To help Claude ask questions, the team first added a parameter to the plan tool: Claude got confused. Then a markdown format for questions: output was unreliable. Third, a dedicated AskUserQuestion tool: it worked.

Lesson: watch what the model does with a tool and redesign until it calls it the way you meant.

### 3Effort on a sanitiser [f]

Task: an HTML filter that strips every way of smuggling JavaScript in. Fable 5.1 passed 1/5 at low and 5/5 at xhigh.

Low (~2 min) wrote it in one pass. High (~33 min) reviewed its draft adversarially, read the parser's source, ran an XSS suite and wrote a fuzzer.

### 4Medium misses one layer [t]

An API field was renamed. At medium effort the agent fixed the handler but not the client. A check it could run caught the miss, so medium was still enough. The environment did the work that extra effort would have done.

### 5Spec, then clear [p]

The grilling phase fills the window with questions, dead ends and changed minds. Write the agreed spec to a file, clear, and start implementing in the smart zone with only the spec loaded. Nothing is lost because the decisions live in the file.

### 6Cheap first, then rerun [m]

Run everything at low effort and rerun only the failures at high: ~97% solved at ~$0.17 per task, against 95.3% at $0.29 for running everything at high.

## Pitfalls

- **Blaming the model first.** Switching models before checking context, feedback and task size. The fix doesn't carry over and costs more. [e]
- **Treating the agent as if it remembers.** A new session knows nothing your files don't say. Caching is not memory. [h]
- **Compacting by habit.** Compaction "can drop the one log line that mattered". Tell it what to keep, or write state to a file and clear. [t] [p]
- **Breaking the cache.** Changing tools, servers or the model mid-session, or putting a timestamp near the top of a prompt. [c] [w]
- **Trimming too much.** Turning off a tool the task needs saves tokens and costs turns. [w]
- **Old prompt rituals.** "Think step by step" and "double-check your work" add tokens; current models decide when to think and verify. Give a real check instead. [l] Anthropic measured the cost on a toy support-desk benchmark it built: each patch raised cost per ticket with no gain in accuracy. "Look the order up again after any refund" +23%, a reviewer checking every tool call +89%, "you must delegate fact-finding to the specialist" +55%, "be extra careful" +11%. [lm]
- **Not reading the summary.** After a compaction or handoff, check what was kept before carrying on. [p]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**Default effort.** Addy Osmani: start Opus at medium, the shipped default, on Opus 5.5 and again on Opus 5.6. Lance Martin: without an eval, start with a stronger model at *low* effort and scale up only if needed. [m] [l] [op]

Default (Addy): medium. Try low on tasks you can check cheaply.

**Is compaction bad?** The phase-boundary notes call compact the lossy last resort. Addy's cost post treats it as a tool that pays back in ~10 turns when timed before a break. [p] [t]

Default: avoid it mid-phase; when you do compact, do it before a pause and say what to keep.

**How cheap is a cache read?** Lance Martin says about a tenth of the base price and points to the pricing page. Addy's pricing: 5% of input ($0.20 vs $4 per M on Opus 5.5). [l] [t]

Default (Addy): 5%. Check your provider's current prices.

**Does the harness matter?** Jediah Katz: "A fancy harness in this day and age, no longer adds coding intelligence" (a UC Berkeley study ran 7 models in three harnesses on SWE-bench Lite). The crash-course notes say improving the environment and harness usually beats switching models. [j] [e]

Both hold: harness tricks matter less for raw scores, but your environment (tests, task size, context) and the harness's cost still matter.

**When to switch models.** The environment notes list good reasons to switch. The caching post says never switch mid-session. [e] [c]

Default (Addy): switch at a natural break, after compacting. [m]

## In Claude Code

- **`/context`** shows what fills the window. Check it at the start and mid-task. [w]
- **`/clear`** empties the history; **`/compact`** summarises it. You can say what to keep: `/compact keep the failing test names and the schema change`. **`/rewind`** steps back instead. [t]
- **`/handoff`** is Matt Pocock's skill (not built in). It has `disable-model-invocation: true`, so only you can start it. [o]
- **`/effort`** with a level (for example `/effort high`) sets effort; `/effort status` prints the current one. **`/model`** picks the model and saves it as your default. [m]
- **`/usage`** (also `/cost`) shows what a session cost. Read three things: cache share, output vs input, and total input vs conversation size. [t]
- **Keep `CLAUDE.md` under 200 lines**; it is sent every turn. Writing it is [lesson 1](../01-workshop-setup.html). [t]
- **Cheap subagent for reading logs.** A subagent definition with `model: haiku` keeps verbose reading out of the main window. [m]
- **Fresh session from a handoff:** `Read notes_for_crash_course/00-session-handoff.md and continue.` [w]

### Prompts to copy

Before we clear: write the decisions we made, open questions and next steps to docs/spec.md. Don't include anything already in the code.

Use a subagent to read the test logs and report only the failing test names and the first error line of each.

Find where this is implemented. Don't change anything. List each file you opened and why, then stop.

## Quick exercise · Cadence, about 15 min

1. Start Cadence: `npm run db:migrate; npm run db:seed; npm run dev`, then open `http://localhost:5173` and click into a course.
2. Start a fresh agent session. Check the context before typing anything (`/context` in Claude Code) and write down the total and the three biggest items.
3. Ask: "Find where course progress is calculated. Don't change anything. List each file you opened and why, then stop." Count the tool calls. Check the context again: what grew most?
4. Walk the decision tree for "now implement a change to progress". Would you continue, clear, hand off, use a subagent or compact? Write one sentence on why.
5. **Stretch:** ask the same question again in a new session at low effort, then at high. Compare turns, time and session cost.

**Agent-off check, 5 min:** Without the agent, list what went into the context window on your last turn, in order. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

## Checklist

### Before you start

- [ ] **One task per session.** Start fresh for each task, and check how full the window is before you type anything. [w]
- [ ] **Turn off what you won't use.** Unused tools and servers are sent every turn. Decide before you start; changing them mid-session breaks the cache. [w, c]
- [ ] **Give it a way to check its work.** Name a fast, focused test command the agent can run, not the whole suite. [e]
- [ ] **Pick model and effort on purpose.** Default model at medium. Plan to raise effort one level before switching models. [m]
- [ ] **Keep the start of the prompt stable.** No timestamps or changing values near the top; new information goes in as messages. [c]

### Before you call it done

- [ ] **Decisions are in a file.** Anything that matters (spec, open questions, next steps) is written down or committed, so clearing loses nothing. [p]
- [ ] **Boundary chosen with the tree.** Continue → clear → handoff → subagent → compact, first yes wins. No compacting mid-phase. [p]
- [ ] **Compaction told what to keep.** If you compact, say what must survive, and do it before a break, not after. [t]
- [ ] **Summary checked.** After a compact or handoff you read what was kept and corrected it. [p]
- [ ] **Cost read.** You looked at cache share and output vs input for the session. [t]
- [ ] **Failures traced to the environment first.** Context, feedback, task size checked before blaming the model. [e]

Before you start

Before you call it done

## Sources

- **[h]** [Harness vs model](../../notes/notes_for_crash_course/02-harness-vs-model.md), Crash-course notes
- **[e]** [Environment over model](../../notes/notes_for_crash_course/03-environment-over-model.md), Crash-course notes
- **[w]** [Managing the context window](../../notes/notes_for_crash_course/04-managing-context-window.md), Crash-course notes
- **[o]** [The handoff skill](../../notes/notes_for_crash_course/05-handoff-skill.md), Crash-course notes (Matt Pocock's skill)
- **[p]** [Phase-boundary decision tree](../../notes/notes_for_crash_course/06-phase-boundary-decision-tree.md), Crash-course notes (Matt Pocock)
- **[g]** [Running and logging (request logger)](../../notes/notes_for_crash_course/01-running-and-logging.md), Crash-course notes
- **[s]** [Seeing like an agent](../../notes/claude/blog/2026-04-10-seeing-like-an-agent.md), Thariq Shihipar, Anthropic, Apr 2026
- **[c]** [Lessons from building Claude Code: prompt caching is everything](../../notes/claude/blog/2026-04-30-lessons-from-building-claude-code-prompt-caching-is-everything.md), Thariq Shihipar, Anthropic, Apr 2026
- **[x]** [The new rules of context engineering for Claude 5 generation models](../../notes/claude/blog/2026-07-24-the-new-rules-of-context-engineering-for-claude-5-generation-models.md), Thariq Shihipar, Anthropic, Jul 2026
- **[f]** [Spending your effort](../../notes/claude/blog/2026-09-25-spending-your-effort.md), Thariq Shihipar, Anthropic, Sep 2026
- **[t]** [What a task costs on Opus 5.5](../../notes/claude/blog/2026-09-25-what-a-task-costs-on-opus-5-5.md), Addy Osmani, Anthropic, Sep 2026
- **[m]** [Which Claude model should you build with?](../../notes/claude/blog/2026-11-09-which-claude-model-should-you-build-with.md), Addy Osmani, Anthropic, Nov 2026
- **[l]** [Your old prompts are making Claude worse](../../notes/youtube/Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic.md), Lance Martin, Anthropic
- **[j]** [Is the agent harness dead?](../../notes/youtube/Is the Agent Harness Dead — Jediah Katz, SpaceXAI.md), Jediah Katz, SpaceXAI
- **[r]** [LLMs for agent builders: context engineering](../../notes/Stanford_AI/12 - LLMs for Agent Builders - Context Engineering - Stanford CS329Z Lecture 2 with Michael Ryan.md), Michael Ryan, Stanford CS329Z
- **[y]** [What are AI agents](../../notes/Stanford_AI/13 - What Are AI Agents - Agentic Systems Explained - Stanford CS329Z Lecture 1 with Diyi Yang.md), Diyi Yang, Stanford CS329Z
- **[lm]** [Unhobbling agent harnesses](../../notes/claude/blog/2026-12-08-unhobbling-agent-harnesses.md), Lance Martin, Anthropic, Dec 2026
- **[wbp]** [Claude Code best practices](https://code.claude.com/docs/en/best-practices), Anthropic docs. [web]
- **[wos]** [Output styles](https://code.claude.com/docs/en/output-styles), Anthropic docs. [web]
- **[wrct]** [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills), Anthropic, Jan 2026. [web]
- **[wbas]** [Without guardrails, generative AI can harm education](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education), Knowledge at Wharton (Bastani et al.). [web]
- **[wpra]** [The widening gap: benefits and harms of generative AI for novice programmers](https://arxiv.org/abs/2405.17739), Prather et al., 2024. [web]
- **[wdun]** [Improving students' learning with effective learning techniques](https://scholars.duke.edu/publication/954654), Dunlosky et al., 2013. [web]
- **[wrk]** [Test-enhanced learning](https://pubmed.ncbi.nlm.nih.gov/16507066/), Roediger &amp; Karpicke, 2006. [web]
- **[wkal]** [Expertise reversal effect](https://www.uky.edu/~gmswan3/EDC608/Kalyuga2007_Article_ExpertiseReversalEffectAndItsI.pdf), Kalyuga, 2007. [web]
- **[wsk]** [When problem solving followed by instruction works](https://escholarship.org/content/qt89k7p1wr/qt89k7p1wr.pdf), Sinha &amp; Kapur. [web]
- **[mo]** [Harness, loop and graph: how to build AI agents that actually finish the job](../../notes/X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md), Mori, Dec 2026
- **[op]** [Getting the most out of Opus 5.6](../../notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md), Addy Osmani, Dec 2026

**Gaps worth a note:** measured numbers for context rot in coding agents specifically; how other harnesses (Codex, Cursor) cache and compact; a hands-on guide to reading a request log.

[← Course index](../index.html) · [Lesson 1: Workshop setup →](../01-workshop-setup.html)

Source links open the course notes when this page is opened from the repo.
