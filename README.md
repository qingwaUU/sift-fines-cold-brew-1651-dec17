# Sift Fines, 1:7, Never Squeeze

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/qingwaUU/sift-fines-cold-brew-1651-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/qingwaUU/sift-fines-cold-brew-1651-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A cold brew concentrate recipe in 177 characters: exact grams, a grind
cue you can see, a steep time, a serving dilution, and one
anti-bitterness secret — sift out the fines before you steep.

## The entry

> 1) Sift fines from 100g coarse, sea-salt coffee. 2) Add 700g cold filtered water (1:7), stir 10s, lid, 13h on counter. 3) Strain, never squeeze. Serve 1:1.5 with water over ice.

Character count: **177 / 180** (UTF-8, no trailing newline in the file).

## Why each number

- **100g coffee + 700g water (1:7)** — a true concentrate ratio. Brewed
  this strong, the jar keeps for a week in the fridge and every glass
  is diluted fresh, so the flavour never sits around getting stale.
- **Coarse, sea-salt grind** — big particles extract slowly and evenly
  in cold water. The sea-salt comparison gives a size you can check
  with your eyes, no grinder setting numbers needed.
- **Sift the fines (the anti-bitterness secret)** — every grind sheds
  tiny powder particles. Fines over-extract long before the coarse
  pieces are done, and over-extracted coffee tastes bitter and ashy.
  Twenty seconds in a fine sieve removes them before the steep, so
  the long steep can pull sweetness without the bitter tail.
- **Cold filtered water, stir 10s, lid on** — filtered water keeps
  chlorine from flattening sweetness; a short stir wets every ground;
  the lid keeps kitchen odours out during the long steep.
- **13h on the counter** — long enough for coarse particles to give up
  their full, round, chocolatey flavour in cold water, short enough
  to stop before the woody bitterness that arrives after ~16 hours.
  Room temperature extracts a touch faster and sweeter than the fridge.
- **Strain, never squeeze** — squeezing forces bitter fines and harsh
  oils through the filter. Gravity alone keeps the concentrate clean.
- **Serve 1:1.5 with water over ice** — one part concentrate to one
  and a half parts water is normal drinking strength, with headroom
  for melting ice so the last sip is not watery.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It creates `/output`
if needed and writes the entry text exactly, with no extra newline.

## Troubleshooting

- **Tastes bitter** — you skipped the sieve, steeped past ~16 hours, or
  squeezed the grounds. Sift, stop at 13h, and let gravity strain.
- **Tastes weak or sour** — grind was too coarse, steep was cut short,
  or the dilution was too generous. Keep the sea-salt size, give it
  the full 13 hours, and hold the 1:1.5 serving ratio.
- **Tastes flat** — unfiltered tap water or stale beans. Filtered
  water and beans roasted within the last month make the difference.

## License

MIT — see [LICENSE](LICENSE).
