#!/usr/bin/env python3
"""
make.fun entry: "Sum up 29 November's world news in one image"

Draws a single deterministic 1024x1024 PNG news infographic summarising the
verified world news of Sunday, 29 November 2026.

Dependencies: Pillow + Python standard library only. No network access.
Determinism: no randomness, no timestamps, no external data -- running this
program twice produces byte-identical output.

Output: entry.png inside the output directory:
  - $OUTPUT_DIR/entry.png          if the OUTPUT_DIR env var is set
  - /output/entry.png              if /output already exists
  - <script dir>/output/entry.png  otherwise (local runs)
The output directory is created if it does not exist.
"""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# --------------------------------------------------------------------------
# Canvas / palette (dark newspaper style)
# --------------------------------------------------------------------------
W = H = 1024
BG = (13, 18, 28)            # deep ink navy
PANEL = (24, 33, 48)         # card background
PANEL_EDGE = (52, 68, 92)
INK = (240, 243, 247)        # main text
MUTED = (168, 182, 200)      # secondary text
ACCENT = (255, 196, 64)      # headline gold
RULE = (255, 196, 64)

MARGIN = 32
GAP = 12

# Region tag colours (background, foreground)
TAG_STYLES = [
    ((198, 40, 40), (255, 255, 255)),     # red
    ((21, 101, 52), (255, 255, 255)),     # green
    ((30, 90, 168), (255, 255, 255)),     # blue
    ((146, 64, 14), (255, 255, 255)),     # brown/orange
    ((88, 60, 160), (255, 255, 255)),     # purple
    ((178, 34, 34), (255, 255, 255)),     # firebrick
    ((0, 105, 120), (255, 255, 255)),     # teal
    ((160, 30, 90), (255, 255, 255)),     # magenta-dark
]

# --------------------------------------------------------------------------
# News content -- verified events of 29 November 2026 only, stated plainly.
# (region tag, headline, one/two-line explainer)
# --------------------------------------------------------------------------
STORIES = [
    (
        "SPAIN",
        "ELECTION TURNS RIGHT",
        "People's Party + Vox won a majority. PM Sanchez "
        "conceded after 8 years in office.",
    ),
    (
        "PAKISTAN - SAUDI",
        "TROOPS SENT TO SAUDI",
        "Pakistan sent troops after Houthi attacks on "
        "Jeddah and energy sites.",
    ),
    (
        "UKRAINE WAR",
        "DEADLY NIGHT OF STRIKES",
        "Russia said it downed 1,246 drones overnight. "
        "Strikes killed 10+ civilians.",
    ),
    (
        "STRAIT OF HORMUZ",
        "TANKERS STRIKE MINES",
        "Iran said two tankers struck mines amid the US "
        "blockade. US sent another carrier.",
    ),
    (
        "ISRAEL",
        "UNITY TALKS COLLAPSE",
        "Eisenkot rejected Netanyahu's unity offer with "
        "a rotating premiership.",
    ),
    (
        "AFGHANISTAN",
        "BLAST NEAR A SCHOOL",
        "Explosion near a school in Kunar killed at "
        "least 10 and wounded 90+.",
    ),
    (
        "PERU & ECUADOR",
        "EL NINO FLOODS",
        "El Nino floods left waist-high water in Peru's "
        "streets; homes flooded.",
    ),
    (
        "CHINA - SPACE",
        "SPACE STATION HANDOVER",
        "Shenzhou-23 & -24 crews held China's "
        "space-station handover ceremony.",
    ),
]

FOOTER = (
    "ALSO TODAY:  WHO - measles deaths at a historic low, but the fight "
    "is faltering   |   Kamchatka quake, magnitude 6.2"
)

# --------------------------------------------------------------------------
# Fonts: DejaVu Sans / Noto Sans (bold for headlines), graceful fallback.
# --------------------------------------------------------------------------
_BOLD_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf",
]
_REGULAR_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf",
]


def _load_font(candidates, size):
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def bold(size):
    return _load_font(_BOLD_CANDIDATES, size)


