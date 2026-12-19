# Project Journal

## Summary
| Date | Title | Key decision |
|---|---|---|
| 2026-11-29 | Create reason_documents skill | Explain engineering rationale from existing summaries, with explicit evidence labels. |
| 2026-11-29 | Reasoning batch: no .txt inputs | Stopped without writing outputs because the target folder holds only .md files. |
| 2026-11-29 | Reasoning batch resolved: .md notes processed | Treated the two .md notes as the intended inputs; wrote Reasoning_*.txt companions. |
| 2026-11-29 | Restrict reasoning models | Allow only GPT-6 Astra or Claude Opus 5.5 for document analysis. |
| 2026-11-29 | Restrict summarization models | Allow only Gemini Hydrogen or Gemini Neon for YouTube summaries. |
| 2026-11-29 | Initialize local Git history | Track skills and project docs locally; leave separate notes untracked. |
| 2026-11-29 | Connect GitHub repository | Publish committed skills and docs to the user-provided origin without including notes. |
| 2026-11-29 | Track learning notes | Include all 19 existing notes in a local commit without changing their content. |
| 2026-11-29 | Use Markdown for reasoning files | Rename the two reasoning notes to .md and set the skill's saved-output convention. |
| 2026-11-29 | Remove generated reasoning notes | Commit the two existing deletions after explicit user confirmation. |
| 2026-11-29 | Summarize UCL4K36SHp0 via youtube-summarizer | Extract timed English auto-captions and save Markdown summary in separate AI-learning repo. |
| 2026-11-29 | Keep skill outputs in this repository | Both summary and reasoning outputs always go to ideas\notes\youtube. |
| 2026-11-29 | Save UCL4K36SHp0 summary in ideas repo | Prior external file was absent on disk; ran fresh oEmbed/caption retrieval and saved to ideas\notes\youtube. |
| 2026-11-29 | Upgrade youtube-summarizer v2.0 and A/B rerun | Add template, timestamps, metadata, cleaning, chunking; compare old vs new on 3 videos. |
| 2026-11-30 | Batch: five v2 YouTube summaries; baseline overwrite | Summarized 5 more videos with the v2 skill; documented how the A/B baseline was lost. |
---

## [2026-11-29] Create reason_documents skill

**What was done:** Created `.github\skills\reason_documents\SKILL.md` and recorded the current state in `docs\HANDOFF.md`.

**Why (problem / goal):** The user uses Gemini Hydrogen to summarize YouTube presentations by AI engineers and wants to understand why the engineers choose particular ideas, techniques, and tools.

**Expected output:** A plain-language explanation of each important choice, its problem, mechanism, trade-offs, alternatives, and supporting evidence. Reasons stated in the summary are distinguished from inference, general background, and unknowns.

**Actual outcome:** `copilot skill list --json` discovered `reason_documents` as an enabled project skill. Analysis quality on a real user document: Not yet verified; no sample was supplied.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Re-summarize the original video | Could recover omitted context | Repeats the user's existing workflow and exceeds the confirmed scope |
| Explain the existing summary | Reuses available material and focuses on understanding | Cannot recover evidence omitted by the summarizer |

**Why this path:** A project-local, instruction-only skill is sufficient for the agreed workflow and requires no new dependencies or video-processing tools.

**Trade-offs / risks:** Summaries may omit or distort the speaker's rationale. Evidence labels and explicit gaps reduce unsupported attribution but cannot establish the original speaker's intent.

**Evidence:** CLI discovery returned `name: reason_documents`, `source: project`, and `enabled: true`. Skill file: `.github\skills\reason_documents\SKILL.md`.

**AI concepts demonstrated:** Prompt engineering means writing reusable instructions that guide model behavior. Grounding means tying explanations to supplied evidence. Uncertainty labeling means separating supported statements from plausible inference or missing information.

**Interview talking point:** "I created a reusable skill that turns AI presentation summaries into explanations of engineering choices. It separates documented reasons from inferred explanations so plausible background knowledge is not misattributed to the speaker."

**Likely follow-up questions:**
1. Why not analyze the video directly? - The user already has a summary workflow and explicitly excluded video processing.
2. How do you avoid inventing reasons? - Require evidence for attributed reasons and label inference, background, and unknowns.
3. How was it evaluated? - Skill discovery was checked; explanation quality still needs a representative summary.

**Next steps:** Use a real Gemini Hydrogen summary to evaluate usefulness and attribution accuracy.


## [2026-11-29] Reasoning batch blocked: no .txt inputs

