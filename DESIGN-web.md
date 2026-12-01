# Enterpret v4 — Web

Web-specific layout and page patterns. Builds on the core system in [`DESIGN.md`](DESIGN.md) (colors, type, spacing, shape, buttons, gradients, data viz); everything there applies here. Section references like "core §7" point into `DESIGN.md`.

## 1. Page frame

Pages are drawn on a visible hairline grid, like a blueprint. Content never floats on a blank canvas; it sits inside a frame.

**The frame starts after the hero.** The nav and the hero (including any row that belongs to it, such as integration logos) sit in the same content column but have **no rails and no nodes**. The nav keeps a full-width bottom hairline. Rails and corner nodes begin at the top line of the first content section after the hero and continue to the end of the page.

- **Canvas.** Page sections sit on `--cte-page`: off-white stone-50 in light, darkest stone (stone-950) in dark (`neutral-1` in both). "Near black" is stone-950 (core §1), the same value as the dark page.
- **Rails.** Two vertical 1px hairlines (`--cte-border`) run the full height of the page, one on each side of the content column. Content is inset from the rails by `xxl` (48px) on desktop, `l` (24px) on mobile. On mobile the rails sit 16px from the viewport edge.
- **Section lines.** Every new section starts with a 1px horizontal hairline (`--cte-border`) running the full viewport width, crossing both rails. Sections are separated by lines, never by background color changes or cards.
- **One line per boundary.** Shared edges belong to one section only: draw the top line of each section and the bottom line only at the end of the frame. Never stack a preceding section's bottom line with the next section's top line, or duplicate rails or inner dividers. Each visible line stays 1px at the same 10% opacity. At ordinary rail crossings, the node covers the junction; do not double-draw the shared edge. At a light-to-dark or dark-to-light boundary, omit the nodes and retain only the single boundary line.
- **Corner nodes.** Place an 8×8px circle centered where a section's outer line crosses a rail. Its fill is the **opaque page background** (`--cte-node-fill: var(--cte-page)`), its 1px inset edge is the **same color as the grid line** (`--cte-node-edge: var(--border-default-color)`), and the whole node stays at opacity 1. Paint the node above the lines so neither rails nor section lines show through the fill or edge. At a light/dark transition, place no nodes at either rail intersection. Elsewhere nodes mark only the four outer corners; inner dividers get no nodes. Adjacent sections share nodes at their common boundary. No other dots, crosses or tick marks.
- The frame is structural and quiet: hairlines and nodes never use an accent color, and never animate. In both modes the hairlines are 10% of the text color, so the frame stays equally faint.

```
   nav ─────────────────────────────────────────────   ← hairline, no nodes
          Ship like you heard from                     ← hero: centered,
              every customer.                             no rails, no nodes
        supporting copy in neutral-6
        [ Primary → ]  [ Secondary ]
        Go headless · Claude · Cursor …        ← or, with the combined hero (below),
       ┌──────────────────────────────┐          the strip under the hero edge
       │   visual placeholder 16:9    │
       └──────────────────────────────┘
┼○──────────────────────────────────────────○┼   ← frame starts: first section line
 │      Section heading, centered           │
 │          [ Secondary → ]                 │   ← section action is a button
 │  ┌ card ┐ ┌ card ┐ ┌ card ┐             │
 │  │ link→│ │ link→│ │ link→│             │   ← links live inside sub-sections
┼○──────────────────────────────────────────○┼
```

## 2. Hero

### Hero composition

**Centered**, outside the frame (no rails, no nodes), with generous space: 128px above and 120px below on desktop (72px each on mobile). The combined hero below replaces this spacing on the homepage. In this order, all centered, starting with the header (no eyebrow, core §7): the **title + sub** block (core §3: one type style, `h1` or the larger hero display size, sub on the next line at 50% opacity; ≤ 3 lines in all, max ≈ 16ch per line; the AE hero sets it in Enterpret Sans 400 at 56/64), an optional body paragraph in `p2` `neutral-6` (max ≈ 40ch), a button row (primary first, then secondary, gap `m`), any row that belongs to the hero (e.g. "Go headless" integrations, a `mono-2` label plus chips), then the **hero visual**: a full-width 16:9 slot below the copy (72px above it). Until the visual exists, use the hatched placeholder (faint neutral hatch, `radius-m`, 1px inset hairline, centered `mono-2` label).

