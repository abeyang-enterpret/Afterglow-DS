# Enterpret v8 — Framer

How the v8 system lives in **Framer**: the project, its color and text styles, the `/design-system` page, and the working rules for editing it with an agent through the Framer MCP tools. Builds on the core system in [`DESIGN.md`](DESIGN.md); page layout follows [`DESIGN-web.md`](DESIGN-web.md) as amended in v7 (no page grid, sections separated by space).

## 1. The project

| | |
| --- | --- |
| Project | **Enterpret**, id `Qw9vg1JjoHy4YYDWWuJ7` (workspace "Enterpret") |
| Editor | https://framer.com/projects/Qw9vg1JjoHy4YYDWWuJ7 |
| Published | https://bright-listening-734225.framer.app (production) |
| Pages | `/` Home (empty: Desktop, Tablet, Phone breakpoints) · `/design-system` |
| Fonts | Enterpret Sans (custom upload), DM Mono (Google) |

Other projects in the workspace ("Enterpret Feedback Management", "Arnav Sharma's Portfolio", "Untitled") are older and not part of v8 work.

## 2. Branches

- An agent's first edit in a session auto-creates a branch (named things like `sunlit-plane`, `bright-loop`).
- **Merge every branch into `main` by default** once the work is verified with screenshots, unless told otherwise. Unmerged work is invisible on `main`, which is what gets reviewed.
- Merging is not publishing. Publish the site only on an explicit request.
- If a session reports that its branch "is no longer available", the branch was merged or deleted elsewhere: open the project again and continue on `main`.

## 3. Color styles

Assets → **Colors**, 296 color styles in two folders.

### Enterpret DS v8 (semantic)

The core §1 tokens, named exactly as in `DESIGN.md`, each with its light and dark value. They use the **pinned Tailwind v3 hexes** from core §1, not the v4.3 ramps; switching them to v4.3 is a brand decision (core §13, "Hex vs v4.3").

| Style | Light | Dark |
| --- | --- | --- |
| `color-1` | `#f97316` | `#f97316` |
| `color-2` | `#7c3aed` | `#8b5cf6` |
| `color-3` | `#f59e0b` | `#f59e0b` |
| `color-4` | `#ec4899` | `#ec4899` |
| `button-primary` | `#f97316` | `#f97316` |
| `positive` | `#16a34a` | `#22c55e` |
| `warning` | `#eab308` | `#facc15` |
| `negative` | `#ef4444` | `#ef4444` |
| `white` | `#ffffff` | `#ffffff` |
| `near-black` | `#0c0a09` | `#0c0a09` |
| `neutral-1` … `neutral-10` | stone-50 … stone-950 | mirrored, stone-950 … stone-50 |
| `surface` | `#ffffff` | `#0c0a09` |

`surface` is core's `--cte-surface` (bentos, selected rows and pills). It was added in Framer because a bento on `white` turns into light text on white in dark mode. Use `surface` for raised fills, `white` only where the color itself is white in both modes (a white button on orange, the white swatch).

### Tailwind v4.3 (ramps)

All 25 Tailwind v4.3 families, 50 → 950, one folder per family, named `orange-500`, `stone-100` and so on: red, orange, amber, yellow, lime, green, emerald, teal, cyan, sky, blue, indigo, violet, purple, fuchsia, pink, rose, slate, gray, zinc, stone, mauve, olive, mist, taupe.

- **Source:** `tailwindcss@4.3.5/theme.css` (unpkg), OKLCH converted to sRGB hex with gamut clipping. The results match the v4.3 hexes in core §13 (orange-500 `#ff6900`, violet-500 `#8e51ff`, red-500 `#fb2c36`).
- `zinc-50` and `mauve-50` are `oklch(98.5% 0 none)`: plain `#fafafa`.
- Ramps are light-only (no dark value). Use them for tints, ramps on reference pages and one-off steps; use the semantic styles at every normal use site (core §10).
- `stone-950` from this set is the fixed stone-950 label color on orange (button labels, text on an orange surface), since `neutral-10` flips to stone-50 in dark.

## 4. Text styles

Assets → **Typography** → Headings / Paragraphs / Labels. 15 styles, sizes and line heights from core §2. **Default color is `stone-950`** (`#0c0a09`, the Tailwind ramp style), the same value as `near-black`. It's fixed in both modes, so text on a dark surface sets its color locally (`neutral-10` or `stone-50`).

