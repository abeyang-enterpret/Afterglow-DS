# Enterpret v8 — Apps

How we build **real, working apps**: editors, generators and internal tools that people use to make things (the first is **Goo Field**, which makes the Signal from Noise illustration). Builds on the core system in [`DESIGN.md`](DESIGN.md) for the brand, and on **Toolcraft** for the app itself.

**Not the same as [`DESIGN-ui.md`](DESIGN-ui.md).** That file is for *drawing* product UI on marketing pages: fake screens and screenshots that only have to look right. This file is for apps that have to *work*: real controls, real state, real exports.

**Based on Toolcraft:** https://github.com/pixel-point/toolcraft (MIT, by Pixel Point). It's an open-source starter kit and UI library for building custom design apps with AI: React, TypeScript, Tailwind CSS v4 and Base UI, with a canvas, layers, timelines and keyframes, and image and video export. Future sessions should start from Toolcraft's conventions and the rules below.

- **Component gallery:** https://toolcraft.sh/components. Use it as the visual and behavioral reference for every control: open the matching component (for example `#select`) and match its size, spacing, states and icon placement before building or porting one.
- **Source:** the GitHub repo above; the components are in [`starter/src/toolcraft/ui/components`](https://github.com/pixel-point/toolcraft/tree/main/starter/src/toolcraft/ui/components) (controls, primitives, panel), and `examples/` has full apps built with them. Read a component's source when the gallery doesn't answer how it behaves (keyboard, drag, focus).

**Reference build:** the "Goo Field · Dots + Marquee" frame in MagicPath (Enterpret v7 project). Its files: `toolcraftUi.tsx` and `toolcraftUi.css` (the Toolcraft port), `centralIcons.ts` (icons), `goo3d.ts` (camera and 3D math), `GooFieldDotsMarquee.tsx` (the app).

## 1. Which route

| Route | When | How |
| --- | --- | --- |
| **Toolcraft starter** | A standalone app, run locally or deployed, that needs a timeline, keyframes, video export or many controls | `npx @pixel-point/toolcraft create`, then build inside it. The starter's UI source is copied into the project (`src/toolcraft/ui`), so edit it rather than wrapping it |
| **Toolcraft port** | An app that lives on the MagicPath canvas | MagicPath can't install packages, so Toolcraft can't be added as-is. Recreate its tokens, panel sections and controls in plain React (copy `toolcraftUi.tsx` and `.css` from Goo Field) |

**Why Toolcraft can't be installed on MagicPath (tested 2026-11-12).**

- **npm.** `@pixel-point/toolcraft` is a command-line tool that creates a new app. Its UI kit ships as about 230 source files that get copied into that app, with no ready-made build to import or load from a CDN. (`toolcraft` on npm is an unrelated package from Poe.)
- **Why DialKit worked.** DialKit also ships a single self-contained file with no React (`dist/vanilla/index.js`), which a frame can load from jsDelivr at runtime. Toolcraft has no equivalent.
- **Copying the source fails.** MagicPath doesn't let a frame add packages, and a test build showed its build is missing what Toolcraft needs:

| Package | Toolcraft uses it for | On MagicPath |
| --- | --- | --- |
| `@base-ui/react` | Every control (slider, select, tabs, switch, popover, tooltip, menu, dialog) | Missing |
| `@phosphor-icons/react` | Icons | Missing (we use Central anyway) |
| `react-resizable-panels` | Resizable sidebars | Older major version, without the `Group` API |
| class-variance-authority, clsx, tailwind-merge, sonner, dnd-kit | Variants, class merging, toasts, drag to reorder | Available |
| Radix (`@radix-ui/react-slider`, `-select`, `-switch`, `-tabs`), lucide-react, framer-motion | Not used by Toolcraft | Available |

So on MagicPath, keep the dependency-free port. If a control needs real popover, menu or listbox behavior, build it on **Radix** and style it to match the Toolcraft gallery. Never add Base UI by any other route.

Never load React component libraries from a CDN at runtime (a second React breaks hooks). Never keep a floating tuning panel (DialKit) in an app that has sidebars: one home for every control.

## 2. Layout

Three columns, full height: **left sidebar 264px · canvas · right sidebar 300px**.

| Area | Holds | Notes |
| --- | --- | --- |
| **Left: the whole picture** | Header (app name, Undo, Redo) · **View** · **Frame** · **Scene** · **Tools** · footer with live stats | In this order. Tools disable themselves where they can't act (in 3D, dragging is the camera). Destructive actions ("Clear drawing") sit at the end of their section, quiet until hovered |
| **Canvas** | The artwork inside an **export frame** (§7) | Black, with a 1px dot pattern every 16px |
| **Right: one layer at a time** | Header (scene name, secondary **Copy changes** button) · **layer tabs** · that layer's sections · footer (file type, PNG scale, then the primary **Export** button) | Sections show only when they apply (heatmap controls only with a heatmap color). Rarely used sections start collapsed |

**Left sidebar, section by section**

- **View**: a segmented toggle **2D | 3D | Animate**. Animate plays the artwork's 2D sequence once and **stops at the end**; a Reveal switch sits under the toggle and Replay is an icon in the section header. Editing tools are off while animating. Choosing 3D reveals, under it, a second segmented row (**Isometric | Stack Z | Perspective**, remembering the last one) and every 3D setting (Spacing, Opaque, Layer names). There is no separate 3D section. Reset camera is an icon button in the section header, shown only in 3D.
- **Frame**: format, density, and the resulting grid size.
- **Scene**: Preset and Color. Light or dark is a **moon / sun icon toggle in the section header**, not its own row.
- **Tools**: the tool list with shortcut keys, then Clear drawing.

**Right sidebar: layer tabs.** A tab bar lists the artwork's layers **bottom up, in stack order**, then anything that spans them (Noise, Enterpret, Signal, Actions, then Connect). Tabs show **just their first letter until chosen**; the chosen tab opens to its full name (N E **Signal** A C). Only the chosen layer's settings show below. Each layer's main section has its **eye toggle in the header**, so there is no separate Layers list. In Goo Field: Noise → Pattern; Enterpret → Marquee and Tab; Signal → Goo, Dots, Shimmer; Actions → Action (phrase, glow); Connect → corner lines and threads.

**Export lives with its settings.** The primary Export button sits at the bottom of the right sidebar, right under File and Scale, and just says "Export" (the file type is already chosen above it). Copy changes, used less, is the secondary button in the header, which leaves the space between free for layer settings.

**Timeline (Animate).** A bar pinned to the bottom of the canvas (16px in from the edges, popover surface, 10px radius, 44px tall): play/pause (Central Play, Pause), a scrubber (4px track filled in accent to the playhead, 12px white thumb) and the time as `1.6 / 6.0 s`. It plays once and stops; scrubbing pauses and shows that exact moment; play from the end starts over; Space toggles play while the scrubber has focus. The playhead and time update outside React so playback stays smooth.

**Use the least space.** Prefer a header icon or a toggle that reveals settings over a new row or section. A variant that only belongs to one option (Invert, which only makes sense for Solid) is a switch that appears under that option, not another option beside it. When a control moves somewhere better, delete the old one: never two homes for one setting.

When motion arrives, the **timeline goes along the bottom of the canvas** (Toolcraft has timelines and keyframes), not in a sidebar.

## 3. Tokens (from Toolcraft)

Dark only. These set the **app's chrome**; the artwork keeps the Enterpret palette (§9).

| Token | Value | Use |
| --- | --- | --- |
| Background | `oklch(0 0 0)` | Canvas |
| Surface | `oklch(0.205 0 0)` | Sidebars, popovers |
| Foreground | `oklch(0.977 0 0)` | Text, icons |
| Muted foreground | `oklch(0.708 0 0)` | Meta, captions |
| Border | `oklch(0.311 0.013 279.19)` | Sidebar edges and dividers at ~55%, field edges at ~70% |
| Primary | `oklch(0.546 0.215 262.88)` | The one primary button (Export). Hover mixes 12% black, pressed 18% |
| Accent | `#0c8ce9` | Switch on, the selected view or tool's icon |
| Destructive | `hsl(0 84% 60%)` | Destructive hover |
| Ring | `oklch(0.556 0 0)` | Focus outline, 2px at ~45% |
| Field fill | foreground at 4% | Inputs, selects, sliders, segmented controls |
| Hover / pressed | foreground at 6% / 11% | List items, ghost buttons, segment states |
| Radius | 8px fields and buttons, 6px list items and segments, 10px popups | |

## 4. Type

Inter (400, 500, 600); mono is the system stack (`ui-monospace, SF Mono, Menlo`).

| Role | Size / line | Weight | Color |
| --- | --- | --- | --- |
| Section title | 11 / 11, uppercase, +0.02em | 600 | foreground 75% |
| Control label | 12 / 16 | 400 | foreground 60% |
| Control value, list item | 12 / 16, tabular figures for numbers | 500 | foreground |
| Button, app title | 13 / 18 | 500 (title 600) | foreground |
| Meta, captions | 11 / 14 | 400 | muted foreground |
| Shortcut key | 10 / 16 mono | 400 | foreground 45% on 5% |

## 5. Controls

All controls are **28px tall** and fill their row. A row is a label column (84px) and a control column, 12px side padding, 8px between rows. Sections have a 36px header with a collapse chevron, and a hairline above all but the first.

| Control | Spec |
| --- | --- |
| **Slider (scrub field)** | A field whose fill shows the value, number right-aligned. Drag anywhere to set, arrow keys to nudge (Shift ×10), Home/End, double-click or Enter to type. Fill turns accent while dragging. `role="slider"` with value attributes |
| **Select** | Native `<select>` styled as a field with a **caret on the right** (Central ChevronTriangleDownSmall, 14px, 7px from the edge, foreground 60%, 90% on hover or focus) so it never reads as a text input. Text stops before the caret. `optgroup` for grouped choices (formats by LinkedIn and Blog) |
| **Segmented** | Up to about 6 short options in a 2px inset track; the chosen one gets the pressed fill. Labels must fit without truncation (3px side padding; shorten the label before letting it clip). Use for small fixed sets (view, density, per-cell, file type) |
| **Tabs** | A segmented track used as a tab bar (32px, 26px tabs) for switching which panel shows, e.g. layers. `role="tablist"`, arrow keys move between tabs, future tabs show disabled with "(coming soon)". **Compact tabs** (more than four, or long names): each shows its first letter in a 34px cell, the chosen one grows to its full name; every tab keeps its full name as its accessible name and tooltip |
| **Text input** | A field (28px, 8px side padding) for short text, e.g. the Actions phrase. Focus shows the ring |
| **Icon toggle** | A small segmented track of 22px icon cells (24px tall) for a binary choice in a section header, e.g. moon / sun. Each icon has an accessible name and tooltip |
| **Switch** | 28×16, accent when on, white thumb |
| **Buttons** | 28px, 8px radius, 13px label, 14px icon at 70% (100% on hover). Primary (one per screen), outline, ghost, muted ghost, danger. Icon-only: 28 or 24 square, always with an accessible name and a tooltip |
| **List item** (view, tool) | 30px, 6px radius, icon, label, shortcut key. Selected: pressed fill, icon in accent |
| **Tooltip** | Muted surface at 95%, hairline, 8px radius, 12/16 500, shown on hover and keyboard focus |
| **Floating bar** | Over a selection on the canvas: popup surface, 10px radius, ghost buttons (Text, Duplicate, Delete). Never covers what it acts on |

## 6. Icons

**Central Icons**: outlined, round join, radius 2, **2px stroke** on a 24px grid, shown at 16px (14px inside buttons), the same color as their text. Never draw our own icons; pick the closest Central one.

Central is licensed and installed in `DS/v8` (`@central-icons-react/all`). In a local app, import the components. On MagicPath, copy the SVG strings for just the icons you use (variant key `round-outlined-radius-2-stroke-2/<IconName>`) into `centralIcons.ts`.

| Use | Central icon |
| --- | --- |
| Select, Paint, Erase, Link, Text, Label, Marquee | Cursor1, PaintBrush, Eraser, ChainLink1, Text1, Tag, SquarePlaceholderDashed |
| 2D, Isometric, Stack Z, Perspective | FormRectangle, LayersThree, SlidesWide, 3dBoxTop |
| Dark, Light | Moon, Sun |
| Undo, Redo | ArrowUndoUp, ArrowRedoDown |
| Show, Hide | EyeOpen, EyeSlash |
| Export, Copy, Done | ArrowOutOfBox, SquareBehindSquare1, Checkmark1Small |
| Reshuffle, Clear, Reset camera, Close | Shuffle, TrashCan, ArrowRotateCounterClockwise, CrossSmall |
| Expand, Collapse | ChevronDownSmall, ChevronTopSmall |
| Select caret | ChevronTriangleDownSmall |

## 7. Canvas, frame and export

- **The frame is a viewfinder.** The chosen format is drawn as a frame centered on the canvas, as large as fits (48px sides, room above for its caption). Caption: group and name on the left ("LinkedIn · Square"), pixel size on the right. What's inside the frame is exactly what exports.
- **2D:** the artwork fills the frame. If it's a grid, the grid adapts to the format (density = cells on the short side) rather than being cropped.
- **3D:** objects keep their own size; outside the frame is dimmed to 55% black, with a 1px white line at 35% marking the frame.
- **Formats**

| Group | Name | Size |
| --- | --- | --- |
| LinkedIn | Landscape | 1200 × 627 |
| LinkedIn | Square | 1080 × 1080 |
| LinkedIn | Portrait | 1080 × 1350 |
| Blog | Hero 16:9 | 1600 × 900 |
| Blog | Wide 2:1 | 2000 × 1000 |
| Blog | Inline 3:2 (default) | 1440 × 960 |
| Blog | Social card | 1200 × 630 |
| Out of home | Billboard (bulletin, 14 × 48 ft) | 2880 × 840 |
| Out of home | Poster (30-sheet) | 2280 × 1050 |
| Out of home | Digital billboard | 1400 × 400 |
| Out of home | Bus shelter (6-sheet) | 1200 × 1800 |
| Out of home | Digital bus shelter | 1080 × 1920 |
| Out of home | Bus side (king) | 2880 × 600 |
| Out of home | Subway car card | 2800 × 1100 |

Out-of-home sizes keep each face's real proportions (print trims scaled, digital screens at their native pixels); export at 2× for print and check the vendor's spec before sending.

- **Video.** File is always **SVG | PNG | MP4** (SVG off in 3D). MP4 adds a **Duration** row under Scale; in Animate it also sets the timeline's length, so it shows there even before MP4 is picked (one home for the setting). In every view, render it frame by frame, never by recording the screen: set the clock for each frame, draw the 2D artwork, hand the frame to the browser's H.264 encoder (WebCodecs) and wrap the result as MP4 (`mp4Mux.ts`). Every frame lands on time no matter how slow drawing is; the Export button shows progress as a percentage.
- **Export** at the format's exact size. **SVG** is standalone: fonts embedded as data, CSS variables resolved to colors, editing marks (selection, handles, hit areas) removed. **PNG** at 1× or 2×. When a view can't be vector (perspective 3D), offer PNG only and say so in the menu. **Copy changes** (in the right sidebar's header) copies only what differs from the scene as it loads: changed settings, a moved object and the format it was moved in, a moved marquee, an edited drawing, layers shown or hidden. That is what someone needs to reproduce or review an edit, not the whole state. File names say what's in them: `goo-field-<scene>-<format>[-<view>].png`.

## 8. Behavior

- **Shortcuts.** One letter per tool, shown in the list (V select, P paint, E erase, L link, T text, A label, M marquee); ⌘Z / ⇧⌘Z undo and redo; Esc clears the selection, then the marquee. Keys never fire while typing in a field.
- **Everything on the artwork is selectable.** The Select tool picks up any object the artwork places for you (blocks, callouts, the action bar) and drags it in grid steps, with a selection outline. A position set by hand is kept per format, because each format lays things out differently.
- **Effects read only what they use.** An effect that rebuilds heavy artwork (thousands of dots) lists exactly the settings it reads, never the whole settings object, so an unrelated slider (a plane's blur) doesn't redraw it on every key press.
- **Edit in one place.** Editing happens in the flat 2D view; 3D views are for looking and exporting. Switching to 3D closes editors and selections.
- **Camera (3D).** Drag to rotate, Shift-drag or right-drag to pan, scroll or pinch to zoom, double-click or Reset camera to return. Changing views animates (about 0.75s, ease in-out); reduced motion jumps. **Every part of the view eases together, never snaps:** the camera angles, the planes' tilt (flat in Isometric, upright in Stack Z and Perspective, mid-turn between), the lens (orthographic to perspective as a dolly zoom that keeps the center the same size) and the framing. Test a view switch frame by frame: no plane corner should jump more than about 20px between frames. The default 3D view is **Perspective**, seen almost straight on from slightly above, so each plane behind the front one peeks out above it. Layer names start off. Perspective has a **Field of view** slider (10–90°, default 32°): wider makes near planes bigger and far ones smaller; the framing re-fits so the stack stays in the frame.
- **Undo covers content.** Scene changes are one undo step for the drawing; look settings (colors, patterns) are not undone.
- **Focus.** Clicking the canvas takes keyboard focus, so shortcuts work right away inside an embedded frame.

## 9. The brand inside an app

- The **chrome is Toolcraft** (dark, Inter, blue primary). The **artwork is Enterpret** (orange, stone, Enterpret Sans, DM Mono). Don't mix them: no orange buttons in the sidebars, no Toolcraft blue in the artwork.
- The artwork's dark or light mode (the moon / sun toggle in Scene) is a setting of the artwork, not the app's theme. The chrome stays dark.

## 10. Checklist before shipping

- Every control works, from keyboard and pointer, with focus visible.
- Exports open on their own (SVG in a browser, fonts present) and are the size the frame says.
- Test on the hosted page, not only locally: embedded frames add offsets and focus rules.
- No duplicate controls between panels, no hint captions on the canvas.
- Every select shows its caret; no segmented label is truncated.

## Changes

- **2026-11-11.** Created from the Goo Field app: Toolcraft as the base (ported for MagicPath), the two-sidebar layout, Central icons, the export frame and formats.
- **2026-11-11.** Layout revision: left sidebar is View (2D / 3D / Animate, with 3D modes and settings folded in) > Frame > Scene (moon / sun mode toggle in the header) > Tools; right sidebar switches between layers with bottom-up tabs and shows one layer's settings, with eye toggles in section headers. Select caret, Tabs and Icon toggle controls. Perspective is the default 3D view; layer names off by default.
- **2026-11-12.** Links to the Toolcraft component gallery and source. Recorded why Toolcraft can't be installed on MagicPath (no Base UI or Phosphor in its build) and that Radix is the fallback for richer controls.
- **2026-11-12.** Noise to Action update: compact letter tabs (N E S A C), Export moved to the bottom under File and Scale with Copy JSON in the header, text input control, and the rule that view changes blend every part of the camera (no pops).
- **2026-11-12 (later).** Copy JSON became **Copy changes** (only what differs from the scene). Select picks up and drags placed objects (the action bar), kept per format. Perspective gets a Field of view slider.
- **2026-11-12 (evening).** Style presets as one segmented control (Tint, Dither, Solid, Invert) with the default first; controls that only apply to some presets (block size, spread) show only with them. Continuous motion (the Connect stream) draws on a canvas each frame from the clock alone, so the live view and the export match.
- **2026-11-12 (night).** Animate view (reveal sequence, duration, Replay), MP4 export rendered frame by frame with WebCodecs, disabled switches, and a per-layer fill option shown only in the views where it applies (the Enterpret shader in 3D).
- **2026-11-12 (late).** Animate gets a timeline pinned to the canvas (play once, stop, scrub, pause). MP4 in every view with a Duration row; 3D video renders frame by frame with static planes cached. Out-of-home formats.
- **2026-11-12 (late).** Options that belong to one choice appear under it (Invert under Solid). Heavy effects depend on just the settings they read.