def regular(size):
    return _load_font(_REGULAR_CANDIDATES, size)


# --------------------------------------------------------------------------
# Text helpers
# --------------------------------------------------------------------------
def wrap(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


# --------------------------------------------------------------------------
# Drawing
# --------------------------------------------------------------------------
def draw_card(draw, x, y, w, h, tag, headline, body, tag_style):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14,
                           fill=PANEL, outline=PANEL_EDGE, width=2)
    pad = 18
    cx = x + pad
    inner_w = w - 2 * pad

    # Region tag pill
    tag_font = bold(20)
    tag_text = " " + tag + " "
    tag_w = draw.textlength(tag_text, font=tag_font) + 14
    tag_bg, tag_fg = tag_style
    draw.rounded_rectangle([cx, y + 14, cx + tag_w, y + 14 + 32],
                           radius=8, fill=tag_bg)
    draw.text((cx + 7, y + 19), tag_text, font=tag_font, fill=tag_fg)

    # Headline (up to 2 lines)
    head_font = bold(29)
    hy = y + 54
    for line in wrap(draw, headline, head_font, inner_w)[:2]:
        draw.text((cx, hy), line, font=head_font, fill=INK)
        hy += 34

    # Body (designed for 2 lines; hard-capped so it can never leave the card)
    body_font = regular(21)
    by = hy + 3
    max_lines = max(1, (y + h - by) // 26)
    for line in wrap(draw, body, body_font, inner_w)[:max_lines]:
        draw.text((cx, by), line, font=body_font, fill=MUTED)
        by += 26


def build_image():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # ---- Header -----------------------------------------------------------
    draw.rectangle([0, 0, W, 6], fill=RULE)
    draw.text((MARGIN, 22), "ONE DAY  -  ONE IMAGE  -  THE NEWS AT A GLANCE",
              font=bold(22), fill=ACCENT)
    draw.text((MARGIN, 52), "THE WORLD ON", font=bold(46), fill=INK)
    date_font = bold(58)
    draw.text((MARGIN, 104), "29 NOVEMBER 2026", font=date_font, fill=ACCENT)
    sun_font = bold(28)
    sun_x = W - MARGIN - draw.textlength("- Sunday", font=sun_font)
    draw.text((sun_x, 128), "- Sunday", font=sun_font, fill=MUTED)
    draw.line([MARGIN, 178, W - MARGIN, 178], fill=PANEL_EDGE, width=2)

    # ---- Grid: 2 columns x 4 rows ----------------------------------------
    grid_top = 190
    grid_bottom = 946
    rows, cols = 4, 2
    card_w = (W - 2 * MARGIN - (cols - 1) * GAP) // cols
    card_h = (grid_bottom - grid_top - (rows - 1) * GAP) // rows
    for i, (tag, headline, body) in enumerate(STORIES):
        r, c = divmod(i, cols)
        x = MARGIN + c * (card_w + GAP)
        y = grid_top + r * (card_h + GAP)
        draw_card(draw, x, y, card_w, card_h, tag, headline, body,
                  TAG_STYLES[i % len(TAG_STYLES)])

    # ---- Footer ticker -----------------------------------------------------
    draw.line([MARGIN, 960, W - MARGIN, 960], fill=PANEL_EDGE, width=2)
    # Centre the footer on one line, shrinking the font until it fits.
    size = 20
    foot_font = regular(size)
    while draw.textlength(FOOTER, font=foot_font) > W - 2 * MARGIN and size > 12:
        size -= 1
        foot_font = regular(size)
    tw = draw.textlength(FOOTER, font=foot_font)
    draw.text(((W - tw) / 2, 972), FOOTER, font=foot_font, fill=MUTED)

    return img


def output_path():
    env_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("ENTRY_OUTPUT_DIR")
    if env_dir:
        out_dir = Path(env_dir)
    elif Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.png"


def main():
    img = build_image()
    path = output_path()
    # Fixed encoder settings, no metadata -> byte-identical across runs.
    img.save(path, format="PNG", optimize=False)
    print(f"Wrote {path} ({path.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
