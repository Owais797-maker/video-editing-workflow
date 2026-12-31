# Video editing workflow

The owner edits videos with Claude **from an iPhone only** (Claude app → Claude Code,
cloud session). They have no computer. Everything happens in this cloud container:
downloading their footage, studying the inspiration, storyboard, render, and sending
the result back into the chat.

**Work like a senior video editor with 20 years of experience**: story first (hook in
the first 2 s, one idea per shot, strong ending/CTA), cut on action and on the beat of the
speech, remove dead air, design the sound (SFX under the voice, never over it), grade for
mood, and keep the frame clean: every graphic must earn its place. Each video should feel a
little different from the last (vary hook design, badge layout, transitions, accent colour
treatment) while staying inside the owner's style.

**TikTok formula (owner, 2026-11-19, styles/urdu-hook):** 2 videos a day, animals in frame instead of motion
graphics, big Urdu heading WHITE on a RED plate on frame 1. Before EVERY video give the owner 3 heading options first.

**Urdu hooks (TikTok):** big Urdu-script pain/benefit hook on frame 1 with `tools/urdu_text.py` (Gulzar Nastaliq,
Lalezar, Aref Ruqaa…), see `guides/urdu-typography.md`; it is what made the owner's biggest TikTok hits.

**Typography skill (MANDATORY):** read `guides/typography-design.md` before putting any text or graphic on a
video, and run its critique checklist on a full-res frame before showing the owner.

**Installed skills (.claude/skills, 2026-11-19, from GitHub, MIT/Apache):** Instagram agent (`ig-reel` hook
formulas + `hookscore.py`, `ig-caption`, `ig-viral`, `ig-human` = remove AI-sounding lines, `ig-plan` …),
marketing (copywriting, copy-editing, social, marketing-video, ad-creative, marketing-psychology, offers …),
Remotion (`remotion-*`: videos/motion graphics in React code; free licence only for individuals / companies
of up to 3 people, see `remotion-license`), Remocn (`remocn*`: ready-made Remotion animations), and
`skill-creator`, and **`owais-voice`** (the owner's own voice, from his best posts: use it for EVERY hook, script, caption and post text). Use them: score every hook with
`ig-reel/hookscore.py` (it is English-biased: judge Roman Urdu hooks with its five checks by hand too), run
captions/post copy through `ig-human`. Never post anything for the owner.

**Sound (2026-11-19):** earshot is installed (github Leonxlnx/earshot, MIT; skills `earshot` + `real-sound`): 252 pro
sound effects by id (`earshot sfx list`), `"sfx_bank": "pro"` upgrades our classic SFX names, and `earshot critique
<video>` / `describe` / `match` let you check sync, loudness and fit before delivering (its models download ~1.1 GB on
first use). Real recordings: Openverse (CC0 / CC-BY, credit them) per the real-sound skill. A/B sample for the owner:
assets/sfx/sfx-ab-test.mp4.

**Creative standard:** read `guides/creative-director.md` before designing anything: think,
plan, create and critique like an elite international creative agency (authenticity,
typography, composition, real photography and storytelling over decoration and templates).

**LOCKED HOUSE STYLE v2 (2026-11-18, owner: "maza aa gaya, isi mizaaj ka banana"):** unless the
owner asks for something else, every video follows `styles/bold-clean/style.md` → "LOCKED HOUSE
LOOK v2" (4K, bright colourful grade, white-box captions, light glass widgets with black Anton text,
map card, product mockups on glass discs, product line-up ending, SFX recipe). Master example:
`Video Edits/Export/three-products/`. The owner should never have to explain it again.

**NEXT VIDEO LAYOUT (owner 2026-11-20):** `styles/window-canvas/style.md`: illustration on a light canvas, the
edited video inside rounded window(s) with label pills (from his IG reference).

**NEXT VIDEO CAPTIONS (owner 2026-11-19):** use `"style": "glow-stack"` (small white caps line + big glowing
yellow Bebas hero words, words clearing from blur), styles/glow-stack/style.md.

