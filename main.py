"""Ten Days' Rest, Then the Fridge.

A cold brew concentrate recipe built on one unfashionable
idea: the most important step happens ten days before the
jar. Fresh-roasted coffee is still venting carbon dioxide
for days after roasting. In hot brewing that gas escapes
during the bloom, but in a cold jar it clings to the
grounds, blocks even wetting, and leaves some particles
over-extracting harsh and bitter while their neighbours
barely extract at all. Resting the beans ten days after
the roast lets the gas leave on its own schedule, so when
the water finally arrives every ground wets at the same
rate and the long cold steep pulls sweetness evenly
instead of a bitter-sour patchwork. That rest is the
anti-bitterness secret, and it costs nothing but patience.

Everything after the rest is exact, because a concentrate
recipe lives or dies on repeatability. One hundred grams
of medium-roast beans to six hundred grams of filtered
water is a 1:6 concentrate: strong enough to keep a week
in the fridge and dilute fresh per glass, not so strong
that the grounds cannot fully wet. Medium roast keeps the
chocolate and caramel notes cold water extracts best,
without the ashy edge dark roasts bring to a long steep.
The grind is coarse and sized, about 900 micrometres,
roughly coarse sea salt: big particles extract slowly and
evenly, and a number beats a feel cue when a beginner is
dialling in a grinder for the second batch.

The steep is sixteen hours in a fridge at 4 degrees
Celsius, lid on, after a single ten-second stir to wet
every ground. Cold and exact beats warm and vague: at
fridge temperature extraction is slow enough that the
window between round and woody is hours wide, so the
recipe forgives a late morning. Filtered water keeps
chlorine from flattening the sweetness over that long
steep, and the lid keeps fridge odours out of the jar.

Paper-filtering is the finish. Paper holds back the fine
sediment and most of the oils that make cold brew taste
muddy, so the concentrate pours clean and keeps its
flavour for days instead of turning stale overnight.
Serve one part concentrate to one and a half parts cold
water over ice: normal drinking strength, with headroom
for the ice to melt without the last sip going watery.

The program below writes the 179-character entry exactly
as scored, validates it against the 180-character gate,
and is safe to run repeatedly: same beans, same rest,
same jar, same cup.
"""

import os

# The scored entry: 179 of the 180 allowed characters. The
# secret leads the numbers -- beans rested ten days, the
# step nobody else in the jar can undo -- then every
# quantity a beginner needs is exact: grams of coffee and
# water, grind size in micrometres, stir seconds, steep
# hours, fridge temperature, and the serving dilution in
# parts. Nothing is left to feel, so batch two matches
# batch one.
ENTRY = (
    "100g medium-roast beans rested 10 days, coarse grind "
    "(900µm), +600g filtered water. Stir 10s, lid, steep "
    "16h in fridge (4°C). Paper-filter. Serve 1 part "
    "+1.5 parts water over ice."
)

MAX_CHARS = 180


def validate(entry):
    """Check the entry against the one-recipe gate.

    The entry must be non-empty UTF-8 text of at most one
    hundred and eighty characters, on a single line with
    no surrounding whitespace, so what is judged is exactly
    what is written here. Returns the entry unchanged when
    every check passes; raises AssertionError otherwise.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be between 1 and {MAX_CHARS} characters, "
        f"got {len(entry)}"
    )
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    return entry


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If
    that directory cannot be created or written, falls back
    to a local output/ directory under the current working
    directory, so a local test run never needs root.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, print it.

    Validation runs before any file is touched, so a bad
    entry can never leave a stale or partial output file
    behind for the scorer to read.
    """
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
