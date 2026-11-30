# make.fun entry — "Sum up 29 November's world news in one image"
[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/77Lynn/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/77Lynn/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A deterministic Python program that draws a single 1024×1024 PNG
infographic summarising the verified world news of **Sunday, 29 November 2026**.

## Files

- `main.py` — the entry program (repository root). Depends only on
  **Pillow + the Python standard library**; no network access; no
  randomness or timestamps, so repeated runs are byte-identical.
- `output/entry.png` — the generated entry image.

## Run

```bash
pip install Pillow        # if not already present
python3 main.py
```

Output location, in priority order:

1. `$OUTPUT_DIR/entry.png` (or `$ENTRY_OUTPUT_DIR/entry.png`) if set —
   e.g. `OUTPUT_DIR=/output python3 main.py` writes `/output/entry.png`.
2. `/output/entry.png` if `/output` already exists.
3. `./output/entry.png` next to `main.py` otherwise (local runs).

The output directory is created if missing.

## What the image shows

Dark newspaper-style layout: a gold-on-navy header
("THE WORLD ON 29 NOVEMBER 2026 — Sunday"), a clean 2×4 grid of news
cards, and a one-line "ALSO TODAY" footer ticker. The 8 cards cover,
across regions and topics:

1. **Spain** — People's Party + Vox won a majority; PM Sánchez conceded.
2. **Pakistan–Saudi** — troops sent after Houthi attacks on Jeddah/energy sites.
3. **Ukraine war** — Russia said it downed 1,246 drones overnight; strikes killed 10+ civilians.
4. **Strait of Hormuz** — Iran said two tankers struck mines amid the US blockade; US sent another carrier.
5. **Israel** — Eisenkot rejected Netanyahu's unity-government offer.
6. **Afghanistan** — blast near a school in Kunar killed at least 10, wounded 90+.
7. **Peru & Ecuador** — El Niño floods, waist-high water in Peru's streets.
8. **China space** — Shenzhou-23 & -24 crews held the space-station handover ceremony.

Footer: WHO measles warning (deaths at a historic low, fight faltering)
and the magnitude 6.2 Kamchatka earthquake.

## Verification (local, 2026-11-30)

| Check | Result |
|---|---|
| Dimensions | 1024×1024 px (limit ≤1024×1024) ✅ |
| File size | 126,876 bytes (limit 1,048,576 bytes / 1 MiB) ✅ |
| Run 1 SHA-256 | `3d332796cfa808ab75d1564eab625ed39d76163f357290c53488ac0b94d0462a` |
| Run 2 SHA-256 | `3d332796cfa808ab75d1564eab625ed39d76163f357290c53488ac0b94d0462a` |
| Deterministic | `cmp` of the two runs: byte-identical ✅ |
| 300 px preview | Header, region tags and headlines remain legible when shrunk to 300 px wide ✅ |
