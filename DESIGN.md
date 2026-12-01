---
name: Enterpret v8
version: 8
source: v5 DESIGN.md, with the v6 decisions (2026-10-30, 2026-11-02), the v8 ember trial (2026-11-05) and the return to orange (2026-11-06) — orange primary, violet secondary, amber and pink supporting, on a stone 50 → 950 ramp in both modes; white and near black (stone-950, 2026-11-17) as their own tokens; text stone-950 by default, never pure black; separate button token, no eyebrows, radius scale S, three-step shadow scale (S on raised elements); Enterpret Sans for titles and body
modes: [light, dark]
palette: Tailwind CSS v4.3 default colors (names and OKLCH); hex values below are the pinned sRGB values
colors:
  light:
    color-1: "#f97316"   # orange-500 · primary: text accents, links, chart indicator
    color-2: "#7c3aed"   # violet-600 · secondary: gradients, supporting accents
    color-3: "#f59e0b"   # amber-500 · supporting accent (2.06:1 on page: fills and marks, not text)
    color-4: "#ec4899"   # pink-500 · supporting accent (3.38:1 on page: AA large only)
    button-primary: "#f97316"   # orange-500 · primary button fill (stone-950 label); independent of color-1
    positive: "#16a34a"   # green-600 · data: good / up / resolved
    warning: "#eab308"   # yellow-500 · data: caution / watch
    negative: "#ef4444"   # red-500 · data: bad / down / spike
    white: "#ffffff"   # own colour, outside the ramp · bentos and raised surfaces
    near-black: "#0c0a09"   # stone-950 · "black" always means this, both modes; same value as default text
    neutral-1: "#fafaf9"   # stone-50 · page
    neutral-2: "#f5f5f4"   # stone-100
    neutral-3: "#e7e5e4"   # stone-200
    neutral-4: "#d6d3d1"   # stone-300
    neutral-5: "#a8a29e"   # stone-400
    neutral-6: "#78716c"   # stone-500
    neutral-7: "#44403c"   # stone-700
    neutral-8: "#292524"   # stone-800
    neutral-9: "#1c1917"   # stone-900
    neutral-10: "#0c0a09"   # stone-950
  dark:   # the light stone ramp mirrored; same orange primary, violet secondary
    color-1: "#f97316"   # orange-500 · primary: text accents, links, chart indicator
    color-2: "#8b5cf6"   # violet-500 · secondary
    color-3: "#f59e0b"   # amber-500 · supporting accent (9.20:1 on page)
    color-4: "#ec4899"   # pink-500 · supporting accent (5.60:1 on page)
    button-primary: "#f97316"   # orange-500 · stone-950 label (same as light)
    positive: "#22c55e"   # green-500
    warning: "#facc15"   # yellow-400
    negative: "#ef4444"   # red-500
    white: "#ffffff"   # own colour, outside the ramp
    near-black: "#0c0a09"   # stone-950 · same in both modes
    neutral-1: "#0c0a09"   # stone-950 · page
    neutral-2: "#1c1917"   # stone-900
    neutral-3: "#292524"   # stone-800
    neutral-4: "#44403c"   # stone-700
    neutral-5: "#78716c"   # stone-500
    neutral-6: "#a8a29e"   # stone-400
    neutral-7: "#d6d3d1"   # stone-300
    neutral-8: "#e7e5e4"   # stone-200
    neutral-9: "#f5f5f4"   # stone-100
    neutral-10: "#fafaf9"   # stone-50
typography:
  h1:      { textWrap: balance, font: heading, family: "Enterpret Sans", weight: 600, size: 48px, lineHeight: 48px, letterSpacing: 0em }
  h2:      { textWrap: balance, font: heading, family: "Enterpret Sans", weight: 600, size: 36px, lineHeight: 36px, letterSpacing: 0em }
  h3:      { textWrap: balance, font: heading, family: "Enterpret Sans", weight: 600, size: 27px, lineHeight: 27px, letterSpacing: 0em }
  h4:      { textWrap: balance, font: heading, family: "Enterpret Sans", weight: 600, size: 24px, lineHeight: 24px, letterSpacing: 0em }
  h5:      { textWrap: balance, font: heading, family: "Enterpret Sans", weight: 600, size: 18px, lineHeight: 24px, letterSpacing: 0.01em }
  p1:      { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 400, size: 36px, lineHeight: 48px, letterSpacing: 0em }
  p1-plus: { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 700, size: 36px, lineHeight: 48px, letterSpacing: 0em }
  p2:      { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 400, size: 24px, lineHeight: 36px, letterSpacing: 0em }
  p2-plus: { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 700, size: 24px, lineHeight: 36px, letterSpacing: 0em }
  p3:      { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 400, size: 18px, lineHeight: 24px, letterSpacing: 0em }
  p3-plus: { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 700, size: 18px, lineHeight: 24px, letterSpacing: 0em }
  p4:      { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 400, size: 14px, lineHeight: 18px, letterSpacing: 0em }
  p4-plus: { textWrap: pretty, maxWidth: 66ch, font: brand, family: "Enterpret Sans", weight: 700, size: 14px, lineHeight: 18px, letterSpacing: 0em }
  mono-1:  { font: data, family: "DM Mono", weight: 500, size: 14px, lineHeight: 17px, letterSpacing: 0.1em, textTransform: uppercase }
  mono-2:  { font: data, family: "DM Mono", weight: 500, size: 12px, lineHeight: 14px, letterSpacing: 0.1em, textTransform: uppercase }
  mono-3:  { font: data, family: "DM Mono", weight: 500, size: 10px, lineHeight: 12px, letterSpacing: 0.1em, textTransform: uppercase }
introductionSpacing: { sharedGap: 32px, titleToSubline: 0px, subOpacity: 0.5, headerToBody: 16px }   # header = title + sub in one style, sub at 50% opacity, no gap between them; sharedGap: header (or body) → CTA row; no eyebrow slot
spacing: { zero: 0px, xxs: 4px, xs: 8px, s: 12px, m: 16px, l: 24px, xl: 36px, xxl: 48px }
radius:  { zero: 0px, xs: 2px, s: 4px, button-s: 4px, button: 6px, m: 8px, l: 12px, xl: 24px, full: 9999px }   # scale S
shadow:  { s: "0 1px 2px rgba(0,0,0,0.05)", m: "0 1px 2px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.04)", l: "0 2px 4px rgba(0,0,0,0.04), 0 12px 32px rgba(0,0,0,0.08)" }   # s: secondary buttons, bentos, selected row, selected segmented pill (and every other raised element); m: popovers, menus, tooltips; l: dialogs, sheets, drag ghosts
border:  { none: 0px, s: 1px, m: 1px, l: 2px }
---

# Enterpret v6 — Design System

Warm and editorial in both modes: orange on a stone ramp, with violet as the secondary color and amber and pink in support. Dark is the same warm system inverted, not a separate palette. The same typography, spacing, geometry and hierarchy connect the two. Data is mostly neutral; green, yellow and red retain their status meanings. The primary color (`color-1`) is also the sparing, non-semantic chart indicator. Enterpret Sans sets titles and headings (Semibold 600, +1% tracking) and body and UI text (400, 700 for emphasis); uppercase DM Mono sets metadata. Surfaces are flat with hairline edges; the small shadow (`--shadow-s`) lifts secondary buttons, bentos and selected states; M and L are kept for layers that float.