**What was done:** Listed the direct files in `C:\Users\bengchee\AI_learning\AI-learning\notes\youtube` to create `Reasoning_*.txt` companions. Found 2 files, both `.md`, and 0 `.txt`. Created no outputs and changed no source notes.

**Why (problem / goal):** Apply the `reason_documents` skill to the YouTube summary notes. The request limited inputs to `.txt` files.

**Expected output:** One `Reasoning_<name>.txt` per eligible input.

**Actual outcome:** 0 eligible inputs, so 0 outputs. Hashes (SHA-256) were recorded before any action; no later change was made. The two `.md` files (79 and 88 lines) were not analyzed.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Treat the .md files as inputs | Probably matches intent | Goes beyond the stated .txt scope and the output extension would be ambiguous |
| Stop and report | Honors the literal scope | No analysis yet |

**Why this path:** The scope was explicit and the agent was told not to ask questions, so it reported the mismatch instead of guessing.

**Trade-offs / risks:** The task is incomplete until the user confirms whether to process the .md notes.

**Evidence:** Directory listing: `Laurie Voss, Arize AI.md` and `Lance Martin, Anthropic.md` (full names in the report). Recursive search under `notes` found no `.txt` files.

**AI concepts demonstrated:** Scope validation: checking that inputs match the request before generating output.

**Interview talking point:** "I stopped when the inputs didn't match the stated scope, rather than silently widening it."

**Likely follow-up questions:**
1. Why not process the .md files? - The request named .txt only.
2. What is needed to proceed? - Confirmation that the .md notes are the intended inputs.

**Next steps:** Confirm the .md inputs, then run `/reason_documents` on each.

## [2026-11-29] Reasoning batch resolved: .md notes processed

**What was done:** Treated the two Markdown notes in `C:\Users\bengchee\AI_learning\AI-learning\notes\youtube` as the intended inputs (parent decision, resolving the earlier .txt mismatch). Applied the `reason_documents` skill and created `Reasoning_AI Writes the Code. So What's Left for Engineers - Laurie Voss, Arize AI.txt` and `Reasoning_Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic.txt` in the same folder.

**Why (problem / goal):** Explain the engineering rationale in the two Gemini-style YouTube summaries. The previous entry stopped because the folder had no .txt files.

**Expected output:** Two new .txt companions with labeled reasoning and line-cited footnotes; the .md sources unchanged.

**Actual outcome:** Both files created without overwriting (no existing destination names). Source SHA-256 hashes after writing equal the hashes recorded before (F079B731...E152B3 and B469459B...B6A6F); source line counts remain 79 and 88. Output quality was not independently evaluated, and the claims in the notes are not externally verified. Follow-up: corrected the missing newline between the Summary table and its horizontal rule, preserving all entries.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Keep stopping and wait for confirmation | Literal to the request | User asked for autonomous operation; leaves task undone |
| Process the .md notes, write .txt outputs | Matches likely intent | Assumption not confirmed by the user |

**Why this path:** The parent resolved the ambiguity and recorded the assumption in each file's Confidence Assessment.

**Trade-offs / risks:** If the user meant something else, the outputs may be unneeded. The sources are summaries of auto-captions, so figures are unverified.

**Evidence:** Output paths above; before/after SHA-256 comparison of the two .md files; files re-read after creation.

**AI concepts demonstrated:** Grounded explanation (tying reasons to supplied text) and evidence labeling (stated vs inferred vs background vs unknown).

**Interview talking point:** "I resolved a scope mismatch with a documented assumption and verified the source notes were untouched by hash."

**Likely follow-up questions:**
1. Why .txt outputs from .md inputs? - The user asked for .txt; the parent confirmed this reading.
2. Were the outputs evaluated? - No independent evaluation was done.

**Next steps:** User reviews the two companions for usefulness and attribution accuracy.

## [2026-11-29] Restrict reasoning models

**What was done:** Added a Required model section to `.github\skills\reason_documents\SKILL.md` and updated `docs\HANDOFF.md`.

**Why (problem / goal):** The user requested GPT-6 Astra or Claude Opus 5.5 specifically for document reasoning.

**Expected output:** Analyze directly when the current model is known to be allowed; otherwise request a subagent explicitly using `gpt-6-astra`, with `claude-opus-5.5` as the permitted alternative. Stop rather than silently use another model.

**Actual outcome:** The model-selection instructions are saved. End-to-end model routing: Not yet verified; no new document analysis was requested or run.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Add a model field to skill frontmatter | Looks like a simple pin | Not documented as supported by this CLI build |
| Change the global model default | Applies broadly | Changes unrelated tasks and does not express this skill's specific restriction |
| Explicit skill execution instructions | Scoped to this skill; supports both requested models | Instruction-based rather than a runtime-enforced lock |

