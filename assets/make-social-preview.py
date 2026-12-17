#!/usr/bin/env python3
"""Generate assets/social-preview.png (1280x640, GitHub social preview).

Usage: python3 assets/make-social-preview.py
Requires Pillow (pip install pillow). No network, no external assets.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 640
BG = (13, 17, 23)          # dark slate
ACCENT = (255, 144, 232)   # gumroad pink, matches README badge
TEXT = (240, 246, 252)
MUTED = (139, 148, 158)
CARD = (22, 27, 34)
BORDER = (48, 54, 61)

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT_REGULAR_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]


def load_font(candidates, size):
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    title_font = load_font(FONT_CANDIDATES, 64)
    sub_font = load_font(FONT_REGULAR_CANDIDATES, 32)
    card_title_font = load_font(FONT_CANDIDATES, 36)
    card_body_font = load_font(FONT_REGULAR_CANDIDATES, 26)
    footer_font = load_font(FONT_REGULAR_CANDIDATES, 26)

    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.text((80, 70), "claude-agent-skills-starter", font=title_font, fill=TEXT)
    d.text((80, 155), "2 free Claude Code skills · MIT · install script included",
           font=sub_font, fill=MUTED)

    cards = [
        ("commit-message", "diff -> conventional commit\nwith why + test evidence"),
        ("bug-report", "vague symptom -> reproducible\nreport, unknowns stay unknown"),
    ]
    x = 80
    for name, body in cards:
        d.rounded_rectangle([x, 250, x + 530, 470], radius=16, fill=CARD,
                            outline=BORDER, width=2)
        d.text((x + 32, 285), name, font=card_title_font, fill=ACCENT)
        d.multiline_text((x + 32, 350), body, font=card_body_font,
                         fill=TEXT, spacing=8)
        x += 570

    d.text((80, 530), "Full 6-skill AI Agent Ops Kit ($19) linked in the README",
           font=footer_font, fill=MUTED)
    d.text((80, 570), "by Inho Kim", font=footer_font, fill=MUTED)

    out = Path(__file__).resolve().parent / "social-preview.png"
    img.save(out, "PNG")
    print(f"wrote {out} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
