# gamedev-skills/awesome-gamedev-agent-skills

[https://github.com/gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) · list: [Tools](README.md) · captured 2026-12-22

## What it is for

82 game development skills plus a router, covering Godot, Unity, Unreal, Bevy, Phaser, three.js, Roblox and more. The router picks what your project needs, and Game Loop turns a rough idea into a playable game and refines it through playtests.

**Use it when:** Building or debugging a game with an agent, from first prototype to publishing on itch.io or Steam.

## How it works

```mermaid
flowchart LR
  Q["Game task"] --> R["router: detect engine and task"]
  R --> E["Engine skills"]
  R --> D["Discipline and genre skills"]
  R --> L["game-loop"]
  L --> P["Playtest and refine"]
  E --> G["Game"]
  D --> G
  P --> G
```

## Skills (83)

| Skill | What it does / when to use |
|---|---|
| [`router`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/router/SKILL.md) | Routes any game-development request to the right skills: detects the engine and the task. |
| [`ai-behavior-trees-utility-ai`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/ai-behavior-trees-utility-ai/SKILL.md) | Engine-neutral behavior tree and utility AI code for NPCs: Blackboard, reactive composites, decorators and response-curve scoring. |
| [`audio-design`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/audio-design/SKILL.md) | Engine-neutral game audio: bus layout, volume in decibels, loudness, ducking, adaptive music and SFX variation. |
| [`camera-systems`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/camera-systems/SKILL.md) | Game camera rigs: 2D follow, deadzones, look-ahead, orbit, first-person look, split-screen, jitter and clipping fixes. |
| [`create-game-assets`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/create-game-assets/SKILL.md) | Plans, generates or sources, and validates consistent game art: style guides, sprites, tilesets, icons and textures, with licence records. |
| [`dialogue-systems`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/dialogue-systems/SKILL.md) | Branching dialogue in Ink, Yarn Spinner or JSON: choices, conditions, variables and localization IDs. |
| [`game-ai`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/game-ai/SKILL.md) | Enemy and NPC AI: picks FSM, behavior tree, utility or GOAP, and builds perception, steering and A* pathfinding. |
| [`game-feel`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/game-feel/SKILL.md) | Adds juice to a working mechanic: screen shake, hit-stop, tweens, squash and stretch, knockback. |
| [`game-ui-ux`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/game-ui-ux/SKILL.md) | HUD and menu flow: scaling between screens, health bars, controller navigation and safe areas. |
| [`game-visuals`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/game-visuals/SKILL.md) | Turns everyday requests for a game's look into lighting, materials, particles and rendering choices. |
| [`input-systems`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/input-systems/SKILL.md) | Input architecture: named actions, stick deadzones, buffered presses and rebinding with conflict checks. |
| [`level-design`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/level-design/SKILL.md) | Level design: player metrics, key and ability gating with a soft-lock check, and pacing. |
| [`performance-optimization`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/performance-optimization/SKILL.md) | Finds and fixes frame-rate problems by measurement: CPU vs GPU bound, draw calls, pooling, GC spikes. |
| [`physics-tuning`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/physics-tuning/SKILL.md) | Physics tuning: fixed timestep, tunnelling, damping, solver iterations and collision layers. |
| [`procedural-gen`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/procedural-gen/SKILL.md) | Procedural generation: seeded RNG, dungeons, wave function collapse, noise terrain and loot tables. |
| [`save-systems`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/save-systems/SKILL.md) | Save and load: what to serialize, slots, autosave, atomic writes and versioned migration. |
| [`shader-programming`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/shader-programming/SKILL.md) | Shader technique in GLSL and HLSL: dissolve, outline, fresnel rim and post effects. |
| [`ebitengine-game`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/ebitengine/ebitengine-game/SKILL.md) | Creates, debugs and packages 2D games in Go with Ebitengine v2. |
| [`card-game`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/card-game/SKILL.md) | Card games and deckbuilders: cards as data, deck zones, a trigger stack and seeded shuffles. |
| [`fps-shooter`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/fps-shooter/SKILL.md) | First-person shooter combat: hitscan vs projectiles, time-to-kill, recoil and lag compensation. |
| [`platformer`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/platformer/SKILL.md) | 2D platformer movement and levels: jumps, coyote time, jump buffering, wall jumps and gap sizing. |
| [`puzzle`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/puzzle/SKILL.md) | Grid and logic puzzles: match-3, Sokoban, unique-solution grids, exact undo and solver-checked levels. |
| [`roguelike`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/roguelike/SKILL.md) | Run-based roguelikes and roguelites: run structure, permadeath, meta-progression and seeded runs. |
| [`rpg`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/rpg/SKILL.md) | RPG progression and combat numbers: stats, XP curves, damage formulas, items and quests. |
| [`survival-crafting`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/survival-crafting/SKILL.md) | Survival-crafting loops: gathering, recipes and tech trees, hunger, spoilage and base building. |
| [`tower-defense`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/tower-defense/SKILL.md) | Tower defense: maze and lane pathing, wave pacing, targeting priorities and gold economy. |
| [`visual-novel`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/genres/visual-novel/SKILL.md) | Visual novels in Ren'Py or any engine: routes and endings, save-anywhere, backlog and skip-read text. |
| [`godot-2d-movement`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-2d-movement/SKILL.md) | Godot 4 CharacterBody2D movement: platformer and top-down motion, slopes, one-way platforms. |
| [`godot-3d-essentials`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-3d-essentials/SKILL.md) | Godot 4 3D scene setup: camera, lights, environment, materials, GridMap and transforms. |
| [`godot-animation`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-animation/SKILL.md) | Godot 4 animation: AnimationPlayer, AnimationTree state machines, sprites and Tweens. |
| [`godot-audio`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-audio/SKILL.md) | Godot 4 audio: stream players, bus layout, volume, polyphony and beat sync. |
| [`godot-csharp`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-csharp/SKILL.md) | C# and .NET in Godot 4, including porting from GDScript. |
| [`godot-export`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-export/SKILL.md) | Exporting Godot 4 projects to desktop, Web and Android. |
| [`godot-gdscript-headless-testing`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-gdscript-headless-testing/SKILL.md) | Runs Godot 4 GDScript tests headless with a runner that exits non-zero on failure, for CI. |
| [`godot-gdscript`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-gdscript/SKILL.md) | GDScript 2.0: static typing, annotations, coroutines and porting 3.x code. |
| [`godot-multiplayer`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-multiplayer/SKILL.md) | Godot 4 multiplayer: ENet host and join, RPCs, spawners and synchronizers. |
| [`godot-nodes-scenes`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-nodes-scenes/SKILL.md) | Godot 4 scene-tree structure: reusable scenes, instancing, autoloads and broken-path checks. |
| [`godot-physics`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-physics/SKILL.md) | Godot 4 physics in 2D and 3D: bodies, collision layers, areas, raycasts and Jolt. |
| [`godot-resources`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-resources/SKILL.md) | Data-driven design with custom Resources and .tres files. |
| [`godot-shaders`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-shaders/SKILL.md) | Godot Shading Language: canvas, spatial and particle shaders, wiring and compile checks. |
| [`godot-signals-groups`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-signals-groups/SKILL.md) | Godot 4 signals and node groups: typed signals, event buses and group calls. |
| [`godot-tilemap`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-tilemap/SKILL.md) | Godot 4 tile maps: TileMapLayer, TileSet, terrain autotiling and runtime edits. |
| [`godot-ui-control`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/godot/godot-ui-control/SKILL.md) | Godot 4 Control nodes for menus and HUDs: anchors, containers, themes and focus. |
| [`bevy-ecs`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/bevy-ecs/SKILL.md) | Builds and debugs Bevy games in Rust: ECS, schedules, states and headless tests. |
| [`defold-core`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/defold-core/SKILL.md) | Builds and debugs Defold games in Lua. |
| [`love2d-core`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/love2d-core/SKILL.md) | Builds and debugs LÖVE (Love2D) 11.x games in Lua. |
| [`pygame-core`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/pygame-core/SKILL.md) | Builds and debugs 2D games in Python with pygame-ce. |
| [`roblox-characters`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-characters/SKILL.md) | Roblox player characters: lifecycle, Humanoid, rigs, respawn and Tools. |
| [`roblox-datastores`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-datastores/SKILL.md) | Roblox data persistence: load, save, session locking and leaderboards. |
| [`roblox-luau`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-luau/SKILL.md) | Writes and debugs Roblox Luau scripts and modules. |
| [`roblox-networking`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-networking/SKILL.md) | Client-server networking and anti-exploit: remote contracts, server authority and rate limits. |
| [`roblox-physics`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-physics/SKILL.md) | Roblox physics: assemblies, constraints, collision groups, raycasts and network ownership. |
| [`roblox-simulator-economy`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-simulator-economy/SKILL.md) | Simulator and tycoon economies: cost curves, income rates, rebirth pacing and egg odds. |
| [`roblox-studio-workflow`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-studio-workflow/SKILL.md) | Editing and testing a Roblox place or Rojo project: where things belong and source of truth. |
| [`roblox-ui`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/other-engines/roblox-ui/SKILL.md) | Roblox UI: scaling, layouts, safe areas, gamepad and touch controls. |
| [`unity-animation`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-animation/SKILL.md) | Unity Animator: states, transitions, blend trees, layers, root motion and IK. |
| [`unity-build-pipeline`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-build-pipeline/SKILL.md) | Building and shipping Unity players: build profiles, IL2CPP, stripping, Addressables and CI. |
| [`unity-build-size`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-build-size/SKILL.md) | Finds and shrinks what makes a Unity build too big. |
| [`unity-csharp-scripting`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-csharp-scripting/SKILL.md) | Writes and fixes Unity C# gameplay scripts. |
| [`unity-input-system`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-input-system/SKILL.md) | Unity Input System: action assets, maps, PlayerInput and control schemes. |
| [`unity-navmesh`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-navmesh/SKILL.md) | Unity pathfinding with AI Navigation: NavMesh baking, agents, links and rebakes. |
| [`unity-physics`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-physics/SKILL.md) | Unity dynamic bodies in 3D and 2D: falling through floors, triggers and raycasts. |
| [`unity-scriptableobjects`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-scriptableobjects/SKILL.md) | Data and decoupling with ScriptableObjects: config assets, shared variables and event channels. |
| [`unity-tilemap-2d`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unity/unity-tilemap-2d/SKILL.md) | Unity 2D tilemaps: Tile Palette, Rule Tiles, runtime edits and tile colliders. |
| [`unreal-behavior-trees`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unreal/unreal-behavior-trees/SKILL.md) | Unreal NPC AI with Behavior Trees, Blackboards, EQS and StateTree. |
| [`unreal-blueprints`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unreal/unreal-blueprints/SKILL.md) | Unreal Blueprint visual scripting: classes, event graphs, interfaces and dispatchers. |
| [`unreal-cpp-gameplay`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unreal/unreal-cpp-gameplay/SKILL.md) | Unreal C++ gameplay: reflection macros, Gameplay Framework, GC-safe pointers and builds. |
| [`unreal-enhanced-input`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unreal/unreal-enhanced-input/SKILL.md) | Unreal Enhanced Input: actions, mapping contexts, bindings and remapping. |
| [`unreal-niagara`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unreal/unreal-niagara/SKILL.md) | Unreal Niagara VFX: systems, emitters, parameters and spawning. |
| [`unreal-packaging`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/unreal/unreal-packaging/SKILL.md) | Packaging and shipping Unreal projects: cooking, pak files and cook logs. |
| [`phaser-arcade-physics`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/web-engines/phaser-arcade-physics/SKILL.md) | Phaser 4 Arcade Physics: movement, colliders, overlaps and bullet pools. |
| [`phaser-core`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/web-engines/phaser-core/SKILL.md) | Sets up and debugs Phaser 4 games, including migration from Phaser 3. |
| [`pixijs-rendering`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/web-engines/pixijs-rendering/SKILL.md) | 2D browser game rendering with PixiJS v8. |
| [`threejs-gltf-loading`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/web-engines/threejs-gltf-loading/SKILL.md) | Loads glTF/GLB models into three.js and plays their animations. |
| [`threejs-materials-lighting`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/web-engines/threejs-materials-lighting/SKILL.md) | three.js materials, lights, shadows, environment lighting and tone mapping. |
| [`threejs-scene-setup`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/web-engines/threejs-scene-setup/SKILL.md) | Sets up and debugs a plain three.js scene: camera, renderer, loop, resize and controls. |
| [`web-game-playtest`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/web-engines/web-game-playtest/SKILL.md) | Playtests a browser game through real inputs and verifies with screenshots, game state and browser errors. |
| [`game-docs`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/workflows/game-docs/SKILL.md) | Writes and maintains a game's design docs, kept true to the code by a checker. |
| [`game-jam`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/workflows/game-jam/SKILL.md) | Plans and ships a game jam entry against a deadline, with a cut list. |
| [`game-loop`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/workflows/game-loop/SKILL.md) | Builds a complete playable game from a short idea, or keeps improving an existing one autonomously. |
| [`itch-publish`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/workflows/itch-publish/SKILL.md) | Publishes and updates games on itch.io with butler. |
| [`prototype-fast`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/workflows/prototype-fast/SKILL.md) | Builds a throwaway prototype to answer one question, or scopes a vertical slice. |
| [`steam-publish`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/workflows/steam-publish/SKILL.md) | Publishes or updates a game on Steam with Steamworks and SteamPipe. |

## Agents (0)

_No agents found._