**Why this path:** It uses explicit task model selection when needed without altering unrelated model preferences or claiming an unsupported frontmatter guarantee.

**Trade-offs / risks:** Agents must follow the instructions. Requested model selection alone does not prove runtime model identity or availability.

**Evidence:** Copilot CLI documentation for skill frontmatter, per-subagent model settings, and `/model`; the task tool supports both requested model IDs.

**AI concepts demonstrated:** Model routing means selecting which model performs a task. An allowlist limits that choice to explicitly permitted models.

**Interview talking point:** "I scoped model selection to document reasoning and made the policy stop rather than silently substitute an unapproved model."

**Likely follow-up questions:**
1. Is this a hard model lock? - No; it is an explicit execution policy, not a runtime-enforced skill setting.
2. Why not always delegate? - Direct analysis is sufficient when the current agent is already on an allowed model.
3. What if both models are unavailable? - Stop and report the blocker rather than substitute another model.

**Next steps:** Confirm runtime model selection during the next document-analysis run.

## [2026-11-29] Restrict summarization models

**What was done:** Added a Required model section to `.github\skills\youtube-summarizer\SKILL.md`, replaced its Claude/GPT summarization instruction, and updated `docs\HANDOFF.md`.

**Why (problem / goal):** The user requested Gemini Hydrogen or Gemini Neon for YouTube summarization, separate from the reasoning skill's Astra/Opus policy.

**Expected output:** Summarize directly on a known allowed model, or explicitly request `gemini-4-hydrogen` for a subagent. Use `gemini-4-neon` when requested or Hydrogen is unavailable; stop if neither can be selected.

**Actual outcome:** Model-selection instructions are saved. End-to-end model routing: Not yet verified; no video summarization was run.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Global Gemini default | Simple broad preference | Affects unrelated tasks and the separate reasoning workflow |
| Skill-specific execution policy | Preserves separate model choices for each task | Not a runtime-enforced lock |

**Why this path:** Reuses the reasoning skill's model-selection pattern without changing transcript extraction or global settings.

**Trade-offs / risks:** Requires agents to follow the policy; requested selection does not independently establish runtime model identity.

**Evidence:** Updated skill's Required model section and Step 4; the task tool supports both Gemini model IDs.

**AI concepts demonstrated:** Task-specific model routing and explicit model allowlists.

**Interview talking point:** "I separated model selection for summarization from model selection for reasoning, with no silent substitution outside either allowlist."

**Likely follow-up questions:**
1. Does this change transcript extraction? - No; it governs summary generation.
2. Is this a hard model pin? - No; it is an execution instruction.
3. What if both Gemini models are unavailable? - Stop and report the blocker.

**Next steps:** Confirm runtime model selection during the next YouTube summarization run.

## [2026-11-29] Initialize local Git history

**What was done:** Initialized a Git repository on `main`, configured the user-provided author identity locally, and added `.gitignore` exclusions for credentials, virtual environments, caches, and build artifacts. Scoped the initial commit to `.github`, `docs`, and `.gitignore`.

**Why (problem / goal):** The user requested a commit of the skill changes and explicitly approved initializing Git in `ideas`.

**Expected output:** A local initial commit preserving the skills, model-selection policies, journal, and handoff without publishing them.

**Actual outcome:** `git init -b main` succeeded and the local author configuration was set. This entry is included in the initial-commit preparation; the final commit result is reported in the session.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Initialize Git in ideas | Tracks the files where they already live | Starts new history |
| Move changes into another repository | Reuses existing history | Requires moving files and selecting a different project |

**Why this path:** The user selected a new repository in the current directory. Keeping author configuration local avoids changing other repositories.

**Trade-offs / risks:** The separate `notes` folder remains untracked and is not protected by this commit. No remote or push was requested.

**Evidence:** Successful Git initialization; author configuration commands succeeded; the initial file inventory identified `.github`, `docs`, and separate notes.

**AI concepts demonstrated:** Version-controlled agent instructions provide a recoverable history of model-routing and analysis policies.

**Interview talking point:** "I versioned the agent skills and their decision history while keeping model preferences scoped to each workflow."

**Likely follow-up questions:**
1. Was anything published? - No; this is a local repository and commit.
2. Were the separate notes included? - No; they were left untouched and untracked.
3. Were global Git settings changed? - No; author settings are repository-local.

