# Enterpret v8 — Product UI

How we draw product UI on marketing pages, and the tab control that switches between screens. Taken from the "Hero v8B" frame in MagicPath, where it's live: `HeroV8BScreens.tsx` (the screens), `HeroV8B.tsx` and `HeroV8B.css` (the tabs and the buffer around them). Builds on the core system in [`DESIGN.md`](DESIGN.md); page layout is in [`DESIGN-web.md`](DESIGN-web.md).

This is an illustration of the product, not a copy of it. It should read as real software at a glance, stay quiet enough to sit under a hero, and tell one story per screen.

## 1. The idea

- **One window, many products.** Enterpret, Claude and Slack are all drawn in the same language, called **Wash**: a stone sidebar, a white main pane with a faint orange glow in its corner, 14/18 text and hairline rows. We never recreate another product's look. Its logo and its content are enough to say where you are.
- **One story per screen.** A screen shows one moment: a signal with its proof, an answer with a dashboard, a thread with a card. No settings, empty states or menus unless they are the story.
- **One accent.** Everything is stone, except orange on the thing that matters: the newest bars, the trend line, a status dot. Brand colors appear only in a logo.
- **Real content.** Use real-sounding numbers, accounts and customer quotes that agree with each other across screens (412 conversations is 412 everywhere). Sample data is marked "Example" where it could be mistaken for a claim.

## 2. The window

The window sits inside the buffer (§5).