**This file is the core system**: color, type, spacing, shape, components, gradients, data viz and the rules every design follows. Eight companions build on it:
- [`DESIGN-web.md`](DESIGN-web.md): web pages: the page frame (rails, section lines, corner nodes), hero, sections, gradient bands.
- [`DESIGN-illo.md`](DESIGN-illo.md): illustrations. Positive examples to match are in [`ref/`](ref/README.md) (first: `ref/signals-to-actions-node-diagram/`, BD · Signals to Actions).
- [`DESIGN-slides.md`](DESIGN-slides.md): slide decks: the 2× slide scale, the slide frame, slide types, and linear gradients for slides.
- [`DESIGN-ui.md`](DESIGN-ui.md): product UI on marketing pages: the Wash window, its parts, and the tab control with its buffer and bump.
- [`DESIGN-goo.md`](DESIGN-goo.md): the goo motif: titles (with the connect shimmer and hanging icon), the liquid loader, node diagrams and the engine.
- [`DESIGN-app.md`](DESIGN-app.md): real, working apps (editors and tools such as Goo Field), built on Toolcraft: layout, controls, Central icons, the export frame. Not for drawing product UI on marketing pages (that's `DESIGN-ui.md`).
- [`DESIGN-copy.md`](DESIGN-copy.md): the words: voice, headline and subhead patterns, word choices, buttons and links. Copy variations (§12, "Copy variants") are added only when Abe asks for them.
- [`DESIGN-OOH.md`](DESIGN-OOH.md): out-of-home ads (subway cards, billboards, buses). Overrides some core rules for OOH: every headline line at 100%, no background grid, plain-text footnote without a URL, the verb as a static goo pair with an icon.

**Dark mode is the default (2026-11-20).** Build every new design, frame and mockup in dark unless Abe asks for light. Light stays fully specced, so it is there when called for.

Light and dark are first-class expressions of the same system. Both modes use orange (primary), violet (secondary), amber and pink (supporting) and stone. White and near black are their own colors, outside the ramp. Text is stone-950, never black. Status hues retain their meaning across modes.

## 1. Colors

Use semantic tokens, not literal colors at use sites. Pinned sRGB hex values are the Tailwind v3 values. `neutral-1` is the page and `neutral-10` the primary text in both modes; `white` and `near-black` sit outside the ramp.

### Accent and status

| Token | Light | Dark | Role |
| --- | --- | --- | --- |
| `color-1` | orange-500 `#f97316` | orange-500 `#f97316` | Primary: text accents, links, active state, the one chart indicator |
| `color-2` | violet-600 `#7c3aed` | violet-500 `#8b5cf6` | Secondary: gradients and supporting accents |
| `color-3` | amber-500 `#f59e0b` | amber-500 `#f59e0b` | Supporting accent: illustration, gradients, categories |
| `color-4` | pink-500 `#ec4899` | pink-500 `#ec4899` | Supporting accent: illustration, gradients, categories |
| `button-primary` | orange-500 `#f97316` | orange-500 `#f97316` | Primary button fill, stone-950 label |
| `positive` | green-600 `#16a34a` | green-500 `#22c55e` | Good, up, resolved |
| `warning` | yellow-500 `#eab308` | yellow-400 `#facc15` | Caution, watch |
| `negative` | red-500 `#ef4444` | red-500 `#ef4444` | Bad, down, spike |

**Primary and button are separate tokens.** `color-1` and `button-primary` are set independently; they happen to share orange-500 in both modes. Links follow `color-1`, never the button. `color-2`, `color-3` and `color-4` are never status colors and never the primary button. Amber and pink are 500 in both modes; in light they are below AA on the page (amber 2.06:1, pink 3.38:1), so use them for fills, marks and large type, not body text. Labels on amber or pink fills are stone-950.

`color-1-transparent` is the mode's primary at 20% alpha. Status colors also have 20% alpha companions. Status colors are reserved for data and status; pair colored dots or fills with neutral labels. The chart indicator is `color-1`; never use it to mean good or bad. Keep series identities and status meanings stable across themes; only the shade changes with the mode.

### Orange ramp

The primary is the Tailwind orange ramp. `color-1` and `button-primary` both use orange-500 in both modes. Other steps are available for tints and shades of the primary and are not tokens of their own.

| Step | Hex |
| --- | --- |
| orange-50 | `#fff7ed` |
| orange-100 | `#ffedd5` |
| orange-200 | `#fed7aa` |
| orange-300 | `#fdba74` |
| orange-400 | `#fb923c` |
| orange-500 | `#f97316` |
| orange-600 | `#ea580c` |
| orange-700 | `#c2410c` |
| orange-800 | `#9a3412` |
| orange-900 | `#7c2d12` |
| orange-950 | `#431407` |

### Neutral ramps

N1 is stone-50 and N10 stone-950 in light; dark is the same ramp mirrored (N1 stone-950 → N10 stone-50). Ten steps from eleven: stone-600 is skipped.

| Token | Light · stone | Dark · stone, mirrored | Typical use |
| --- | --- | --- | --- |
| `neutral-1` | stone-50 `#fafaf9` | stone-950 `#0c0a09` | Page; secondary button fill (light) |
| `neutral-2` | stone-100 `#f5f5f4` | stone-900 `#1c1917` | Well, tab track, hover and disabled fills |
| `neutral-3` | stone-200 `#e7e5e4` | stone-800 `#292524` | Muted surface, chart marks (light) |
| `neutral-4` | stone-300 `#d6d3d1` | stone-700 `#44403c` | Strong edge (light), chart marks |
| `neutral-5` | stone-400 `#a8a29e` | stone-500 `#78716c` | Disabled text, strong edge (dark) |
| `neutral-6` | stone-500 `#78716c` | stone-400 `#a8a29e` | Muted text |
| `neutral-7` | stone-700 `#44403c` | stone-300 `#d6d3d1` | Secondary text |
| `neutral-8` | stone-800 `#292524` | stone-200 `#e7e5e4` | Strong text |
| `neutral-9` | stone-900 `#1c1917` | stone-100 `#f5f5f4` | Strongest text, below primary |
| `neutral-10` | stone-950 `#0c0a09` | stone-50 `#fafaf9` | Primary text |

### White and near black

| Token | Light | Dark | Role |
| --- | --- | --- | --- |
| `white` | `#ffffff` | `#ffffff` | Bentos and raised surfaces in light; labels on dark fills |
| `near-black` | stone-950 `#0c0a09` | stone-950 `#0c0a09` | What "black" means anywhere in these docs: a black dot, chip or line in an illustration, a black fill, and the default text colour on light |

**Text colour rule.** Text is stone-950 by default: `neutral-10` in light, and any dark text on a light fill (white, amber, pink, orange-500, a light chip) in either mode. On dark surfaces text is `neutral-10` stone-50. **"Black" always means near black**, stone-950 `#0c0a09`, in both modes: the same value as default text, so text and black marks match. Pure `#000000` and slate-950 `#020617` are not brand colours. Translucent black tints (hairlines at 10%, hatching at 6%, shadows, the hover mix) are not colour uses and stay as written.

Near black is stone-950, the darkest step of the ramp; no other neutral hue (slate, zinc, gray) is used in either mode.

### Semantic roles and mode checks

| Role | Light | Dark |
| --- | --- | --- |
| `--cte-page` | `neutral-1` stone-50 | `neutral-1` stone-950 |
| `--cte-surface` (bento, selected row and pill) | `white` | `neutral-1` stone-950 |
| `--cte-well` (well and tab track) | `neutral-2` stone-100 | `neutral-2` stone-900 `#1c1917` |
| `--cte-text` / `--cte-text-muted` | `neutral-10` / `neutral-6` | same tokens, mirrored ramp |
| `--cte-border` | black at 10% | white at 10% |
| `--cte-node-fill` / `--cte-node-edge` | page stone-50 / grid hairline | page stone-950 / grid hairline |
| `--cte-edge-strong` | `neutral-4` stone-300 | `neutral-5` stone-500 |
| `--cte-accent` (`color-1`, also the chart indicator) | orange-500 | orange-500 |
| `--cte-accent-2` (`color-2`) | violet-600 | violet-500 |
| `--cte-accent-3` / `--cte-accent-4` (`color-3` / `color-4`) | amber-500 / pink-500 | amber-500 / pink-500 |
| `--cte-button-primary` / text | orange-500 / stone-950 | orange-500 / stone-950 |
| `--cte-button-primary` hover | 10% toward black | 15% toward white |
| `--cte-link` (follows `color-1`) | orange-500 | orange-500 |
| `--cte-button-secondary-bg` | `neutral-1` stone-50 | `neutral-2` stone-900 |
| Secondary button | stone-50, stone-300 edge, stone-950 label | stone-900, stone-500 edge, stone-50 label |
| Focus ring | stone-950 at 50% | white at 50% |
| Hatching | black at 6% | white at 7% |

**Contrast** (WCAG, on the page colour: stone-50 `#fafaf9` light, stone-950 `#0c0a09` dark):

| Pair | Ratio | Note |
| --- | --- | --- |
| orange-500 on stone-50 | 2.68:1 | Below AA, including large text. Accepted for `color-1` links, labels and marks; body copy stays neutral |
| stone-950 on orange-500 | 7.05:1 | AA; button labels are 18px Regular |
| orange-500 on stone-950 | 7.05:1 | AA |
| violet-600 on stone-50 | 5.46:1 | AA |
| violet-500 on stone-950 | 4.67:1 | AA |
| amber-500 on stone-50 | 2.06:1 | Fails. Fills and marks only, never text |
| amber-500 on stone-950 | 9.20:1 | AA |
| pink-500 on stone-50 | 3.38:1 | AA large only |
| pink-500 on stone-950 | 5.60:1 | AA |
| stone-950 on amber-500 / pink-500 | 9.20:1 / 5.60:1 | AA; labels on amber and pink fills are stone-950 |
| near black (stone-950) on stone-50 / white on near black | 18.92:1 / 19.76:1 | AA |
| stone-500 (muted) on stone-50 | 4.59:1 | AA |
| stone-400 (muted) on stone-950 | 7.83:1 | AA |
| yellow-500 on stone-50 | 1.84:1 | Status only, always with a neutral label |

Verify contrast for the actual size and surface rather than assuming a hue is accessible.

## 2. Typography

Two families. **Enterpret Sans** (our build of Cal Sans) sets titles, headings, body and UI text; DM Mono sets data. Enterpret Sans is self-hosted from `EnterpretSans-Variable.ttf` (variable: `wght` 400–700, `opsz` 8–45 with optical sizing on auto); DM Mono comes from Google Fonts.

| Role | Family | Weights | Used for |
| --- | --- | --- | --- |
| `heading` | Enterpret Sans | 600 | Titles, display headlines, and headings H1–H4 |
| `brand` | Enterpret Sans | 400, 700 | Paragraphs P1–P4, paragraph emphasis, and UI text |
| `data` | DM Mono | 500 | Labels, tags, metadata, numeric/tabular data |

**Backup pairing.** Where Enterpret Sans can't be loaded (a third-party tool, a Google Slides deck, email), fall back to the v5 pairing: Schibsted Grotesk Bold 700 for titles (tracking −2% h1/h2, −1% h3, 0% h4) and DM Sans 400/700 for body. Never mix the two pairings in one piece. The brand-guide frame keeps this pairing behind its Typeface toggle.

Format is **size / line-height** in px. Letter spacing is in em (1% = 0.01em).

### Headings — Enterpret Sans, Semibold (600)

| Style | Size / Line | Tracking | Use |
| --- | --- | --- | --- |
| `h1` | 48 / 48 | +1% | Page title |
| `h2` | 36 / 36 | +1% | Section title |
| `h3` | 27 / 27 | +1% | Subsection |
| `h4` | 24 / 24 | +1% | Card / group title |
| `h5` | 18 / 24 | +1% | Small title over `p3` body for text outside cards (text columns, detail rows); text inside a card (bento) uses `h4`/`p2` |

Base value 18, scale ≈1.333. Heading line-height equals font size (1.0); keep headings to two lines or fewer. All titles and headings use Enterpret Sans Semibold 600 at +1% tracking (0.01em). A larger hero display size, if used, follows `h1`: Enterpret Sans 600, +1%. Paragraph `+` emphasis is Enterpret Sans Bold 700; body, buttons, and other UI copy are Enterpret Sans 400.

### Paragraphs — Enterpret Sans, Regular (400); `+` = Bold (700)

| Style | Size / Line | Use |
| --- | --- | --- |
| `p1` / `p1-plus` | 36 / 48 | Default for feature body |
| `p2` / `p2-plus` | 24 / 36 | Smaller body sections |
| `p3` / `p3-plus` | 18 / 24 | Standard body; captions |
| `p4` / `p4-plus` | 14 / 18 | Used rarely |

Tracking 0%. Use the `+` variant for emphasis within a paragraph or for run-in labels, not as a replacement for a heading.

### Labels — DM Mono, Medium (500), ALL CAPS, tracking +10%

| Style | Size / Line | Use |
| --- | --- | --- |
| `mono-1` | 14 / 17 | Primary labels and tags |
| `mono-2` | 12 / 14 | Secondary labels, table headers |
| `mono-3` | 10 / 12 | Dense metadata, chart annotations |

Apply `text-transform: uppercase`; do not type labels in capitals in the source copy. Keep labels short (≈1–3 words). Never use mono styles for sentences.

**Monospace is always all caps.** Any text set in DM Mono, anywhere: labels, chart axes and annotations, tooltips, numbers and deltas, log lines, pills, table metadata. No exceptions. Track +10% for labels; dense chart and table data may tighten to +6%.

### Rules
- Set size, line-height, tracking, weight, and family together as one named style; don't mix-and-match.
- **Titles and headings:** use `text-wrap: balance` for display titles and H1–H4.
- **Body copy:** use `text-wrap: pretty` and `max-width: 66ch` for paragraphs P1–P4, including hero subheads. The 66ch measure is a maximum; narrower layouts can constrain it further. Keep this measure on body text blocks, not their shared section wrapper.
- Minimum body size is `p4` (14). `mono-3` (10) is for non-essential metadata only.
- Use `font-variant-numeric: tabular-nums` for numbers in tables and metrics.
- **Colour:** text is stone-950 (`neutral-10` in light, the same value as `near-black`; stone-50 on dark surfaces). Never pure `#000000` (§1).

## 3. Layout & spacing

Base unit 4px. Spacing tokens: `xxs 4 · xs 8 · s 12 · m 16 · l 24 · xl 36 · xxl 48`. Use `m`/`l` for component and card padding, `xl`/`xxl` between sections. Group related items with `xs`/`s`; separate groups with `l`+.

### Headers: title + sub

Every hero and section header is a **title and a sub set as one block**, with no eyebrow (§7). Reference: the AE hero ("Hero · Panel, beginning") and the Homepage frame.

- **Same size.** The title and sub use the same type style: same family, size, weight, line-height and tracking. The sub starts on the next line, with no extra gap.
- **Opacity is the only difference.** The title is the text colour at 100%; the sub is the same colour at **50%** opacity (`--intro-sub-opacity`; tuning range 0.2–1). Never a smaller size, a lighter weight or a different grey.
- **One unit.** The title and sub are written, swapped and rotated together (§12, Copy variants; `DESIGN-copy.md` §2). Keep the sub to one line, about the title's length.
- **Markup.** One heading element with two lines: `<h2 class="h2 intro-title">Customer feedback<span class="sub">Structured for your team and agents</span></h2>`.
- **Eyebrows in references.** If a mockup or reference shows an eyebrow above a title, the eyebrow becomes **the title** and the old title becomes **the sub**, both in the header style above. Write the eyebrow's words in sentence case (its caps were only a style).
- Longer supporting copy, if a header needs it, is a separate body paragraph (P2–P4, neutral) below the block.

### Introduction stack spacing

For the header → body → CTAs pattern (no eyebrow; the stack starts with its heading), use these semantic gaps:

| Between | Default |
| --- | --- |
| Title and sub | **0** (the sub is the title's next line) |
| Header and body paragraph (optional) | **16px** (`--intro-title-subline`) |
| Header (or body) and CTA row | **32px** (`--intro-shared-gap`) |

This applies to H1–H4 headers and P1–P4 body paragraphs, with either left or center alignment. If a slot is absent, apply only the gaps between the remaining adjacent slots; do not add an empty spacer. The gap inside the CTA row stays independent. Own each gap once so parent `gap` and child margins never add together. In tuning frames, default Shared Gap to 32, Header To Body to 16 and Sub Opacity to 0.5; guide overlays must not affect measured spacing.

Page layout (the frame, hero and section patterns) is web-specific: see [`DESIGN-web.md`](DESIGN-web.md).

## 4. Shape, borders & elevation

| Token | Value | Use |
| --- | --- | --- |
| `radius-xs` | 2px | Small chips |
| `radius-s` | 4px | **Default**: inputs, small controls |
| `radius-button-s` | 4px | Small buttons (36px) |
| `radius-button` | 6px | Buttons (48px) |
| `radius-m` | 8px | Cards, bentos, wells, popovers |
| `radius-l` | 12px | Large panels |
| `radius-xl` | 24px | Hero containers |
| `radius-full` | 9999px | Status pills, avatars |

This is radius scale **S** (half the v5 values).

- **Edges are box-shadow hairlines, not CSS borders.** Set `border: 0` and draw the edge with `0 0 0 1px <border-color>` (`--border-shadow-s`). Light edge `rgb(0 0 0 / 0.1)`; dark edge `rgb(255 255 255 / 0.1)`. Use `--border-shadow-l` (2px) for emphasis.
- **Elevation is minimal: three shadow levels.** Surfaces separate by tone and hairline. Shadows always sit under the 1px hairline, never replace it.

| Level | Token | Value | Use |
|---|---|---|---|
| **S** | `--shadow-s` | `0 1px 2px rgba(0,0,0,0.05)` | **Default for anything raised in the page:** secondary buttons, bentos, the selected content row, the selected segmented-control pill, toasts and inline cards |
| **M** | `--shadow-m` | `0 1px 2px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.04)` | Floating layers attached to a trigger: popovers, menus, dropdowns, tooltips, hover cards |
| **L** | `--shadow-l` | `0 2px 4px rgba(0,0,0,0.04), 0 12px 32px rgba(0,0,0,0.08)` | Layers above the page: dialogs, sheets, command palettes, a card being dragged |

  Primary buttons, wells and every other surface stay flat. Never step a raised element up to M or L for emphasis; use M and L only when the element floats over other content. (M is the previous `--soft-shadow`; S replaces it everywhere it was used.)

### Bentos and wells

Two surface levels sit on the page:

| Surface | Fill | Edge | Use |
| --- | --- | --- | --- |
| **Bento** (raised) | `--cte-surface` (`white` in light, stone-950 in dark) | 1px hairline `--border-shadow-s` + `--shadow-s` | Cards that stand alone: customer stories, features |
| **Well** (recessed, one step down) | `--cte-well` (stone-100 light, stone-900 dark) | none, no shadow | A group of joined items, e.g. the loop steps; split inside with hairlines. The segmented control's track is the same well |

Both use `radius-m` (8px). Bentos are elevated wells: never put a stroke on a well, and never nest a well in a well. Sets of bentos sit **8px apart**, with `l` (24px) inner padding. Dividers inside a well use a one-sided inset shadow. (Where they sit on a framed web page: `DESIGN-web.md` §3.) A bento card in a UI mock can also take the optional **Glimmer** finish (a soft stone-50 wash plus a 1px white top highlight, much quieter in dark): `DESIGN-ui.md` §3.

### Selectable rows and steps

A selected content row or step uses the **bento** treatment: `--cte-surface` fill (`white` in light), a single 1px hairline plus `--shadow-s`, and `radius-m` (8px). It should read as a raised surface rather than a recessed well. A quiet neutral hover previews an unselected row. Keep the selected label and content legible, preserve keyboard focus, and never add a left accent bar. This content-row treatment is distinct from the sliding pill used by segmented controls below.

### Segmented tabs and toggles

A segmented control sits on `--cte-well`: stone-100 in light and stone-900 in dark. The selected option is a single `--cte-surface` pill with a quiet hairline and `--shadow-s`; its label uses `neutral-10`. Unselected labels use `neutral-6`. On hover over an unselected option, deepen its footprint with a flat fill, `color-mix(in srgb, var(--neutral-10) 5%, transparent)`: no inner shadow, no stroke. The hover fill is neutral and never replaces the selected state. On selection, **slide the same pill continuously** to the new option, including changes of width; do not simply swap independent fills. Use the large motion curve (300ms), measure the selected option so uneven labels and responsive layouts work, and keep the text legible above the moving pill. Keyboard focus remains clearly visible; controls retain their selected state and semantic labels. With `prefers-reduced-motion`, move the pill instantly without animation. Hover is supplementary and must not be the only indication of selection.

## 5. Motion

| Token | Value |
| --- | --- |
| Small | `150ms cubic-bezier(0.2, 0.8, 0.2, 1)` |
| Large | `300ms cubic-bezier(0.16, 1, 0.3, 1)` |

Honor `prefers-reduced-motion`: remove transforms and loops; keep opacity fades short.

### Cycling cards: centred carousel, never a flip

When a set of cards takes turns (a signal feed, rotating quotes, alerts, any card that steps to the next one), show it as a **centred carousel**, never a 180° flip or any other 3D card turn.

- **Active card dead centre.** It is the focus: full opacity and full size. It may be a little narrower and taller than a lone card would be, so it holds more vertical space and leaves room at the sides.
- **Previous and next at the sides, with a gap.** The cards before and after sit left and right of the active card with a clear, visible gap between them (about 24 to 32px): never behind it, under it or overlapping it. They may be partly clipped by the container's edge, so they read as "more" without competing: smaller (about 0.85 to 0.9 scale), more translucent (about 40 to 60% opacity), same vertical centre. Only one card on each side.
- **Stepping.** On each step the next card slides into the centre while it grows and fades up, and the old one shrinks and fades as it moves to the side. All cards move together on the large motion curve (300ms or a little slower for a hero), with no rotation, flip or bounce.
- **Reduced motion.** Swap the cards with a short opacity fade, no sliding or scaling.

## 6. Icons

UI icons: outlined, 2px stroke (Lucide). Decorative icons are `aria-hidden`; icon-only buttons need an accessible name. Illustrations use Phosphor instead (`DESIGN-illo.md`).

## 7. Buttons & links

Buttons are **rounded squares** (`radius-button`, 6px) with **flat, plain treatment**: no gradients, gloss or inner highlights. The primary button has no shadow; the secondary carries only `--shadow-s` under its edge. Label is Enterpret Sans **Regular 400** at `p3` size (18/24), sentence case, never Bold, never mono.

| Variant | Token | Light | Dark | Use |
| --- | --- | --- | --- | --- |
| **Primary** | `button-primary`, stone-950 label | orange-500 | orange-500 | Main action |
| **Secondary** | `--cte-button-secondary-bg` fill, 1px `--cte-edge-strong` edge, `--shadow-s`, `neutral-10` label | stone-50 / stone-300 / stone-950 | stone-900 / stone-500 / stone-50 | Alternative action |
| **Tertiary / link** | `--cte-link` (= `color-1`) | orange-500 | orange-500 | Inline action |

`button-primary` and `color-1` are separate tokens: the button fill never sets the link colour. **The secondary button is always monochrome:** no orange anywhere on it (label, edge, fill, hover or focus). Its label is `neutral-10` (stone-950 in light, stone-50 in dark), never `color-1`. **Monochrome option:** primary buttons may also be set monochrome (`neutral-10` fill, with the inverse label); the secondary doesn't change. Secondary is always backed, never hollow. Section-header actions use the secondary button with a text label only; omit arrow and decorative iconography. Check contrast for actual text size and surface.

| Property | Value |
| --- | --- |
| Height | 48px (`p3` line 24 + padding `s` 12 top and bottom) |
| Corner radius | `radius-button` 6px |
| Horizontal padding | `l` (24px) |
| Icon | Optional. Lucide, 18px, 2px stroke. Leading for an object (platform logo, download), trailing for direction (`arrow-right`). Gap `xs` (8px) |
| Gap between buttons | `m` (16px) |
| Hover | Primary: light darkens, `color-mix(in srgb, var(--button-primary) 90%, black)`; dark lightens, `color-mix(in srgb, var(--button-primary) 85%, white)`. Secondary: fills with `neutral-2`. Trailing arrow nudges 2px right |
| Pressed | `translateY(1px)` |
| Focus | Focus ring, 2px offset |
| Disabled | Primary: fill `neutral-2`, label `neutral-5`. Secondary: edge `--cte-border`, label `neutral-5`. No hover |
| Motion | Small curve (150ms) on color and transform only |

Small size (nav, dense layouts): 36px tall, `radius-button-s` 4px, `p4` label (14/18, Regular), padding `xs` 8 / `m` 16, 16px icon. Same colors as the full size: the small primary uses `button-primary` with a stone-950 label.

### Buttons on orange

On an orange-500 surface (`--orange-500` fill, such as the homepage hero) the button pair changes, in both modes. Text on the surface is stone-950, never white.

| Variant | Fill | Edge | Label | Hover |
| --- | --- | --- | --- | --- |
| **Primary** | `white` | None | stone-950 | Fill `neutral-2` (stone-100) |
| **Secondary** | None (hollow) | 1px stone-950 | stone-950 | Fill stone-950 at 10% |

Neither button carries a shadow. The focus ring is solid 2px stone-950. Everywhere else the primary stays `button-primary` and the secondary keeps its backing.

### Links

Links use `--cte-link`, which follows `color-1`, in Regular weight: orange-500 in both modes. Underline on hover; a trailing arrow nudges 2px right. Links belong inside cards, rows and inline text; a section's own action is a text-only secondary button with no arrow or icon.

### No eyebrows

Don't use eyebrows. Start a section or hero with its header (title + sub, §3). Where a reference shows an eyebrow, it becomes the title and the old title becomes the sub. A row label inside a section (e.g. "Go headless", "Also") is a `mono-2` label.

## 8. Gradients

One expressive surface, used sparingly: a **radial glow** that rises from the bottom center of a full-bleed band, inspired by Stripe's homepage glow. Everything else stays flat. Where a band goes on a web page, with example CSS, is in `DESIGN-web.md` §4; illustration panels are in `DESIGN-illo.md`.

- **Always interpolate in OKLCH**: `radial-gradient(in oklch shorter hue ellipse …)`. sRGB blends between distant hues pass through muddy gray mid-tones; OKLCH keeps chroma up. Use `longer hue` only deliberately.
- **Shape (default):** `ellipse 58% 92% at 50% 100%`; stops vary per preset (2–10 stops, see table). The band is full-bleed (the glow spills past the rails), ≈ 560px tall, and its top fades in from the page color over the first ≈ 22%.
- **Blur: none by default.** The final presets ship with `blur: 0`. A blur on the glow layer is available for drafts (extend the layer past the band by twice the blur so its edges don't fade in), but don't rely on it to hide a hard ring; fix the stops instead.
- **Grain (optional, default 0.3):** a film-grain layer over the band, made with SVG `feTurbulence` (`type="fractalNoise"`, `numOctaves="2"`, `stitchTiles="noStitch"`, desaturated) on one rect covering the whole band. It's procedural and seeded, so it never tiles or shows a repeat, and it renders once. Blend `overlay` at 0.2–0.35 opacity, grain frequency ≈ 0.85, with the same top fade mask as the glow. Pick a random seed per page load.
- **Presets** — a list of stops from the glow's center (0%) to its edge (100%); the last stop is also the band's base, and `page` means the page color. Sunrise and Day are the reviewed, final light versions (2026-10-23). The dark presets are three violet trials; none is final yet, so use **Midnight violet** as the dark default until one is picked.

| Preset | Stops (center → edge) | Status |
| --- | --- | --- |
| **Sunrise** | pink-400 `#f472b6` 0% · orange-400 `#fb923c` 22.3% · amber-200 `#fde68a` 59.7% · page 100% | Light; final |
| **Day** | amber-200 `#fde68a` 0% · stone-100 `#f2f0ec` 70.6% · page 100% | Light; revised for warm palette |
| **Midnight violet** | violet-500 `#8b5cf6` 0% · violet-800 `#5b21b6` 38% · violet-950 `#2e1065` 100% (band base) | Dark; trial, current default |
| Violet → fuchsia | fuchsia-400 `#e879f9` 0% · violet-500 `#8b5cf6` 30% · violet-950 `#2e1065` 100% (band base) | Dark; trial |
| Violet → orange | orange-400 `#fb923c` 0% · violet-600 `#7c3aed` 34% · violet-950 `#2e1065` 100% (band base) | Dark; trial. `shorter hue` passes through pink and red |

Sunrise and Day are light-only. The violet presets are dark-only; they adapt the violet linears from the Teal Sky Gradients sheet into bottom-centre glows. Night and Violet tonal are removed, as are the Sunset and Ember gradient drafts and the mixed orange/blue drafts. Gradient-only pink, fuchsia, amber and orange-400 are confined to their bands; violet here is `color-2`, the secondary colour. The Radial Gradient Maker frame in MagicPath has the live controls; this table is the starting point, not a final pick.

## 9. Data visualization

- **Mostly neutral.** Bars, lines, and areas default to the neutral ramp (`neutral-3`/`neutral-4` for marks, `neutral-6` for axes and labels). A chart that is entirely neutral is a good chart.
- **Status colors** (`positive` green, `warning` yellow, `negative` red) only where the value has that meaning: sentiment splits, health, up/down deltas, SLA breaches. Same mapping everywhere, one shade per mode (see §1 Accent and status).
- **Indicator, sparingly.** One `color-1` mark per chart at most: the current week, the selected series, or the point a callout is about. Pair it with a `mono-3` callout so the reader knows why it's highlighted.
- **Labels stay neutral.** Deltas and legend text are `neutral-10` with a colored dot or arrow beside them, not colored text.
- **Hatching (zigzags).** Diagonal hatching marks a window, projection or unresolved state. It is always a **faint neutral**: ≈ `rgb(255 255 255 / 0.07)` on `neutral-1` in dark mode, ≈ `rgb(0 0 0 / 0.06)` in light mode. Never hatch in an accent color.
- **Where hatching goes.** For a window or region, draw it as a backdrop behind the line or cells it highlights. For a projected part of a bar ("on pace"), the neutral hatch fills the inside of that segment, with a dashed outline in its series color.
- **Live indicators** are a static dot. No ping, pulse, or ripple animation.
- Annotate with callouts (leader line + `mono-3` label) at the point that matters, not with legends alone.
- **Hero charts.** Ranked bars and the this-week vs last-week trend line used in the panel heroes are specced in [`DESIGN-ui.md`](DESIGN-ui.md) §7.

## 10. Do's and Don'ts

**Do**
- Write **Enterpret** with a capital E everywhere: the wordmark, headings, body copy, buttons, alt text and file names people see. Never lowercase it.
- Use named tokens (`neutral-10`, `color-1`, `--space-l`) at every use site; keep literals in token definitions only.
- Use the named type styles (`h1`–`h5`, `p1`–`p4`, `mono-1`–`mono-3`) instead of ad-hoc font declarations.
- Use `color-1` for the focal point, links and the chart indicator: orange-500 in both modes. The main action is `button-primary` (orange-500 in both modes).
- Use `color-2` (violet) only for gradients and supporting accents.
- Keep charts mostly neutral; add green, yellow, or red only where data is good, cautionary, or bad, and at most one `color-1` indicator.
- Check contrast in **both** modes. Check each text and button combination against its actual surface.
- Review every page in light and dark before calling it done.

**Don't**
- Don't write "enterpret" in lowercase, including in the logo lockup.
- Don't hardcode hex values or invert colors by hand for dark mode — switch the token set.
- Don't introduce other hues. Both modes have the primary (orange), the secondary (violet) and three data/status hues (green, yellow, red); the one exception is inside a gradient band (§8).
- Don't use green, yellow, or red outside data and status, or as text on light backgrounds.
- Don't use violet (`color-2`) as a status colour or for the primary button.
- Don't use the indicator to mean "bad" in a chart; it only points at something. Red means bad.
- Don't put more than one indicator in a chart.
- Don't use more than one primary button in a view, or use accents decoratively.
- Don't derive the link colour from the button; links follow `color-1`.
- Don't use CSS `border`. Don't add shadows to flat surfaces. Raised elements (secondary buttons, bentos, the selected content row, the selected segmented pill) use `--shadow-s`; `--shadow-m` and `--shadow-l` are only for floating layers.
- Don't give buttons gradients, gloss, inner highlights, or drop shadows beyond the secondary's `--shadow-s`; the primary has no shadow. Buttons are flat 6px rounded squares; pills are for status.
- Don't set text in pure black (`#000000`) or slate-950. Text is stone-950 (near black) unless a spec explicitly says otherwise.
- Don't use white text on orange-500. Primary button labels are stone-950 on orange-500 in both modes.
- Don't set body copy in `color-1`. On the light page orange-500 is 2.68:1, below AA, so keep it to links, button labels and marks.
- Don't make the secondary button hollow, except on an orange surface (§7, Buttons on orange); elsewhere it always has a `--cte-button-secondary-bg` backing behind its edge, and a `neutral-10` label.
- Don't use orange on a secondary button: not the label, edge, fill, hover or focus ring. Secondary buttons are monochrome in both modes (§7).
- Don't set button or link labels in Bold.
- Don't draw the Enterpret mark in the same value as the rest of an illustration. It is always inverted against the mode: a near-black circle with a white E in light mode, a white circle with a near-black E in dark mode (`DESIGN-illo.md`, Principles).
- Don't cycle cards with a 180° flip or other 3D turn. Use the centred carousel (§5): active card in the middle, previous and next smaller and translucent at the sides with a visible gap, never behind or overlapping it.
- Don't use eyebrows. Start a section with its header (title + sub); a reference's eyebrow becomes the title. A row label inside a section is a `mono-2` label.
- Don't set a header's sub smaller, lighter or in a different grey than its title: same style, 50% opacity (§3).
- Don't interpolate gradients in sRGB; always `in oklch` (§8 Gradients).
- Don't set titles or headings in a light or regular weight, or track them tighter; titles and H1–H4 use Enterpret Sans Semibold 600 at 0%.
- Don't mix Enterpret Sans with the backup pairing (Schibsted Grotesk + DM Sans) in one piece.
- Don't set uppercase labels in Enterpret Sans — uppercase labels are always DM Mono.
- Don't use `p1`/`p2` (large) in dense layouts; reach for `p3`/`p4` there.
- Don't recolor part of a title. A heading is one neutral color (`neutral-10`) from first word to last: no accent or gradient on a single word.
- Don't add filler subtitles or redundant helper copy.
- **Never** use a "ping" (pulsing / ripple ring) on status or live dots.
- **Never** use a rounded-corner highlight with an accent mark on its left edge (the "left bar" selected state).
- Don't draw hatching in accent colors or on top of the thing it highlights.
- Don't set monospace in lowercase or sentence case.

## 11. Implementation (CSS variables)

```css
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@500&display=swap');
/* Enterpret Sans: self-hosted variable font (subset to Latin + woff2 for the web) */
@font-face { font-family:"Enterpret Sans"; src:url("EnterpretSans-Variable.woff2") format("woff2"), url("EnterpretSans-Variable.ttf") format("truetype"); font-weight:400 700; font-style:normal; font-display:swap; }

:root {
  /* orange ramp: the primary hue */
  --orange-50:#fff7ed; --orange-100:#ffedd5; --orange-200:#fed7aa; --orange-300:#fdba74; --orange-400:#fb923c; --orange-500:#f97316;
  --orange-600:#ea580c; --orange-700:#c2410c; --orange-800:#9a3412; --orange-900:#7c2d12; --orange-950:#431407;

  /* primary (links, text accents, chart indicator) and secondary; independent of the button */
  --color-1:#f97316; --color-1-transparent:#f9731633; /* orange-500 */
  --color-2:#7c3aed; --color-2-transparent:#7c3aed33; /* violet-600 */
  --color-3:#f59e0b; --color-3-transparent:#f59e0b33; /* amber-500, both modes */
  --color-4:#ec4899; --color-4-transparent:#ec489933; /* pink-500, both modes */
  /* white and near black are their own tokens; "black" means near black, stone-950, both modes */
  --white:#ffffff; --near-black:#0c0a09;
  /* text is stone-950 (neutral-10), never black */
  /* stone 50 → 950 (600 skipped) */
  --neutral-1:#fafaf9; --neutral-2:#f5f5f4; --neutral-3:#e7e5e4; --neutral-4:#d6d3d1; --neutral-5:#a8a29e;
  --neutral-6:#78716c; --neutral-7:#44403c; --neutral-8:#292524; --neutral-9:#1c1917; --neutral-10:#0c0a09;
  /* data & status (per mode); the chart indicator is var(--color-1) */
  --positive:#16a34a; --warning:#eab308; --negative:#ef4444;
  --positive-transparent:#16a34a33; --warning-transparent:#eab30833; --negative-transparent:#ef444433;
  --border-default-color: rgb(0 0 0 / 0.1);
  --focus-ring-outline: 2px solid color-mix(in srgb, #0c0a09 50%, transparent);
  --cte-accent-text:#000000;
  /* primary button: orange-500, stone-950 label, both modes */
  --button-primary:#f97316; --button-primary-text:#0c0a09;
  --button-primary-hover:color-mix(in srgb, var(--button-primary) 90%, black);
  --cte-page:var(--neutral-1); --cte-surface:var(--white); --cte-well:var(--neutral-2);
  --cte-button-secondary-bg:var(--neutral-1);
  --cte-node-fill:var(--cte-page); --cte-node-edge:var(--border-default-color); --cte-edge-strong:var(--neutral-4);
  --cte-link:var(--color-1); /* never the button */
  /* shadow scale: S raised elements, M popovers/menus, L dialogs */
  --shadow-s:0 1px 2px rgba(0,0,0,0.05);
  --shadow-m:0 1px 2px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.04);
  --shadow-l:0 2px 4px rgba(0,0,0,0.04), 0 12px 32px rgba(0,0,0,0.08);
  --segmented-hover:color-mix(in srgb, var(--neutral-10) 5%, transparent);

  --font-heading:"Enterpret Sans", system-ui, sans-serif;
  --font-brand:"Enterpret Sans", system-ui, sans-serif;
  --heading-weight:600;
  /* backup pairing: --font-heading "Schibsted Grotesk" 700 (−2/−2/−1/0% tracking), --font-brand "DM Sans" */
  --font-data:"DM Mono", ui-monospace, monospace;

  /* Titles and headings */
  --h-weight:700;
  --h1-size:48px; --h1-line:48px; --h1-tracking:0.01em;
  --h2-size:36px; --h2-line:36px; --h2-tracking:0.01em;
  --h3-size:27px; --h3-line:27px; --h3-tracking:0.01em;
  --h4-size:24px; --h4-line:24px; --h4-tracking:0.01em;
  --h5-size:18px; --h5-line:24px; --h5-tracking:0.01em;
  /* Paragraphs */
  --p1-size:36px; --p1-line:48px;
  --p2-size:24px; --p2-line:36px;
  --p3-size:18px; --p3-line:24px;
  --p4-size:14px; --p4-line:18px;
  --p-tracking:0em; --p-weight:400; --p-plus-weight:700;
  /* Mono labels */
  --mono-1-size:14px; --mono-1-line:17px;
  --mono-2-size:12px; --mono-2-line:14px;
  --mono-3-size:10px; --mono-3-line:12px;
  --mono-weight:500; --mono-tracking:0.1em;

  --intro-shared-gap:32px; --intro-title-subline:16px; --intro-sub-opacity:0.5; /* title-subline: header → body paragraph */
  --space-xxs:4px; --space-xs:8px; --space-s:12px; --space-m:16px; --space-l:24px; --space-xl:36px; --space-xxl:48px;
  --radius-xs:2px; --radius-s:4px; --radius-button-s:4px; --radius-button:6px; --radius-m:8px; --radius-l:12px; --radius-xl:24px; --radius-full:9999px; /* scale S */
  --border-shadow-s:0 0 0 1px var(--border-default-color);
  --border-shadow-l:0 0 0 2px var(--border-default-color);
  --motion-duration:150ms; --motion-easing:cubic-bezier(0.2,0.8,0.2,1);
  --motion-large-duration:300ms; --motion-large-easing:cubic-bezier(0.16,1,0.3,1);
}

[data-theme="dark"] {
  --color-1:#f97316; --color-1-transparent:#f9731633; /* orange-500 */
  --color-2:#8b5cf6; --color-2-transparent:#8b5cf633; /* violet-500 */
  /* --button-primary stays orange-500; hover lightens instead of darkening */
  --button-primary-hover:color-mix(in srgb, var(--button-primary) 85%, white);
  /* stone ramp mirrored, 950 → 50 */
  --neutral-1:#0c0a09; --neutral-2:#1c1917; --neutral-3:#292524; --neutral-4:#44403c; --neutral-5:#78716c;
  --neutral-6:#a8a29e; --neutral-7:#d6d3d1; --neutral-8:#e7e5e4; --neutral-9:#f5f5f4; --neutral-10:#fafaf9;
  --positive:#22c55e; --warning:#facc15; --negative:#ef4444;
  --positive-transparent:#22c55e33; --warning-transparent:#facc1533; --negative-transparent:#ef444433;
  --border-default-color: rgb(255 255 255 / 0.1);
  --focus-ring-outline: 2px solid color-mix(in srgb, #ffffff 50%, transparent);
  /* stone-950 page; opaque nodes match the page */
  --cte-page:var(--neutral-1); --cte-surface:var(--neutral-1); --cte-well:var(--neutral-2);
  --cte-button-secondary-bg:var(--neutral-2);
  --cte-node-fill:var(--cte-page); --cte-node-edge:var(--border-default-color); --cte-edge-strong:var(--neutral-5);
}

.h1 { font:var(--heading-weight) var(--h1-size)/var(--h1-line) var(--font-heading); letter-spacing:var(--h1-tracking); }
.h2 { font:var(--heading-weight) var(--h2-size)/var(--h2-line) var(--font-heading); letter-spacing:var(--h2-tracking); }
.h3 { font:var(--heading-weight) var(--h3-size)/var(--h3-line) var(--font-heading); letter-spacing:var(--h3-tracking); }
.h4 { font:var(--heading-weight) var(--h4-size)/var(--h4-line) var(--font-heading); letter-spacing:var(--h4-tracking); }
.h5 { font:var(--heading-weight) var(--h5-size)/var(--h5-line) var(--font-heading); letter-spacing:var(--h5-tracking); }
.p3 { font:400 var(--p3-size)/var(--p3-line) var(--font-brand); letter-spacing:var(--p-tracking); }
/* Title wrapping and readable body measure apply at every breakpoint. */
:where(h1,h2,h3,h4,h5,.h1,.h2,.h3,.h4,.h5) { text-wrap:balance; }
:where(p,.p1,.p1-plus,.p2,.p2-plus,.p3,.p3-plus,.p4,.p4-plus) { text-wrap:pretty; max-width:66ch; }
.mono-1 { font:500 var(--mono-1-size)/var(--mono-1-line) var(--font-data); letter-spacing:var(--mono-tracking); text-transform:uppercase; }

/* Introduction stack: one owner per vertical gap. */
.intro-copy { display:flex; flex-direction:column; align-items:flex-start; gap:0; }
.intro-copy > * { margin-block:0; }
.intro-title > .sub { display:block; opacity:var(--intro-sub-opacity); } /* same style as the title, next line, no gap */
.intro-copy > :is(.h1,.h2,.h3,.h4) + .subline { margin-block-start:var(--intro-title-subline); }
.intro-copy > :is(.h1,.h2,.h3,.h4,.subline) + .ctas { margin-block-start:var(--intro-shared-gap); }

/* Buttons: flat 6px rounded squares */
.btn {
  display:inline-flex; align-items:center; gap:var(--space-xs);
  height:48px; padding:0 var(--space-l); border:0; border-radius:var(--radius-button);
  font:400 var(--p3-size)/var(--p3-line) var(--font-brand);
  transition:background-color var(--motion-duration) var(--motion-easing), transform var(--motion-duration) var(--motion-easing);
}
.btn-primary { background:var(--button-primary); color:var(--button-primary-text); }
.btn-primary:hover { background:var(--button-primary-hover); } /* light darkens, dark lightens */
.btn-secondary { background:var(--cte-button-secondary-bg); color:var(--neutral-10); box-shadow:inset 0 0 0 1px var(--cte-edge-strong), var(--shadow-s); }
.btn-secondary:hover { background:var(--neutral-2); }
/* On an orange-500 surface: white primary, hollow secondary, stone-950 text and focus ring */
.on-orange { background:var(--orange-500); color:#0c0a09; --button-primary:#ffffff; --button-primary-text:#0c0a09; --button-primary-hover:var(--neutral-2); --focus-ring-outline:2px solid #0c0a09; }
.on-orange .btn-secondary { background:transparent; color:#0c0a09; box-shadow:inset 0 0 0 1px #0c0a09; }
.on-orange .btn-secondary:hover { background:color-mix(in srgb, #0c0a09 10%, transparent); }
/* Monochrome option: primary neutral-10 (stone-950 light / stone-50 dark); the secondary is already monochrome */
.is-mono .btn-primary { background:var(--neutral-10); color:var(--neutral-1); }
.bento { background:var(--cte-surface); border-radius:var(--radius-m); box-shadow:var(--border-shadow-s), var(--shadow-s); }
.well { background:var(--cte-well); border-radius:var(--radius-m); } /* no edge, no shadow */
.row.is-selected, .segmented .pill { background:var(--cte-surface); box-shadow:var(--border-shadow-s), var(--shadow-s); }
.segmented .option:not(.is-selected):hover { background:var(--segmented-hover); } /* flat fill: no inner shadow, no stroke */
.btn-small { height:36px; padding:0 var(--space-m); border-radius:var(--radius-button-s); font-size:var(--p4-size); line-height:var(--p4-line); }
.link { color:var(--cte-link); font-weight:400; text-underline-offset:3px; text-decoration:none; }
.link:hover { text-decoration:underline; }
.btn:active { transform:translateY(1px); }
.btn:focus-visible { outline:var(--focus-ring-outline); outline-offset:2px; }
.btn:disabled { background:var(--neutral-2); color:var(--neutral-5); }
```

## 12. Tuning (DialKit)

Every MagicPath frame built from this system ships with **DialKit** controls for its tunable parameters (shape, sizes, colors, shader params, motion), and a **DialKit Timeline** only when it has a choreographed sequence with a start and an end (a hero cycle, a reveal). Ambient, always-on motion (a stream, a drifting field, a flow shader) has **no timeline**: it runs on a built-in clock and its pace lives in panel sliders (rate, speed, drift). This is the default. Don't ask whether to include it, and don't hand-roll a substitute panel.

**How to load it (MagicPath can't install packages).** Import the vanilla adapter at runtime from jsDelivr, pinned to an exact version, and inject its stylesheet. No `package.json` change is needed:

```ts
const DIALKIT_JS = 'https://cdn.jsdelivr.net/npm/dialkit@2.1.0/dist/vanilla/index.js';
const DIALKIT_CSS = 'https://cdn.jsdelivr.net/npm/dialkit@2.1.0/dist/vanilla/styles.css';

useEffect(() => {
  let alive = true, cleanup = () => {};
  const link = Object.assign(document.createElement('link'), { rel: 'stylesheet', href: DIALKIT_CSS });
  document.head.append(link);
  import(/* @vite-ignore */ DIALKIT_JS).then(DK => {
    if (!alive) return;
    const root = DK.createDialRoot({ position: 'top-right', theme: 'light', defaultOpen: true });
    const kit = DK.createDialKit('Frame · Section', { size: [72, 48, 110, 1], shape: { type: 'select', options: ['square', 'cylinder'], default: 'square' } }, { id: 'frame-section' });
    const unsub = kit.subscribe(v => apply(v));
    // choreography: one timeline per looping sequence; read clip.current so the dock can scrub it
    const dock = DK.createDialTimelineRoot({ theme: 'light', defaultOpen: false });
    const tl = DK.createDialTimeline('Cycle', TIMELINE, { id: 'frame-cycle', loop: true });
    const unsubTl = tl.subscribe(values => render(values));
    cleanup = () => { unsubTl(); unsub(); tl.destroy(); kit.destroy(); dock.destroy(); root.destroy(); };
  }).catch(() => {});
  return () => { alive = false; cleanup(); link.remove(); };
}, []);
```

- **Fallback.** The frame must render and animate without DialKit. Keep the defaults in code, and drive motion from a built-in clock until the timeline loads (or if the CDN fails).
- **Panel config.** Group controls in folders named for the object (`E block`, `Flow shader`, `Dots`). Sliders are `[default, min, max, step]`. Use `select` for discrete options (square vs cylinder), `color` for hex swatches, and `action` for buttons such as replay. Use a stable `id` per frame.
- **Timeline.** Only for sequences with a start and end; never for ambient loops. Times are in seconds. Group clips by the element they move (`tile`, `signal`, `card`), bind `clip.current`, and add the `TODO(production)` note above the timeline call. Use `loop: true` for repeating hero cycles. Treat loop wraps as the "next item" boundary.
- **Placement.** Put the panel `top-right` in `light` theme on light frames and `dark` on dark frames. Keep the timeline dock collapsed by default.
- **Reduced motion.** Pause the timeline (or the ambient clock) at a representative frame instead of looping.
- **Drag to rotate.** Direct manipulation: the object follows the pointer. Dragging right swings the near side right; dragging down tips the top toward the viewer, up tips it away. Clamp tilt to a readable range, keep the frame's box fixed while orbiting, and offer a reset (double-click, Home, and a panel action) plus arrow keys.
- Reference implementations in the Enter-Experiments 4.0 project: Gradient Shaders · 5×4 (panel per tile), Enterpret Mixed Homepage 4 (panel), and Hero · Noise to Next Action (panel + timeline).

### Copy variants

**Only on request (2026-11-24).** By default a design ships with **one copy, the current one**: the copy Abe gave (verbatim) or the copy already in the design it's based on, or, if there's none, one line written from [`DESIGN-copy.md`](DESIGN-copy.md). No variant options, no `Copy` select in the tweak pane, no marquee and no ‹ › arrows. Don't add them, and don't offer them, unless Abe explicitly asks for copy variations ("give me variations", "show me options for the copy"). Then add them only to the slots he names (or every copy slot, if he doesn't say), following the rules below.

When variations are asked for, each copy slot (a hero, a section header, a card, a button) gets **five copy options**, so the words can be explored like any other parameter.

- **Option 1 is the given copy, verbatim.** If Abe supplies copy, it is option 1 exactly as written: no tidying, no case or punctuation fixes. If no copy is given, write all five.
- **Options 2–5 are generated** from the design's context and [`DESIGN-copy.md`](DESIGN-copy.md): its voice, headline and subhead patterns (§2), word choices, mechanics and the "Before you ship" checks. Make each one a real alternative (a different pattern or angle), not a reword of option 1, and keep each within the slot's measure and line limits.
- **A header is one unit.** The headline and its subhead (and the supporting line of a section header) rotate together as a single option. Never let the title change while the subhead stays, or the reverse. Separate slots on the same frame (the hero, each section header, a card set) each get their own selector.
- **In the tweak pane.** One `select` per slot (for example `Hero copy: 1 · Given, 2, 3, 4, 5`) in whichever pane the design uses (DialKit, or the Tweaks panel). Group them in a `Copy` folder.
- **In the design.** Hovering a slot draws a marquee (a dashed outline, a few px outside the copy) with **‹ ›** arrows at its left and right edges and a small `2/5` count. The arrows cycle through the options and wrap; ←/→ do the same while the slot is focused. The marquee is an overlay, so it never shifts the layout, and it's hidden when the pointer leaves.
- **Keep the arrows reachable.** The hover zone is the whole marquee, not just the text: pad the slot out to the marquee's edges (with a matching negative margin, so the layout doesn't move) and draw the marquee at that padded box. The arrows then sit inside the hover zone, and the marquee stays up while the pointer travels from the copy to an arrow. Hide it after a short delay (≈ 400ms) once the pointer leaves, so a small overshoot doesn't drop it.
- **One source of truth.** The pane select and the in-design arrows drive the same state, so changing either updates the other.
- **Defaults (when variations are on).** The frame loads on option 1 and renders without the pane (same fallback rule as above).
- **Exploration only, never production.** The switcher, the marquee and the unused options are for exploring. When a design is ported to Framer or other production code, carry over **only the chosen option** as plain text: no variant array, selector, marquee or arrows. If it's unclear which option was chosen, ask before porting (`DESIGN-framer.md` §6).

## 13. Provenance & changes from v2

- **`ref/` examples folder (2026-11-30).** `ref/` holds positive examples of well-made illustrations, one folder each with code and/or screenshots and a NOTES.md, indexed in `ref/README.md`. First entry: `ref/signals-to-actions-node-diagram/` (BD · Signals to Actions). `DESIGN-illo.md` points there before its Principles.
- **H5 (2026-11-30).** New `h5`: Semibold 600, 18/24, +1%, the `p3` size in the heading face. Use it with `p3` body for text outside cards (text columns, detail rows), title at 100% and body at the sub opacity, 8px apart. Text inside a card (bento) stays `h4`/`p2`. First used in Home v5 rounds 24–25.
- **Centred carousel for cycling cards (2026-11-30).** Cards that take turns (the signal feed and the like) never flip 180°. The active card sits dead centre, a little narrower and taller; the previous and next cards are smaller and translucent at the sides, with a visible gap (never behind or overlapping the active card; clarified the same day). New §5 subsection and a §10 Don't; `DESIGN-illo.md` Interaction points here.
- **Secondary buttons are monochrome (2026-11-30).** The secondary button's label moves from `color-1` (orange) to `neutral-10` (stone-950 light, stone-50 dark), with no orange on its edge, fill, hover or focus. The monochrome-primary option no longer changes the secondary. Updated §1 mode table, §7, §10, §11 CSS, `DESIGN-framer.md` and `DESIGN-ui.md`. Supersedes the orange-label entry of 2026-10-22.
- **Enterpret mark inverted against the mode (2026-11-30).** In illustrations the element that represents Enterpret always takes the opposite value to the mode: light mode keeps everything light with a near-black (stone-950) Enterpret circle and a white E; dark mode keeps everything dark with a white Enterpret circle and a near-black E. Rule in `DESIGN-illo.md` Principles and §10 Do's and Don'ts.
- **Copy variations only on request (2026-11-24).** §12 Copy variants is now opt-in: by default a design has one copy (the current one) with no options, select, marquee or arrows. Add the five options and the switcher only when Abe explicitly asks for variations. Supersedes the "default; don't ask" line from 2026-11-20.
- **Hero charts (2026-11-20).** The ranked bars and trend line from the AA / AE panel heroes are specced in `DESIGN-ui.md` §7; §9 points there.
- **Headers and dark default (2026-11-20).** Headers are a title + sub in one type style, the sub at 50% opacity with no gap (§3, from the AE hero). Eyebrows stay out; a reference's eyebrow becomes the title and its title becomes the sub. Title-to-sub gap is 0; the 16px gap now sits between the header and an optional body paragraph. Dark mode is the default for new work; light only when asked.
- **Reachable copy arrows (2026-11-20).** §12 Copy variants: the marquee is the hover zone (slot padded out to it), so the ‹ › arrows stay up while the pointer moves to them, with a ≈ 400ms hide delay.
- **Copy variants (2026-11-20).** New `DESIGN-copy.md` companion for the words, and §12 "Copy variants": every copy slot ships with five options (the given copy verbatim, plus four written from `DESIGN-copy.md`), a selector in the tweak pane and a hover marquee with ‹ › arrows in the design. Headline and subhead rotate as one unit. Exploration only: only the chosen copy is ported to Framer or production.
- **Card glimmer (2026-11-19).** Optional finish for bento cards in UI mocks: a top-to-bottom stone-50 wash and a 1px white inner highlight on an inner layer, so the edge and shadow don't change. Light: 10% → 100% wash, 100% highlight. Dark: 5% wash fading out by 75%, 3% highlight. Spec in `DESIGN-ui.md` §3.
- **Near black is stone-950 (2026-11-17).** `near-black` moves from slate-950 `#020617` to stone-950 `#0c0a09` in both modes, the same value as default text; slate is no longer used anywhere. "Black" in these docs (dots, chips, lines, fills) now means stone-950. Text styles default to stone-950. Contrast: stone-950 on stone-50 18.92:1, white on stone-950 19.76:1. Supersedes the near-black entry of 2026-11-02 below.
- **Heading tracking (2026-11-12).** Headings `h1`–`h4`, and any larger hero display size, are set at +1% tracking (`0.01em`); they were 0%. Weight, sizes and line-heights are unchanged, and so is the backup pairing (Schibsted Grotesk keeps −2 / −2 / −1 / 0%). Applied in the v8 brand-guide frame and Hero v8C.

- **Apps (2026-11-11).** New companion, `DESIGN-app.md`, from the Goo Field app: building real tools on Toolcraft (https://github.com/pixel-point/toolcraft), with Central icons. `DESIGN-illo.md` gains Signal from Noise and stacked-layer 3D (isometric, Stack Z, perspective).
- **Goo in v8 (2026-11-06).** `DESIGN-goo.md` joins v8, with the connect shimmer and hanging icon added to goo titles.
- **Product UI (2026-11-06).** New companion, `DESIGN-ui.md`, from the Hero v8B frame: the Wash window language and the tab control.

- **`color-1` is orange-500 (2026-11-06).** `color-1` moves from orange-600 to orange-500 in light, so `color-1` and `button-primary` are orange-500 in both modes. This trades contrast for one consistent orange: orange-500 on stone-50 is 2.68:1, below AA even for large text, where orange-600 was 3.41:1. Body copy stays neutral. Supersedes the `color-1` split in the entry below.
- **Back to orange (2026-11-06).** Orange replaces ember as the primary, and the custom ember ramp is retired for the Tailwind orange ramp. `button-primary` is orange-500 in both modes with a stone-950 label (7.05:1), not v7's orange-600 with a white label. `color-1` returns to v7's values, orange-600 in light and orange-500 in dark, because orange-500 text on the page is 2.68:1; orange-600 is 3.41:1. Buttons on ember and the ember hero become Buttons on orange and the orange hero, on an orange-500 surface with the same stone-950 text, white primary and hollow secondary. Entries below keep their original colour names.
- **Ember surfaces and buttons (2026-11-05).** The homepage hero goes all-in on a flat ember-500 surface. On ember, text is stone-950, the primary button is white with a stone-950 label, and the secondary button is hollow with a 1px stone-950 edge and label (§7, Buttons on ember). Web §2 adds the ember hero.

- **v8 ember ramp and ember-500 default (2026-11-05).** The ember ramp is retuned (ember-500 `#fe4d20`, ember-600 `#ee3102`; 50 is unchanged). ember-500 is now the primary in both modes: `color-1` and `button-primary` are both ember-500, and primary button labels are stone-950, not white. Contrast: stone-950 on ember-500 and ember-500 on stone-950 are 5.92:1; ember-500 on stone-50 is 3.19:1, AA large only. Supersedes the mode split in the entry below.

- **v8 ember primary (2026-11-05).** Ember, a custom 50 → 950 ramp, replaces orange as the primary, step for step: `color-1` is ember-600 `#ed2a03` in light and ember-500 `#fd4725` in dark; `button-primary` is ember-600 in both modes. Contrast moves to 4.08:1 for ember-600 on stone-50, 4.26:1 for white on ember-600 and 5.74:1 for ember-500 on stone-950. orange-400 stays as a gradient-only stop in Sunrise and Violet → orange.

- **Text and near black (2026-11-02).** Text is stone-950 by default (`neutral-10` in light, and dark text on any light fill); never black or near black unless a spec says so. The `black` token becomes `near-black`, slate-950 `#020617` in both modes (it was `#000000` in light), and "black" anywhere in these docs means near black. Labels on amber and pink fills move from black to stone-950. Supersedes the black entries in the 2026-11-02 ramp change below.

- **v6 ramp, white & black, amber & pink (2026-11-02).** Settled in the brand-guide prototype. White and black come out of the ramp as their own tokens (`white` `#ffffff`; `black` `#000000` in light and slate-950 `#020617` in dark, the one place slate is used). The neutral ramp is stone 50 → 950 in light (N1 stone-50 … N10 stone-950, stone-600 skipped) and mirrored in dark (N1 stone-950 … N10 stone-50), with the Tailwind v3 hexes replacing the earlier hand-tuned stone values. The page is `neutral-1` in both modes (dark moves from stone-900 to stone-950); bentos, the selected row and the selected pill use the new `--cte-surface` (`white` in light, stone-950 in dark); the secondary button fill is the new `--cte-button-secondary-bg` (stone-50 light, stone-900 dark). Usage references shift down one step so light-mode tones stay the same (muted text `neutral-7` → `neutral-6`, wells `neutral-3` → `neutral-2`, and so on); dark wells and tab tracks move to stone-900. New supporting accents `color-3` amber-500 and `color-4` pink-500, the same shade in both modes; in light they are below AA on the page (2.06:1 and 3.38:1), so they are for fills, marks and large type, with black labels. Slate was trialled as the neutral ramp and not adopted.

- **Enterpret Sans (2026-11-02).** Enterpret Sans (our Cal Sans build, self-hosted variable font) replaces Schibsted Grotesk for titles and DM Sans for body and UI. Titles and H1–H4 are Semibold 600 at 0% tracking (was 700, −2% / −2% / −1% / 0%); body 400 with 700 emphasis. DM Mono stays for data. Schibsted Grotesk + DM Sans remain as the backup pairing where Enterpret Sans cannot load.
- **Shadow scale (2026-11-02).** One soft shadow becomes three levels. M is the old `--soft-shadow` (0 1px 2px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.04)); new S (0 1px 2px rgba(0,0,0,0.05)) and L (0 2px 4px rgba(0,0,0,0.04), 0 12px 32px rgba(0,0,0,0.08)). S replaces the soft shadow on every raised element (secondary buttons, bentos, selected row, selected segmented pill, toasts); M is for popovers and menus, L for dialogs and sheets. `--soft-shadow` is retired.
- **v6 decisions (2026-10-30).** Settled in the brand-guide prototype; supersedes the "v6 violet & zinc" entry below. Eyebrows are removed: sections and heroes start with their heading, and the eyebrow → title gap goes. Orange is the primary in both modes (`color-1` orange-600 light, orange-500 dark) and `button-primary` is a separate token, orange-600 with a white label in both modes (hover darkens in light, lightens in dark); links follow `color-1`. New `color-2` secondary, violet-600 light / violet-500 dark, for gradients and supporting accents. The secondary button is `neutral-2` with a `--cte-edge-strong` edge and `color-1` label, going `neutral-10` when primaries are monochrome. Dark neutrals are the stone ramp mirrored (stone-900 → stone-50), replacing zinc. Status colours are per mode (light green-600 / yellow-500 / red-500; dark green-500 / yellow-400 / red-500) and the separate indicator token is gone: the chart indicator is `color-1`. Radius scale S halves every radius (buttons 6px, small 4px, cards and bentos 8px). A `--soft-shadow` sits under the hairline on secondary buttons, bentos, the selected content row and the selected segmented pill. Segmented-control hover is a flat 5% `neutral-10` fill, no imprint. Dark gradients are the three violet trials, Midnight violet by default; Night and Violet tonal are removed.

- **v6 violet & zinc (2026-10-30).** Dark mode moves from blue on slate to violet on zinc, step for step: `color-1` and the indicator are violet-500 `#8b5cf6`, `button-primary` violet-600 `#7c3aed`, the pill eyebrow fill violet-950 `#2e1065`, and the dark neutrals zinc-900 → zinc-50. Light mode (orange on stone) is unchanged. Four violet glows are added to §8 as trials beside Night; the Sunset and Ember drafts are removed. Entries below are historical and keep their original colour names.

- **v5 plain eyebrows (2026-10-28).** Eyebrows are plain `p4` text in `color-1` by default, with no pill. The pill (28px, stone-100 / blue-950 fill) remains an option via `.eyebrow.is-pill`; use one treatment per page or deck.

- **v5 introduction spacing (2026-10-28).** Eyebrow-to-title and subline-to-CTA gaps share a 32px default. Title-to-subline stays 16px. These semantic gaps are independent of the general spacing scale and CTA-row button gap.

- **v5 wrapping (2026-10-28).** Titles and H1–H4 use `text-wrap: balance`. Body paragraphs and hero subheads use `text-wrap: pretty` with a maximum readable measure of `66ch`. Narrower layout constraints still apply.

- **v5 title typography (2026-10-28).** Titles, display headlines, and headings H1–H4 use Schibsted Grotesk Bold 700. Body/UI remain DM Sans 400 with 700 emphasis; monospaced labels and data remain DM Mono 500. Sizes, line-heights, tracking, colors, and layout rules carry over from v4. This supersedes historical heading-family and weight entries below.

- **Ambient motion & drag (2026-10-28).** The DialKit Timeline is only for start-to-end sequences; ambient, always-on motion runs on a built-in clock with panel sliders. Drag-to-rotate follows the pointer (direct manipulation), with a reset.
- **DialKit by default (2026-10-27).** New §12: every tunable frame ships with a DialKit panel (and a Timeline for choreographed motion), loaded from the jsDelivr CDN at runtime because MagicPath can't install packages.

- **Mode split (2026-10-27).** Light uses orange and stone; dark uses blue and slate. The primary accent also supplies the non-semantic indicator. Historical entries below describe earlier versions and are superseded where they differ.

- **v4 typography (2026-10-27).** DM Sans replaces Rethink Sans for headings, body, and UI text. Headings and display titles use Light 300 instead of Semibold 600; paragraph emphasis remains Bold 700. DM Mono remains for data and metadata.


- **Split (2026-10-23).** Web-specific layout (page frame, hero, combined hero, section headers, bento placement on the page, gradient bands, frame CSS, web do's and don'ts) moved to `DESIGN-web.md`; illustrations (was §8b) moved to `DESIGN-illo.md`. Core section numbers are unchanged.
- **2026-10-22.** Forked from v2 `DESIGN.md`.
- **Type.** Rethink Sans replaces Timeless Sans for headings and body, and also covers the former `ui` role (Geist). DM Mono replaces Geist Mono for labels and data. The alternate heading sets (`serif h1`–`h4` in Timeless Serif, `grotesk h1`–`h4` in Clash Grotesk) and their font roles are removed. Sizes, line-heights, and tracking carry over from v2 unchanged.
- **Color.** Primary `color-1` is now `orange-500` (was `emerald-400`); `color-2` is now `blue-500` as the single accent (was `amber-400`). `sky-500` and `rose-400` (`color-3`, `color-4`) are removed. Stone neutrals and the mirrored dark ramp are unchanged.
- **Semantics.** Data and status use Tailwind `green-500` (positive), `yellow-400` (warning), and `red-500` (negative). Charts stay mostly neutral; orange (`color-1`) is a sparing indicator with no good/bad meaning. Blue is not a data color.
- **Removed.** The GUI component spec (fields, tabs, navigation, dialogs, switches, toasts, menus) and the references to `GUI.md` / `gui/themes/`.
- **Added (2026-10-22).** The page frame (full-height rails, full-width section lines, square corner nodes at every intersection), the hero composition, and buttons as flat pills (secondary as the inverse neutral, tertiary blue link).
- **Light and dark (2026-10-22).** Primary button is `orange-600` with a white label in both modes (new `button-primary` token; `color-1` stays orange-500 everywhere else). Page background and frame nodes are now per-mode roles (`--cte-page`, `--cte-node-fill`, `--cte-node-edge`) so dark pages are near-black stone-900 instead of stone-800. Added the light vs dark resolved-value table.
- **Data colors (2026-10-22).** Added `positive`, `warning`, `negative` (green-500, yellow-400, red-500) and the `indicator` role. Replaced the earlier interim mapping (blue = positive, orange = negative).
- **Look update (2026-10-22).** Buttons are 12px rounded squares (9px small); the secondary button is hollow (1px `--cte-edge-strong` outline); the small primary uses the mode’s `button-primary` with a white label like the full size. Frame nodes are 8px hollow circles. Links are orange (`--cte-link`: orange-600 light, orange-500 dark) instead of blue. Eyebrows are sans text in a pill. `--cte-node-edge` is renamed `--cte-edge-strong`.
- **Weights & nodes (2026-10-22).** Button and link labels are Regular 400, not Bold. The secondary button's label is `color-1` (orange-500). Corner nodes sit only on a section's four outer corners, never on inner dividers or column lines.
- **Headings & eyebrows (2026-10-22).** Headings H1–H4 are Semibold 600 (was Bold 700); `h1` tracking is −2% (was −3%). Rethink Sans now loads 400/600/700. Eyebrows are allowed only above a section's top heading, never on sub-sections.
- **Eyebrow color (2026-10-22).** Eyebrow pills are orange-500 text on a faint orange fill (`--cte-eyebrow-bg`: orange-100 light, orange-950 dark), no edge, 16px horizontal padding (was neutral text, white fill, hairline edge, 12px).
- **Hero, frame, actions & gradients (2026-10-23).** The hero is centered, frameless (no rails or nodes, nav included), with more space and a 16:9 visual slot below the copy; "Go headless" belongs to the hero. The frame starts at the first section after the hero. Section-level actions are secondary buttons; links only live inside sub-sections. Section headers may be centered, with `h2` kept to two lines. New §8 Gradients: OKLCH radial glow, default shape, and eight presets (four Stripe-inspired, four brand).
- **Gradient blur & grain (2026-10-23).** Blur defaults to 0 (the final presets use none). Added an optional procedural grain layer (feTurbulence, non-repeating, default 0.3 overlay).
- **Gradient presets (2026-10-23).** Sunrise, Day and Night finalized from the stop editor; presets are now stop lists of any length instead of five fixed rings.
- **Gradient blur & particles (2026-10-23).** Gradient glow gets a 10px blur by default. Added a note on the particle-ring exploration.
- **Illustrations, round 2 (2026-10-23).** No small dots (logos and bigger circles stand alone), Phosphor icons, red-500 only for the problem with the fix in black as the focus, flat stone / #1F1B4C panels for Taxonomy, Alerts and Routing.
- **Illustrations (2026-10-23).** New §8b: monochrome strokes and mono labels without brackets, gradient or neutral panels, orange only on Night (and the neutral panel), title + body lockup in the card.
- **Dark homepage & recognition row (2026-10-23).** The dark homepage mirrors the light one (combined hero with the Night glow and a dark E box, "Go headless" strip, wells and bentos). The recognition row (award chips) is removed from both.
- **Buttons, wells & bentos (2026-10-23).** The secondary button is no longer hollow: it has a `neutral-2` backing (stone-50 light, stone-800 dark). New **well** surface (`neutral-3`, no edge), one step below a bento. Bentos and wells run 24px from the rails (first tried at 16px) and sit 8px apart. On the combined hero the primary is "Talk to sales" and the secondary "Tour Enterpret"; the "Go headless" strip has 16px padding above and below, and its closing line may pass behind the E box.
- **Hex vs v4.3.** Pinned hex values are the Tailwind v3 sRGB values; v4.3 defines the same names in OKLCH and renders slightly more vivid: `orange-500` is `#ff6900` in v4.3 (vs `#f97316`), `orange-600` `#f54900` (vs `#ea580c`), `violet-500` `#8e51ff` (vs `#8b5cf6`), `violet-600` `#7f22fe` (vs `#7c3aed`), `green-500` `#00c950` (vs `#22c55e`), `green-600` `#00a63e` (vs `#16a34a`), `yellow-400` `#fdc700` (vs `#facc15`), `yellow-500` `#edb200` (vs `#eab308`), `red-500` `#fb2c36` (vs `#ef4444`). The stone steps differ by a few points. Switch to the v4.3 hexes only as an explicit brand decision.