### Orange hero (homepage)

The homepage hero sits on a flat orange-500 field instead of a glow. No gradient, in either mode.

- **Field.** A rounded container inset 24px from the window (12px on mobile), 32px radius (24px on mobile), never wider than 1920px. It ends at the middle of the product pane, so the pane overlaps into the page. The logo wall follows outside the field.
- **Copy.** Centered title + sub block (core §3), stone-950 with the sub at 50% opacity. Any body paragraph below runs to ≈ 58ch.
- **Buttons.** White primary and hollow secondary (core §7, Buttons on orange).
- **Tabs.** Unselected tabs have no fill and a stone-950 label; hover fills them with stone-950 at 10%. The selected tab joins the stone-100 frame around the product pane.

### Combined hero (homepage, light and dark)

The hero visual can be the three studies together instead of a 16:9 slot:

- **Glow.** The Sunrise gradient (core §8) on light pages, the dark violet glow (**Midnight violet** until a dark preset is final) on dark, rises from the hero's bottom edge, cut off **sharply** there and running the full window width, past the rails.
- **Rays.** The Rays particle ring is centred on that edge, so only its top half shows. It is one flat colour (white by default), never a gradient over the gradient, and it may run up behind the buttons and copy (copy stays on top). Leave clear space between the ring's inner ends and the box. On hover, dots slide along their own ray toward the cursor (in toward the centre or out), never sideways.
- **E box.** The Enterpret E box (light: stone-50 plate, dark ink; dark: stone-900 plate with a stone-50 E) sits at the ring's centre, straddling the edge: it hangs over the top of the frame, above the lines, never clipped.
- **Spacing.** Keep it tight so the box shows without scrolling: 48px above the headline, supporting copy widened to ≈ 50ch so it fits on two lines, and the edge about 300px under the button row.
- **"Go headless" strip.** The integrations move out of the hero into the first frame section, flanking the box: on the left, the title in `h3` (title case) then the first logos; on the right, the remaining logos then a small secondary "Via MCP →" button. Logos are monochrome marks with their names in `neutral-7`, not chips. The strip has 16px padding above and below; its closing line may pass behind the E box. The corner nodes stay on the hero edge; the strip closes with a plain section line (no nodes) before the customers section. Below 1100px the strip stacks under the box.

## 3. Sections

### Section headers & actions

- A section header is a title + sub block in the `h2` style, the sub at 50% opacity (core §3); no eyebrow (core §7). Keep the title to one or two lines and the sub to one; widen the measure (≈ 30ch) rather than letting it run longer. Longer supporting copy is a body paragraph below.
- **Readable measure.** Never let a heading and paragraph span the full rail-to-rail width. For a left-aligned desktop intro, default to two equal columns: heading on the left, body and action on the right; constrain body copy to about 50–60ch. A stacked or centered intro must also cap its text measure. Stack the columns responsively when either becomes too narrow.
- Headers may be **centered** (e.g. the customers section) or left-aligned; pick one per section and keep its content aligned to match.
- **Section-level actions are buttons**, never links. Use a text-only secondary button with no arrow or icon, placed under a centered header or at the end of a left-aligned one. Reserve the primary button for the hero and the page's main conversion.
- **Links live only inside sub-sections**: cards ("Read their story →"), rows ("Via MCP →"), and inline text.

### Bentos and wells on the page

Bentos and wells are defined in core §4. Bentos, secondary buttons and other raised elements carry `--shadow-s` (core §4); floating layers such as the nav menu, popovers and toasts over content use `--shadow-m`, and dialogs `--shadow-l`. Dark wells and segmented tab tracks use stone-900 (`--cte-well`); light wells use stone-100. On a framed page they run **24px (`l`) from the rails**, wider than the section's own content inset (48px desktop; on mobile the inset is already 24px). With their 24px inner padding, text inside lands on the section's 48px text column.

