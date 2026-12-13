---
name: kt-broll
description: Find and place b-roll: free animal/farm/product stock (Wikimedia CC0/CC-BY), the owner's own library clips and product cutouts, matched to what is being said. Use when a talking clip needs cutaways, when a word names something that can be shown, or when the owner says b-roll, beech mein clips dalo.
---

# B-roll

1. From the transcript, list nouns worth showing (product, animal, milk, feed, city, truck).
2. Sources in this order:
   - the owner's own footage: `Video Edits/Raw/library-*` (Buttery Milk = Jeelani clean clips only), earlier project Raw folders;
   - product cutouts: `python3 tools/cutout.py <photo>` (+ `tools/upscale.py` when small);
   - free stock: `python3 tools/stock.py list` / `search "<query>" --kind video --cat <cat>` (credit CC-BY authors in the post).
3. Grade every insert (`kt-color-grade`) and cut it 1.0-2.5 s long, on the spoken word (start 0.1 s before the word).
4. Keep the speaker's face on screen for at least the first and last line; b-roll never covers a farm credit/praise line.
5. Farm footage keeps its credit pill + "ماشاءاللہ دبا کر دودھ پلاتے ہیں!" (Jeelani / Naveed Goat Farm).
