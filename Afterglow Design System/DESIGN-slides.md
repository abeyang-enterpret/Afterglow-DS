# Enterpret v3 — Slides

Slide-specific rules for decks (the Enterpret Deck Builder, exported to Google Slides). Builds on the core system in [`DESIGN.md`](DESIGN.md) (colors, type, spacing, shape, buttons, gradients, data viz); everything there applies here. Slides do not use the web page frame (web §1); see §2. Section references like "core §8" point into `DESIGN.md`, "web §1" into `DESIGN-web.md`.

## 1. Canvas & scale

- **Canvas.** 16:9, authored at **1920×1080**.
- **Everything at 2×.** Slides use the core styles, tokens and radii at twice their web size, so a deck reads at presentation distance. Doubling is the only change; families, weights, tracking and line-height ratios stay as in core §2.

| Core style | On a slide (size / line) | Typical use |
| --- | --- | --- |
| hero display (core §2) | 144 / 144 | Cover title |
| `h1` | 96 / 96 | Section, closing and statement titles |
| `h2` | 72 / 72 | Content slide title |
| `h3` | 54 / 54 | Column heading, large box title |
| `h4` | 48 / 48 | Box and step titles |
| `p1` | 72 / 96 | Quote |
| `p2` | 48 / 72 | Cover / section subtitle, agenda items |
| `p3` | 36 / 48 | Content subtitle, body, bullets |
| `p4` | 28 / 36 | Text inside boxes and steps |
| `mono-1` · `mono-2` · `mono-3` | 28 / 34 · 24 / 28 · 20 / 24 | Section label · card labels, deltas · chart callouts |

| Element | On a slide |
| --- | --- |
| Hairlines (edges, dividers) | 2px |
| Bento / well radius | 16px (2× `radius-m`) |
| Gap between bentos | 16px |
| Bento / well inner padding | 48px |

- **No buttons on slides (Abe, 2026-12-01).** Slides are presented, not clicked: never put a button (primary, secondary or link-button) on any slide, closing included. A call to action is written as text (title, sub or a `p3` line).
- **Small text lines are `p3`, not mono.** Cover and closing footer lines (presenter, date, contact) are `p3` in `neutral-6`; mono stays for labels, data and chart text.

## 2. Slide layout (no grid)

Slides do **not** use the web page frame: no rails, no section lines, no corner nodes. The page is plain.

- **Geometry.** Content sits in a 1680×888 box, 120px from the sides and 96px from top and bottom, so the title sits high and left and leaves room for the work being shown. Bentos, wells, photos and embeds may reach 48px past it (§5); photo slides may also run down to 48px from the bottom edge.
- **No footer on individual slides.** A slide built on its own (for example one MagicPath frame per slide) has no footer: no deck description, no slide number, no wordmark.
- **Compiled decks get navigation, not a footer.** When the slides are compiled into one deck, the deck adds the navigation below; it never adds a deck description, slide number or wordmark to the slides.

### Deck navigation (compiled decks)

A compiled deck is one frame that shows every slide in order, top-left to bottom-right as they sit on the canvas. Each slide runs live (its own page in the deck), so shaders, embeds and interactions work and later edits to a slide show up in the deck.

- **Recede, never lead.** The navigation is nondescript: it blends into the slide and is never the centerpiece. No bar or pill behind the dots.
- **Layout.** Bottom center, 24px from the bottom edge: a round previous button, the page dots, a round next button, 12px apart.
- **Dots.** Translucent stone so they read on light and dark slides: stone-400 at 45% (85% on hover), 6px, one per slide. The current slide is a short stone-500 bar (16px, 90%), not the orange accent.
- **Buttons.** 32px circles, translucent stone-500 (28%, 50% on hover) with a light chevron; disabled at the first and last slide.
- **Hidden until needed.** The navigation fades in when the pointer moves over the slide and fades out after 2 seconds without movement, or when the pointer leaves the deck. It stays while the pointer is on it, and shows briefly after each slide change.
- **Titles on hover.** Hovering a dot shows a small tooltip with the slide's number (`mono`) and its title.
- **Slides with a scrolling embed** (§5 "Embedded pages") drop the dots for one compact dark pill: previous, the count ("6 / 27" in `mono`), next. It fades the same way.
- **Keys work everywhere.** Left / right arrows (and Page Up / Page Down for clickers) move between slides from any slide, including while a slide's own embed has focus; Home and End jump to the ends. Space, Up and Down are left to the slide so embeds can scroll.
- **Keep the place.** The current slide is kept in the URL (`#slide-6`), so a reload stays on the same slide.
- **Never get stuck.** A bottom-center hover zone (about 680×88px, invisible) sits above the slide; moving into it always brings the navigation back, even when the pointer is deep inside a slide's own app. The arrow keys listen inside every level of a slide, including apps embedded inside it, and keep checking as they load; where a browser blocks that, the deck takes focus back after each click so the arrows still advance.

