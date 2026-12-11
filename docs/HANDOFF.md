# Handoff

## Current state

- Created the project skill `.github\skills\reason_documents\SKILL.md`.
- Purpose: explain why AI engineers choose ideas, techniques, or tools, using
  existing Gemini Hydrogen summaries of YouTube presentations.
- Output includes problems, mechanisms, trade-offs, alternatives, evidence,
  and uncertainty. Stated reasons are separate from inference and background.
- Downloading or re-summarizing the original video is out of scope.
- Recorded the decision in `docs\JOURNAL.md`.

## Verification

`copilot skill list --json` discovered `reason_documents` as an enabled project
skill. End-to-end analysis quality: Not yet verified; no sample was supplied.

## Usage and next step

Run `/reason_documents` with pasted summary text or a document path.
If the current session has not picked up the new skill, use `/skills` to reload it.
Evaluate a representative summary for useful explanations and accurate evidence
labels before treating the output quality as verified.

## Update: reasoning batch (2026-11-29)

- Target `C:\Users\bengchee\AI_learning\AI-learning\notes\youtube` has 0 `.txt` files and 2 `.md` files. (Initially blocked; resolved below.)
- Source notes were not modified.

## Update: reasoning batch resolved (2026-11-29)

- Resolved: the two `.md` notes were treated as the intended inputs (assumption, noted in each output's Confidence Assessment).
- Created in that folder: `Reasoning_AI Writes the Code. So What's Left for Engineers - Laurie Voss, Arize AI.txt` and `Reasoning_Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic.txt`.
- Verified: source SHA-256 hashes unchanged; outputs re-read. Output quality not independently evaluated; claims not externally verified.
- Next step: user reviews the outputs.
- Fixed the journal formatting issue: the Summary table and horizontal rule are now separated by a blank line.

## Update: reasoning model restriction (2026-11-29)

- `reason_documents` now permits only `gpt-6-astra` or `claude-opus-5.5`.
- Analyze directly on either known allowed model; otherwise explicitly select
  Astra for a subagent, or Opus if requested or Astra is unavailable.
- No silent fallback to other models and no global settings changes.
- This is an instruction-based policy, not a runtime model lock.
- End-to-end routing: Not yet verified; confirm during the next analysis run.

## Update: summarization model restriction (2026-11-29)

- `youtube-summarizer` permits only `gemini-4-hydrogen` or `gemini-4-neon`.
- Run directly on either known allowed model; otherwise explicitly request
  Hydrogen for a subagent, or Neon if requested or Hydrogen is unavailable.
- No silent fallback to other models; transcript extraction is unchanged.
- The separate `reason_documents` Astra/Opus restriction remains unchanged.
- Instruction-based policy, not a runtime lock. End-to-end routing:
  Not yet verified; confirm during the next summarization run.

## Update: local Git history (2026-11-29)

- Initialized this directory as a Git repository on `main` with repository-local
  author settings supplied by the user.
- Initial-commit scope: `.github`, `docs`, and `.gitignore`.
- The separate `notes` folder is intentionally left untouched and untracked.
- No remote or push was requested. Use `git log -1` for the commit identity.

## Update: GitHub destination (2026-11-29)

- The user subsequently requested publication to
  `https://github.com/BengChee/Ideas_and_documentations`.
- `origin` points to that public repository; the pre-push branch listing was empty.
- Push scope remains committed skills, docs, and ignore rules; `notes` stays untracked.
- Verify publication by comparing local HEAD with the remote `main` commit.

## Update: notes included in Git (2026-11-29)

- The user expanded the scope to all 19 existing files under `notes`.
- Include the 15 crash-course notes and four YouTube documents unchanged.
- This supersedes the earlier decision to leave notes untracked.
- This request creates a local commit only; pushing the notes is a separate step.

## Update: Markdown reasoning files (2026-11-29)

- The notes commit was subsequently pushed; local and remote main matched before this change.
- Renamed both `notes\youtube\Reasoning_*.txt` files to `.md`, preserving their contents.
- `.github\skills\reason_documents\SKILL.md` now saves reasoning as
  `Reasoning_<source filename stem>.md` beside the source unless another
  destination is specified. Existing outputs are not overwritten without approval.
- Earlier .txt filenames in this handoff and journal describe historical outputs.
- The user requested committing and pushing this change to `origin/main`.

## Update: generated reasoning notes removed (2026-11-29)

- The user explicitly confirmed committing and pushing the deletion of both
  `notes\youtube\Reasoning_*.md` documents.
- Source YouTube summaries and the `reason_documents` skill remain.
- Earlier commits retain the removed analyses; historical entries above describe
  their previous creation and rename.

## Update: YouTube summary UCL4K36SHp0 (2026-11-29)

- Executed `youtube-summarizer` for `https://www.youtube.com/watch?v=UCL4K36SHp0`
  with parent-requested model `gemini-4-hydrogen` (runtime model identity not
  independently verified from within the agent).
- Reused existing Python 3.13.2 and `youtube_transcript_api`; no dependency
  changes were made.
- Saved output in the separate `AI-learning` project:
  `C:\Users\bengchee\AI_learning\AI-learning\notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md`.
- Verified oEmbed metadata (`AI Engineer`), 562 timed English auto-generated
  caption segments (`00:01`–`19:38`), and re-read the saved summary.
- Duration, publication date, visuals, and speaker quantitative claims remain
  unavailable or unverified. No git commit or push was performed.

## Update: repository-local skill outputs (2026-11-29)

- Both `youtube-summarizer` and `reason_documents` now always save Markdown
  outputs in `C:\Users\bengchee\AI_learning\ideas\notes\youtube`.
- Resolve `notes\youtube` from the repository containing the skill, not from
  the input document or shell working directory.
- Summary filenames remain `<Sanitized Video Title>.md`; reasoning filenames
  remain `Reasoning_<source filename stem>.md`.
- This supersedes optional reasoning saves and the earlier external destination.
- The Adobe summary above has not been moved; it remains at its recorded path.
- End-to-end generation with these updated paths: Not yet verified.

## Update: YouTube summary UCL4K36SHp0 saved in ideas (2026-11-29)

- Executed `youtube-summarizer` for `https://www.youtube.com/watch?v=UCL4K36SHp0`
  with parent-requested model `gemini-4-hydrogen` (runtime model identity not
  independently verified).
- Checked for the prior external file at
  `C:\Users\bengchee\AI_learning\AI-learning\notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md`;
  it did not exist on disk, so oEmbed metadata and 562 English auto-caption
  segments (`00:01`–`19:38`) were freshly retrieved via Python 3.13.2 and
  `youtube_transcript_api`.
- Saved the new summary inside this repository at
  `C:\Users\bengchee\AI_learning\ideas\notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md`
  (10,798 characters, 84 lines) and verified by re-reading.
- Duration, publication date, visuals, and speaker quantitative claims remain
  unavailable or unverified. No git commit or push was performed.
