# kinetic-pro (owner loved it, 2026-12-10: "ایک دم ٹھک کر کے دل پہ لگ رہی ہے")

Master example: hyperframes/if (Indus Fumigation, friend's video). Apply this ANIMATION touch to the owner's
own videos too, but with URDU as the main text (farmers read Urdu); English/Roman only as a small kicker.

Kit (all in hyperframes/if/index.html, copy the helpers `words()`, `wipe()`, `badge()`):
- Word-by-word mask reveal: each word in `.w > span`, slides up from a hidden mask (yPercent 110 -> 0,
  power4.out, stagger 0.07). For Urdu: reveal per word too (RTL), Aslam/Noori.
- Highlight box: key word gets a brand-colour box that WIPES in (background-size 0% -> 100%) while its text
  turns dark. One key word per line.
- Small kicker line above (letter-spaced Montserrat 800, accent colour) + thin coloured bar beside the sub-line.
- Numbered chip top-left ("01 / 02 / 03") for list-type videos; round badge top-right with emoji + red slash.
- Transition = 3 skewed colour bars (brand colours) sweeping across on each cut, with whoosh.
- Brand scene: dark radial bg + rotating arcs, logo card pops (back.out), letter-spaced tagline tightening.
- Feature rows slide in from the side with a yellow tick square that spins in (tick SFX).
- Tiles pop up (back.out) for places/options; phone number reveals in 3 parts with ticks; end card pulses.
- Frame 1: hook text fully visible (tl.set), quick punch-in on every clip (scale 1.18 -> 1.02).