## 3. Slide types

No slide type carries a footer (§2).

| Type | Background | Content |
| --- | --- | --- |
| **Cover** | Neutral or gradient | "Enterpret" wordmark at the top; display title (≤ 16ch); `p2` subtitle in `neutral-6` (≤ 40ch); `p3` line in `neutral-6` under it (presenter · date). Centered by default, left as an option |
| **Section** | Neutral or gradient · **dark by default** | `mono-1` label, numbered automatically ("Section 02") unless overridden; `h1` title (≤ 20ch); `p2` subtitle. **Centered by default**, left as an option |
| **Closing** | Neutral or gradient | Wordmark; `h1` title; `p2` subtitle; `p3` contact line in `neutral-6` |
| **Agenda** | Neutral | Title left; numbered rows (`mono-2` number, `p2` item, `mono-2` timing) split by hairlines. Up to 7 rows; above 5, items drop to `p3` |
| **Title & body** | Neutral | Header plus a paragraph or bullet list (`p3`, ≤ 60ch). Layout: title left with body right, or stacked |
| **Statement** | Neutral | One `h1` line, centered (≤ 22ch), optional subtitle |
| **Quote** | Neutral | Quote in `p1` (≤ ~180 characters; longer drops to `p2`); name in `p3-plus`, role and company in `mono-2` |
| **Bento grid** | Neutral | Header plus 1–6 boxes, title left or title on top. Box: optional `mono-2` label, `h3`/`h4` title, `p4` text |
| **Two columns** | Neutral | Header plus two columns: `mono-2` label, `h3` heading, body or bullets |
| **Steps** | Neutral | Header plus 2–5 steps in order: "Step 01" in `mono-2`, `h4` title, `p4` text |
| **Stats** | Neutral | Header plus 2–4 numbers (see §7) |
| **Bar chart** | Neutral | Header plus up to 8 bars (see §7) |

### Templates

Six layouts are the starting point for any new slide (canvas page "Slides", row BX–CC; source `slide-templates/gen.py` in the project files). Pick the closest template and swap in the content. Don't build a one-off layout when one of these fits. The templates came from studying a peer's product deck (Ramp, 2026-12-01). Their patterns were kept, but every detail follows this system, not theirs.

**Shared across every template**

- **Geometry.** Header at the content box (120 / 96). The body starts 64px below the header and runs to 48px from the bottom. Surfaces reach 48px past the content edge on the sides (left/right 72px).
- **Header.** Title + sub in one style (§4), sub at 50%. Size is a tweak: `h2` 72 (default), `h3` 54 or `h4` 48. The body moves down to match.
- **Box text.** A title + sub pair at 36/44, Semibold, with the sub at the same opacity as the header's sub. No mono step labels and no numbering ("Step 01").
- **Theme as tokens.** Every template sets `--bg`, `--ink`, `--muted` (`neutral-6`), `--line` (hairline), `--surf` (bento/well) and `--bg2` on its root, and the markup uses only those. A dark background flips them all: ink stone-50, muted stone-400, hairlines white 12%, surfaces Stone 800.
- **Tweaks.** Colours are enums named in Tailwind (never hex pickers):
  - `background`: White (default), Stone 50, 100, 200, 900 and 950; Cover also gets Midnight violet.
  - `surface`: Auto, White, Stone 50, 100, 200, 800 or 900. Auto is Stone 100 on white, White on Stone 100/200, and Stone 800 on dark.
  - `subOpacity`: 0.2–1, default 0.5.
