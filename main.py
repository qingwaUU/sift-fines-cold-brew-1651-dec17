"""The 3-Minute Barista: cold brew concentrate recipe entry.

Recipe logic, in plain English:

1. Sift the fines. Even a coarse, sea-salt grind sheds tiny powder
   particles called fines. Fines have huge surface area for their
   weight, so during a long cold steep they over-extract first and
   dump bitter, ashy compounds into the concentrate while the big
   particles are still giving up their sweet, chocolatey flavours.
   Shaking the grounds in a fine sieve for twenty seconds and
   discarding that dust is the anti-bitterness secret: you remove
   the part that would turn bitter before the steep even starts.

2. Brew strong at 1:7. One hundred grams of coffee to seven hundred
   grams of cold filtered water makes a true concentrate, not a
   ready-to-drink brew. Filtered water matters because chlorine and
   heavy minerals flatten sweetness over a long steep.

3. Steep 13 hours on the counter. Cold water extracts slowly, so
   the brew needs most of a day; 13 hours is long enough for full,
   round flavour from coarse particles, but stops before the
   woody, bitter tail that creeps in after about 16 hours. A lid
   keeps fridge or kitchen odours out. Room temperature extracts
   a little faster and sweeter than the fridge.

4. Strain, never squeeze. Pressing or squeezing the grounds forces
   bitter fines and harsh oils through the filter. Let gravity do
   the work and the concentrate stays clean and sweet.

5. Dilute 1:1.5 to serve. One part concentrate to one and a half
   parts water, poured over ice, lands at normal drinking strength
   with room for the ice to melt without turning watery.

The program below writes the 177-character entry exactly as scored.
"""

import os

# The scored entry: 177 of the 180 allowed characters. Every number
# earns its place -- grams for both ingredients, the 1:7 brew ratio,
# a 10-second stir, a 13-hour steep, and the 1:1.5 serving dilution --
# so a first-time brewer can follow it with only a scale and a sieve.
ENTRY = (
    "1) Sift fines from 100g coarse, sea-salt coffee. "
    "2) Add 700g cold filtered water (1:7), stir 10s, lid, 13h on counter. "
    "3) Strain, never squeeze. Serve 1:1.5 with water over ice."
)


def main() -> None:
    """Write the entry text to /output/entry.txt with no extra newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
