"""Generate a clean tipographical cover for Risco & Recompensa.

The text is taken verbatim from the back-cover/colophon (PDF p. 105 of the
original scan): main title, subtitle, author and affiliation.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
OUT = ROOT / "images" / "cover.png"

W, H = 1400, 2000
BG = (252, 250, 245)            # subtle warm off-white (paper feel)
INK = (15, 30, 70)               # deep navy
ACCENT = (180, 30, 30)           # subtle accent for the rule
META = (90, 90, 90)              # muted grey for metadata

# Try to find a serif and italic-serif font on the system; fall back to PIL default.
FONT_CANDIDATES_REGULAR = [
    "C:/Windows/Fonts/georgia.ttf",
    "C:/Windows/Fonts/times.ttf",
    "C:/Windows/Fonts/cambria.ttc",
]
FONT_CANDIDATES_ITALIC = [
    "C:/Windows/Fonts/georgiai.ttf",
    "C:/Windows/Fonts/timesi.ttf",
    "C:/Windows/Fonts/cambriai.ttf",
]
FONT_CANDIDATES_BOLD = [
    "C:/Windows/Fonts/georgiab.ttf",
    "C:/Windows/Fonts/timesbd.ttf",
    "C:/Windows/Fonts/cambriab.ttf",
]

def font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont:
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

f_title    = font(FONT_CANDIDATES_BOLD,    110)
f_subtitle = font(FONT_CANDIDATES_ITALIC,   60)
f_kicker   = font(FONT_CANDIDATES_ITALIC,   42)
f_author   = font(FONT_CANDIDATES_REGULAR,  46)
f_meta     = font(FONT_CANDIDATES_REGULAR,  34)
f_year     = font(FONT_CANDIDATES_ITALIC,   34)


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Decorative top + bottom rules (same navy as ink)
    d.rectangle([60, 60, W - 60, 64], fill=INK)
    d.rectangle([60, H - 64, W - 60, H - 60], fill=INK)
    # Thin red accent below top rule
    d.rectangle([60, 78, 360, 82], fill=ACCENT)

    # Kicker
    kicker = "O Negócio de Crédito ao Consumidor"
    bbox = d.textbbox((0, 0), kicker, font=f_kicker)
    d.text(((W - (bbox[2] - bbox[0])) / 2, 320), kicker, fill=META, font=f_kicker)

    # Main title — two lines, large bold serif
    title_lines = ["Risco", "&  Recompensa"]
    y = 440
    for line in title_lines:
        bbox = d.textbbox((0, 0), line, font=f_title)
        tw = bbox[2] - bbox[0]
        d.text(((W - tw) / 2, y), line, fill=INK, font=f_title)
        y += 130

    # Subtitle italic
    sub = "Uma doutrina Instrumental"
    bbox = d.textbbox((0, 0), sub, font=f_subtitle)
    d.text(((W - (bbox[2] - bbox[0])) / 2, y + 30), sub, fill=INK, font=f_subtitle)

    # Decorative diamond / center mark
    cy = y + 180
    d.line([(W / 2 - 90, cy), (W / 2 - 18, cy)], fill=INK, width=2)
    d.line([(W / 2 + 18, cy), (W / 2 + 90, cy)], fill=INK, width=2)
    d.regular_polygon((W / 2, cy, 6), 4, rotation=45, fill=INK)

    # Author block
    author = "David B. Lawrence"
    bbox = d.textbbox((0, 0), author, font=f_author)
    d.text(((W - (bbox[2] - bbox[0])) / 2, H - 420), author, fill=INK, font=f_author)

    affiliation_lines = [
        "Comitê de Política de Crédito",
        "Individual Bank · Citicorp",
    ]
    yy = H - 350
    for line in affiliation_lines:
        bbox = d.textbbox((0, 0), line, font=f_meta)
        d.text(((W - (bbox[2] - bbox[0])) / 2, yy), line, fill=META, font=f_meta)
        yy += 50

    # Edition info at bottom
    edition = "Edição Brasileira · 1987"
    bbox = d.textbbox((0, 0), edition, font=f_year)
    d.text(((W - (bbox[2] - bbox[0])) / 2, H - 160), edition, fill=META, font=f_year)

    img.save(OUT, optimize=True)
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
