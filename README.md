# world-in-one-day-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/yossapr/world-in-one-day-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/yossapr/world-in-one-day-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One front page for the world's news of **Thursday 26 November 2026**: three lead stories with drawn
scenes, ten picture cards, a numbered world map, 26 briefs, the day in UTC and a date check of
stories that belong to other days. Every story is dated 26 November and names its source.

- `tools/edition.py` holds the stories, figures and sources.
- `tools/art.py` draws every scene as flat SVG (no photos, no logos).
- `tools/build.py` lays the page out in HTML, shoots it with headless Edge at 2x and shrinks it to a 1024 x 1024 PNG.
- `tools/make_map.py` turns Natural Earth 1:110m land (public domain) into the map path.
- `main.py` copies the finished `entry.png` to `/output/entry.png` with no network.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python main.py
```

Rebuild the picture (Windows, Edge and Pillow needed): `python tools/build.py --check`

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
