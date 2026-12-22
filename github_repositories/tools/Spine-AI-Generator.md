# funsanity/Spine-AI-Generator

[https://github.com/funsanity/Spine-AI-Generator](https://github.com/funsanity/Spine-AI-Generator) · list: [Tools](README.md) · captured 2026-12-22

## What it is for

A local tool that splits one 2D character illustration into parts, builds the bone hierarchy and mesh weights, and exports Spine resources for Cocos Creator, Unity, LayaAir, Phaser, PixiJS or the Spine editor. The output is an editable starting point with an idle animation, not finished animation. Needs Node 20+ and a vision-model API key; SAM segmentation and inpainting are optional.

**Use it when:** You want to rig a 2D character for skeletal animation without cutting the parts by hand.

## How it works

```mermaid
flowchart LR
  In["Character image"] --> U["Vision model: parts and order"]
  U --> Cut["Cut parts"]
  Cut --> P["Fill hidden areas"]
  P --> B["Bones, mesh, weights"]
  B --> E["Spine export + idle"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
