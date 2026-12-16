# ui-story (owner 2026-12-17, from an FB reel by @sadiigraphics)

Reference: `Video Edits/Reference/fb-style-1216/` (36 s, one continuous motion-graphic "shot", no footage).
A calm first-person STORY told by a voice-over, illustrated only with tiny flat UI elements on white.

## Look
- Background: pure white #FFFFFF with 3-4 big, very soft purple blobs (radial blur, ~#B98BE0 at 15-25 %),
  drifting slowly. Lots of empty space: max 2-3 elements on screen at once.
- Accent: royal purple #6A3D9A (main), soft lilac #EDE3F7 (pill track), green #2E9E5B (good / tick),
  red #E0393E (bad / X / "?" bubbles), dark plum text #3B1F55.
- Elements (flat, soft shadow 0 10px 30px rgba(80,40,120,.12), rounded 18-24 px):
  avatar circle + speech bubble, white row cards with a green tick or purple star icon, "Rs" coin,
  calendar strip with red "?" bubbles, document card with lines, big red X circle, clock, 5-star rating
  (1 red star = bad review), grid of text-line cards (one gets a green border + tick = the right choice),
  line chart going up, small 3D character (optional).
- Small tag pills under each icon: green (good), red (problem), purple/plum (info), 30-34 px semibold.
- Watermark-style handle under the caption (we do NOT add shop branding: skip it or use the farm credit).

## Captions (the signature)
- ONE pill at ~y 1390 (in a 1920 frame), centred: lilac track #EDE3F7 with plum text; a purple #6A3D9A fill
  grows across the pill IN SYNC with the speech (karaoke progress fill), text turns white where filled.
- Short lines (3-6 words), semibold geometric sans (Jost/Poppins 600) for Roman Urdu;
  for Urdu use Noori in the pill and fill RIGHT-to-LEFT.
- Lines change on each phrase; tag pills above echo the key word ("Bad review", "Sahi kaam").

## Motion
- Elements pop/slide in with soft back-out (0.35 s), fade/blur out; nothing fast or flashy.
- X stamps scale in; ticks draw; a struck item fades to 40 % while the next appears.
- Ends with a QUESTION to the viewer (engagement), e.g. "Aap ne kabhi ...?".
- Sound: soft pops on each element, a light "ding" on the lesson line, no heavy impacts. Calm music bed optional.

## Using it for the owner
Story reels / lessons in his voice (owais-voice): "Ek farmer aya tha...", why we refused a sale, why the cheap
feed costs more, etc. Keep URDU (Noori pill) or Roman Urdu per the owner. Animals: per the hook rule, open with
a full-bleed animal clip + red plate for promos; for pure story/lesson reels this clean UI look can start directly.
Build in HyperFrames (one paused GSAP timeline), like hyperframes/nc but on white.