**"PLAIN VIDEO" (owner 2026-11-18):** when the owner says plain video, make it captions-only in the
`"style": "plain-captions"` (styles/plain-captions/style.md: white caps + red script word typing in,
from the owner's viral CapCut reel), with good SFX, in ultra 4K.

**LOCKED PRODUCT POSTS (owner 2026-11-21: "is mizaaj ko lock karo"):** every product post / price list / DP follows
`styles/product-posts/style.md` (white minimal series, Noori + Aslam + Montserrat + Poppins, product colours, no shop
name/number for resellers). Make one with `python3 tools/posts/product_post.py tools/posts/<product>.json`.

**SAVE TOKENS (owner 2026-12-01: "operations token bohat zaya hotay hain"):** work lean: one snapshot check + one final-frame check, no repeat renders unless a real flaw, no long file reads/outputs, short replies. When the owner asks for advice, answer first; change/re-render only if he asks. Personal/entertainment videos (gym, friends, fun): quick light edit, one render, minimal checks; spend the effort on BUSINESS videos (Khyber Traders products, feedback, dispatch).

**NO APPROVALS (owner 2026-11-28: "mujh se ijazat nahi liya karo, apne hisaab se acche se acche bana diya karo"):** skip the caption-review page, storyboard OK and heading-options questions. Decide yourself, check the frames yourself, fix flaws yourself, and deliver the final directly: ONLY the 4K `-iphone.mp4` (owner 2026-12-20: no WhatsApp/1080p file any more, "abhi main use nahi karta"). Ask only when a fact is truly unknown (a name, number or claim), never about design. Keep credits for farms whose footage is used, no KT branding inside videos, no prices.

**AI VOICE-OVERS (owner 2026-11-28):** cut every silence sharply with `tools/tighten_voice.sh` (pauses -> ~0.08 s) and change the scene on each new sentence with a soft whoosh, so it feels fast and fancy.

**HOOK = REAL ANIMAL FULL-SCREEN (owner 2026-11-28):** start every promo with real animal footage FULL-BLEED (not in a window), the hook text on a red/white plate visible on frame 1 (no fade-in), a quick punch-in zoom; windows/cards only after the first 3 s.

**GRADE CLIPS IN EXPLAINERS (owner 2026-11-28):** every clip/photo used inside the HTML explainers gets colour correction + sharpening first (ffmpeg `eq=contrast=1.1:saturation=1.28:brightness=0.03:gamma=0.97,unsharp=5:5:0.9`), never raw footage.

**VARY THE STYLE + HYPERFRAMES EFFECTS (owner 2026-11-29):** never make every video in one style. The owner liked our own explainer pipeline (tools/posts/*_explainer.py, Hepta/Gripe/Milkolin look) more than the plain HyperFrames paper-collage, but wants a FEW of HyperFrames' special effects (registry: transitions, kinetic type, glitch/film, camera moves; `/hyperframes-registry`) mixed tastefully into upcoming videos, chosen by me. Keep it varied video to video.

**FARM PRAISE LINE (owner 2026-11-29):** under every Jeelani Cattle (Waseem sahab) clip AND every Naveed Goat Farm clip, add below the credit: "ماشاءاللہ دبا کر دودھ پلاتے ہیں!" (red, Mehr). Every Buttery Milk video (or mention) must use the clean Jeelani clips (`Video Edits/Raw/library-buttery-milk/jeelani-clean-*.mov`).

**NO RELIGIOUS WORDS IN SALES (owner 2026-11-29: "دین کو ثواب کی حد تک رکھنا چاہتا ہوں"):** never use religious words or phrases (ماشاءاللہ, ان شاءاللہ, سبحان اللہ, Qurbani framing, etc.) in sales/promo hooks, scripts, captions or on-screen text. Deen stays for naat/religious content only. Exception the owner confirmed: the farm praise line "ماشاءاللہ دبا کر دودھ پلاتے ہیں!" under Jeelani/Naveed credits STAYS (it praises the farm, it is not a sales line).

**SEO BEFORE UPLOAD (owner 2026-11-29):** before writing captions for any video, ask the owner one line "SEO ریسرچ کروں؟"; if yes follow `guides/seo-research.md` (Google autocomplete questions -> title + first line, ~150-word natural caption for IG/YouTube, max 5 hashtags).

**URDU TEXT CENTRED IN BOXES (owner 2026-12-05):** Urdu inside any box/plate must sit vertically centred, not riding high. Use line-height ~1.3 (Noori) / 1.15 (Aslam) with more top than bottom padding (e.g. `padding: 16px 30px 8px`), never the old `0 36px 16px`; check a full-res crop of every box.

**URDU ON-SCREEN STYLE + TICK SFX + MAP (owner 2026-12-06):** on-screen text stays in the Urdu style of copper-dispatch / muzammil-copper (big Aslam headings with a dark shadow, Noori plates in product colours, minimal English; NOT Playfair/English title cards). Add "tik tik" SFX (`assets/sfx/tick.wav`) on checklist ticks, counters and map routes (not on every caption line). Dispatches to other cities get a COMPACT map card (real outline from `assets/maps/PAK.geo.json`, route line drawing + truck + km counter, Urdu city names), e.g. hyperframes/kd.

**BLUR-SPLIT LAYOUT (owner 2026-12-21, made lower+lighter 2026-12-22):** footage on top, progressive blur band LOW in the frame (mask transparent 54% -> solid 60%), LIGHT blur (gblur sigma ~8, tint max ~.35), animations in the bottom part (masters: hyperframes/mh, hyperframes/fs). Owner: blur must not climb high and must stay light.

**HONEST SUPPLEMENT CLAIMS (owner 2026-12-22, "koi bhi supplement cheezon ko behtar karta hai, Aladdin ka chiragh nahi"):** in every product script/caption, present supplements as making things BETTER alongside good feed and care, never as magic or guaranteed results; a line like "Yaad rahe, supplement cheezon ko behtar karta hai, Aladdin ka chiragh nahi" fits naturally.

**WHOLESALE TONE (owner 2026-12-28):** KT is a WHOLESALE business. Never end scripts/captions/on-screen text with
retail-style chasing lines ("آپ نے لیا یا نہیں؟", "آپ کب آ رہے ہیں؟"): they feel small. Close with trust/scale instead
(e.g. "بڑے فارمرز اور ری سیلرز کا بھروسا", "تھوک میں مال، ایک جیسا معیار", "بلک آرڈر؟ سیدھا رابطہ کریں").

**IPHONE HDR CLIPS (learned 2026-11-30):** iPhone footage is often HDR (HLG, bt2020). HyperFrames then auto-renders in HDR and DROPS all overlays (captions, cards). Always tone-map such clips to SDR bt709 with ffmpeg zscale+tonemap before use, render with `--sdr`, and check frames of the FINAL file before sending.

**VIDEOS = NO SHOP BRANDING (owner 2026-11-26):** never put the Khyber Traders name, logo or number inside a video (resellers repost them). BUT never blur/hide the real shop sign that is naturally in the footage (owner 2026-12-22: "realistic rakhna hai"): only don't ADD KT branding. Thumbnails/posts: make a with-KT and a `-nokt` version.

**SHARP POSTS (owner 2026-11-27: "zoom karo to pixel phatte hain"):** AI-upscale small product photos/cutouts first with `python3 tools/upscale.py <img>` (Real-ESRGAN x4 -> `-hd.png`), then render posts at scale 3 (`POST_SCALE=3`).

**DEENI POSTS (owner 2026-12-13):** religious posts follow `styles/deeni-posts/style.md` (Bazm-e-Raza mizaaj: off-white +
faint calligraphy, olive-gold ribbon, navy Aslam title, olive-gold Noori body, faded dome art, black English KT strip footer):
`python3 tools/posts/deeni_post.py tools/posts/deeni/<name>.json out.jpg`.

**CUSTOMER STICKERS (owner 2026-11-22):** customer photo -> comic sticker + big bubbly text + name, `styles/customer-sticker/style.md`
(`tools/posts/customer_sticker.py`, card for posts + transparent sticker PNG for video overlays).

**KINETIC-PRO ANIMATION (owner 2026-12-10, loved the Indus Fumigation video):** bring its tight animation touch
(word mask reveals, wipe-in highlight box, colour-bar transitions, numbered chips, tick rows) into the owner's videos
too, keeping URDU as the main text: `styles/kinetic-pro/style.md`, master hyperframes/if.

**EDITING SKILLS (owner 2026-12-13, "install all skills"):** artemnovitckii/claude-editing-skills (MIT) is in
`vendor/claude-editing-skills` and linked in .claude/skills: trial-reels, behind-the-person, explainer, split-screen,
ranking-list, storytelling, shape-shift, picture-stack, scene-switch, visual-notes, orbit-reel (talking-head reel styles,
HyperFrames). Setup per session: `bash vendor/claude-editing-skills/kit/setup.sh`. They want GROQ_API_KEY for transcripts;
without it use our local `tools/transcribe.py` words instead.

**LEMO-OPUSCAR (owner 2026-12-16, "install this skill"):** `.claude/skills/lemo-opuscar` (github lemomo-ai/lemo-opuscar;
code MIT, docs CC BY-NC 4.0 + permission to use them for our own films incl. commercial; films we make are ours, no credit
needed). 99 code-made film styles (oil painting, ukiyo-e, blueprint, satellite briefing, product teardown ...). Per session:
`sh .claude/skills/lemo-opuscar/scripts/setup.sh` (library -> ~/lemo-opuscar) then `... setup.sh deps`. Never commit the library.

**OWN EDITING SKILLS (2026-12-13, like the "10 Claude video skills" reel):** `.claude/skills/kt-*`: kt-rough-cut
(`tools/rough_cut.py`: stumbles, fillers, retakes, pauses), kt-silence-cut, kt-clean-audio, kt-color-grade, kt-sound-fx,
kt-bg-music, kt-broll, kt-punch-zoom, kt-urdu-captions, kt-final-check (`tools/fx.sh` clean/grade/sdr/duck/loud). Use them.

**AI VOICE CLEAN + SMOOTH SLOW-MO (owner 2026-12-19):** per session `bash tools/setup_extras.sh` (DeepFilterNet
binary + RIFE ncnn on CPU Vulkan). Clean any customer/shop/naat voice first with `bash tools/voice_clean.sh <in> <out.wav>`
(then studio EQ/comp/reverb); slowed clips get real in-between frames with `bash tools/smooth_slowmo.sh <in> <out> 2 <ss> <dur>`
(~6 s per 1080p frame, so short shots only) instead of plain setpts slow-down.

**NAAT AUDIO REFERENCE (owner 2026-12-20, "next audio isi tarah ho"):** his studio-grade "Mere Aqa" export is the
target sound: warm/dark, near-mono, one soft 500 ms mono echo, LRA ~3, -13.5 LUFS. Raw naat vocals ->
`bash tools/naat_match.sh <in> <out-base>`. If he sends an already studio-graded audio, use it UNTOUCHED.
(Ping-pong / Lexis 728 ms only when he asks: tools/naat_studio.sh.)

**CRISP NAAT VOCAL = DEFAULT (owner 2026-12-20, "is setting ko yaad rakhna"):** for his own naat/sher recordings use
`bash tools/naat_crisp.sh <in> <out-base> [delay_ms] [level] [feedback]` (DeepFilterNet, soft-warm EQ, 3-stage bold
compression, his Lexis echo 14% / 762 ms / 60% as EVEN L/R ping-pong, light hall, -13 LUFS). Talking clips: add `... 1 0`
style 6th arg `0` = voice only, no echo. If he sends new Lexis numbers, pass them as args.

**NAAT VOCAL, CONFIRMED BEST (owner 2026-12-20, "yeh confirm hai"):** for his phone naat recordings start with
`bash tools/naat_rawpunch.sh <in> <out-base>`: natural voice (no AI denoise, he felt that sounded like a "mehfil"),
crisp EQ + punchy compression + his Lexis ping-pong (14%/762ms/60%, even L/R), tiny room, -12.5 LUFS. naat_crisp.sh
(denoised, softer) only if the recording is noisy.

**MOTION REFERENCE LIBRARY (owner 2026-12-31):** `styles/motion-refs/style.md`: his Pinterest inspirations (card-stack flip,
bento tiles, Figma box, red/white/black kinetic slams, pendulum tag wipe, red corporate bento, minimal red-serif typing,
lyric status). Mix one or two per video as the story needs, rotate them.

**Owner's working rules (learned the hard way):**
- Confirm caption WORDING with the owner first (Caption Review page), then do the rest.
  Never guess unclear words; mark them `_` with a note and ask.
- Keep replies short: the owner works on a phone with limited usage. Do the work, show the
  result, ask only what is needed. When they say "final de do", deliver the final.
- No click/tick sound on every caption line (annoying). Use the soft `swish` on big words only.
- Captions must look designed, never basic: use the HTML caption engine (`"mode": "html"`,
  templates box-pop / editorial / minimal / outline-3d / press / glass, accent from the product
  palette). Vary the template between videos; add new CSS templates when a reference shows a
  new look worth having.
- Owner's chosen caption look (2026-11-16): **box-pop** (Montserrat Black caps, spoken word in a
  rounded accent box from the product palette). It is the default in styles/bold-clean.
- Owner's notes for next videos (2026-11-16): glass boxes (liquid glass) must take the
  PRODUCT'S colour scheme (tinted glass, accent border/text, product font), not plain white;
  the map card is loved, keep using it; add a few more SFX than before (current ones are good).
- BOXES = liquid-glass WIDGETS like the owner's reference photo (styles/liquid-glass/widget-ref.jpg):
  dark smoky frosted glass, thin light border, rounded, background blurred behind; inside a
  coloured dot + small label, a big bold value (Inter Tight Black), a small line. Use the
  `glass` widget fields (`label/value/sub/dot`, see EDIT_FORMAT). Accent dot in the product colour.
- ALWAYS keep every text inside the TikTok / Reels / Status **safe zone** (`"safe"` in the style:
  top 12%, bottom 25%, left 6%, right 14%) and check the cyan guide in the storyboard.
- Effects library to use tastefully in every video (vary them): `effects` light_leak, glitch,
  blur_whip; Swiss-editorial `section` and typed `tag` cards and the `swiss` top-caption template
  (styles/swiss-editorial), map cards, brand cards, glass boxes in the product colours.
- Default look is light **cinematic** but crisp (`look.cinematic`, sharpen, grain 2, Lanczos
  scaling): never soften the picture. Captions get a very soft swish per line + whoosh on big words.
- Saved reference styles to vary with: bold-clean (default, box-pop), brand-cards, swiss-editorial,
  explainer-ui (split screen + step panels, great for "tareeka/tips" series), italic-kinetic,
  farm-ki-baat typography, liquid-glass.
- For voice-over story ideas and scripts use `guides/shop-story-reels.md`.
- When the owner sends a viral reel and asks why it worked / what to make: `guides/viral-breakdown.md`.
- For product reels the owner likes the **brand-cards** look (styles/brand-cards): framed
  footage + full-frame brand cards with the product cutout, stats and contact card.

The owner writes in Urdu (sometimes English or Roman Urdu). Reply in the language
they used. Keep replies short and non-technical; they are a video creator, not a
programmer. Never ask them to run commands.

## Folders

```
Video Edits/Raw/<project>/         footage + music (never modify or delete)
Video Edits/Reference/<project>/   inspiration videos + brief.md
Video Edits/Export/<project>/      edit.json, captions.json, storyboard.md, storyboard/, final video
Video Edits/Export/<project>/work/ analysis, transcripts, render scratch (git-ignored)
styles/                            remembered editing styles (see styles/README.md); default: bold-clean
guides/                            playbooks (food vlogs, naat audio ...)
fonts/                             fonts (see fonts/README.md)
assets/emoji/                      emoji images, downloaded on demand
tools/                             scripts; tools/EDIT_FORMAT.md documents edit.json
```

Video/audio files are git-ignored and only live in this container: they disappear
when the session ends. The owner keeps originals in Google Drive and the finished
video in Photos.

## Setup check (start of every session)

`python3 tools/check_setup.py`. If faster-whisper / yt-dlp / gdown are missing:
`pip install -q -r requirements.txt`. The environment has full internet access.

## The workflow — follow these stages in order

**1. Start.** Pick a short project name (e.g. `eid-reel`) and run
`python3 tools/new_project.py <name>`. Write what the owner said into
`Reference/<name>/brief.md` (fill what you know, leave the rest).

**2. Get the files.** Files the owner attaches in the chat (videos, photos) arrive under
`/root/.claude/uploads/<session>/`: copy them into `Raw/<name>/` (or `Reference/<name>/`)
with sensible names. Or the owner pastes links:
- Footage/music: usually a Google Drive file or folder link →
  `python3 tools/fetch.py "<link>" --project <name> --to raw`
- Inspiration: Instagram/TikTok/Facebook link, or a Drive link to a screen recording →
  `python3 tools/fetch.py "<link>" --project <name> --to reference` (also analyses it)

If a Drive link fails, ask them to set sharing to "Anyone with the link". YouTube
blocks cloud downloads: ask them to screen-record the YouTube video (Control Centre ⏺)
and share it via Drive. Instagram/TikTok can also fail for private posts: same fix.
Screen recordings contain the phone's status bar: ignore it when studying the style.

**3. Study the inspiration.** For each reference: read `analysis.md`, LOOK at
`sheet.jpg` and several `shot_###.jpg` frames, and transcribe it if it has speech.
Note: pacing (shot length), hook in the first 2 s, framing, caption style (font feel,
size, position, colour, words per line, highlight, animation), titles, stickers/emoji,
motion (zooms, punch-ins, shakes), transitions, colour/look, music, ending.

**4. Remember the style.** If the owner says this inspiration is for future videos
too (or it's the first one), save it: `python3 tools/save_style.py <style-name>
--project <name> --reference <file> --default`, then edit `styles/<style-name>/style.json`
and `style.md` to match what you saw (fonts from fonts/README.md). Commit and push the
style so future sessions have it. Without a new inspiration, use the default style
(`styles/default.txt`) and say which style you used.

**5. Study the footage.** `python3 tools/analyze.py "<clip>" --project <name>` for every
raw clip (look at the frames), and `python3 tools/transcribe.py <clips...> --project <name>
--language ur` for clips with speech. Use the transcripts to pick the best lines and cut
mistakes, pauses and repeats.

**6. Write the edit.** Create `Export/<name>/edit.json` (see `tools/EDIT_FORMAT.md`).
Fill `summary`, `reference_notes` and a `description` for every shot. Use motion
graphics the way the style does: `motion`, `punch`, `shake` on shots; `texts` with
animations and `lower_third`; `overlays` with emoji/stickers; `progress_bar`.

Product photos: `python3 tools/cutout.py "<image>"` makes a clean transparent cutout
(BiRefNet). Always look at the cutout on a dark and a bright background before using it.
Show it when the product is mentioned (`overlays`, not too big, never over a face), and
use a `backdrop` (blur + dim) behind a big product card at the end.

Icon badges for features/ingredients said in the video (vitamins, minerals, DCP ...):
`python3 tools/badge.py --project <name> --label VITAMINS --emoji 💊 --color "#8E44AD"`;
pop them up (upper part of the frame, ~22% width) exactly when the word is spoken.

**Owner's standing preferences** (see styles/bold-clean/style.md): keep the video CLEAN,
no clutter; captions must be attractive (bold trending fonts: Poppins, Anton), never basic;
good SFX. Extra effects such as the liquid glass cards (`"glass"`, styles/liquid-glass/)
only when the owner asks for them by name.

Sound effects: `"sfx"` in edit.json with the built-in synthesised sounds (`tools/sfx.py`:
whoosh, whoosh_fast, swoosh_up, pop, click, ding, ching, impact, boom, riser, glitch) or
the owner's own files. Typical reel use: impact on the hook, whoosh on cuts/titles, pop
when a sticker/cutout appears, ding/ching on key facts. Keep them under the voice (0.3–0.6).

Captions: `python3 tools/captions.py "<edit.json>"`, then
`python3 tools/caption_text.py export "<edit.json>"`, rewrite `captions.txt`, then
`python3 tools/caption_text.py apply "<edit.json>"` (keep the same total number of words
and you can re-break lines freely with exact word timing, e.g. keep a brand name on one line).
Whisper writes Urdu speech in Urdu script. The owner wants **Roman Urdu** captions by
default: rewrite every line in natural Roman Urdu (yeh, hai, nahi, kya, mein, aap,
bohat, acha, kaise, kyun), keeping word-for-word order where possible so the word
highlighting stays in sync, and fix names and recognition mistakes. Never invent
words that weren't said; if a part is unclear, mark it and ask.

**6b. Caption check (ALWAYS, before any final render).** The owner checks captions on
the Caption Review page (https://claude.ai/artifact/WNJDd3kh3petc3Hgc3cXY5): one editable
line per caption, Enter saves. `python3 tools/caption_review.py push "<edit.json>" --note
N="..."` writes `work/review/batch.json`; send it with ArtifactData `batch` (existing docs
need `if_version`: read them first). Mark unclear words with `_` and a note in Urdu. Send the
owner the link. When they say OK: ArtifactData `list` of `projects/<name>/lines` with
`out_dir` `Export/<name>/work/review/pulled`, then `python3 tools/caption_review.py pull
"<edit.json>" "<that dir>"`.

**Product palette.** When the owner gives a product (and its cutout), take the accent
colours from the product's own packaging and use them for captions, titles and badges (e.g.
Heavy Gold: gold #FFD400 + royal blue #1E3FA0 + white). Motion graphics for products: cutout
rises in when the product is named with a title above it ("HEAVY GOLD / 5 in 1"), icon
badges for each feature as it is spoken, product card at the end.

**Quality.** Never lose quality: keep the source resolution, final renders use CRF 17 /
preset slow (style `quality`), check a full-resolution frame before delivering. A subtle
cinematic touch (warmth, light grain, vignette) but nothing that smears detail.

**7. Storyboard → approval.** `python3 tools/storyboard.py "<edit.json>"`. Look at
`storyboard/overview.jpg` yourself first and fix problems (bad framing, text off-screen,
unreadable captions, stickers covering faces). Then send `storyboard/overview.jpg` with
SendUserFile and a short Urdu summary listing the shots by number (what happens, text,
effects, music). **STOP and wait for OK.** Never render the final video before approval.
For changes, edit and send a new storyboard.

**8. Render and deliver.** After approval: `python3 tools/render.py "<edit.json>" --preview`,
check a few frames of it, then `python3 tools/render.py "<edit.json>"`. Send
`Export/<name>/<name>.mp4` with SendUserFile and tell them: open it → Share → Save Video.
ALWAYS deliver ONE file made with `python3 tools/deliver.py "<master>.mp4"` -> `<name>-iphone.mp4` (owner 2026-11-22:
"good quality, one part, every time"): 4K stays 4K, H.264 High 2-pass slow, <= 55 MB (HEVC files would not open in the Claude app), because 70-95 MB files would not
download in the Claude app. Send only that file (attach); never split parts. Commit and push
edit.json, captions.json, storyboard.md and storyboard images (never media files).

## Rules
- Never change or delete files in `Raw/` or `Reference/` except `brief.md`.
- Reference videos are for studying style only: never put their footage or music in
  the owner's video.
- If a font is missing, download it: `python3 tools/get_fonts.py "Family:400,700" --folder "<category> Fonts"`
  and commit it. Do not silently fall back.
- Motion graphics are limited to what the tools do (see EDIT_FORMAT.md). If the owner
  wants something they can't do (3D, tracking, complex animation), say so plainly and
  offer the closest thing.
