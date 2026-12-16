---
title: TLA+ — checking every order of events
date: 2026-12-16
tags: [tla-plus, formal-methods, verification, claude-code, testing]
source: notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md
---

# TLA+: checking every order of events

From Addy Osmani's note ([section 6](../X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md)): have Claude write a small TLA+ model of risky logic and let a model checker try every ordering before you trust the code.

## What it is

TLA+ is a language for describing **how a system moves from state to state**. You don't write the app in it. You write a small model of one risky piece (save logic, retries, booking), then a tool called **TLC** (the model checker) tries **every possible order of events** and checks that your rules hold in all of them.

A test checks the orders you thought of. TLC checks all of them, within the size limits you set.

## The mental model

| Piece | Meaning | Example |
|---|---|---|
| **State** | The data at one moment | `phase = "celebrating"`, `saved = FALSE` |
| **Action** | One thing that can happen and how it changes the state | Finish, Save, Restart |
| **Invariant** | A rule that must be true in every reachable state | "A finished run always counts" |
| **Counterexample** | The exact step-by-step path TLC found that breaks a rule | Finish → Restart → rule broken |
| **Size limits** | How big the world is for the check | 2 users, 3 retries, 2 devices |

## Example: the race that loses a score

A game: the player finishes a run, a celebration plays, then the score is saved. But during the celebration the player can hit Restart.

```tla
---- MODULE Race ----
VARIABLES phase, finished, saved
vars == <<phase, finished, saved>>

Init == phase = "playing" /\ finished = FALSE /\ saved = FALSE

Finish    == phase = "playing"     /\ phase' = "celebrating" /\ finished' = TRUE  /\ UNCHANGED saved
Save      == phase = "celebrating" /\ phase' = "done"        /\ saved' = TRUE     /\ UNCHANGED finished
Restart   == phase = "celebrating" /\ phase' = "playing"     /\ UNCHANGED <<finished, saved>>
PlayAgain == phase = "done"        /\ phase' = "playing"     /\ finished' = FALSE /\ saved' = FALSE

Next == Finish \/ Save \/ Restart \/ PlayAgain
Spec == Init /\ [][Next]_vars

\* The rule: if a run was finished and we're back to playing, it must have been saved.
FinishedRunCounts == (phase = "playing" /\ finished) => saved
====
```

What TLC would report (this example has not been run in TLC):

1. Init: playing, not finished, not saved
2. **Finish**: celebrating, finished, not saved
3. **Restart**: playing, finished, **not saved** → `FinishedRunCounts` is broken

That's the bug: Restart during the celebration throws away the score. A normal test only finds it if someone thought to press Restart at exactly that moment.

## Use cases

TLA+ pays off when **the order of events** is the risk, not a single calculation.

| Area | What can go wrong | Example rule |
|---|---|---|
| **Offline sync** | Two devices edit offline, then both sync | No edit is silently lost |
| **Retries** | A request times out but actually succeeded, then retries | A payment is charged at most once |
| **Payments / refunds** | Partial refunds race with each other | Total refunded ≤ amount charged |
| **Booking** | Two people book the last seat at once | A seat is never double-booked |
| **Job queues** | A worker crashes mid-job; the job is picked up again | Every job finishes exactly once |
| **Cross-device notifications** | Read on phone while laptop is offline | A read message never shows as unread again |

## What it's not for

- **UI layout, styling, copy**: no ordering problem.
- **Single calculations** ("is this tax formula right for all inputs?"): use **property tests** (fast-check, Hypothesis), or **Lean** if you need a proof for all inputs.
- **Simple CRUD** with no concurrency: normal tests are enough.
- **Proof the real code is right**: TLA+ checks the *model*. The code can still differ from it.

Rule of thumb: try property tests first; reach for TLA+ when bugs come from timing, retries, crashes or two things happening at once.

## Who decides what

| Part | Who | Why |
|---|---|---|
| **States** | Agent | It reads the code and sees what data exists |
| **Actions** | Agent | It sees the buttons, events, timers and network calls |
| **Size limits** | Agent proposes, you adjust | Tell it only when you know a case matters ("3 devices") |
| **Invariants (rules)** | **You decide**, agent can draft | Code shows what the app *does*, not what it *should* do |

Same idea as "you own the test, Claude owns the code": the invariant is the contract. If restart deleting the score were a deliberate "forfeit" feature, it wouldn't be a bug, and only you know that.

## How to use it with Claude

**Step 1: get the rules in plain English first.**

```text
Read the save/restart logic. List the states and actions you'd model,
and propose invariants in plain English. Don't write TLA+ yet —
I'll confirm the rules first.
```

**Step 2: review the rules.** Keep, reword, remove ("actually, restart *should* forfeit") or add. About 2 minutes.

**Step 3: let it model and check.**

```text
Write the TLA+ spec with those invariants, run TLC, and show me any
counterexample as a numbered list of steps. Then reproduce each
counterexample in the real app before proposing a fix.
```

**Step 4: reproduce, then fix.** Every counterexample must be reproduced in the real app (or a test) before you trust it. The model can be wrong too.

### When to give it more yourself

- **You know a scary case**: "make sure it handles two phones editing offline."
- **A business rule isn't in the code**: legal, money or customer rules ("refunds can't exceed the charge, even across partial refunds").
- **Its rules look too weak**, like "the app doesn't crash." Push for rules about data and money: never lost, never doubled, never negative.

## Related

- [App verification setup checklist](app-verification-setup-checklist.md)
- [Dynamic workflows](dynamic-workflows.md): finder/checker pattern; a counterexample is a finding that still needs checking
