# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b241-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b241-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image that sums up the world's news of **Thursday 26 November 2026**,
drawn as a newspaper front page — *"THE WORLD IN ONE DAY"* — for the
[make.fun news-image-20261126](https://make.fun/bounty/news-image-20261126)
bounty ($100, top 50).

## What's on the page

- **Giant serif date title** — "Thursday 26 November 2026", the largest
  text on the page, with the date in red.
- **Strip of 6 numbers** — 100th · 60 MPH · STOXX +1.6% · 77,000 ·
  1M satellites · $3,572 gold.
- **Region bar + counts** and a **"THE DAY IN UTC"** timeline strip.
- **Three heroes, side by side, art on top:**
  1. Macy's 100th Thanksgiving Parade postponed — first weather delay ever.
  2. IRGC claims two tankers hit by mines in the Strait of Hormuz.
  3. Trump tariffs: global markets rebound (STOXX +1.6%).
- **12 cards**, each with its own drawn scene, source line, and a
  C / R / CL confidence badge — including Gaza, Kyiv, the Bogor mine
  flood (13 dead, 13 missing), Netanyahu, Kim Jong Un, SpaceX Starmind,
  UK migration, Russia's record budget, the Bangkok oil depot blast,
  the Cologne synagogue plot, the Trump GDP-data probe, and the
  Saudi-led coalition's 50 Houthi targets.
- **21 more stories in "ALSO ON THURSDAY"** — 36 stories in total,
  across 8 regions.
- **Dotted world map** with numbered pins at the right cities
  (Cologne, not Berlin; Bogor; Khasab; Cape Canaveral…).
- **DATE CHECK** (red box): stories deliberately left out because they
  are not 26 November news — COP31 (22 Nov), Shenzhou-24 (25 Nov),
  Cartagena hostages freed (25 Nov), UK energy prices +26% (25 Nov),
  UNRWA funding row (not 26 Nov). Every date was checked against the
  day's reporting; when a date could not be pinned down it is written
  as "not 26 Nov" rather than guessed.
- **HOW SURE** legend: C = confirmed (2+ outlets), R = reported
  (1 outlet), CL = claim (one side, unverified).

## Files

- `entry.png` — the rendered front page (1024×1024, under 1 MiB).
- `main.py` — stdlib-only entry point: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (mode 0644, hash-verified).
- `gen.py` — the Pillow renderer that draws the page at build time.

## Run it

```sh
python3 gen.py            # re-render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it to out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
