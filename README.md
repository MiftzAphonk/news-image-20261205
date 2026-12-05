# One Day's News — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205)](https://make.fun/bounty/news-image-20261205)

A dense newspaper front page — "The Daily Globe" — summing up the world
news of Saturday, 5 December 2026: the U.S. F-16 down over the Strait of
Hormuz, Iran's offer of talks, the Papua unrest toll, the Fort Hood
firing-squad execution, Bitcoin below $50,000, India's rate hike, AI
safety principles from King Charles III, and the day's briefs.

## How to run

```sh
python3 draw.py          # regenerate entry.png from the news baked into draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it to the output dir
```

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` and checks it against the gate limits (at most
1024x1024 px, at most 1 MiB). `draw.py` needs Pillow locally to render the
image; the entry itself makes no network calls.
