# Signals to Actions (node diagram)

Canvas name: "BD · Signals to Actions".

- **What:** feedback sources (left rows) flowing through the Enterpret box (centre) into actions (right cards). 1920×720, animated, Dark (default) and Light via the `mode` prop.
- **Where:** canvas page "Home 3", frame "BD · Signals to Actions". Project files `signals-actions/` (v5 + fades, 2026-11-30).
- **Files:** `signals-to-actions.dc.html` (the frame, self-contained), `signals-to-actions-gen.py` + `signals-to-actions-logos.json` (rebuild with `python3 signals-to-actions-gen.py`), `signals-to-actions-dark.png` / `signals-to-actions-light.png` (2× screenshots).
- **Spec:** `../../DESIGN-illo.md` → "Node diagrams".

## What makes it good

- One clear direction of flow, left to right, with nothing touching: every connector ends in a dot a small gap away from its row, box or card.
- Orange is used only for what is live right now (the lit sources, their path and the action they trigger); everything idle is quiet stone.
- The Enterpret box is inverted against the mode (white box with dark E in dark mode, near-black box with white E in light mode), so it is the fixed point of the drawing.
- Real brand logos as solid, low-opacity marks inside outlined chips; they only turn orange when lit.
- Volume is shown by a small number of boxes (not a unit like "/day"), lighting left to right like an energy bar.
- Motion is calm: travelling dots only on lit lines, 0.2s fade out / fade in between connectors, never a hard cut.
- Wells with design-system radii (rows and cards 8px, box 12px), no strokes or shadows on them.