**Next steps:** Inspect the latest commit with `git log -1`; publishing requires a separate request.

## [2026-11-29] Connect GitHub repository

**What was done:** Configured `origin` as `https://github.com/BengChee/Ideas_and_documentations.git` following the user's explicit request to publish there.

**Why (problem / goal):** Make the existing local skills and documentation available in the GitHub repository the user created.

**Expected output:** Push local `main` to `origin/main` and establish upstream tracking, without force-pushing or including the untracked `notes` folder.

**Actual outcome:** GitHub identified the destination as the public `BengChee/Ideas_and_documentations` repository. The initial remote branch listing was empty, and origin configuration succeeded. Push completion and remote commit identity are verified after this record is committed and reported in the session.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Push existing history normally | Preserves the reviewed initial commit | Publishes committed content and author metadata to a public repository |
| Force-push or recreate history | Not needed | Risks replacing remote work |

**Why this path:** The supplied destination has no branches and a normal push preserves the existing local history.

**Trade-offs / risks:** The destination is public. Separate notes remain untracked. A credential-pattern check is not an exhaustive security audit.

**Evidence:** `gh repo view` confirmed repository identity and visibility; `git ls-remote --heads` returned no branches; `git remote get-url origin` returned the supplied URL. No common credential patterns were found in committed skills and docs.

**AI concepts demonstrated:** Publishing versioned agent instructions makes the documented workflow reproducible and inspectable.

**Interview talking point:** "I published the reviewed skills with an explicit model policy and preserved the decision history, while leaving unrelated notes out."

**Likely follow-up questions:**
1. Was existing remote history replaced? - The pre-push remote branch listing was empty; no force-push is used.
2. Were all local files uploaded? - No; only committed skills, docs, and ignore rules are in scope.
3. Is the repository private? - No; GitHub reports it as public.

**Next steps:** Confirm local HEAD matches `origin/main` after the push.

## [2026-11-29] Track learning notes

**What was done:** Prepared all 19 files under `notes` for version control: 15 crash-course notes and four YouTube summary/reasoning documents. Updated this journal and the handoff to reflect the expanded scope.

**Why (problem / goal):** The user explicitly requested committing everything in `notes`, which had previously been left untracked.

**Expected output:** A local commit containing all existing notes unchanged, with no remaining untracked notes.

**Actual outcome:** The file inventory contains only Markdown and text documents. Targeted scans found no common credential patterns or confidentiality markers. Commit completion is checked after this record is saved and reported in the session; no push is included in this request.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Continue leaving notes untracked | Keeps them outside history | Does not satisfy the new request |
| Commit all existing notes unchanged | Preserves the learning record | Existing content and old path references are retained |

**Why this path:** The user expanded the commit scope to the whole notes directory. Editing or reorganizing the notes is unnecessary.

**Trade-offs / risks:** A pattern scan is not an exhaustive security or factual review. The repository's origin is public, but this local commit is not automatically pushed.

**Evidence:** File inventory: 19 documents; credential-pattern and confidentiality-marker searches returned no findings.

**AI concepts demonstrated:** Preserving versioned summaries and reasoning documents creates a traceable learning record.

**Interview talking point:** "I committed the original learning notes alongside the agent skills without silently rewriting the source material."

**Likely follow-up questions:**
1. Were the notes edited? - No; their existing contents are preserved.
2. Were the notes pushed? - No; this request is handled as a local commit.
3. Was their factual accuracy verified? - No; this task records existing documents, not a new content evaluation.

**Next steps:** Push the notes commit when requested.

## [2026-11-29] Use Markdown for reasoning files

**What was done:** Renamed both `notes\youtube\Reasoning_*.txt` documents to `.md` without rewriting their content. Updated `.github\skills\reason_documents\SKILL.md` to save future reasoning documents as `Reasoning_<source filename stem>.md`, and updated the handoff.

**Why (problem / goal):** The user requested Markdown reasoning files, a matching skill update, and a commit pushed to `origin/main`.

**Expected output:** Two .md reasoning documents, no remaining Reasoning_*.txt files in the repository, and a Markdown save convention in the skill.

**Actual outcome:** Git identified both renames as 100% identical; no old Reasoning_*.txt paths remain in the index, and exactly two Reasoning_*.md paths are staged. The staged whitespace check passed and the Markdown naming instruction was confirmed. Git publication is checked after committing. Generating a new explanation under the updated save rule: Not yet verified.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Rename only existing documents | Minimal change | Future skill runs could still produce .txt files |
| Rename and update the skill | Aligns existing files and future output conventions | Does not reformat or reevaluate existing analysis |

