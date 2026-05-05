"""Extract a clean cover image from page 105 of the original PDF (right half)."""
from pathlib import Path
import fitz

ROOT = Path(__file__).parent
PDF = ROOT / "Risco e Recompensa_convertido-compactado.pdf"
OUT = ROOT / "images" / "cover.png"

doc = fitz.open(str(PDF))
page = doc[104]  # 0-indexed: PDF page 105
rect = page.rect
# Right half of the spread = the actual cover-page composition
clip = fitz.Rect(rect.width / 2, 0, rect.width, rect.height)
zoom = 600 / 72  # high-res
mat = fitz.Matrix(zoom, zoom)
pix = page.get_pixmap(matrix=mat, alpha=False, clip=clip)
pix.save(str(OUT))
print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes, {pix.width}x{pix.height} px)")
