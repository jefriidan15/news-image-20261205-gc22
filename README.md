# Daily Globe — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jefriidan15/news-image-20261205-gc22/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jefriidan15/news-image-20261205-gc22/reward.svg)](https://make.fun/bounty/news-image-20261205)

A broadsheet front page summing up **Saturday 5 December 2026** in one
image. The lead story is the fire at Russia's Sarov nuclear centre (five
killed); six further stories follow in a three-column grid — the Russian
airstrikes on Kyiv (25 killed, German embassy damaged), India's central bank
holding its repo rate at 6%, Kim Jong Un's visit to China, the UN's $2.8B
Horn of Africa appeal, Bitcoin falling below $50,000, and four cheetah cubs
born at Kuno, India.

## How it works

- `gen_image.py` draws the 1024×1024 broadsheet with Pillow (masthead,
  lead story with a large flame illustration, six story cards, footer
  ticker). Fully deterministic — no randomness, no network.
- `main.py` (the entry program, Python stdlib only) copies the pre-built
  `entry.png` to the output directory (`$MAKEFUN_OUTPUT_DIR`, default
  `/output`).

## Reproduce

```sh
python3 gen_image.py        # writes entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both runs of `main.py` write identical bytes to `/output/entry.png`.
