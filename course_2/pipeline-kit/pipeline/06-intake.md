# Step 06: Intake (living review)

Read `pipeline/00-rules.md` first. Run this when a new note lands in `notes/`.

**Input:** one note path, plus `note-map.md` and every `stages/*/objectives.md`.
**Output:** a report for the user. **Nothing changes until they approve it.**

1. **Screen.** Is the note about building software with coding agents? Check it against these inclusion criteria:
   - it describes a practice, number, rule or tool a builder can apply; and
   - it isn't purely news, a product launch with no practice, or a topic outside software building.

   Propose a `note-map.md` row: `| <path> | included / excluded | <one-line reason> | <A/B/C or mixed> | <stages> |`.
2. **Map.** If the note is included, list which stage objectives it feeds.
3. **Classify each idea** against the stage's existing `facts.jsonl`:
   - **new**: no fact covers it. Propose the fact line.
   - **better**: it replaces a weaker fact, because the grade is higher or the detail is more concrete. Name the fact id it replaces.
   - **duplicate**: an existing fact already says it. Don't add a fact; just mention it.
   - **conflicting**: it contradicts a fact. Show both and the default per the conflict rule in `00-rules.md`.
   - **new objective?**: it doesn't fit any objective. Log it here; don't force it in.
4. **Impact.** List the tutorial and reference lines that would change. Pages get regenerated (steps 03–05) only when the change is approved.

Then run `python course_2/pipeline-kit/gate.py` and confirm the map row is in place.