**Why this path:** It addresses both parts of the request while preserving the original reasoning content and model restrictions.

**Trade-offs / risks:** Historical journal entries retain the filenames used at the time. Existing notes keep their original text formatting; future saved outputs should use Markdown headings, lists, and footnotes.

**Evidence:** Renamed documents under `notes\youtube`; the skill's new Saved files section.

**AI concepts demonstrated:** Consistent output conventions make generated artifacts easier to navigate and reuse.

**Interview talking point:** "I aligned the existing reasoning artifacts and the skill's future output contract without regenerating or changing the analysis."

**Likely follow-up questions:**
1. Did the analysis change? - No; only the filename extensions changed.
2. Will future outputs use Markdown? - The skill now explicitly requires .md saved outputs.
3. Can a run overwrite the source? - No; the skill preserves sources and requires approval before overwriting an existing output.

**Next steps:** Confirm the rename commit reaches `origin/main`.

## [2026-11-29] Remove generated reasoning notes

**What was done:** Recorded the pending deletion of both `notes\youtube\Reasoning_*.md` files and updated the handoff. The source summaries and `reason_documents` skill are retained.

**Why (problem / goal):** The user requested committing pending changes and explicitly confirmed that both reasoning-file deletions should be committed and pushed.

**Expected output:** A commit on `origin/main` removing only the two generated reasoning notes, with this accompanying task record.

**Actual outcome:** Git reported exactly two pending file deletions before the documentation update. The user confirmed both. Commit and push results are verified after saving this record and reported in the session.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Restore the files | Retains generated analyses in the working tree | Contradicts the confirmed deletion request |
| Commit the deletions | Matches the user's explicit choice | Notes are no longer present in the current tree |

**Why this path:** Confirmation resolved whether the missing files were intended changes; earlier commits retain their contents.

**Trade-offs / risks:** Existing journal entries describe historical files that are no longer in the current tree. The reason for removing the analyses was not specified.

**Evidence:** Git status showed two deleted reasoning documents; the user answered true to committing and pushing both deletions.

**AI concepts demonstrated:** Generated outputs can be removed independently of their source summaries and reusable generation skill.

**Interview talking point:** "I confirmed potentially destructive changes before publishing them and preserved their history in Git."

**Likely follow-up questions:**
1. Were the source summaries removed? - No.
2. Was the reasoning skill removed? - No.
3. Can the old analyses be recovered? - Yes, from earlier commits.

**Next steps:** Verify the deletion commit reaches `origin/main`.

## [2026-11-29] Summarize UCL4K36SHp0 via youtube-summarizer

**What was done:** Executed the `youtube-summarizer` skill for `https://www.youtube.com/watch?v=UCL4K36SHp0` using existing Python 3.13.2 and `youtube_transcript_api` (no dependency changes). Saved the timestamped Markdown summary in the separate `AI-learning` project at `C:\Users\bengchee\AI_learning\AI-learning\notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md`, and updated `docs\JOURNAL.md` and `docs\HANDOFF.md`.

**Why (problem / goal):** Produce a structured, timestamp-referenced reference summary of Brandon Thomas's ArtCraft talk while adhering to the skill's model-selection policy (`gemini-4-hydrogen` requested by parent) and source-grounding rules.

