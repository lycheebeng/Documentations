# HKUDS/Game-Anything

[https://github.com/HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) · list: [Research & understanding](README.md) · captured 2026-12-09

## What it is for

"Play Games. Learn Anything." A harness of 35 skills that has a coding agent build an original browser game whose outcomes follow the real rules of a subject (Big-O sorting, music theory, courtroom evidence…). It covers a whole game-studio pipeline: concept and domain sourcing, art direction, build on a template kernel, audio, level design, balance, playtests by a blind fresh-context player, independent review and release. Each game also ships a headless RL environment for agent training. Needs Node 20.10+ and Python 3.10+.

**Use it when:** You want to turn a topic you're learning or teaching into a playable game rather than a quiz.

## How it works

```mermaid
flowchart LR
  T["Topic to learn"] --> St["ga-start: genre, look, team"]
  St --> D["ga-domain + ga-game-design"]
  D --> AD["ga-art-direction"]
  AD --> B["ga-build (browser game + RL env)"]
  B --> P["Playtest: ga-blind-playtest"]
  P --> Rv["ga-review / ga-art-review (fresh session)"]
  Rv -->|fix| B
  Rv --> Rel["ga-release"]
```

## Skills (35)

| Skill | What it does / when to use |
|---|---|
| [`ga-accessibility`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-accessibility/SKILL.md) | Review and build accessible controls, cues and settings for Game-Anything. Use at the style review, greybox, playable slice and release when checking the design and the real play loop across devices and languages. Not fo… |
| [`ga-animation`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-animation/SKILL.md) | Produce character animation, world VFX and staged sequences for a Game-Anything game. Use when designing motion in the vertical slice, adding action clips and ceremonies, or diagnosing motion in playable builds. Not for… |
| [`ga-art-direction`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-art-direction/SKILL.md) | Set the look of a Game-Anything game before polishing. Show the owner four mock-ups to approve the style. Develop the reference board, style studies and art bible during the greybox and slice, before ga-art-polish. Not f… |
| [`ga-art-polish`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-art-polish/SKILL.md) | Compare live gameplay to the chosen visual target and the reference board, repair the worst defects at their source, and collect evidence for independent art review. Use after ga-art-direction. Not for choosing the initi… |
| [`ga-art-review`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-art-review/SKILL.md) | Independently judge a Game-Anything build against the reference board and the owner's brief. Use a fresh session for a playable slice or final review and write qa/art-review.json for the reviewed round. Not for creating… |
| [`ga-assets`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-assets/SKILL.md) | Import local art and sound into a Game-Anything browser package with ga assets import. Use for rigged GLBs, prop mounts, collision proxies, sprite sheets, seamless WAV loops and asset budgets. Not for choosing visual ref… |
| [`ga-audio`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-audio/SKILL.md) | Choose audio with the style pack, then design interaction sounds, compose adaptive music and mix the browser game. Use for sound designer and composer work from the playable slice through release. Not for visual style re… |
| [`ga-blind-playtest`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-blind-playtest/SKILL.md) | Play a Game-Anything blind pack as a first-time player who has never seen its design or code, and report what happened in playtest.json. Use only inside a folder produced by `npx ga blind-pack`. Not for reviewing require… |
| [`ga-build`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-build/SKILL.md) | Implement a Game-Anything game as static web files on the template kernel with deterministic rules, world input, window.__GA__, a headless RL environment and bilingual play from the first commit. Use at stage 7 of the ha… |
| [`ga-camera-feel`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-camera-feel/SKILL.md) | Tune playable framing, follow, occlusion and event feedback in Game-Anything. Use when the target goes off-screen, the view jitters, or an action lands without a readable consequence. Not for redesigning the art style, m… |
| [`ga-domain`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-domain/SKILL.md) | Source the real rules that drive a Game-Anything game, map them to player decisions and consequences, and test the shared simulation against them. Use when re-theming a template or adding a domain rule to a playable slic… |
| [`ga-economy-balance`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-economy-balance/SKILL.md) | Tune prices, resources, rewards, upgrades and difficulty in a Game-Anything game using ledgers, restricted policies and paired replays. Use when one action dominates, a resource stops mattering or a lead becomes irrevers… |
| [`ga-engine-godot`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-engine-godot/SKILL.md) | Build an original GDScript Game-Anything project for the `--engine godot` route and package its Web export with shared headless rules, bilingual browser controls and the standard gates. Not for native binaries or C# proj… |
| [`ga-engine-unity`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-engine-unity/SKILL.md) | Build an original Game-Anything project for the `--engine unity` route and export a browser-playable WebGL package with deterministic shared rules and the standard gates. Not for native builds or projects that use a brow… |
| [`ga-environment`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-environment/SKILL.md) | Build and evaluate a Game-Anything environment with shared browser and headless rules, tasks, difficulty, seat views, verifiers, and reproducible policy comparisons. Not for rendering or player-facing copy. |
| [`ga-game-design`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-game-design/SKILL.md) | Choose a genre and design a Game-Anything loop whose outcomes follow real domain rules. Use for the concept, first minute, playable decisions, difficulty and endings. Use ga-domain to source the rules. Not for sourcing t… |
| [`ga-input-controls`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-input-controls/SKILL.md) | Design, implement and test stable input bindings for a Game-Anything browser game. Use for keyboard, pointer, touch, gamepad, remapping, stuck controls and phone adaptation. Not for deciding game physics or writing the f… |
| [`ga-level-design`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-level-design/SKILL.md) | Design the opening, encounters, routes, difficulty and rewards for a Game-Anything game. Use after choosing the core activity and genre, and when adding playable levels, cases or cards through JSON. Covers the level edit… |
| [`ga-localization`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-localization/SKILL.md) | Write native Simplified Chinese and English game copy, set tone and glossary, check real layouts and run an independent bilingual play review. Use when building a Game-Anything slice, revising game text or adding a local… |
| [`ga-mod`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-mod/SKILL.md) | Turn something a player wants to learn into a challenge that installs into a game they already own (Minecraft, Civilization VI, Cities: Skylines, GTA V on FiveM, Stardew Valley, Terraria, Skyrim), either as a new mod or… |
| [`ga-multi-seat`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-multi-seat/SKILL.md) | Design local shared-screen, pass-and-play or host-driven multi-seat games in Game-Anything. Use for turn order, simultaneous commitments, seat privacy, fair resolution and replay. Not for online transport, matchmaking or… |
| [`ga-narrative`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-narrative/SKILL.md) | Write the world, cast and words of a Game-Anything game. Develop world laws, character voices, dialogue that acts on game state, environmental storytelling, localized copy and subtitles, portrait and voice direction, rea… |
| [`ga-npc-behavior`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-npc-behavior/SKILL.md) | Design and implement deterministic opponents, allies and autonomous characters in Game-Anything. Use for decision states, public perception, readable intent, navigation and fair difficulty. Not for dialogue writing or tr… |
| [`ga-performance`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-performance/SKILL.md) | Diagnose a slow opening or uneven browser play on laptop and phone. Pick a repeatable route, measure response sizes and frame pacing, and fix the expensive part of the scene. Not for grading a game’s visual direction. |
| [`ga-physics-tuning`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-physics-tuning/SKILL.md) | Tune deterministic movement, forces, contacts and sensors in a Game-Anything game. Use for tunneling, jitter, slopes, friction, braking, jumps and fixed-tick browser/headless parity. Not for camera smoothing, input bindi… |
| [`ga-playtest-research`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-playtest-research/SKILL.md) | Observe where a first-time player gets stuck. Run an uncoached five-minute think-aloud, collect optional local telemetry, and hand the evidence to the newcomer check. Not for replacing consent or observing a player remot… |
| [`ga-procedural-content`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-procedural-content/SKILL.md) | Generate solvable, replayable maps, encounters, or cases for Game-Anything from a seed. Use when variation needs constraints, deterministic retry, seed sampling and inspection of bad rolls. Not for hand-authoring individ… |
| [`ga-production`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-production/SKILL.md) | Turn the chosen activity into a playable Game-Anything slice and grow it through content milestones. Use after concept selection to plan, build, review or resume a game whose domain drives the rules. Not for choosing the… |
| [`ga-qa`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-qa/SKILL.md) | Run the Game-Anything long-session browser diagnostic for resource leaks, missed input, late frame drops, save/restore, language switching and content repetition. Use before handing off a longer playable build. Not for f… |
| [`ga-release`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-release/SKILL.md) | Prepare a local, bilingual store page and showcase kit from real browser play. Use for store copy, key art, titled covers (ga pack), a gameplay GIF, game capsules, screenshot captions, a gameplay trailer, hub media, or r… |
| [`ga-review`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-review/SKILL.md) | Independently judge a Game-Anything build against its frozen requirement contract and knowledge map, writing qa/review.json with a verdict and evidence for every visual and play requirement and a check of the knowledge t… |
| [`ga-save-progression`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-save-progression/SKILL.md) | Build local progress, checkpoints, resume and versioned saves for a Game-Anything game. Use when a run spans sessions, choices persist, a content update changes IDs or recovery must survive a reload. Not for cloud accoun… |
| [`ga-start`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-start/SKILL.md) | Install Game-Anything for your coding host, start an original browser game, or recover an existing playtest and review. Choose a playable genre template, a look and a team, then ask the owner to approve the style and try… |
| [`ga-ux-flow`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/ga-ux-flow/SKILL.md) | Design and check the player experience of a Game-Anything game at studio level - screen state diagram, core-loop interaction cost (pointing-time model, choice-time model), spatial and information flow, first 30 s / 1 min… |
| [`game-anything`](https://github.com/HKUDS/Game-Anything/blob/HEAD/harness/skills/game-anything/SKILL.md) | Make an original browser game whose outcomes follow the real rules of its domain. Use for a new Game-Anything package, owner checkpoints, playable feedback and release. Agent training is enabled by default. Not for quizz… |

## Agents (0)

_No agents found._