| Style | Family | Weight | Size / line | Tracking | Tag |
| --- | --- | --- | --- | --- | --- |
| `h1` | Enterpret Sans | 600 | 48 / 48 | +1% | h1 |
| `h2` | Enterpret Sans | 600 | 36 / 36 | +1% | h2 |
| `h3` | Enterpret Sans | 600 | 27 / 27 | +1% | h3 |
| `h4` | Enterpret Sans | 600 | 24 / 24 | +1% | h4 |
| `p1` / `p1+` | Enterpret Sans | 400 / 700 | 36 / 48 | 0% | p |
| `p2` / `p2+` | Enterpret Sans | 400 / 700 | 24 / 36 | 0% | p |
| `p3` / `p3+` | Enterpret Sans | 400 / 700 | 18 / 24 | 0% | p |
| `p4` / `p4+` | Enterpret Sans | 400 / 700 | 14 / 18 | 0% | p |
| `mono-1` | DM Mono | 500 | 14 / 17 | +10%, uppercase | p |
| `mono-2` | DM Mono | 500 | 12 / 14 | +10%, uppercase | p |
| `mono-3` | DM Mono | 500 | 10 / 12 | +10%, uppercase | p |

- The emphasis styles are named **`p1+` … `p4+`** in Framer (the docs' `p1-plus`), renamed by hand. Keep those names.
- **Enterpret Sans is a custom upload** (Site Settings → Fonts, `EnterpretSans-Variable.woff2`). Framer registers it as one variable weight, so weights are set through the `wght` axis (`fontVariationAxes.wght` 400 / 600 / 700), not `fontWeight` alone. Leave `opsz` unset so optical sizing stays automatic.
- No responsive sizes yet: the DS defines none, so the styles have no tablet or phone overrides.
- Backup pairing (Schibsted Grotesk 700 / DM Sans) is no longer in the styles; it's only for places Enterpret Sans can't load (core §2).

## 5. The `/design-system` page

A living reference built entirely from the styles above: no one-off fonts or colors. Order:

1. **Hero:** h1, p2 summary, a row of mono-2 facts. No eyebrow.
2. **Color:** accent and status swatches, the neutral ramp, white / near black / the stone-950 text rule, Tailwind ramps (orange, violet, amber, pink, stone).
3. **Typography:** every style set in itself with its specs, plus type rules, mono caps and the backup pairing.
4. **Space and shape:** spacing scale (color-1 squares at true size), radius scale S, elevation (flat, S, M, L).
5. **Bentos and wells:** both surfaces and a segmented control.
6. **Buttons and links:** default and small buttons, a link, buttons on orange, sizes and states.
7. **Motion, icons and gradients.**
8. **Data visualization:** a neutral bar chart with one color-1 bar and a mono-3 callout.
9. **Do's and don'ts.**
10. **Guides:** one card per companion doc (web, UI, goo, illustrations, slides, apps).

**Layout.** Desktop breakpoint 1200px, `neutral-1` fill, 48px side padding (24px on phone). Sections are 100% wide with a 1080px max, 48px top and bottom padding, 36px between header and content. Section header: h2 on the left, p3 intro in `neutral-6` on the right, both columns min 300px so they stack when narrow. Card sets are grids with an auto-fill minimum column width, 8px gaps (24px for larger cards), so tablet and phone reflow on their own. Phone overrides: side padding, the hero's top padding, and a 280px column minimum on the four grids that use 420–480px on desktop.

**Surfaces in Framer.** Bento: `surface` fill, radius 8, box shadows `0 0 0 1px rgba(0,0,0,0.1)` + `0 1px 2px rgba(0,0,0,0.05)`, padding 24. Well: `neutral-2` fill, radius 8, no shadow. Shadow M and L add their core §4 layers under the same hairline. Hairlines are box shadows, matching core §4; the one CSS-style border is the 1px row divider inside the type specimen.

**Buttons in Framer.** Frames with `htmlTag: button`, 48px (36px small), radius 6 (4 small), 24px (16px) side padding, label p3 (p4). Primary: `button-primary` fill, `stone-950` label, hover fill `#e06814`. Secondary: `neutral-1` fill, `0 0 0 1px #d6d3d1` + shadow S, `neutral-10` label (monochrome, never orange), hover `#f5f5f4`. Hover transitions use the small curve. They're specimens, not a component yet: build a Button component before using buttons on real pages.

## 6. Agent rules (Framer MCP)

Lessons from building the above; they save failed passes.

- **Open the project first** (`open_project`) and reuse the session; a "branch no longer available" error means open it again.
- **Reference text styles by ID**, not by name. `textStylePreset: "h1"` fails; look up `{name: id}` from `getNodesOfTypes("TextStylePresetNode")` first. Color styles go through `tree.token(node)`.
- **Look styles up by name every session**; IDs are stable, but the user may rename (as with `p1+`).
- **Rich text can't take padding.** Wrap it in a frame instead.
- **Bulleted text:** set its color with a patch after the list is built; setting `textColor` on insert of an empty rich-text node fails.
- **Page breakpoints need `height: auto`** with a vertical stack. If the breakpoint reads 200px tall, patch it again.
- **"Siblings too close" linter warnings** with large negative spacing can be stale measurements. Confirm with a screenshot of the whole breakpoint before restructuring.
- **Screenshot every breakpoint** (desktop, tablet, phone) before calling a page done, and fix grids whose minimum column is wider than the phone column (342px).
- **Fonts can't be uploaded through the API.** Custom fonts are added by hand in Site Settings → Fonts, then the styles are switched over.
- **Organize new assets into folders** (Colors / Typography) as they're made.
- **Port only the chosen copy.** When a design carries copy variants for exploration (only when Abe asked for them, core §12, "Copy variants"), in Framer set the chosen option as plain text and drop the rest: no variant array, copy selector, hover marquee or arrows, in the canvas or in a code component. If it's unclear which option was chosen, ask before porting.

## 7. Code components

Prefer the canvas (frames, variants, text and color styles). Write a code component only when the canvas can't do the job: live data, browser APIs, continuous logic. When you do, it must be as easy to adjust as a canvas layer.

### Every parameter is editable without opening the code

- **Expose everything as property controls** (`addPropertyControls`): text, colors, fonts, sizes, spacing, radius, timing, counts, toggles, images, links. If a value could reasonably change, it's a control; nothing tunable stays hard-coded in the source.
- **Use the most direct control type** for each value: `ControlType.String` for copy, `Color` for colors, `Font` for type, `Number` with `min`, `max`, `step` and `unit` (and `displayStepper` for small counts) for sizes and timing, `Enum` with `displaySegmentedControl` for 2–4 choices, `Boolean` for toggles, `Image`, `Link`, `Padding`, `BorderRadius`, `Transition` for motion, `Array` for repeated items.
- **Friendly labels, grouped.** Title every control in plain sentence case ("Bar color", "Gap"), group related ones with `ControlType.Object` (Layout, Type, Colors, Motion), and order them as a designer would scan them: content first, then style, then motion.
- **Good defaults.** Every control has a default that looks right on first insert, so the component works before anyone touches it. Use `hidden` to show a control only when it applies (for example, timing only when animation is on).
- **Auto-size and respond to the canvas.** Support Framer's sizing (`@framerSupportedLayoutWidth` / `Height`) so width and height are set on the canvas, not in code.

### Fonts: the paragraph styles

- Type defaults to the project's paragraph text: **Enterpret Sans, 400**, at the matching style's size and line height. `p3` (18/24) is the default for body and UI text, `p4` (14/18) for dense UI, with the `+` styles (700) for emphasis. Labels use DM Mono 500, uppercase, +10% (`mono-1`–`mono-3`).
- Expose type as `ControlType.Font` with `controls: "extended"`, defaulting to the values above, so the font, weight, size, line height and tracking can be changed or matched to a text style in the properties panel.
- Never ship a component in a font the project doesn't use (no system or Inter fallbacks as the visible default).

### Colors: best match to the existing styles

- Every color default comes from a color style that already exists, matched in this order: the semantic DS v8 styles (`color-1`, `neutral-6`, `surface`, `positive` …, §3) for their roles, then the nearest Tailwind v4.3 ramp step. Never invent a hex.
- When a design calls for a color that isn't a style, pick the **closest existing style by perceptual distance** (compare in OKLCH, not RGB) and use it; note in the control's title or description which style it is ("Bar color · color-1").
- Expose each color as `ControlType.Color` with that style's value as the default, so it can be relinked to the style in the properties panel. Follow the core color rules: text `neutral-10`, muted `neutral-6`, one `color-1` accent, status colors only for status.
- **The site is light-only for now.** The Site Layout breakpoints are fixed `#ffffff`, but `neutral-*` and `surface` flip in dark mode, so components built on them turn dark on a white page (and Framer's canvas often previews in dark). Until the site has a real dark mode, components placed on site pages use the fixed light values: the Tailwind `stone-*` styles (text stone-950, muted stone-500, wells stone-100, page stone-50, strong edge stone-300). Code components that inline colors use those same hexes.

### Panel layout: keep the main panel short

- **The main panel holds the content of the thing itself**: its pieces, eyebrow, subtitle, size, alignment. Everything that's a self-contained sub-part (a CTA, a card's footer, motion settings) goes in its **own `ControlType.Object` popover**, one row in the main panel per sub-part ("Primary CTA", "Secondary CTA"), with its fields (Show, Label, Link, Arrow) inside.
- **Optional parts are easy to switch off.** A text part (eyebrow, subtitle) hides when its field is cleared, with a placeholder saying so ("Leave empty to hide"). A grouped part has a **Show** toggle as its first field. Sub-settings that only apply when something's on use `hidden`.
- **Labels are short and literal.** Use the symbol a designer already reads: `\n` for a line break, not "New Line"; "Size ≤560" for the small-screen size. Segmented controls for 2–4 options.
- **Alignment is Left or Center** (no Right) unless a design needs it, and it moves every part of the block together (eyebrow, title, subtitle, buttons).
- **Ordered content is an `Array` of pieces** with a segmented Type (for the goo title: Chip / Word / `\n`), so a title or list is built in reading order, and per-type fields hide when they don't apply.
- **Changing a control's shape resets instances** (for example, moving flat CTA fields into an Object). Say so when shipping the change, or migrate existing instance values in the same pass.

### Icons: Central Icons by name

- Icons are **Central Icons** (lined, 2px), picked from an **Icon dropdown** of names, never pasted per instance. The code components share one map, `MagicPath/Shared/CentralIcons.tsx` (`CentralIcon`, `CENTRAL_ICON_NAMES`).
- Central isn't an installable Framer icon set and its plugin can't be driven by an agent, so a new icon is added by pasting its SVG from the Central plugin into that map (and the canvas **Central Icon** component, one variant per icon). Don't substitute Lucide or another set.

### When the design moves, keep the real motion

- If a MagicPath design has interaction (the goo title's assemble-in, drag-to-tear and shine), ship it as a **code component that reuses the design's own engine** (`MagicPath/Shared/GooTitle.tsx`) rather than a canvas approximation, and expose the behavior as toggles ("Drag to tear", "Assemble in").
- Static pieces of the same system (a single chip, a button) can still be canvas components.

### Section blocks

- A heading component is a full block, each part optional: **eyebrow** (`mono-2`, color-1, uppercase) → **title** → **subtitle** (`p3`, stone-500, max width ~660px, balanced) → **Primary and Secondary CTAs** (core §7 buttons: 48px, radius 6, 16px apart, primary arrow optional; they stack on phones).
- **v8 headers (2026-11-20), not yet in the component.** Core §3 now makes a header a title + sub in one style, the sub at 50% opacity with no gap, and no eyebrow. Until the Goo Title is updated: leave Eyebrow empty (a reference's eyebrow goes in Title, and its title goes in Subtitle) and don't use Split for new sections. Updating the component (subtitle in the title style with an opacity control, eyebrow field removed) is pending.
- Responsive by **container query** on the component's own width: a separate size for ≤560px instead of breakpoint variants.
- **Two layouts.** *Stacked*: everything in one column, aligned Left or Center. *Split*: eyebrow, title and CTAs in the left column, subtitle in the right column (top-aligned with the title, max width from Subtitle Max); it falls back to Stacked when the component is 720px or narrower, and when there's no subtitle.

### Site sections: a native layout frame, a Goo Title header

Every section on a site page is built from Framer's own layout frames, not a full-width code block:

- **Section** frame: a direct child of the breakpoint, 100% wide, vertical stack, centered, `htmlTag: section`. It owns any full-bleed background (the MagicPath sections sit on `stone-50`), so the fill still reaches the browser edges.
- **Container** frame inside it: 100% wide with a **1280px max width** (the web frame width, web §`.frame`), vertical stack, centered. It carries the section's top padding and the gap between header and content. A design with a Field (the hero) uses the Field's 1920px cap instead.
- **Header** frame inside the Container: 100% wide, with the design's side inset as horizontal padding (48px desktop, 24–32px on tablet/phone), holding a **Goo Title (code)** instance with the section's eyebrow, title, subtitle and CTAs.
- The section's own design (code component) follows the Header in the Container, 100% wide. Once a Goo Title replaces a design's heading, **delete that heading from the design's code** (its JSX, copy constants and CSS) and drop its top spacing in the section wrapper, so there's one heading per section and no dead code.
- **Use the Goo Title wherever the heading is static**, rather than writing more heading code into a section. Keep a design's own heading only when it does something the Goo Title can't yet: words that roll or change with a tab (Sources, Build) or a heading built into an animated hero. Extend the Goo Title when a new heading pattern comes up (the Split layout came from Build's title-left, subtitle-right header).
- Spacing comes from the design: on Home, 112–120px top padding and 56–72px header-to-content gap on desktop, 68–84px and 48–56px on tablet and phone, set as breakpoint overrides on the Container.

## 8. Do's and Don'ts (Framer)

**Do**
- Use the semantic styles at every use site; reach for the Tailwind ramps only for tints and reference material.
- Use `surface` for raised fills so dark mode stays legible.
- Merge to `main` when verified.
- Make every code component fully adjustable from the properties panel (§7).
- Build every page section as Section frame → Container (1280px max) → Goo Title header + the section's content (§7).

**Don't**
- Don't hard-code a tunable value, font or color inside a code component.
- Don't crowd the main properties panel: group sub-parts (CTAs, motion) into their own Object popovers (§7).
- Don't use the flipping `neutral-*` / `surface` styles in site components while the site is light-only (§7).
- Don't type hex values on nodes when a style exists (the button hover fills are the exception until there's a Button component).
- Don't mix the backup pairing into styles that use Enterpret Sans.
- Don't let a section's content run full width: cap it with the Container's max width, not with side padding alone (§7).
- Don't write a new heading into a section's code when the Goo Title can express it (§7).
- Don't port the copy-variant switcher (selector, marquee, arrows) or the unused options; only the chosen copy goes into Framer (§6).
- Don't publish without being asked.

## Changes

- **2026-11-20 (headers).** §7 notes the core header change (title + sub, same style, sub at 50%, no eyebrow) and that the Goo Title component still needs updating to match.

- **2026-11-20 (copy variants). §6 and §8: designs explore copy with five options and an in-design switcher (core §12); in Framer only the chosen option is ported, as plain text, with no switcher.

- **2026-11-18 (site sections).** §7 adds the site section rule: every section is a native Section frame → Container (1280px max, from the web frame) → Header with a Goo Title, followed by the design with its own heading deleted from code. Use the Goo Title wherever the heading is static. The Goo Title gains a Split layout (title and CTAs left, subtitle right). Home's Taxonomy, Automate and Customers headings now use it; Hero, Sources and Build keep their animated headings.

- **2026-11-17 (code component preferences).** §7 adds Abe's general rules from the goo title: a short main panel with sub-parts (CTAs) in their own Object popovers, Show toggles and clear-to-hide text, literal labels (`\n`), Left/Center alignment, ordered content as an Array of typed pieces; Central Icons picked by name; real MagicPath motion via code; the section block (eyebrow, title, subtitle, CTAs); and fixed light `stone-*` colors while the site is light-only.
- **2026-11-17 (near black, text color).** `near-black` is stone-950 `#0c0a09` (was slate-950), matching core §1. Text styles default to `stone-950` instead of `neutral-10`.
- **2026-11-16 (code components).** New §7: code components expose every parameter as grouped property controls with good defaults, so nothing needs editing in code; type defaults to the paragraph styles (Enterpret Sans, p3); colors default to the best-matching existing color style. Do's and Don'ts moves to §8.
- **2026-11-16.** First version. Created the Enterpret Framer project's color styles (20 DS v8 semantic + `surface`, 275 Tailwind v4.3 ramp steps) and 15 text styles; switched headings and paragraphs from the backup pairing to the uploaded Enterpret Sans; built the `/design-system` page with tablet and phone breakpoints; adopted merge-to-main as the default.
