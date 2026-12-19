"""Grind It Frozen: 1:5, Dilute 1:2.

The whole recipe turns on the temperature of the beans at the
moment the burrs meet them. Coffee ground at room temperature
does not break into tidy, even pieces: the bean is a little
pliable, so instead of shattering cleanly it tears, and a
meaningful share of every dose ends up as dust-fine particles
called fines. In a fourteen-hour steep those fines are the
problem. Their huge surface area lets water strip them
completely long before the coarse pieces have given up their
sugars, so the cup picks up the harsh, ashy, bitter compounds
that only come out at the end of extraction, while the big
pieces are still under-extracted and thin. Bitterness in cold
brew is mostly an uneven-grind problem wearing a recipe
problem's clothes.

Freezing the beans first changes how they fracture. A frozen
bean is brittle all the way through, so it shatters into
pieces of much more similar size, with far fewer fines mixed
in. Grind straight from the freezer, before the beans warm up
and collect condensation, and the dose that lands in the jar
is mostly honest coarse particles. With the dust largely gone,
nothing in the jar over-extracts early, the long steep can run
its full course, and what comes out tastes round and sweet
instead of muddy and bitter. That is the anti-bitterness
secret: not an additive, not a wait, just one cold step before
the grinder that anyone with a freezer can repeat tomorrow.

The numbers around that secret are chosen for a true
concentrate. One hundred grams of medium-roast beans against
five hundred grams of water is a 1:5 ratio, strong enough that
the finished brew can be cut with water and ice at serving
time and still taste like coffee, yet wet enough that every
ground is fully submerged and extracting. Medium roast is the
sweet spot for cold water: it carries the chocolate and
caramel notes that cold extraction shows off, without the
smoky, ashy edge a dark roast drags into a long steep and
without the sharp acidity a light roast never quite rounds
off at low temperature. Filtered water matters over fourteen
hours, because chlorine and heavy mineral content flatten
sweetness and add their own stale note to a drink that sits
that long.

The grind cue is coarse as breadcrumbs, a size anyone can see
and match without calipers or a micron chart. Pieces that big
extract slowly and steadily, which is what makes a long steep
forgiving: an extra hour changes the cup a little, not a lot.
A ten-second stir at the start wets every ground and knocks
loose the trapped air that would otherwise leave dry pockets
floating on top, unextracted. Fourteen hours at twenty degrees
Celsius, ordinary room temperature, is the extraction window:
warm enough, unlike a fridge, for the water to actually pull
the sugars and body out of coarse particles, and timed so the
brew is ready the next morning without drifting into the woody,
stale flavours that arrive when a steep runs far too long.

Paper-filtering finishes the job the frozen grind started.
Paper traps the remaining fine sediment and most of the oils,
so the concentrate pours clear and keeps well for several days
in the fridge instead of turning muddy. At serving time, one
part concentrate to two parts water over ice brings the 1:5
brew down to roughly drinking strength, with a little headroom
built in so melting ice thins the last sip gracefully rather
than washing it out.

The program below writes the 179-character entry exactly as
scored, checks it against the 180-character gate before
touching any file, and is safe to run again and again: same
frozen beans, same ratio, same jar, same glass.
"""

import os

# The scored entry, 179 of the 180 characters allowed. It leads
# with the secret -- beans ground while still frozen, so they
# shatter evenly and leave few fines to turn bitter -- then
# gives every number a first-timer needs in order: grams of
# coffee, a grind size you can see, grams of water with the
# ratio spelled out, stir seconds, steep hours and temperature,
# the filter, and the dilution for the glass. Nothing is left
# to guesswork, so the second batch matches the first.
ENTRY = (
    "Grind 100g medium-roast beans frozen, coarse as "
    "breadcrumbs—fewer fines, less bitterness. +500g filtered "
    "water (1:5), stir 10s, steep 14h, 20°C. Paper-filter. "
    "Dilute 1:2 over ice."
)

# Gate limit for the scored entry: at most 180 characters.
MAX_CHARS = 180


def validate(entry):
    """Check the entry against the one-recipe gate.

    The entry has to be non-empty text of at most one hundred
    and eighty characters, on a single line, with no whitespace
    clinging to either end, so the text that gets judged is
    byte-for-byte the text written here. Returns the entry
    unchanged when it passes; raises AssertionError with the
    reason when it does not.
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

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a
    local output/ directory under the current working
    directory, so a test run on a laptop never needs root.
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

    Validation runs before any file is touched, so a bad entry
    can never leave a stale or partial output behind for the
    scorer to read. The file gets the entry with no trailing
    newline, exactly as scored.
    """
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
