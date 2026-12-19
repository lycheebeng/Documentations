# zlab-princeton-internal/figure-guide

[https://github.com/zlab-princeton-internal/figure-guide](https://github.com/zlab-princeton-internal/figure-guide) · list: [Writing & video editing](README.md) · captured 2026-12-19

## What it is for

Zhuang Liu's figure and table guide for his Princeton lab's research papers. It lists concrete rules: Arial/Helvetica fonts with text close to caption size, vector PDF only (HTML figures go through Chrome `--print-to-pdf` and `pdfcrop`), cropped white space, thin pure-black borders and arrows instead of gray, no bold in diagrams, smaller captions placed below, no vertical lines in tables, and one simple core figure. It also says to show side-by-side comparisons, samples and failure cases, and pseudocode, and to make important figures full width. It is a companion to the lab's writing guide.

**Use it when:** You are making figures or tables for a research paper and want a checklist for a clean, consistent look.

## How it works

```mermaid
flowchart LR
  D["Draft figure / table"] --> R["Check the rules:<br/>fonts, vector PDF, crop,<br/>black lines, captions"]
  R --> T["Tables: no vertical lines"]
  R --> F["Core figure: one simple idea"]
  T --> P["Paper-ready figure"]
  F --> P
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
