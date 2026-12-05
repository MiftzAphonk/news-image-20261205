# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/MiftzAphonk/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/MiftzAphonk/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A single dense broadsheet front page — "The Daily Globe" — summing up the world news of Saturday, 5 December 2026 in one 1024×1024 image: the U.S. F-16 down over the Strait of Hormuz, Iran's offer of talks, the Papua unrest toll, the Fort Hood firing-squad execution, Bitcoin below $50,000, India's rate hike, AI safety principles from King Charles III, and the day's briefs. The page is drawn in code by `draw.py` (Pillow) into `entry.png`; `main.py` copies it to the output directory and checks it against the gate limits.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That copies `entry.png` to `out/entry.png` — or just open `entry.png` to view the page. To regenerate the image from the news baked into the source: `python3 draw.py` (needs Pillow locally; the entry itself makes no network calls).

---

<sub>Entered on [make.fun](https://make.fun/?ref=ne64sp4n&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
