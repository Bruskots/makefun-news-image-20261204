# The Daily World — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Bruskots/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Bruskots/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A make.fun `news-image-20261204` entry: one image that sums up the world's
news of Friday 4 December 2026, drawn as a newspaper front page.

## The image

- **Lead:** Iran vows to break the US naval blockade of the Strait of
  Hormuz as tankers hit mines; the US Navy says it has turned back 163
  ships, and Brent crude tops $95 a barrel.
- **Ukraine:** Russian strikes hit Kyiv for a third straight day — a
  shopping centre strike kills 4; Estonia shuts its border with Russia.
- **Asia:** Kim Jong Un ends his state visit to China after meeting Xi
  Jinping; Trump and Xi are to meet at the G20 on 14–15 December.
- **Technology:** Nvidia chief Jensen Huang is grilled in the US Senate
  over China chip sales.
- **Justice:** Nobel laureate Maria Ressa testifies at Rodrigo Duterte's
  crimes-against-humanity trial at The Hague.
- **India:** Parliament passes the women's reservation and delimitation
  bills (Rajya Sabha 177–65).
- **Climate:** the UN weather agency calls this the strongest El Niño on
  record, peaking in December or January.
- **Africa:** the UAE quits the Quad on Sudan; the UN seeks $2.8bn to
  fight hunger in the Horn of Africa.
- **Sport:** Gukesh draws Game 7 of the World Chess Championship in
  Geneva; Newcastle beat Manchester United 2–1; Bad Bunny tops Spotify
  Wrapped.
- **Also today:** a M5.5 quake in Turkey's Çorum province; billionaires'
  wealth hits a record near $20tn; Nepal's August flood toll reaches
  5,366.

## Files

- `main.ts` — the entrypoint. It copies `entry.png` to the output
  directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`), so both runs
  write the same bytes. Node standard library only, no network.
- `entry.png` — the finished 1024×1024 front page (PNG, under 1 MiB).
- `render.py` — the script that drew `entry.png` with Pillow and the
  system DejaVu fonts. It is documentation of how the image was made;
  the entry itself only needs `main.ts` + `entry.png`.

## Run locally

```sh
python3 render.py            # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

MIT licensed.
