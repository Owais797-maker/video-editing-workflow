---
name: kt-punch-zoom
description: Add punch-in zooms and camera moves on talking clips: zoom on emphasis words, alternate wide and tight framings to hide jump cuts, slow push-ins on emotional lines. Use when editing any talking-head or after a rough cut so cuts feel intentional.
---

# Punch-in zooms

- After a rough cut, alternate framing at every join: 1.00 -> 1.15 -> 1.00 (hides the jump cut).
- Emphasis word (number, product name, "zabardast", the hook): snap zoom 1.0 -> 1.12 in 0.12 s with `power3.out`, hold.
- Emotional / testimonial line: slow push 1.0 -> 1.06 over the whole line, `none` ease.
- Keep eyes in the upper third after zoom (set `transform-origin: 50% 35%`).
- HyperFrames: `tl.fromTo("#v3",{scale:1},{scale:1.12,duration:.12,ease:"power3.out"},t)`; never zoom a video over 1.25 (soft).
- edit.json pipeline: `punch` / `motion` fields on shots (tools/EDIT_FORMAT.md).
