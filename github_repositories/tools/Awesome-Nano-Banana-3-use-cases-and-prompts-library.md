# EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library

[https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library) · list: [Tools](README.md) · captured 2026-12-22

## What it is for

A library of Nano Banana 3 use cases and prompts, each linked to its original post, plus five agent skills that turn the model into finished work (parallax site, Live2D-style character, 2.5D poster, e-commerce image set, interactive relighting). The skills generate images through EvoLink, a paid API from the repo's publisher.

**Use it when:** You are looking for image prompts, or want layered visual assets turned into a web page or video.

## How it works

```mermaid
flowchart LR
  In["Image or one-line idea"] --> K["Skill"]
  K --> NB["Nano Banana 3 via EvoLink: layers"]
  NB --> S["Local scripts: align, render, check"]
  S --> Out["HTML page / video / image set"]
  L["Prompt library"] --> NB
```

## Skills (5)

| Skill | What it does / when to use |
|---|---|
| [`nano-banana-25d-poster`](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library/blob/HEAD/skills/nano-banana-25d-poster/SKILL.md) | Turns one image (product photo, portrait or illustration) into a 2.5D motion poster: Nano Banana 3 (through EvoLink) splits it into 3-5 native transparent PNG layers, a local renderer makes a 60fps parallax video, and th… |
| [`nano-banana-ecom-layers`](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library/blob/HEAD/skills/nano-banana-ecom-layers/SKILL.md) | Turns one product into a full, consistent e-commerce image set with Nano Banana 3 (through EvoLink): a hero photo, the hero split into editable layers (background with hidden areas filled, transparent product, transparen… |
| [`nano-banana-live2d`](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library/blob/HEAD/skills/nano-banana-live2d/SKILL.md) | Turns one character image or a one-line idea into a Live2D-style interactive web character: Nano Banana 3 (through EvoLink) splits the character into pixel-registered transparent part layers, scripts calibrate and audit t… |
| [`nano-banana-parallax`](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library/blob/HEAD/skills/nano-banana-parallax/SKILL.md) | Builds scroll-driven 4K multi-plane 2.5D parallax storytelling websites with Nano Banana 3's native transparency, a Node.js + sharp RGBA pipeline, and Playwright pixel-contrast QA. Images are generated through EvoLink (AP… |
| [`nano-banana-relighting`](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-use-cases-and-prompts-library/blob/HEAD/skills/nano-banana-relighting/SKILL.md) | Turns one night scene (an uploaded photo or a one-line idea) into an interactive relighting web page: Nano Banana 3 (through EvoLink) switches the scene's lights off one at a time, scripts turn each difference into a phot… |

## Agents (0)

_No agents found._