| Part | Spec |
| --- | --- |
| Window | Full width of the buffer, 580px tall (auto, min 520px, below 1024px). `neutral-1` fill, 16px radius, 1px hairline plus `--shadow-l`. Clips its content |
| Inner padding | 4px, so the main pane sits just inside the window |
| Sidebar | 212px, 8px padding, no fill of its own (the window's stone shows through). Hidden below 768px |
| Main pane | Fills the rest. 12px radius, padding 24 top, 28 sides, 20 bottom (20 all around on mobile) |
| Corner glow | The pane's only decoration, at top right: `radial-gradient(in oklch shorter hue ellipse 42% 52% at 100% 0%, #fed7aa 0%, rgb(254 215 170 / 0) 100%), #ffffff` (orange-200 fading out, over white) |
| Screen change | New screen fades in and rises 6px, 320ms on the long curve. No motion when reduced motion is on |

## 3. Type and color inside the window

UI text is smaller than page text, and uses Enterpret Sans throughout. DM Mono isn't used here.

| Role | Size / line | Weight | Color |
| --- | --- | --- | --- |
| Screen title | 24/24 | Semibold 600 | stone-950 |
| Card title | 18/24 | Semibold 600 | stone-950 |
| Brand name in sidebar | 16/20 | Semibold 600 | stone-950 |
| Body, rows, nav | 14/18 (14/20 for chat text) | Regular 400 | stone-950, or stone-500 when secondary |
| Row title | 14/18 | Bold 700 | stone-950 |
| Labels, meta, chips, section names | 12/16 | Regular 400 | stone-500 (chips stone-700) |
| KPI value | 24/24, tabular | Semibold 600 | stone-950 |

| Token | Value | Use |
| --- | --- | --- |
| Hairline | `rgba(0,0,0,0.10)` | Card edges, row dividers, chip edges |
| Small shadow | `0 1px 2px rgba(0,0,0,0.05)` (`--shadow-s`) | Anything raised: active nav, selected row, chips, inputs |
| Inset fill | stone-100 `#f5f5f4` | User chat bubbles, avatars, inset pieces inside a bento (tags) |
| Chart neutral | stone-200 `#e7e5e4` | Bars that aren't the point |
| Accent | orange-500 `#f97316` | The one highlight |
| Mention | orange-100 `#ffedd5` fill, orange-800 `#9a3412` text | @mentions in chat |

**Surfaces inside the window: Bento by default.** Every card-like panel in a UI mock (KPI tiles, tiles, detail and list cards, a database panel, embedded cards, quotes) is a **bento**: an opaque raised surface with a hairline and the small shadow. Taken from the "Bento" preset in `BuildV8Riff.css` (Build · v8 · Riff).

| Part | Light | Dark (`.hp-dark`) |
| --- | --- | --- |
| Fill | `#ffffff` | `--cte-surface` (stone-950 `#0c0a09`) |
| Edge + shadow | `box-shadow: 0 0 0 1px rgb(0 0 0 / 0.1), 0 1px 2px rgba(0, 0, 0, 0.05)` (hairline + `--shadow-s`) | `0 0 0 1px rgb(255 255 255 / 0.1), 0 1px 2px rgba(0, 0, 0, 0.05)` (`--border` + `--shadow-s`) |
| Radius | 8px | 8px |

```css
.bento-ui { background: var(--cte-surface); border-radius: 8px; box-shadow: 0 0 0 1px var(--border), var(--shadow-s); }
```

The riff hardcodes `#ffffff` and has no dark override for Bento; in dark, use the tokens above (the same as core's bento, `DESIGN.md` §4). Pieces inset inside a bento stay stone-100, never another bento. The alternates remain as DialKit options in the riff's **Surfaces** control: **Lift** (white, `0 0 0 1px rgb(0 0 0 / 0.06), 0 1px 2px rgba(16,24,40,0.04), 0 8px 24px -6px rgba(16,24,40,0.10)`; dark stone-800 with a deeper shadow), **Well** (stone-100, no edge, no shadow) and **Hollow** (transparent, hairline only).

**Glimmer (optional finish on a bento card or tile).** Makes a UI card feel a touch more 3D without touching its edge. Two parts, drawn on a layer inside the card (`::before`, `inset: 0`, `z-index: -1`, `border-radius: inherit`, with `isolation: isolate` on the card), so the hairline and drop shadow stay exactly as above. Dark mode is much quieter than light. From Automate · v8 · Simple (fair-world-4261), where it's on by default with its DialKit **Cards** controls.

| Part | Light | Dark (`.hp-dark`) |
| --- | --- | --- |
| Wash (top → bottom) | stone-50 `rgb(250 250 249)` from 10% to 100% opacity | stone-50 at 5% at the top, fading to 0% by 75% of the card's height |
| Top highlight (1px inner shadow) | white at 100% | white at 3% |

```css
.card { position: relative; isolation: isolate; }
.card::before { content: ""; position: absolute; inset: 0; z-index: -1; border-radius: inherit; pointer-events: none;
  background: linear-gradient(to bottom, rgb(250 250 249 / 0.1), rgb(250 250 249 / 1));
  box-shadow: inset 0 1px 0 rgb(255 255 255 / 1); }
.hp-dark .card::before {
  background: linear-gradient(to bottom, rgb(250 250 249 / 0.05), rgb(250 250 249 / 0) 75%);
  box-shadow: inset 0 1px 0 rgb(255 255 255 / 0.03); }
```

**Radius inside the window:** 12 pane, 8 rows and cards and tiles, 6 nav items and chips and buttons, 4 bars, 2 tags.

**Spacing inside the window:** 20 between the header and content, 16 between columns (20 for chat beside a card), 14 inside rows and cards, 8 between KPI tiles, 4 between list rows.

## 4. Parts

- **Brand.** Logo in an 18px slot, 8px gap, name. Padding 6 top, 14 bottom, 8 sides. A third-party logo goes black at 80% (`filter: brightness(0)`, opacity 0.8), so it doesn't compete. Slack, the exception, keeps its four colors because it's the workspace's mark.
- **Nav item.** 14/18, 6px radius, padding 6/8, 8px gap to any icon, truncates. Active: white fill, stone-950 text, small shadow. Rest: no fill, stone-500.
- **Section label.** 12/16 stone-500, 18 above and 6 below.
- **Header row.** Title, then a 14/18 stone-500 note ("Last 7 days"), then chips pushed right. Wraps on narrow screens.
- **Chip.** 12/16 stone-700, white fill, hairline, small shadow, 6px radius, padding 4/10. Filters and status ("All products", "Enterpret connected").
- **List row (selectable).** 8px radius, padding 12/14, three lines: 12/16 tag, 14/18 bold title, 14/18 stone-500 meta. A 6px orange dot before the tag marks the hot one. Selected: white fill, hairline, small shadow. Hover: stone-950 at 5%. Real buttons with `aria-pressed`, and picking one swaps the detail card.
- **Detail card.** Bento (§3), 16px padding. Top to bottom: 12/16 label, 18/24 title, KPIs, chart, quote.
- **KPI tiles.** Auto-fit grid, 104px minimum, 8px gap. Bento tile (§3), padding 10/12. Value first, label under it. Use `dl`/`dt`/`dd`.
- **Trend line.** 2px orange, round caps and joins, no axis or gridlines, non-scaling stroke. It grows to fill the card's spare height (84px minimum).
- **Bars.** Flat, 4px radius, 12px gap, no axis. Stone-200, with the last one or two in orange. The story is the jump at the end.
- **Quote.** Bento (§3), padding 12/14. 14/18 quote, then 12/16 stone-500 source ("Zendesk · ticket #48211"). Every number gets a quote nearby: that's the proof.
- **Chat.** User bubble: stone-100, 8px radius, padding 10/14, right-aligned, 88% max. Agent steps: 14/18 stone-500 with a 14px check, 6px apart. Answer: plain 14/20 text, no bubble. Input: white, hairline, small shadow, stone-500 placeholder, pinned to the bottom.
- **Message.** 32px avatar (stone-100, hairline, 6px radius), 12px gap. Name bold, optional `APP` tag (10/14, stone-100), 12/16 time. Text 14/20. 16px between messages.
- **Embedded card.** Inside a message: bento (§3), 14px padding, 440px max.
- **UI button.** 14/18, white fill, 1px stone-300 edge, small shadow, 6px radius, padding 5/10. Smaller and quieter than page buttons. A button can jump tabs: "Open in Enterpret" goes to the Enterpret tab.

## 5. Tab control and buffer

The tabs and the window share one shape: a translucent **buffer** around the window, with a **bump** that grows out of it to hold the tabs. Tabs and content read as one object.

```
 ╭──────────────────────────────────────────────╮
 │  ┌────────────────────────────────────────┐  │  buffer: 12px around the window
 │  │  window (§2)                           │  │
 │  └────────────────────────────────────────┘  │
 ╰──────────╮                        ╭──────────╯
             ╲_ [ Tab ]  Tab   Tab  _╱            bump: 52px, curved shoulders
```

**Buffer**

| Part | Spec |
| --- | --- |
| Width | 1184px max, centered |
| Fill | stone-300 `#d6d3d1` at 25% |
| Padding | 12px around the window (8px at 720px and below) |
| Corner radius | 28px (20px below 720px wide) |
| Bump | 52px tall, centered, as wide as the tabs |
| Shoulders | 72px wide cubic curves flowing into the bump, control points at half the shoulder width. They shrink on narrow screens, 12px minimum, so the bump never outgrows the buffer |
| Position | Below the window by default. It can sit on top, with the same shape flipped |

The shape is one SVG path behind the content, redrawn from measured sizes. This is the bottom version; `w`, `ht` are the buffer's size, `tw` the tabs' width, `f` the shoulder, `r` the corner, `h` the bump:

```js
const a = (w - tw) / 2 - f, b = a + f, c = b + tw, d = c + f, k = f * 0.5, y = ht - h;
`M${r} 0H${w - r}A${r} ${r} 0 0 1 ${w} ${r}V${y - r}A${r} ${r} 0 0 1 ${w - r} ${y}
 H${d}C${d - k} ${y} ${d - k} ${ht} ${c} ${ht}H${b}C${b - k} ${ht} ${b - k} ${y} ${a} ${y}
 H${r}A${r} ${r} 0 0 1 0 ${y - r}V${r}A${r} ${r} 0 0 1 ${r} 0Z`
```

**Tabs**

| Part | Spec |
| --- | --- |
| Tab | 44px tall, padding 0/20, Regular 400 18/24 (40px, 0/12, 14/18 at 720px and below). No wrapping |
| Rest | stone-700 text, no fill |
| Hover | stone-950 text, stone-950 at 5% fill |
| Active (default) | A DS secondary button: `--btn2-bg` fill, strong edge, `--shadow-s`, 12px radius, `neutral-10` label (monochrome, no orange) |
| Active options | **Black:** stone-950 fill, stone-50 label, 8px radius. **White:** white fill, hairline, `--shadow-s`, stone-950 label |
| Moving indicator | One pill slides between tabs on `transform` and `width`, 300ms long curve, measured from the active tab. No slide when reduced motion is on |
| Gap to edge | 10px between the tabs and the buffer's outer edge |
| Labels | Short, and about where you are: "Enterpret", "In your agent", "In Slack" |

**Behavior:** a real `tablist`. Tabs are `role="tab"` with `aria-selected`, `aria-controls` and roving `tabIndex`; left and right arrows move between them and wrap. The window is the `tabpanel`. Re-measure on resize and once fonts load, since the pill and bump depend on text width.

**On the page:** the glow behind the hero ends at the middle of the buffer, so the buffer straddles the edge of the field and the logo wall follows below it (web §2).

## 6. Riffing on it

To add a screen, keep the window and change what's inside:

1. **Pick the moment.** One sentence: "A signal fires and you can see the proof." If it needs two sentences, it's two screens.
2. **Pick where it happens.** Enterpret, an agent, or a tool people already use. The sidebar says where you are in about five items.
3. **Pick a layout.** All three screens so far are one of two: list plus detail (5:6 columns), or a single conversation. Start from those.
4. **Spend the accent once.** Decide what's orange before you draw anything else.
5. **Add the proof.** A number and a quote, from a named source.

**Keep:** the stone and white window, 14/18 text, Bento cards (§3), one accent, the buffer and bump, real tabs.

**Free to change:** the screen count and tab labels, the column split, which parts appear, the corner glow's color (amber or violet work if the page around it calls for one), the buffer's tint, the tabs above or below.

**Ideas to try**
- More surfaces: a Linear issue, a Salesforce account note, a Notion page or a Cursor sidebar, using the same Wash window with only the logo and content changing.
- Tabs as a story: Signal → Agent → Fix, so each tab is the next step on one incident, rather than a different place.
- Live moments: rows arriving one at a time, a KPI ticking up, the agent's checks landing in order.
- Connected tabs: a card in one screen opens the next, like "Open in Enterpret" does today.
- A smaller window: a single card in the buffer, for sections further down the page.

**Avoid:** another product's real UI or colors, empty or loading states, more than one accent, text below 12px, stacked shadows, gradients other than the corner glow and the card glimmer wash, and any caption explaining how to use it.

## 7. Hero charts

Two charts from the panel heroes (AA "Hero · Panel, ask", AE "Hero · Panel, beginning", and "Hero · Panel, theme"). Values below are the dark defaults; dark is the default mode (core intro).

### Ranked bars

A short ranked list (about 3 rows) where each row shows a share of 100.

- **Row.** The name on the left (`p3`, 18/24) and the value on the right (tabular nums), then the bar 10px below. Rows are 22px apart.
- **Track.** Every bar runs the **full width**. The track is 32px tall with 3px padding and a 10px radius. Behind the fill, the empty remainder is faint vertical ticks: white at 13%, 2px wide with a 4px gap and 18px tall, centered vertically. There is no other track fill.
- **Ring.** One ring wraps the whole track: an inset 1px hairline (white 8%), a 2px gap in the page or panel colour, then a faint 1px outer border (white 8%).
- **Fill.** The share is a solid fill at its true percentage, 7px radius, with a 1px inner hairline and a 2px dark gap ring. The winner (#1) is `color-1` (orange-500), with its name in stone-50 and its value in `color-1`. Every other row is stone-600, with its name in stone-300 and its value in stone-400. One accent per chart (core §9).
- **Motion.** The bars fill left to right in rank order, staggered (about 6% of the cycle apart), with the value fading in alongside. With reduced motion, show the filled state.
- **Totals.** Big numbers can close the panel (label in stone-500 16/20, value 34/40): the headline figure in stone-50, the supporting one in stone-400.
- **Tuning.** Expose Tick height, Tick width and Tick gap in a `Chart` folder (defaults 18 / 2 / 4).

### Trend line, this week against last

- This week is a solid stone-50 line (2.5px, round joins and caps). Last week is a dashed stone-500 line (1.5px, `3 4` dashes).
- The gap between the two lines is filled with the faint neutral hatch (core §9), never an accent.
- One `color-1` dot (r 5) marks the latest point. That's the chart's one accent.
- A single hairline baseline (white 8%), no axes or gridlines. The legend sits above, with the dashed swatch beside "Last week".
- Motion: the line draws in, then the hatch fades in, then the dot appears.

## Changes

- **2026-11-20.** New §7, Hero charts: ranked bars (full-width ticked track, one ring, accent winner) and the this-week vs last-week trend line, from the AA, AE and Panel-theme heroes.
- **2026-11-19.** Added the **Glimmer** finish for bento cards and tiles: a stone-50 wash and a 1px white top highlight on an inner layer. Light uses a 10% → 100% wash and a 100% highlight. Dark uses a 5% wash fading out by 75% and a 3% highlight. From Automate · v8 · Simple.
- **2026-11-18.** Bento is the default surface for cards in UI mocks (KPI tiles, cards, quotes, embedded cards, panels), from the "Bento" preset in Build · v8 · Riff. Replaces the stone-100 inset tiles and quotes and the shadowless detail and embedded cards. Lift, Well and Hollow stay as DialKit alternates.
- **2026-11-06.** Created from the Hero v8B frame: the Wash window language, its parts, and the tab control with its buffer and bump.
