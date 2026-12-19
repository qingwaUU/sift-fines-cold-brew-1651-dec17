# Grind It Frozen: 1:5, Dilute 1:2

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/qingwaUU/sift-fines-cold-brew-1651-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/qingwaUU/sift-fines-cold-brew-1651-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A cold brew concentrate recipe in 179 characters, built around
one small trick: grind the beans while they are still frozen.
Everything else is exact numbers — grams, ratio, seconds,
hours, temperature, dilution — so the batch you make next week
tastes like the batch you make today.

## The entry

> Grind 100g medium-roast beans frozen, coarse as breadcrumbs—fewer fines, less bitterness. +500g filtered water (1:5), stir 10s, steep 14h, 20°C. Paper-filter. Dilute 1:2 over ice.

Character count: **179 / 180** (single line, no trailing newline
in the output file).

## Why each number

- **Grind the beans frozen (the anti-bitterness secret)** —
  room-temperature beans are slightly pliable, so the burrs
  tear them and leave a lot of dust-fine particles, or fines.
  Fines over-extract early in a long steep and are where most
  cold brew bitterness and muddiness come from. Frozen beans
  are brittle and shatter into pieces of much more even size,
  with far fewer fines, so nothing in the jar races ahead into
  harsh flavours. Grind straight from the freezer before the
  beans warm up or gather condensation.
- **100g medium-roast beans** — a round, easy-to-weigh dose.
  Medium roast gives cold water the chocolate and caramel
  notes it shows off best, without a dark roast's ashy edge
  or a light roast's sharp, unfinished acidity.
- **Coarse as breadcrumbs** — a size you can judge by eye, no
  calipers or micron charts needed. Pieces that big extract
  slowly and evenly, which makes the long steep forgiving if
  you are an hour late straining it.
- **+500g filtered water (1:5)** — five parts water to one part
  coffee makes a genuine concentrate: strong enough to dilute
  per glass and keep for days, wet enough that every ground
  stays submerged. Filtered water keeps chlorine from
  flattening the sweetness over a fourteen-hour steep.
- **Stir 10s** — one short stir at the start wets every ground
  and releases trapped air, so no dry pockets float on top
  unextracted while the rest of the jar brews.
- **Steep 14h, 20°C** — room temperature, not the fridge. At
  twenty degrees the water actually pulls sugars and body out
  of coarse particles; fourteen hours lands the brew ready the
  next morning, before the woody, stale notes of an over-long
  steep show up.
- **Paper-filter** — paper catches the remaining fine sediment
  and most of the oils, so the concentrate pours clear, tastes
  clean, and keeps its flavour in the fridge for several days.
- **Dilute 1:2 over ice** — one part concentrate to two parts
  water brings the 1:5 brew to about normal drinking strength
  (roughly 1:15 overall), with a little headroom so melting
  ice does not wash out the last sip.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It validates
the entry against the 180-character gate (1–180 characters,
single line, no surrounding whitespace), writes it with no
trailing newline to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`, with a local `output/` fallback when that
is not writable), and prints it. Running it again produces
exactly the same file.

## Troubleshooting

- **Still bitter** — the beans probably warmed up before
  grinding, or the grind drifted finer than breadcrumbs. Keep
  the beans frozen until the second they go into the grinder,
  and check the pieces against actual breadcrumbs.
- **Tastes thin or weak** — the steep ran cold or short. Keep
  the jar at about 20°C for the full 14 hours rather than in
  the fridge, and hold the serving dilution at 1:2 instead of
  stretching it further.
- **Tastes muddy or gritty** — a cloth or metal filter let the
  sediment through. Paper is what keeps this concentrate
  clean; do not squeeze the grounds through it.
- **Tastes stale or woody** — the steep ran well past 14
  hours. Strain on time; the frozen grind buys evenness, not
  an unlimited window.

## A note on keeping the concentrate

Once filtered, the undiluted concentrate keeps well in a sealed
jar in the fridge for several days. Dilute only the glass you
are about to drink — water and ice added at serving time keep
each pour tasting freshly made, while a pre-diluted jug fades
by the second day.

## License

MIT — see [LICENSE](LICENSE).
