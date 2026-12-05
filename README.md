# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Radz91/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Radz91/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page summing up the world news of **Saturday 5 December 2026**: The Gambia's presidential election as the lead story, a grid of six main stories (the European push for Russia–Ukraine talks, the stalled Gaza truce, the UN's Sudan famine warning, ex-president Yoon's drone-case appeal in Seoul, Trump playing down the Miami G20, and Nvidia's Jensen Huang grilled on China) and a dated "around the world" ribbon of 24 more one-line stories from every region — 31 stories in all. Every story was checked against the sources listed in [`SOURCES.md`](SOURCES.md); `tools/render.py` draws the 1024×1024 `entry.png` at build time and `main.ts` (Node 22, no dependencies) copies it to `/output/entry.png`, so the program runs offline and deterministically.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image (needs Python 3 with Pillow and the fonts named in the script):

```sh
python tools/render.py entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wrvtd102&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
