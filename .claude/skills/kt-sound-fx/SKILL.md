---
name: kt-sound-fx
description: Design sound effects for a video: picks the right whoosh/pop/impact/tick/ding for each visual action, places it on the exact frame, and keeps it under the voice. Use for every video render and when the owner says SFX, sound effects, awaazein dalo, tik tik.
---

# Sound effects

Map actions to sounds (volumes for HyperFrames `data-volume`, voice at 1.0):
| action | sound | vol |
|---|---|---|
| hook text slams on frame 1 | impact | 0.18-0.22 |
| scene change / colour-bar wipe | whoosh_fast (start 0.2 s before the cut) | 0.15-0.18 |
| big word / strike / box pop | swish or pop | 0.12-0.15 |
| checklist tick, counter, map route | tick.wav (`assets/sfx/tick.wav`) | 0.25-0.3 |
| key fact / CTA plate | ding | 0.12-0.14 |
| end card | boom (soft) | 0.12 |

Rules: no sound on every caption line; nothing louder than the voice; 6-12 SFX per 20 s is enough.
More sounds: `earshot sfx list` (252 pro sounds by id) or synthesised ones in `tools/sfx.py`; real recordings via the
`real-sound` skill (Openverse CC0/CC-BY). Check sync and mix with `earshot critique <video>` when in doubt.
In HyperFrames every SFX is `<audio id="..." data-start data-duration src data-volume>` (id required).