- **Placeholders.** A media slot is a `surface` well with a centred `mono` label ("Product UI"). Copy is short, real Enterpret copy, never lorem ipsum.
- **No buttons and no footer** (§1, §2).

| Template | Layout | Tweaks (defaults first) |
| --- | --- | --- |
| **Cover lockup** (BX) | Wordmark top-left (240px); title + sub at 96 (header unit, sub 50%); `p3` line in `neutral-6` at the bottom (presenter · date). Abe's default background: Stone 950. | align Left / Centered · titlePosition Center / Top / Bottom · titleSize 96 / 144 / 120 / 72 · wordmark on · label on |
| **Steps** (BY) | Header, then 3–5 equal boxes across the body, 16px apart. Each box holds a title + sub at 36/44, left-aligned, vertically centred. Abe's default background: Stone 950. | columns 4 / 3 / 5 · labelPosition Center / Top / Bottom · style Bento / Outline / Well (one panel split by 2px hairlines) · surface |
| **Text and UI** (BZ) | A text column (header `h3` 54 by default, then one or two `p4` paragraphs in `neutral-6`) beside a media well. The well runs from 48px top to 48px bottom, 96px from the text, and 48px past the content edge. | mediaSide Right / Left · textWidth 760 (480–880) · textPosition Top / Center · secondParagraph on · surface |
| **Full product** (CA) | Header, then one media well filling the body. | media Wide (48px past the content edge) / Content box / Bleed (edge to edge, square corners) · surface |
| **Comparison** (CB) | Header, then two columns 16px apart, each led by a `mono-2` label. Rows are a `p4` Bold title + `p4` `neutral-6` line, split by 2px hairlines. The left column ("without") is plain. The right column ("with Enterpret") is a dark bento with every row inside it, and its label gets the orange dot. | rows 3 / 2 / 4 · highlight on · bentoColor Stone 950 / 900 / 800 |
| **Text cards** (CC) | Header, then 2–4 equal cards. Each card holds a title + sub at 36/44, at the top or bottom, with an optional media slot (`--bg2`) filling the rest. | columns 3 / 2 / 4 · textPosition Top / Bottom · media off · style Bento / Outline · surface |

There is no closing template. End a deck on a Cover lockup, or on a Statement or Section slide (§3).

## 4. Headers on slides

- A content slide's header is a title + sub block (core §3): both in `h2` (≈ 24ch), the sub on the next line at 50% opacity, no gap. The sub is optional and one line.
- **No eyebrows** (core §7). A slide starts with its title. If a reference slide has an eyebrow, it becomes the title and the old title becomes the sub. Boxes, columns, steps and stats use `mono-2` labels; Section slides use the `mono-1` section label.

## 5. Surfaces on slides

Bentos and wells are core §4. Layout slides (Bento grid, Two columns, Steps, Stats) let the author pick the surface:

- **Bento**: separate raised boxes, 16px apart.
- **Well**: one recessed panel holding every item, with the items split by 2px hairlines inside it.
- **Plain** (Two columns and Stats only): no surface; columns are split by a vertical hairline, with no nodes.
- **Placement.** Bentos and wells reach 48px past the content edge, and their 48px inner padding puts text back on the content edge. This is the 2× version of web §3 "Bentos and wells on the page".

### Photos

For slides that show work or references (campaigns, OOH, screenshots):

