# AI 101: Building with Coding Agents

A course and reference for developers who can code but are new to building software with AI coding agents. It distils the notes in `notes/` into one workflow, from idea to merged change.

## Checking the work

**Verification**:
Evidence that a change does what was intended: did we build it right? It comes from running things, such as **Tests**, type checks, the app itself or screenshots.
_Avoid_: testing (as a synonym), QA

**Validation**:
Checking a result against the user's real need or the **Spec**: did we build the right thing? A change can pass **Verification** and still fail validation.
_Avoid_: acceptance (as a synonym), sign-off

**Code review**:
A person or agent reading a change before it merges, to judge correctness, standards and design.
_Avoid_: PR check, audit

**Test**:
An automated check of the project's own code, written as code. **TDD** is one way to produce tests.
_Avoid_: eval (for app code)

**TDD**:
Writing a failing **Test** first, making it pass, then cleaning up (red, green, refactor).
_Avoid_: test-first (as a separate term)

**Eval**:
A measurement of an AI system's behaviour across many cases, as opposed to a **Test** of the app's code.
_Avoid_: benchmark (unless it is a public one), test

## Course structure

**Course**:
The whole body of **Lessons**, ordered by the stages of building a project with an agent.
_Avoid_: library (collides with code libraries), curriculum

**Lesson**:
One stage of the **Course** in one file. It opens with a checklist and stays short enough to use while building.
_Avoid_: module, chapter

**Intake**:
Checking a new **Source note** against the **Course** and proposing changes to **Lessons** for the owner to approve.
_Avoid_: sync, ingest

**Source note**:
A raw note in `notes/` that a **Lesson** cites. Lessons never change it.
_Avoid_: reference, material
