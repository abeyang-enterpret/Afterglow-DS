# Enterpret v8 — Goo

Goo is Enterpret's joined-shape motif: soft pieces that sit side by side and connect through a slim neck, so separate things read as one connected thought (signals → understanding). This file covers every goo pattern. It builds on the core system in [`DESIGN.md`](DESIGN.md) (wells, radius, colour, motion) and on [`DESIGN-web.md`](DESIGN-web.md) for page placement.

**The basis is the "Goo Title · SVG" frame** (MagicPath, Enterpret v7 project): plain SVG shapes, exact neck geometry, redrawn only while something moves. Other goo patterns (the Liquid Loader, future pills or diagrams) start from the same engine and the same rules, and may differ where noted.

## 1. Principles (all goo)

- **Pieces are surfaces from the system.** By default a piece is a **well**: `--cte-well` fill (stone-100 light, stone-900 dark), a 1px hairline in a **solid** edge colour (stone-200 `#e7e5e4` in light, stone-800 `#292524` in dark; on a coloured ground, that colour's 700 step), no shadow, `radius-m`. **No opacity anywhere in goo:** translucent edges add up where the neck meets a piece and show as brighter, clipped-looking marks, so every edge and fill is a solid colour. Patterns may use other fills (the loader uses shape colours), but never gradients inside a piece, except the brief connect shimmer on titles (§2), and never shadows.
- **The neck is geometry, not blur.** Joins are computed shapes (concave fillets tangent to each piece), drawn crisp. Never fake goo with a blur + threshold filter or a shader on UI or headers; it looks rough, costs per-pixel work and can't carry a hairline.
- **One outline.** When pieces join, the hairline follows the **joined outline**: no seams where pieces meet. (Draw all the shapes (pieces and necks) once as one group stroked at twice the hairline width in the solid edge colour, then once filled on top; the fill hides the inner half of every stroke and every inner edge. In the fill pass, let each neck reach about 2px into the pieces on both sides, so no anti-aliased seam shows where the neck meets a face.)
- **Opaque and layered.** Goo is solid, never see-through. Layers, bottom to top: plain content, the goo, each piece's content. A piece being dragged lifts onto its own layer above the others, so it covers what it passes over and only its own content shows.
- **Snap, don't ooze.** Pieces start apart and snap together with a small spring (overshoot, then settle). Necks reach out, meet, fatten; when pulled too far they pinch and snap off. Motion uses the core easing/spring feel; nothing drifts forever unless it's a loader.
- **Cheap by construction.** SVG only: one shape per piece, one `<path>` per neck, recomputed on the CPU only while something moves. One shared animation loop for every goo instance on a page; it stops when everything settles and skips anything off-screen (`IntersectionObserver`) or in a hidden tab. Colours come from CSS, so light/dark costs no script.
- **Reduced motion.** With `prefers-reduced-motion`, show the assembled state and don't animate.
- **Icons are Central** (core §6), outlined, round join, **2px stroke**, same colour as the text, centred in their piece.

## 2. Goo titles

A heading sets a few of its words in goo; the rest stays plain text. The chosen version is **plain text with goo pairs** (the frame's *Mixed* content).

- **What goes in goo.** One to three runs per heading, each a pair (occasionally three) of adjacent pieces: two words, an icon and a word, or an icon on its own. Don't set a whole heading in goo; the contrast with plain words is the point.
- **Surface.** Wells as in §1. Corner radius `radius-m` (16px), dropping to 24% of the piece height on small sizes. Text inside is the heading's own type, colour and weight.
- **Spacing.** Pieces in a pair sit **12px** apart. A plain word sits **0.3em** from a pair (about 17px at 56px, 11px at 36px), wider than the gap inside the pair so each pair reads as one unit. A pair never wraps across lines (wrap each run in a no-wrap group).
  - **Set the gap token, always.** The 12px lives in one CSS variable, `--gs-gap`, and the engine's resting gap (`G0 = 12`) assumes it. Every section that uses a goo title declares `--gs-gap: 12px` on its root, and the goo stylesheet reads it with a fallback, `var(--gs-gap, 12px)`. Without both, an undefined `--gs-gap` silently drops the gap to 0 and the 0.3em plain-word break to 0, so pieces butt together, necks have nothing to span, and an icon piece crowds the word before it. Quick check: in the browser, the pieces of a pair have 12px of clear space between them before they connect.
- **Neck.** A slim waist about a quarter of the piece height (`0.125 × height` each side of the centre line), with concave fillets that meet each face tangentially (quarter-ellipse Béziers), never bulging along the rest of the facing edges. The fillets stay on the straight part of each face.
- **Baseline.** Plain words and pieces share one baseline: plain words take the same vertical padding as a piece (0.18em top, 0.2em bottom), and a piece's baseline always comes from its text. An icon-only piece carries a zero-width character for this, has no icon-to-text gap, and its icon is centred (0.8em icon; 20px at h2 size).
- **Motion.** When the heading scrolls in, each pair starts apart and slides together (about 1.7s, staggered); necks reach out, meet and snap with a small wobble. Scrolling away resets it, so it plays again on return. A piece can be dragged: the neck stretches and thins, snaps off past about 44px, and the piece springs back and re-snaps on release. Plain words never move.
- **Connect shimmer.** When a row connects, a soft band sweeps across that row's joined pieces and necks, under the text, so the connection reads as a small moment of light. It fires on scroll-in and whenever a piece snaps back. Only the row that connected shimmers; everything else is left alone. During scroll-in a row waits until all its pieces have joined, so each row sweeps once.
  - **Look.** orange-300 `#fdba74` → amber-200 `#fde68a`, fading to the well at both ends, never to transparent (where a neck overlaps a piece, transparency doubles up). Top left to bottom right at 32°.
  - **Values.** Strength 0.55 (×0.7 in dark), 0.9s, band width 0.32 of the row, shown through the bottom 60% of the piece with a 0.6 soft edge. The "Goo Title · SVG" frame has all of these in DialKit, with a Flash button.
  - **Cost.** One SVG gradient and a copy of that row's shapes, moved in the shared loop and removed when the sweep ends. No filters, no per-pixel work.
  - A piece alone on a row never connects, so it never shimmers. With reduced motion there is no shimmer.
- **Hanging icon.** When a heading's line opens with an icon piece under a line of plain text, the icon hangs in the margin so the first word lines up with the text above ("Enterpret" over "Agents", robot to the left). Pull the line left by the icon piece, the gap and the word's inner padding (1.72em + 12px at 0.34em padding). If the margin can't hold the icon, indent the copy column by the difference rather than clip it. In a single-column layout, drop the hang.
- **Where.** Section headers (`h2`) and the hero headline. At most one goo title per section header; a page of 6–8 is fine (§1, cost).
- **Reference.** "Goo Title · SVG" frame (Mixed), the live sample under Typography in the v8 brand guide, and "Spots It, Handles It · Dots v8" for the hanging icon.

## 3. Liquid loader (dots)

An animation-studio pattern built on the same engine: round (or rounded-square) dots that animate and merge. Reference: the "Liquid Loader · SVG" frame. It differs from titles in these ways:

- **Shapes.** Each dot is a rounded square whose corner radius is global: 100% = circle, 0% = square. Sizes are per shape (radius 10–60 on a 400×400 canvas).
- **Necks between dots** use the circle **metaball bridge** (two Béziers hugging tangent points on each circle, after Hiroyuki Sato): spread `v` 0.15 (pinched) → 0.85 (thick), default 0.5 (the *Neck size* slider maps 0–100% onto it); handle factor 2.4; necks exist up to `r₁ + 2·r₂` apart, then snap. Keep the spread fixed while a neck stretches: shrinking it as dots part makes the curves cross into slivers. On squares the neck is built on the inscribed circle, so flat faces side by side get a slimmer, straighter join.
- **Colour.** Per shape: black, white, or `color-1`…`color-4`. Between two different colours the neck is an **OKLCH blend** (shorter hue; a neutral borrows the other colour's hue) running only across the neck, so each dot keeps its pure colour.
- **Modes.**
  - *Solid*: dots and necks in each shape's colour.
  - *Nucleus*: one stone membrane (stone-100/300/500/800; default 300) for every dot and neck, and the shape colour moves into a **nucleus** (default 70% of the dot). Nuclei are joined wherever their membranes are (a neck stretched to the membrane's reach). Optional nucleus blur (0–16px) is masked to the membrane so it never spills.
- **Motion.** Animation styles: None (default; still, zero frames drawn), Orbit, Pulse, Wave, Spring, Bounce, Figure 8, Scatter, Breathing. Easings: Linear, Ease In/Out/In Out, Sine In Out, Elastic, Bounce, Quad In Out. Speed and amplitude are global.
- **Drag.** Any dot can be dragged; the selected dot shows a dashed outline while merged. *Snap back* (off by default) decides whether a dropped dot returns to its path or stays put.
- **Presets and JSON.** Presets set shapes (absolute positions), mode, corners, neck, colours and motion. *Copy as JSON* exports the same schema, so any setup can become a preset:

```json
{
  "canvas": { "width": 400, "height": 400, "background": "#e7e5e4" },
  "mode": "solid",
  "cornerRadius": 22,
  "neck": 50,
  "animation": { "style": "none", "easing": "easeInOut", "speed": 0.4, "amplitude": 0.8 },
  "shapes": [
    { "name": "Shape 1", "x": 200, "y": 123, "size": 120, "radius": 60, "color": "Color 2", "hex": "#7c3aed" },
    { "name": "Shape 2", "x": 308.2, "y": 119.5, "size": 52, "radius": 26, "color": "Color 1", "hex": "#f97316" },
    { "name": "Shape 3", "x": 199.2, "y": 224.1, "size": 48, "radius": 24, "color": "Color 4", "hex": "#ec4899" }
  ]
}
```

(That is the built-in *Trio* preset.)

## 4. Nodes (diagram)

A flow diagram in goo: feedback **sources** on the left feed the **core** (the E block, §5) through tubes; the core feeds **action plans** on the right, and an optional **MCP node** sits underneath. Every node is one goo body with its **ports** (bumps) fused on, so a node and its bump read as one unit with no seam. Reference: the **"Goo Nodes"** frame (MagicPath, Enterpret v7 project), dark mode. It differs from titles in these ways:

- **Renderer.** A full-frame WebGL fragment shader (signed distance fields), not SVG. This is the one exception to "geometry, not WebGL" (§1, §7): a diagram with live tubes and dots needs per-pixel goo. The joins are still exact geometry (a smooth union of rounded boxes), never blur and threshold. Labels, logos and controls stay in the DOM on top, in the same coordinates.
- **Surfaces.** Not wells. The page is stone-950 `#0c0a09`, nodes are stone-800 `#292524`, and one shared 1px stroke (stone-700 `#44403c`, inside) traces the joined outline, so a node and its bumps share a single edge. No rim highlight, no shadows.

### 4.1 Layout

Laid out on a fixed 1200 × 640 board, scaled to fit the frame at 92% and centred. Rows stay centred on y = 320.

| Piece | Position | Size | Corner |
|---|---|---|---|
| Sources (4) | x = 200; step = max(size + 24, 104) | 75 × 75 | 16 |
| Core (E) | (600, 320) | 184 × 184 | 24 (§5) |
| Action plans (3) | right column, centre x ≈ 1000; step = max(h + 40, 112) | 300 × 64 | 16 |
| MCP node (optional) | under the core: top = core bottom + 60 + bump | 172 × 100 | 16 |

**Corners are superellipses**: `n = 3.4` (2 is a circular arc; higher is a squircle). Box SDF, as used for every node and bump:

```glsl
float sdBox(vec2 p, vec2 b, float r) {          // b = half size, r = corner, uN = superellipse
  vec2 q = abs(p) - b + r; vec2 m = max(q, 0.0);
  float c = (m.x + m.y) > 0.0 ? pow(pow(m.x, uN) + pow(m.y, uN), 1.0 / uN) : 0.0;
  return c + min(max(q.x, q.y), 0.0) - r;
}
```

### 4.2 Ports (bumps)

A port is a smaller rounded box, **half buried** in its node and fused with goo, so it swells out of the edge with a concave fillet instead of sitting on it.

| Node | Bump side | Width (sticks out) | Height | Roundness |
|---|---|---|---|---|
| Source | right | 12 | 30 (capped at node − 8) | 0.85 |
| Action plan | left | 12 | 30 | 0.85 |
| Core | left **and** right | 18 | 112 (the "jack": one tall bump takes every tube on that side) | 0.85 |
| MCP | top (vertical) | 12 | 30 | 0.85 |

```ts
// a bump on a node edge: half of it buried in the node, the rest sticking out
function port(edgeX, y, dir /* 1 right, -1 left */, len /* width */, h /* height */, round) {
  const buried = h * 0.5, hx = (len + buried) / 2, hy = h / 2;
  return { cx: edgeX + dir * (len - buried) / 2, cy: y, hx, hy, r: Math.min(hx, hy) * round };
}
```

(The MCP bump is the same box rotated: `hx = h / 2`, `hy = (len + buried) / 2`, centred `(len − buried) / 2` above the node's top.)

**Goo.** Every box is merged with a polynomial smooth-min, `k = 12` (*Blend*). Nodes sit further apart than `k`, so only a node and its own bumps fuse:

```glsl
float smin(float a, float b, float k) { if (k <= 0.0) return min(a, b);
  float h = max(k - abs(a - b), 0.0) / k; return min(a, b) - h * h * k * 0.25; }
```

### 4.3 Tubes and dots (not goo)

- **Tubes sit behind everything and never fuse.** They're plain lines on a background layer: 2px, stone-700 at 50% opacity. They don't bulge or swell where they meet a node; the node simply covers their ends.
- **Path.** An S-curve made of two quadratic Béziers that meet tangent-continuous at the midpoint. Control points sit `0.4 × dx` (*Curve*) out from each end, level with that end. A tube starts and ends just inside its bump's outer face (inset `min(width / 2, 6)`).
- **Fan-in and fan-out.** Input tubes end spread across the core's tall left bump at `(i − 1.5) × 112 × 0.2`; output tubes leave the right bump at `(j − 1) × 112 × 0.28`.
- **Dots** ride the tubes, also behind the nodes, sliding under the bumps at each end (they fade in and out over the first and last 10% of a tube; they never shrink). Size 12, 2 per tube, 44 px/s. *Randomness* 0.6 changes **speed only** (up to ±45% per dot); spacing and size stay even. *Offset* 0.7 gives each dot a fixed random head start along its tube (`offset × hash(tube, dot)` added to its phase), so dots enter from the sources and arrive at the plans staggered rather than in waves; 0 restores the even rhythm. Input dots are stone (`oklch(55.3% 0.013 58.071)`), output dots orange-500 `#f97316` (`color-1`, dark). No glow.

### 4.4 Content and interaction

- **Sources** show a monochrome stone-200 mark at 46% of the tile (Notion, Slack, Reddit, Intercom); a toggle switches to brand colours. **Plans** carry one phrase each, Enterpret Sans 16/20 stone-50, two lines max. Section labels ("Sources", "Action plans") are DM Mono 12px uppercase, stone-400.
- **Isolate a stream.** Clicking a source or plan dims every other stream's dots to 22% and lightens that node by 12%; hover lightens 7% and speeds its stream ×1.6. Clicking the core or pressing Esc clears it. Per §7 of `DESIGN.md`, no caption explains this; only the status line ("All streams flowing") remains.
- **Reduced motion.** Dots hold still, the dotted link stops, cursors don't glide or drift.

### 4.5 MCP node (on by default)

- **Shape.** A source-coloured node **as wide as the picker beneath it** (172) and 100 tall, 60 below the core, with its bump on top. It doesn't touch the core: an **animated dotted line** (2.25px stone-500, `stroke-dasharray: 0 7`, round caps, flowing upward every 0.9s) runs from its bump to the E's bottom edge. The core itself is unchanged.
- **Logo.** The current MCP client's mark (the same Claude, ChatGPT, Cursor, Codex marks the homepage uses), at 92% of the node's height, tinted light stone (`filter: brightness(0) invert(0.9)`), crossfading when it changes.
- **Picker.** A 172 × 32 strip under the node: stone-900 with a 1px stone-700 inset edge, radius 8, a ‹ and › button (26px, stone-400, stone-800 on hover) either side of the label (Enterpret Sans 13px, stone-100): "Claude MCP" → "ChatGPT MCP" → "Cursor MCP" → "Codex MCP" → back to Claude.

### 4.6 Collaborator cursors (off by default)

Two arrow cursors, **"You"** and **"Team member"**, toggled together. Both are stone-300 `#d6d3d1` with a 1.5px stone-50 outline; each label is a stone-300 tag (radius 6, Enterpret Sans 600 13/16) with stone-950 text. "You" is mirrored to point northeast with its label to the southwest; "Team member" points northwest with its label to the southeast. They sit low on the E, or, when the MCP node shows, either side of its logo, gliding there in 700ms. A gentle drift loops every 5.5s.

## 5. Core (the E block)

The centre of the diagram. A **gradient frame** (including both side bumps) around a solid **inner panel**, with the letter E on the panel. Same box rules as §4.1: 184 × 184, corner 24, superellipse 3.4; its bumps are the tall 18 × 112 jacks (§4.2).

- **Frame gradient.** Bilinear across the core's box from four corner colours, then two soft highlights that drift slowly (*Drift* 0.25): one along the top centre, one at the bottom right. Fine grain 0.06 on top. The bumps take the same gradient, so there's no colour change where they join.
  - **Ember** (default): amber-400 `#fbbf24` across the top → orange-600 `#ea580c` across the bottom; highlight amber-200 `#fde68a` at 0.45.
  - **Lagoon**: teal-500 `#14b8a6`, cyan-500 `#06b6d4`, blue-600 `#2563eb`, sky-500 `#0ea5e9` (TL, TR, BR, BL); highlight green-400 `#4ade80` at 0.8. Outside the v7 palette: exploration only.
- **Inner panel.** Stone-700 `#44403c`, inset 6 on the top and sides and 16 at the bottom, corner 12. A **goo tab** (width 64, depth 10, blend 10) dips from the panel's bottom edge into the thicker bottom border.
- **The E.** Source Serif 4 600 (or Enterpret Sans 600), stone-50, sized to the core's half-width (×1.05 in sans), centred on the panel (raised by half the difference between the bottom and side borders).
- **Hover and selection** tint the frame the same way as other nodes (§4.4). Clicking the core clears an isolated stream.

```glsl
// frame: bilinear corners + two drifting highlights + grain; panel: inset box + goo tab
vec2 uv = clamp((p - (core.xy - core.zw)) / (2.0 * core.zw), 0.0, 1.0);
vec3 g = mix(mix(TL, TR, uv.x), mix(BL, BR, uv.x), uv.y);
vec2 h1 = vec2(0.5 + 0.18 * sin(t * 0.7), -0.04 + 0.05 * cos(t * 0.9));
vec2 h2 = vec2(0.8 + 0.1 * cos(t * 0.6), 1.03 + 0.04 * sin(t * 0.8));
float w = exp(-dot2((uv - h1) * vec2(aspect, 1.0)) / 0.035) + exp(-dot2((uv - h2) * vec2(aspect, 1.0)) / 0.03);
g = mix(g, highlight, clamp(w * strength, 0.0, 1.0));
float panel = sdBox(p - panelCentre, panelHalf, 12.0);
panel = smin(panel, sdBox(p - tabCentre, tabHalf, min(tabHalf.x, tabHalf.y) * 0.9), 10.0);
```

All of §4 and §5 is live in the frame's DialKit (folders: Mcp, Cursors, Corners, Goo, Stroke, Dots, Colors, Core, Sizes, Content); *Copy parameters* exports the current values.

## 6. Engine

The same small engine runs every goo pattern.

```ts
// one shared loop for every goo instance on the page
const ticker = { active: new Set<Tick>(), wake(t) { /* add t; start rAF if idle */ }, sleep(t) { /* remove t */ } };
// each instance: tick(dt) steps fixed 1/120s physics, redraws, and returns false once settled → leaves the loop
```

- **Physics.** Fixed 1/120s steps. Pieces follow targets on under-damped springs (k ≈ 260, damping ratio ≈ 0.6) so a snap wobbles; a dragged piece follows the pointer stiffly (k ≈ 1600). Each neck has a spring `s` from 0 → 1: 0…0.5 the pieces reach out rounded nubs, 0.5…1 the nubs have met and the waist fattens. Hysteresis: connect when the gap is under ~1.7× the rest gap, break when it's more than ~44px past it.
- **Settled = asleep.** When every velocity and spring is at rest, snap to the exact resting values, draw once, and leave the loop. Wake on scroll-in, pointer down, or a setting change.
- **Drawing.** Pieces are `<rect rx>` (titles, squares) or circles as `rect` with `rx = r`; necks are one `<path>` each. Update attributes only while awake.
- **Union hairline.** `<defs><g id="goo">…shapes…</g></defs>`, then `<use href="#goo" class="edge">` (2px stroke in the solid edge colour, §1, as one group) and `<use href="#goo" class="fill">` on top.
- **Lifted layer.** A second, top SVG holds a copy of the dragged piece only, between the other pieces' content and the dragged piece's content.
- **Text and icons stay in the DOM** (selectable, accessible, crisp); the SVG sits behind them with `pointer-events: none`. Give the heading an `aria-label` with the full sentence and hide the visual pieces from assistive tech.

## 7. Do's and Don'ts

**Do**
- Start new goo patterns from this engine and these rules; note where a pattern differs (as the loader does).
- Keep pieces on system surfaces (wells by default) and keep the joined outline's single hairline.
- Keep icons Central, 2px stroke, centred.

**Don't**
- Don't use blur/threshold filters or WebGL for goo in UI or headers (the WebGL "Goo Title" frame was an exploration). Node diagrams (§4) are the exception: WebGL signed-distance goo, still exact geometry.
- Don't let tubes or dots fuse into a node's goo; they run behind it (§4.3).
- Don't set a whole heading in goo, let a pair wrap, or let plain words show through a piece.
- Don't leave an animation loop running when nothing moves.
- Don't blend neck colours in sRGB; use OKLCH so blends stay bright.
- Don't ship a goo title without `--gs-gap: 12px` on its section, or read the token without its `12px` fallback (§2, Spacing).
- Don't shimmer rows that didn't connect, or add colors beyond orange and amber to the shimmer.

## 8. Changes

- **2026-11-30.** Edges are solid colours, never opacity (§1, §6): a 10% translucent hairline doubled up where the neck met a piece and looked clipped (Abe, OOH subway card BR). The fill pass extends each neck 2px into its pieces to hide anti-aliased seams.

- **2026-11-17 (v8).** Goo titles (§2, Spacing): the 12px gap must be set as `--gs-gap: 12px` on the section and read with a `12px` fallback. A section that left it out ("Signals · Spike · v8") rendered its pieces touching.
- **2026-11-06 (v8).** Brought into v8. Added the connect shimmer and the hanging icon to goo titles (§2), from the "Goo Title · SVG" and "Spots It, Handles It · Dots v8" frames. The loader's Trio preset uses orange-500. The "Ember" core frame preset keeps its name.
- **2026-11-05 (v7).** Added Nodes (§4: layout, ports, tubes and dots, MCP node, collaborator cursors) and Core, the E block (§5), from the "Goo Nodes" frame. Engine and the sections after it renumbered.
- **2026-11-04 (v7).** Created. Goo titles moved here from `DESIGN-web.md` §3; the Liquid Loader added as a second pattern on the same engine (modes, presets, JSON). Icons switch from Lucide to Central (2px stroke).
- **2026-11-03 (v6).** Goo titles specced (plain text with SVG goo pairs), then made opaque and layered.