- **Maximize the photos.** Below the title (32px gap), photos fill the rest of the slide, reaching 48px past the content edge on the sides and down to 48px from the bottom. 16px between photos, 16px radius, cropped to fill their slot (`object-fit: cover`). With three photos, one spans the full height on one side and two stack on the other; put a portrait photo in the tall slot. Screenshots sit side by side at one shared height, each at its own aspect ratio, uncropped.
- **No captions or source labels** under photos. If the source matters, it goes in the subtitle (e.g. the site's URL under the title, `p3` in `neutral-6`).
- **Click to enlarge.** Every photo can be clicked. It grows from where it sits on the slide to fill the screen (the whole photo, uncropped, 94% of the viewport) over a stone-950 88% backdrop. Clicking anywhere, on the photo or around it, shrinks it back into its slot; Escape does the same. 420ms, `cubic-bezier(.22, 1, .36, 1)`, both ways. Hovering a photo scales it 3% inside its slot and shows the zoom-in cursor; no hint text (core §7).

### Embedded pages

For slides that show a live web page or a MagicPath design (a homepage hero, an app):

- **Fit to 16:9.** Lay the page out at a web size (1440×810) and scale it to fill the slide, so its web type reads at slide size. The first screen is what a visitor sees above the fold on a 16:9 display.
- **Scrollable for live demos.** The page scrolls inside the slide (wheel, trackpad, keys), so the presenter can walk down it live. Sticky elements such as the nav stay sticky. No visible scrollbar.
- **Live when possible.** Embed the page itself, or carry the design's real code, rather than a screenshot. When a site refuses to be embedded (`frame-ancestors` / `X-Frame-Options`), fall back to screenshots set as photos (§5 "Photos"), with the site's URL as the subtitle.

## 6. Backgrounds & gradients

- **Neutrals.** Light: **pure white `#ffffff`** (default; Stone 50 only by request). Dark: **Stone 900 `#1c1917`** (default, whenever a slide is in dark mode), or Stone 950 by request. Wells and recessed surfaces on a dark slide step up to Stone 800. Content slides always use a neutral.
- **Gradients are for Cover, Section and Closing slides only**, so text, boxes and data on content slides stay on flat neutral.
- **Presets.** Light slides: **Sunrise** or **Day**. Dark slides: the dark violet preset, **Midnight violet** until one of the core §8 violet trials is picked. Other drafts are not offered. Switching a slide's mode swaps the gradient: Sunrise or Day becomes Midnight violet, Midnight violet becomes Sunrise.
- **Linear, not radial.** On a full slide the radial glow doesn't hold up, so slides use a **linear** gradient with the same final stop lists as core §8, read from the bottom edge (first stop) to the top (last stop). Still interpolated in OKLCH. No top fade mask.
- **Three directions only.** **Straight** (bottom to top, `0deg`, the default), **45° left** (`315deg`), **45° right** (`45deg`). No free angle.
- **Grain** is on by default (core §8 settings) and covers the whole slide.

## 7. Data on slides

Charts follow core §9; on a slide:

- **Stats.** Value in Rethink Sans Semibold 600 at 128px (112px with four numbers), −2%, tabular nums, never wrapping. Above it, the `mono-2` label; below it, the delta: a status dot plus `mono-2` text in `neutral-10`; then an optional `p4` note. At most **one** stat carries the orange indicator, shown as an orange dot before its label.
- **Bar chart.** Vertical bars in `neutral-4` (light, stone-300) or `neutral-5` (dark, stone-500); one optional orange indicator bar with a `mono-3` callout on a short leader line; three gridlines (0, half, max) with `mono-3` tick labels; values above bars and labels below, both mono caps.

## 8. Modes

- Each slide has its own mode (light or dark).
- The deck-wide light/dark switch sets every slide **except sections**, which stay dark so they feel different from the rest of the deck. A section can still be switched by hand.

## 9. Export

- The deck exports to **Google Slides**, so every slide stays editable: text as text, surfaces as shapes.
- **Backgrounds** are neutrals or the gradient presets above, never images.
- **Photos** (§5 "Photos") are allowed on content slides. Click to enlarge is interactive and only works where the slide runs live (MagicPath); an exported slide keeps the photo static.

## 10. Do's and Don'ts (slides)

**Do**
- Build each slide without a footer; a compiled deck adds quiet navigation instead (§2 "Deck navigation").
- Keep deck navigation nondescript: no bar, translucent stone, hidden until the pointer moves.
- Default sections to dark and centered.
- Offer bento or well on layout slides.
- Start every new slide from a template (§3 "Templates") and its tweaks.
- Name colour tweaks in Tailwind ("Stone 950"), never as hex pickers.
- Make every photo click to enlarge, and click anywhere to shrink it back (§5).

**Don't**
- Don't draw the web grid on slides: no rails, section lines or corner nodes.
- Don't add a footer (deck description, slide number or wordmark) to an individual slide.
- Don't use radial gradients on slides, angles other than the three directions, or gradients on content slides.
- Don't offer the Ember gradient, Night or other retired or draft presets.
- Don't put buttons on slides, closing included.
- Don't number steps ("Step 01") or use mono for box titles.
- Don't use eyebrows. Start a slide with its title; labels inside are `mono-2`.

## Changes

- **2026-12-01.** Slide templates (§3 "Templates"): Cover lockup, Steps, Text and UI, Full product, Comparison (dark "with" bento) and Text cards, with shared token theming and Tailwind-named tweaks. Patterns studied from Ramp's product deck and rebuilt on this system. Source: Abe, canvas page "Slides" BX–CC.
- **2026-12-01.** No buttons on any slide (closing included); cover and closing footer lines are `p3` in `neutral-6` instead of `mono-2`. Source: Abe, slide templates review.
- **2026-11-20.** Content-slide headers follow the core header block (§4): title and sub in the same `h2` style, sub at 50% opacity, no gap. A reference's eyebrow becomes the title.
- **2026-11-13.** Deck navigation can't get stuck (§2): a bottom-center hover zone always shows it, and the arrow keys work inside apps embedded in slides. Source: Goo Field app inside "Noise to action".
- **2026-11-13.** Deck navigation for compiled decks (§2): live slides in canvas order; quiet stone dots with round buttons either side, no bar, shown on pointer movement and faded after 2s; dot tooltips with the slide title; a compact "n / N" pill on slides with a scrolling embed; arrow keys from any slide. Replaces the pending footer rule. Source: Enterpret Rebrand Part 2 deck review.
- **2026-11-13.** Embedded pages (§5): fit to 16:9 at a 1440×810 web size, scrollable for live demos, live when possible and screenshots when a site blocks embedding. Source: Hero v8B and v8C slides in Enterpret Rebrand Part 2.
- **2026-11-13.** Dark slides default to Stone 900 instead of Stone 950 (§6); dark wells move to Stone 800. Source: Confidence ↔ Expressiveness, tried on stone-600 → stone-975 and settled on 900.
- **2026-11-13.** Photos on slides (§5 "Photos", §9, §10): photos are maximized below the title with no captions, and every photo is click to enlarge, click anywhere to shrink back. Content box moved to 120px from the sides and 96px from top and bottom (§2) so titles sit higher and further left. Source: Enterpret Rebrand Part 2, Klarna and Ramp slides.
- **2026-11-12.** No footer on individual slides (§2, §3, §10). The footer, which was a deck description plus slide number on every slide except Cover, Section and Closing, is removed; a footer rule will be set when slides are compiled into one deck. Source: Enterpret Rebrand Part 2 review.
- **2026-11-06.** Primary accent is back to orange (core §13): the ember indicator on stats and bar charts became orange.
- **2026-11-05.** Primary accent is now ember (core §13): the orange indicator on stats and bar charts became ember.
- **2026-11-02.** Stone ramp re-based (core §1): dark slides default to Stone 950, the dark page; muted text is `neutral-6`; bars are `neutral-4` light / `neutral-5` dark. Same tones in light as before.
- **2026-10-28.** No grid on slides: rails, section lines and corner nodes are gone; the content box and the footer (now without a line above it) stay. Light slides use pure white `#ffffff` by default instead of Stone 50.

- **2026-10-23.** Created from the deck builder brief and its first round of feedback. Brief: 1920×1080 at 2× the core scale, the frame with four corner nodes on every slide except cover and sections, a right-rail editor per template, gradients as an option (Sunrise and Day for light, Night for dark, no Ember), one eyebrow locked to the title, bento or well on layout slides, no images, Google Slides export. Feedback round 1: gradients are linear with three fixed directions; the footer wordmark became a mono deck description ("Weekly marketing meeting" by default); sections are dark by default and centered. Nothing slide-specific was in `DESIGN.md` to move.