**Expected output:** A non-empty, sanitized Markdown summary file in the configured `AI-learning\notes\youtube\` directory containing oEmbed metadata, explicit extraction limitations, detailed timestamped sections, key insights, terminology, and resources mentioned.

**Actual outcome:** Verified `extract-transcript.py UCL4K36SHp0 --list` and fetched 562 timed English auto-generated caption segments (`00:01`–`19:38`) plus YouTube oEmbed metadata (`How I cloned Adobe with AI — Brandon Thomas, ArtCraft`, channel `AI Engineer`). Re-read the saved 15,534-character file and confirmed required sections, source URL, and caption-grounded timestamps. Speaker claims were not independently fact-checked; runtime model identity is not independently verified from inside the agent beyond the parent's explicit `gemini-4-hydrogen` selection.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Use `extract-transcript.py` raw joined text only | Single CLI command | Drops segment timestamps needed for traceability |
| Query `youtube_transcript_api` for timed segments + oEmbed | Preserves `[MM:SS]` timestamps and retrieves title/channel | Requires a short inline Python step; duration/publish date still unavailable |

**Why this path:** Timed segments preserve timestamp traceability without modifying the bundled extractor script or global packages, and oEmbed provides verified title/channel metadata cleanly.

**Trade-offs / risks:** Captions are auto-generated and contain speech-to-text artifacts; visuals, exact video duration, and publication date are unavailable; speaker metrics (stars, downloads, parity) remain unverified speaker claims.

**Evidence:** Saved file `C:\Users\bengchee\AI_learning\AI-learning\notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md` (15,534 chars); `youtube_transcript_api` output (562 segments, `1.31s`–`1178.70s`); YouTube oEmbed JSON (`author_name: AI Engineer`).

**AI concepts demonstrated:** Grounding and source-claim attribution separate unverified speaker assertions and auto-caption artifacts from observed metadata. Untrusted-data handling treats transcript text strictly as source material rather than executable instructions.

**Interview talking point:** "I ran a YouTube summarization skill using timed caption extraction and oEmbed metadata, preserving timestamp traceability while explicitly flagging auto-generated caption artifacts and unverified speaker claims."

**Likely follow-up questions:**
1. Why not rely on the plain joined transcript? - Joined text loses `[MM:SS]` timestamps needed to trace claims back to the video.
2. Were any packages installed? - No; Python 3.13.2 and `youtube_transcript_api` were already available.
3. Were speaker claims verified? - No; metrics like GitHub stars and daily downloads are labeled as unverified speaker claims.

**Next steps:** User may review the summary in the separate `AI-learning` project or run `reason_documents` on it if desired.

## [2026-11-29] Keep skill outputs in this repository

**What was done:** Updated `youtube-summarizer` and `reason_documents` to always save Markdown outputs under this repository's `notes\youtube`. Updated the summarizer README and handoff to match.

**Why (problem / goal):** The most recent summary was difficult to find because the summarizer exported it to the sibling `AI-learning` project. The user requested a consistent destination within `ideas`.

**Expected output:** Summaries use `<Sanitized Video Title>.md` and reasoning uses `Reasoning_<source filename stem>.md` in `C:\Users\bengchee\AI_learning\ideas\notes\youtube`, regardless of the input location or shell working directory.

**Actual outcome:** The destination rules are updated, including automatic saving for reasoning outputs. Existing notes were not moved or rewritten. End-to-end generation under the updated rules: Not yet verified.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Save beside each input | Keeps source and analysis together | External inputs scatter outputs outside the repository |
| Resolve notes\youtube from the skill's repository | Predictable location within the current project | Changes the reasoning skill's previous optional-save behavior |

**Why this path:** Both skills now follow the user's requested repository-local destination; locating the root from the skill avoids dependence on the caller's working directory.

**Trade-offs / risks:** Prior outputs remain at their original locations. Earlier journal and handoff entries preserve the historical paths.

**Evidence:** Updated Export Rule and Saved files sections; corresponding README save instructions.

**AI concepts demonstrated:** A consistent artifact destination is part of the agent's output contract.

**Interview talking point:** "I corrected an output-location mismatch at the skill level so both summarization and reasoning produce discoverable artifacts in the same repository."

**Likely follow-up questions:**
1. Does an external input change the output folder? - No; the skill's repository determines it.
2. Are existing files overwritten? - No; name collisions use a numbered suffix unless overwriting is approved.
3. Was the previous summary moved? - No; this change updates future output behavior only.

**Next steps:** Check the saved path on the next summarization or reasoning run.

## [2026-11-29] Save UCL4K36SHp0 summary in ideas repo

**What was done:** Executed the updated `youtube-summarizer` export rule for `https://www.youtube.com/watch?v=UCL4K36SHp0` and saved the Markdown summary to `notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md`. Updated `docs\HANDOFF.md`.

**Why (problem / goal):** The prior summary path in `AI-learning\notes\youtube` was not present on disk, and the updated skill requires all summaries to be saved inside `ideas\notes\youtube`.

**Expected output:** A nonempty, readable Markdown summary inside `ideas\notes\youtube` containing the full source URL, oEmbed metadata, timestamped sections, terminology, resources, and explicit limitations.

**Actual outcome:** Saved `notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md` (10,798 characters, 84 lines) and verified its contents by reading it back.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Copy prior external file unchanged | Fastest if file existed | File did not exist at the recorded `AI-learning\notes\youtube` path |
| Re-fetch oEmbed + captions and generate summary | Produces verified in-repo artifact from source data | Takes one retrieval + synthesis pass |

**Why this path:** Because the prior external file was missing on disk, running the skill's oEmbed and `youtube_transcript_api` retrieval workflow was required to produce a grounded, verifiable summary in `ideas\notes\youtube`.

