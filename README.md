[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/yuyan5319-crypto/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/yuyan5319-crypto/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Image — 3 December 2026

A one-page newspaper poster summing up the world news of **Thursday, 3 December 2026**,
drawn with PIL by `draw_poster.py` and shipped as `entry.png`. `main.ts` (Node 22,
standard library only) copies the image to the output directory and reports any
gate-limit breach (1 MiB, 1024×1024) on stderr.

## The 7 stories on the poster

1. **Senate passes Epstein files bill** (USA · Congress) — The US Senate unanimously
   passes a second Epstein files bill, letting victims and states sue for withheld
   records. It now goes to President Trump, who has not said if he will sign.
2. **Xi meets Kim in Beijing** (Asia · Diplomacy) — China and North Korea agree to
   tighten ties as Kim Jong Un makes his first state visit to China in 15 years.
3. **US clears military aid for Syria** (Middle East) — Trump declares Syria eligible
   for US military aid, a further step toward normal ties with Damascus. No specific
   weapons are named.
4. **India votes to expand parliament** (India · Parliament) — The lower house passes
   a bill raising parliament to 850 seats, a third reserved for women. The upper
   house votes next.
5. **Storm floods swamp California** (USA · Weather) — Extreme rain floods Southern
   California; at least one person is dead and a state of emergency is declared
   in Los Angeles.
6. **Haiti opens new public hospital** (Caribbean · Health) — Haiti opens a new public
   hospital, a rare bright spot in its fight against gang violence.
7. **Duterte defence speaks at the ICC** (The Hague · Justice) — Duterte's lawyers tell
   the Hague court the drug-war killings were not crimes against humanity.

All seven were reported on 3 December 2026 (sources: AP, Reuters, AFP, CNN,
Al Jazeera, Manila Times, DVB); nothing on the poster is invented or speculative.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the poster after editing the stories, run `python3 draw_poster.py`
(requires Pillow), then re-run the check above.
