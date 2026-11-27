# The World Ledger — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/omelet25/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/omelet25/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A single-file Python program that draws a complete newspaper front page —
"The World Ledger" — summing up the world news of Friday 27 November 2026
in one 1024×1024 PNG image.

The page carries 40 numbered stories from that day only: a lead story with
an illustration, illustrated top cards, mid-page stories with spot
graphics, and wire briefs, plus per-region story counts, a UTC timeline
strip, a dotted world map with numbered pins, a "THE DAY IN NUMBERS" box,
and a footer DATE CHECK stating that every story happened, or was first
reported, on 27 November 2026 in at least one time zone (with the held-back
earlier-day items named). Each story shows its place, category, a status
tag (ON RECORD / REPORTED / CLAIM), a headline, a summary containing its
key figures, and its source.

Rendering details:

- Pure Python 3 standard library; no file, network, time, or random input,
  so two runs produce byte-identical output.
- The page is drawn at 4096×4096 and reduced to 1024×1024 with a 4×4
  area-average (box) downsample.
- Type is set in genuine Liberation Serif Bold (headlines) and Liberation
  Sans / Sans Bold (body and tags). The needed glyphs were subsetted from
  the real font files and are embedded in `main.py` as data, so the
  program reads nothing outside itself at run time.
- Illustrations are flat polygon / rectangle / circle drawings made in
  code for each top story.

## Run it

```sh
python3 main.py
```

This writes `entry.png` (1024×1024) to `/output`, or to the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable when it is set.

## License

MIT — see `LICENSE`.
