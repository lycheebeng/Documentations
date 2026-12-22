# skill maps

Interactive maps of the skill packs in this repo's catalogue (`github_repositories/`). Each map places a pack's skills on six stages (Plan, Design, Build, Test, Deploy, Maintain) plus an "Anytime" band. Search, filter by platform, pan and zoom on the canvas, and click a stage, category or skill to open its dialog. The dialog covers when to use it, what it is, how it works, an example, what runs behind the scenes, what it calls next, and its sources.

Open `index.html` for the list of maps, or `pstack/index.html` for the pstack map. Each built page is one self-contained file, so it works straight from disk.

The generator and the pstack data come from [super-board](https://github.com/EricTechPro/super-board) by Eric Tech, MIT licensed (see `LICENSE-super-board`). Its live version is <https://erictechpro.github.io/super-board/pstack/>.

## Build a page

Python 3, standard library only:

```bash
python skill-maps/_shared/build_skillmap.py pstack   # writes skill-maps/pstack/index.html
python skill-maps/_shared/sync_explore.py            # refreshes the cards in skill-maps/index.html
python skill-maps/_shared/sync_explore.py --check    # fails if a map is missing from the registry or the cards are stale
```

## Add a map for another repository

1. Make `skill-maps/<id>/map.json`. Use `pstack/map.json` as the schema example. It has these keys:
   - `meta`: `id`, `name`, `version`, `tagline`, `authors`, `sources`, `nav`, `logo`.
   - `stages`: the six stage layers.
   - `categories`: each has `stage`, `chain` (skill ids in trigger order), `principle`, `when`, `chainWhy` and `sources`.
   - `anytime`: skill ids that fit any stage.
   - `skills`: keyed by id. Each has `when`, `whatItIs`, `howItWorks`, `example`, `behindTheScenes`, `calls`, `next`, `platforms` and `sources`.
   - Optional: `chains` and `playbooks`.

   Inside the text, `**bold**`, `==highlight==`, `` `code` `` and `[[skill-id]]` links are rendered.
2. Add an entry to `_shared/maps.json`: `id`, `label`, `short`, `path`, `dir`, `blurb`, `thumb`, `nav`, `logo` and `kind: "map"`. Put the thumbnail and logo under `assets/`.
3. Run the three build commands above.

The pages in `_shared/compare.json` link to each other ("alternatives in other packs"). A link points to a local page only when that pack has an entry in `maps.json`. Otherwise it points to the skill's GitHub source.

## Drill-down maps (`/visual` renderer)

`sop-alternatives/` is a different kind of page: a drill-down map in the style of super-board's [skill map](https://erictechpro.github.io/super-board/skill-map/#view=root). The renderer is vendored in `_visual/` (super-board's `/visual` skill, MIT; see `_visual/THIRD_PARTY_NOTICES.md`).

- **How it drills down.** One model holds shared **nodes** (one per skill) and **views** (one per level). Each view lists the node ids it shows and names its `parent`. A node with `opensView` opens a child view on double-click or Enter. Breadcrumbs, Esc and the browser back button go up a level, and `#view=<id>&node=<id>` deep-links into any view. The same node can sit in many views. Search (Ctrl K) finds it everywhere, and its details strip lists the other views it appears in.
- **The SOP map's levels.** SOP phases → the steps of one phase → every skill for one step, in boxes (`containers`) by fit. Side branches: the debug fork, and the whole-flow tracks, where each track opens its own run order.
- **Prompts.** Each phase view also has a Prompts box: one card per situation in `notes/prompts/suggested-prompts.md`, mapped to a phase by `PROMPT_PHASE` in `build_map.py` (situations 9–12 go to the Anytime prompts branch on the overview). Slash commands from that file's table are split by `CMD_PHASE`. A situation card opens its prompts. Each prompt card has a Prompt tab with the full text and a Copy prompt button. Rebuild after prompt-intake adds prompts.
- **Source of truth.** `github_repositories/SOP-skill-alternatives.md`. Prompts come from `notes/prompts/suggested-prompts.md`. `sop-alternatives/build_map.py` parses its tables into `model.json`, then runs `_visual/scripts/visual.py render`. That searches each view for a layout with no crossing lines, bakes the layout in, and checks every view in headless Chrome. Screenshots go to `.shots/` (gitignored).

```bash
python skill-maps/sop-alternatives/build_map.py             # rebuild after editing the markdown
python skill-maps/sop-alternatives/build_map.py --no-check  # skip the Chrome check
```

Local patches to the vendored renderer:
- Windows Chrome paths and UTF-8 reading of Chrome's output.
- A `prompt` node kind (orange card) and, for nodes with a `prompt` field, a Prompt tab with the full text and a copy button.
- Clicking a card with no wires no longer dims the rest of the view, so boxed alternatives stay readable.
- Double-clicking a card opens its inner view straight away, with a short fade and no zoom into the card. The first click opens the details strip, which can move the map or cover the card. So a double-click within 0.7 s of clicking a card opens that card, wherever the second click lands, and double-clicking never selects text.
- Per-map legend names (`kindLabels`) and card tabs (`kindTabs`). In this map, SOP skill, Installed and Catalogue only replace super-board's own legend names.
