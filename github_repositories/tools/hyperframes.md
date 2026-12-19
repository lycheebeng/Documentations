# heygen-com/hyperframes

[https://github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

HeyGen's open-source AI video editor. You write a video as HTML/CSS/JS and render it to a deterministic MP4. You can edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Skills teach the agent the CLI, the component registry, captions, transitions and title effects, how to remake an existing video, and how to make a personal "Wrapped" video from agent history.

**Use it when:** You want an agent to make or edit a programmatic video such as a product demo, captions, a changelog video or a slideshow.

## How it works

```mermaid
flowchart LR
  B["Brief / footage /<br/>video to remake"] --> A["Agent + hyperframes skills"]
  A --> H["HTML + CSS + JS<br/>timeline composition"]
  H --> REG["Registry blocks<br/>titles, carousels, captions"]
  REG --> P["Preview & tweak frame-exact"]
  P --> R["hyperframes CLI render"]
  R --> MP4["MP4"]
```

## Skills (23)

| Skill | What it does / when to use |
|---|---|
| [`captions-overlay`](https://github.com/heygen-com/hyperframes/blob/HEAD/.agents/skills/captions-overlay/SKILL.md) | Overlay doctrine for captions in HyperFrames videos — the caption MODEL (drop / rail / embed) and the rule that captions are an OVERLAY composited on top of the film, never a reserved bottom band you shift content up to… |
| [`changelog-video`](https://github.com/heygen-com/hyperframes/blob/HEAD/.agents/skills/changelog-video/SKILL.md) | Turn a weekly changelog .md into a finished branded changelog video (square 1080, ~45-60s, Annie VO, animated brand background, mock-UI visualizations, lowkey captions). Use when the user provides a changelog/digest mark… |
| [`cut-the-curve`](https://github.com/heygen-com/hyperframes/blob/HEAD/.agents/skills/cut-the-curve/SKILL.md) | The technique catalog: five velocity-matched SEAMS (zoom-through, INVERSE zoom-through, cut-the-curve, waterfall cut, rack-focus blur-cut) plus the two in-scene techniques — waterfall ENTRY (staggered arrival cascades fo… |
| [`motion-doctrine`](https://github.com/heygen-com/hyperframes/blob/HEAD/.agents/skills/motion-doctrine/SKILL.md) | GATEWAY — load FIRST before composing any HyperFrames animation or video. The high-level motion law that makes a multi-scene video feel like ONE continuous camera move instead of a stack of independently-animated slides.… |
| [`oversized-cursor`](https://github.com/heygen-com/hyperframes/blob/HEAD/.agents/skills/oversized-cursor/SKILL.md) | House-style oversized macOS cursor technique for HyperFrames launch videos. Load whenever a scene involves cursors or a pointer-led action, when kicking off a UI scene, when igniting a morph/transition/typing run with a… |
| [`seam-craft`](https://github.com/heygen-com/hyperframes/blob/HEAD/.agents/skills/seam-craft/SKILL.md) | Render-correctness doctrine for scene-to-scene seams in HyperFrames launch videos — the prerequisites that make transitions composite correctly on the master timeline. Load when assembling the master timeline / index.htm… |
| [`canopy-part-title`](https://github.com/heygen-com/hyperframes/blob/HEAD/registry/blocks/canopy-part-title/SKILL.md) | Leaves sweep through the frame and part to reveal the headline. HyperFrames block, 1920×1080, 12s, 11 variables. |
| [`code-slice-hero`](https://github.com/heygen-com/hyperframes/blob/HEAD/registry/blocks/code-slice-hero/SKILL.md) | A tiled headline surface flips cell by cell under a sweeping depth field to reveal the rear headline. HyperFrames block, 1920×1080, 8s, 18 variables. |
| [`cuboid-carousel`](https://github.com/heygen-com/hyperframes/blob/HEAD/registry/blocks/cuboid-carousel/SKILL.md) | A chain of bevelled cuboids rides a travelling wave as a content carousel. HyperFrames block, 1920×1080, 6.666666666666667s, 40 variables. |
| [`frost-sequence-camera-orbit`](https://github.com/heygen-com/hyperframes/blob/HEAD/registry/blocks/frost-sequence-camera-orbit/SKILL.md) | An orbiting camera follows an ice logo as it breaks apart, reforms into two text moments, and fades. HyperFrames block, 1920×1080, 22.5s, 216 variables. |
| [`glass-shard-title`](https://github.com/heygen-com/hyperframes/blob/HEAD/registry/blocks/glass-shard-title/SKILL.md) | Glass shards fly in through fog and tile themselves into the headline. HyperFrames block, 1920×1080, 12.16s, 19 variables. |
| [`orbit-card`](https://github.com/heygen-com/hyperframes/blob/HEAD/registry/blocks/orbit-card/SKILL.md) | A single feature card orbits a dot sphere on approved Blender camera motion. HyperFrames block, 1920×1080, 10s, 4 variables. |
| [`wireframe-portal-title`](https://github.com/heygen-com/hyperframes/blob/HEAD/registry/blocks/wireframe-portal-title/SKILL.md) | A wireframe portal bursts open, the title comes through, then its letters swap into a second phrase. HyperFrames block, 1920×1080, 8s, 9 variables. |
| [`agent-wrapped`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/community/agent-wrapped/SKILL.md) | Make a personal Wrapped video from local agent history, memories or supplied notes. Use for "make my Wrapped" and similar requests. |
| [`figma`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/figma/SKILL.md) | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connector-assisted motion. Use when the person… |
| [`hyperframes-cli`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/hyperframes-cli/SKILL.md) | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures. |
| [`hyperframes-registry`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/hyperframes-registry/SKILL.md) | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves. Use it before hand-building any named v… |
| [`hyperframes`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/hyperframes/SKILL.md) | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clips, title cards, captions and overlays. Holds t… |
| [`media-use`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/media-use/SKILL.md) | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks - with HeyGen or free local tools, and mix… |
| [`remotion-to-hyperframes`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/remotion-to-hyperframes/SKILL.md) | Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or plain HTML/CSS animation, or renders from M… |
| [`reverse-any-video`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/reverse-any-video/SKILL.md) | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Use to reverse, recreate, remake, replicate o… |
| [`slideshow`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/slideshow/SKILL.md) | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an existing page into one. Use when the person… |
| [`style-sampling`](https://github.com/heygen-com/hyperframes/blob/HEAD/skills/style-sampling/SKILL.md) | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for "an episode of", "in the style of", "sampl… |

## Agents (0)

_No agents found._