**Card rows (draggable).** A horizontal row of same-size bentos (e.g. the problem bentos in "03 · The problem · Bento stories") scrolls inside the frame: it is **clipped exactly at the left and right rails**, never earlier and never past them, so no card shows outside the frame. Cards start and end 24px inside the rails (row padding), sit 8px apart, and snap to a card when a drag ends. **Size cards to the row, not to their content:** three cards fully in view with the fourth just peeking in (~40px) on desktop; two, then one, on narrower rows. Text inside wraps rather than widening the cards. Mouse and pen drag, touch scrolls natively, arrow keys and a pair of prev/next buttons beside the section header step one card.

## 4. Gradient bands

The glow presets live in core §8. Sunrise and Day are for light; the violet glows are for dark, with Midnight violet as the default until one is picked. On a web page:

- **Where:** at most one gradient band per page, as its own block between sections (e.g. under a centered headline). Never behind body text, cards, data, or buttons; never on small components.

Example (Sunrise, light page):

```css
.band { position: relative; overflow: hidden; height: 560px; background: linear-gradient(to bottom, var(--cte-page) 0%, var(--cte-page) 40%); }
.band .glow { position: absolute; inset: 0; mask-image: linear-gradient(to bottom, transparent 0%, #000 22%);
  background-image: radial-gradient(in oklch shorter hue ellipse 58% 92% at 50% 100%, #f472b6 0%, #fb923c 22.3%, #fde68a 59.7%, var(--cte-page) 100%); }
```

**Particle rings (exploration).** A related decorative motif, under evaluation in the Particle Rings frame: a flat circle drawn with dots or rays, drifting gently and reacting softly to the pointer. Variants: scatter ring, dot-grid disk, rays, concentric orbits. Same placement rules as the gradient band (one decorative surface per view, never behind text or data); not yet part of the system.

## 5. Do's and Don'ts (web)

**Do**
- Put every section in the page frame: rails, a full-width section line, and corner nodes at outer intersections except where light and dark meet.

**Don't**
- Don't overlap coincident grid lines or draw shared boundaries twice.
- Don't put corner nodes where a light section meets a dark section, in either direction.
- Don't put nodes on a section's inner dividers or column lines; only its four outer corners.
- Don't use a link as a section's action; use the secondary button. Links belong inside cards, rows, and text.
- Don't draw rails or nodes around the nav or hero; the frame starts at the first section after the hero.
- Don't color the frame. Rails, section lines, and corner nodes are always neutral.
- Don't let a card row bleed past the rails or clip short of them; its scroll area runs rail to rail.

## 6. Implementation (page frame CSS)

Uses the tokens from core §11.

```css
/* Page frame: rails + section lines + corner nodes */
.page { background:var(--cte-page); color:var(--neutral-10); }
.frame { position:relative; max-width:1280px; margin-inline:auto; box-shadow:-1px 0 0 var(--border-default-color), 1px 0 0 var(--border-default-color); }
.section { position:relative; padding:var(--space-xxl); }
.section::before { /* full-bleed section line */
  content:""; position:absolute; top:0; left:-100vw; right:-100vw; height:1px; background:var(--border-default-color);
}
.section:last-child::after { /* only the frame’s final bottom edge */
  content:""; position:absolute; bottom:0; left:-100vw; right:-100vw; height:1px; background:var(--border-default-color);
}
.node { /* place at outer rail intersections except light/dark boundaries */
  position:absolute; width:8px; height:8px; translate:-50% -50%; border-radius:50%;
  background:var(--cte-node-fill); box-shadow:inset 0 0 0 1px var(--cte-node-edge); opacity:1; z-index:3;
}
.node.tl { top:0; left:0; } .node.tr { top:0; left:100%; }
.node.bl { top:100%; left:0; } .node.br { top:100%; left:100%; }
```