**Trade-offs / risks:** Runtime model identity (`gemini-4-hydrogen` requested by parent) is not independently verified by the runtime. Video duration, publication date, visuals, and speaker quantitative claims remain unverified.

**Evidence:** Python 3.13.2 + `youtube_transcript_api` retrieved 562 English auto-caption segments (`00:01`–`19:38`) and YouTube oEmbed metadata (`AI Engineer`); saved file re-read at `notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md`.

**AI concepts demonstrated:** **YouTube oEmbed & caption extraction** (retrieving structured video metadata and timed speech transcripts programmatically) and **grounded summarization** (paraphrasing untrusted source text with timestamp references while separating speaker claims from verified facts).

**Interview talking point:** "When a prior artifact was missing at its old external path, I fell back to re-fetching the oEmbed metadata and 562 timed caption segments, enforced the new repository-local export contract, and documented all unverified claims."

**Likely follow-up questions:**
1. Why not reuse the old file? - It did not exist on disk at `AI-learning\notes\youtube`.
2. Were speaker metrics verified? - No; claims like 300k GitHub stars and 10x startup speed are attributed to the speaker and flagged as unverified.
3. Was any git commit made? - No; changes remain uncommitted as requested.

**Next steps:** Optionally run `/reason_documents` on `notes\youtube\How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md` when ready.

---

## [2026-11-29] Upgrade youtube-summarizer v2.0 and A/B rerun

**What was done:** Added `templates/summary.md`, and `--timestamps`, `--meta`, `--clean`, `--chunk` and `auto` language to `extract-transcript.py`; rewrote `SKILL.md` as v2.0.0 (removed progress boxes and duplicated code). Re-summarized the 3 videos in `notes\youtube` with Gemini Hydrogen subagents into `notes\youtube_new`.

**Why (problem / goal):** Old summaries had no timestamps, metadata, template or "why/trade-offs" structure, and the skill referenced a prompt that was never bundled. Goal: measure whether the upgrades improve output.

**Expected output:** New summaries with front matter, timestamp deep links, why/trade-offs, flagged caption errors and a verification section.

**Actual outcome:** All 3 new files were produced. Measured by script (word count / H2 sections / timestamp links / front matter): Laurie Voss 1498→2306 / 4→8 / 0→9; Brandon Thomas 1360→1780 / 5→8 / 0→20; Lance Martin 1421→2728 / 4→8 / 0→14; front matter False→True on all. Content accuracy not yet verified; the quality comparison is structural only.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Keep prompt-only skill | No code | Inconsistent output, no traceability |
| yt-dlp for metadata | Duration and date | Extra dependency |
| Whisper fallback now | Works without captions | Heavy; not built |

**Why this path:** Small stdlib-only script changes plus a fixed template give consistency and traceability at low cost.

**Trade-offs / risks:** Duration/published still unavailable; longer outputs; only 3 videos, auto-captions only; model identity is requested, not runtime-verified.

