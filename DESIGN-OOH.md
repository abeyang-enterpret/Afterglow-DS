# Enterpret v8: Out of home (OOH)

Rules for out-of-home ads: subway car cards, billboards, bus sides and shelters. This file builds on the core system in [`DESIGN.md`](DESIGN.md). Everything there applies unless this file says otherwise. **Where this file and a general rule disagree, this file wins for OOH.** An ad is read in a couple of seconds, from a distance, in bad light, so some rules that suit a screen don't hold here.

Reference: BR "Subway card" on the canvas page "OOH" (project files `ooh/`, `OOHSubwayCard.dc.html`), 2026-11-30.

## 1. Overrides of the general system

| General rule | OOH rule | Why |
| --- | --- | --- |
| Header title + sub, sub at 50% opacity (core §3, slides §4) | **Every headline line is 100% opacity.** Same size, weight and colour through and through. No faint lines anywhere in the ad | A dimmed line disappears at a distance |
| Mono labels (DM Mono caps) for metadata (core §2) | **The footnote is plain text**: Enterpret Sans Regular 400, sentence case, `neutral-10` at 100%. Never mono, never caps | Caps mono reads as texture from a platform |
| URL in the sign-off | **No URL** ("enterpret.com" is dropped). The footnote is the line alone, e.g. "Customer context for AI-native product teams" | Nobody types a URL off a train wall |
| Square grid / hairline grid behind illustrations (illo, Signal from Noise) | **No background grid.** The ground is flat | Fine lines turn to noise in print and at distance |
| Goo is animated: pairs slide together, necks snap (goo §2) | **Goo is static**: the assembled state only | Print |

## 2. Headline

- Enterpret Sans Semibold 600, +1% tracking, line height 1.0 per line, `neutral-10` (stone-50 on dark). Dark (stone-950 ground) is the default, as everywhere.
- Two lines on a car card: line 1 is the customer and what they do, line 2 the sign-off ("with Enterpret.").
- **One goo pair per ad.** The whole verb phrase ("listens", "hits the right note", "takes notes") sits in ONE goo piece, never split with plain words after it, joined to a second piece holding an icon that says the same thing (an ear). Everything else is plain text. Goo geometry follows `DESIGN-goo.md` §1–2 (well fill, a solid hairline on the joined outline, neck about a quarter of the piece height with concave fillets). **Solid colours only, no opacity:** on stone-950 the well is stone-900 and the edge stone-800, a 3px edge drawn as a 6px stroke under the fill. A translucent edge doubles up where the neck meets a piece and looks clipped. At an 80px headline: piece height 1.38em, 0.34em side padding (0.3em on the icon piece), 16px between the pieces, 20px radius, 0.3em to the plain words either side, icon 0.8em.
- Icons are Central, round outlined, 2px stroke (in a 24 grid), in the text colour, centred in their piece.

| Verb phrase (subway cards) | Icon |
| --- | --- |
| listens, hears every word | `IconEar` |
| hits the right note | `IconAudio` (Central's musical note) |
| takes notes | `IconNotes` |
| swipes right | `IconHeart` |
| cuts the noise | `IconScissors1` |
| sees the big picture | `IconEyeOpen` |
| keeps pace | `IconStopwatch` |
| does its homework | `IconBook` |

## 3. Footnote

Enterpret Sans Regular, at about 0.45× the headline (36/44 under an 80px headline), in the text colour at 100%, 32px below the headline. One line, a sentence ending in a period ("Customer context for AI-native product teams."), no URL, no mono.

## 4. Background colour

Dark stone-950 is the default. An ad may instead sit on a solid brand colour: primary orange-500, or violet-500, amber-500 or pink-500. Each colour sets the whole ad, all solid:

| Ground | Text | Goo well / edge | Idle squares | Accent squares |
| --- | --- | --- | --- | --- |
| Stone 950 `#0c0a09` | stone-50 | stone-900 / stone-800 | stone-800 | orange, violet, pink |
| Orange 500 `#f97316` | stone-950 | orange-600 / orange-700 | orange-600 | stone-950 (the one focal square), stone-50 |
| Violet 500 `#8b5cf6` | stone-950 | violet-600 / violet-700 | violet-600 | stone-950, stone-50 |
| Amber 500 `#f59e0b` | stone-950 | amber-600 / amber-700 | amber-600 | stone-950, stone-50 |
| Pink 500 `#ec4899` | stone-950 | pink-600 / pink-700 | pink-600 | stone-950, stone-50 |

On a coloured ground the well steps one shade darker (600) and its edge one more (700), the way a light-mode well sits a step below its page. Text on every coloured ground is stone-950 (core §1). No gradients.

## 5. Goo colour

The goo pair can carry its own colour, set apart from the ground: Default (the ground's own well and edge, text colour as the headline) or a hue tint, like a highlighted word. A tint is a dark well, a deeper edge and bright text and icon, all solid colours:

| Goo colour | Well | Edge | Text and icon |
| --- | --- | --- | --- |
| Orange | orange-950 `#431407` | orange-900 `#7c2d12` | orange-400 `#fb923c` |
| Violet | violet-950 `#2e1065` | violet-900 `#4c1d95` | violet-400 `#a78bfa` |
| Amber | amber-950 `#451a03` | amber-900 `#78350f` | amber-400 `#fbbf24` |
| Pink | pink-950 `#500724` | pink-900 `#831843` | pink-400 `#f472b6` |

The same tint works on every ground (a dark violet pair reads on an orange card). Only the goo pair changes; the rest of the headline keeps the text colour.

## 6. Text mosaic backgrounds

When an OOH ad sits on the text mosaic (rows of DM Mono question phrases, some on filled tiles):

- **No light tiles.** The general mosaic's brightest tone (stone-300 fill, dark text) jumps out at a distance. On stone-950 the four tile tones are stone-900, stone-800, stone-700 and stone-600, with stone-400/300 text. Bare text is stone-500.
- **Clear space behind the content.** Tiles stop at the copy and the goo, plus a small clearance (about 10px). For a plain line, that means its ink (cap top to baseline, or to the descender), not its line box, so the mosaic comes in tight above and below. Each tile that meets the clear space is cut there, so the mosaic runs right up to it.
- **One punch tile.** One short line of three to five words, a reason the advertiser cares about Enterpret, set in the mosaic as an orange-500 tile with stone-950 text (inverted on the Orange background). It uses twice the mosaic type and is two rows tall, on the row grid.

## 7. Formats

| Format | Working size | Note |
| --- | --- | --- |
| NYC subway car card (46 × 11 in) | 1840 × 440 | Headline left (96px in), squares motif on the right edge |
| Billboard (Harrison St) | 2040 × 960 | Headline over an orange-500 band with the tagline and wordmark |

Other OOH export sizes (billboard 2880 × 840, bus side 2880 × 600, shelters) are listed under Signal from Noise in `DESIGN-illo.md`.

## Changes

- **2026-11-30.** Goo colour presets (§5).
- **2026-11-30.** Goo edges are solid colours (no opacity); background colour presets (§4); the footnote ends in a period and is 36/44.
- **2026-11-30.** Created from Abe's BR review: line 2 at 100%, no background grid, plain-text footnote without the URL, the verb as a goo pair with an icon.
- **2026-11-30 (later).** Abe: the full verb phrase always goes in the one goo piece, icon piece to its right (Suno [hits the right note][wave]).
- **2026-11-30 (BR-4).** Abe: text mosaic rules for OOH (§6): no light tiles, mosaic tight around the copy's ink, one orange punch tile at twice the mosaic size.
