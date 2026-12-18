# Ten Days' Rest, Then the Fridge

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/qingwaUU/sift-fines-cold-brew-1651-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/qingwaUU/sift-fines-cold-brew-1651-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A cold brew concentrate recipe in 179 characters: exact grams, a
sized grind, an exact steep, a serving dilution, and one
anti-bitterness secret — rest the beans ten days after roasting.

## The entry

> 100g medium-roast beans rested 10 days, coarse grind (900µm), +600g filtered water. Stir 10s, lid, steep 16h in fridge (4°C). Paper-filter. Serve 1 part +1.5 parts water over ice.

Character count: **179 / 180** (UTF-8, no trailing newline in the file).

## Why each number

- **Rested 10 days (the anti-bitterness secret)** — fresh-roasted
  beans vent CO2 for days. In a cold jar that gas blocks even
  wetting, so some grounds over-extract bitter while others stay
  sour. Ten days of rest lets the gas leave first, and the steep
  then extracts evenly and sweetly.
- **100g medium-roast beans + 600g filtered water (1:6)** — a true
  concentrate: strong enough to keep a week in the fridge and
  dilute fresh per glass. Medium roast keeps the chocolate notes
  cold water does best, without a dark roast's ashy edge.
  Filtered water keeps chlorine from flattening sweetness.
- **Coarse grind, 900µm** — big particles extract slowly and
  evenly. A size in micrometres is repeatable on any grinder;
  "like sea salt" is a guess.
- **Stir 10s, lid, steep 16h in fridge (4°C)** — one short stir
  wets every ground, the lid keeps fridge odours out, and an
  exact cold temperature makes the window between round and
  woody hours wide, so the recipe forgives a late morning.
- **Paper-filter** — paper holds back fine sediment and most
  oils, so the concentrate pours clean instead of muddy and
  keeps its flavour for days.
- **Serve 1 part +1.5 parts water over ice** — normal drinking
  strength, with headroom for melting ice so the last sip is
  not watery.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It validates the
entry against the 180-character gate, writes it (no trailing
newline) to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default
`/output`, local `output/` fallback), and prints it. Deterministic
and safe to run repeatedly.

## Troubleshooting

- **Tastes bitter or sour at once** — the beans were too fresh.
  Rest them ten days after the roast date before grinding.
- **Tastes weak** — grind finer toward 800µm or hold the serving
  dilution at 1 + 1.5; do not stretch the steep past 18 hours.
- **Tastes muddy** — the filter was cloth or metal. Paper is
  what keeps the concentrate clean.

## License

MIT — see [LICENSE](LICENSE).