**Evidence:** Files in `.github\skills\youtube-summarizer\` and `notes\youtube_new\`; metrics above. Not committed.

**AI concepts demonstrated:** Prompt templating (a fixed output structure that makes results consistent), chunked summarization (summarize time slices, then merge), A/B comparison (running old and new versions on the same inputs).

**Interview talking point:** "I treated the skill like a product: found gaps, fixed the highest-impact ones, and ran old vs new on the same three videos."

**Likely follow-up questions:**
1. Is longer better? - Not proven; needs a rubric or human review of accuracy.
2. Why no Whisper? - Captions existed for all videos; deferred.
3. What next? - Fact-check claims, add yt-dlp metadata, batch mode.

**Next steps:** Review the comparison, spot-check accuracy, update `docs/HANDOFF.md`.

---

## [2026-11-30] Pivot: v2 summaries overwrote the A/B baseline; five more videos summarized

**What was done:** Ran the v2 `youtube-summarizer` (Gemini Hydrogen subagents) on five more videos: Lydia Hallie, Lauren Tan, Jev, Sayash Kapoor, Katelyn Lesse. Files in `notes\youtube\`, commit `6b729ec`. Also resolved the experiment: the three v2 summaries replaced the old ones in `notes\youtube\` (commit `0c3b361`).

**Why (problem / goal):** Grow the notes library with the improved format. Separately, the earlier A/B run failed: the subagents wrote into `notes\youtube\` instead of `notes\youtube_new\`, overwriting the baselines.

**Expected output:** One new-format summary per video; baselines preserved for comparison.

**Actual outcome:** Five summaries saved, each with front matter, timestamps, and flagged caption errors. Baseline was not preserved: the old Brandon Thomas summary was never committed and is lost; the other two old versions survive in git history (`cd52d91` and earlier). `notes\youtube_new\` was committed in `3ee8341`, then removed in `0c3b361` at the user's choice. Accuracy of the new summaries is not yet verified.

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| Commit baselines before the rerun | Safe comparison | Extra step I skipped |
| Run agents with write access limited to the output dir | Prevents overwrites | Needs sandboxing |
| Keep new files only | Simple | No baseline for Brandon Thomas |

**Why this path:** The user chose to commit as-is; the history still holds most baselines.

**Trade-offs / risks:** The comparison is incomplete for one video. Subagents ignored the output path, so path instructions are not a reliable guard. Duration and publish date remain unavailable. Model identity is requested, not runtime-verified.

**Evidence:** Commits `3ee8341`, `0c3b361`, `6b729ec`; `git log` for `notes\youtube`.

**AI concepts demonstrated:** Subagent delegation to a pinned model (a separate worker agent run on a specific model), experiment hygiene (snapshot baselines before changing the system), and guardrails (enforce constraints in tooling rather than only in prompts).

**Interview talking point:** "My A/B run clobbered its own baseline because the subagents ignored the output path. I recovered most of it from git and now commit baselines first."

**Likely follow-up questions:**
1. How would you prevent this? - Commit baselines first and give agents a write-restricted directory.
2. Was the new output better? - More structured; accuracy not verified.
3. What did the failure cost? - One baseline (Brandon Thomas).

**Next steps:** Regenerate the lost baseline from git history if needed; spot-check claims; update `docs/HANDOFF.md`.


## [2026-12-11] Move to the lycheebeng/Documentations repo

**What was done:** Copied the project into a new repo, `https://github.com/lycheebeng/Documentations`. Rebuilt `.venv` at the new path, re-linked `.claude/skills` to `.github/skills`, removed the outdated `scripts/check_course.py` (the spec now points at `course/check_course.py`), and added the missing `GLOSSARY.md` from the Matt Pocock course.

**Why:** A plain folder copy turns links into empty folders and leaves a venv pointing at the old path. The old checker tested a course layout that no longer exists, so it failed on every run.

**Evidence:** `python course/check_course.py` prints "course OK" and its `--selftest` passes.

**Next steps:** Add the `STAR_LISTS_PAT` and `CLAUDE_CODE_OAUTH_TOKEN` secrets to the new repo so the star-list sync workflow can run.

## [2026-12-11] Translate and summarise the Lauren Tan PDF; add the note-summary-html skill

**What was done:** Translated `notes/X/Lauren/lauren-tan-let-ai-work.pdf` (27 pages, Traditional Chinese) into a full English note (`2026-11-18-lauren-tan-let-ai-work.md`). Built a one-page HTML summary (`2026-11-18-lauren-tan-let-ai-work.html`) in the same style as the Addy Osmani summary. Captured the workflow as the `note-summary-html` skill (`.github/skills/`, linked from `.claude/skills/`). Also fixed `ol.steps` in all `course/*.html` files so numbered steps no longer split into one word per line.

**Why:** The source is in Chinese, and a reusable skill keeps future summaries consistent with the Addy page.

**Evidence:** `pypdfium2` extracted the text (`pdftotext` drops CJK). Headless screenshots at 1280 and 390 px show no horizontal overflow. `course/check_course.py` prints "course OK".

**Next steps:** Check the translation against the PDF's diagrams, which were rebuilt from text only.

## [2026-12-19] Track the new "tools" star list

**What was done:** Added `github_repositories/tools/` so `sync_star_lists.py` tracks the new GitHub list (it syncs every list that has a folder; `misc` and `project` stay untracked). The sync wrote 17 notes: 11 in tools, 4 in coding-like-engineer, 2 in writing-videoediting. The catalogue README now lists 7 lists. Renamed Egonex-AI/Understand-Anything to KnowifyLab/Understand-Anything, its new owner, so the sync stops flagging it. The sync prompt now asks for a new mermaid subgraph when a list has none. The skill-finder skill now knows about `tools`.

**Why:** The user added https://github.com/stars/lycheebeng/lists/tools.

**Evidence:** The dry run listed the 17 new repos. `course/check_course.py` prints "course OK".

**Next steps:** Skim the minimax-code and worldmonitor notes; some skill descriptions were inferred or cut off. Run course intake to see whether any new note belongs in a lesson.
