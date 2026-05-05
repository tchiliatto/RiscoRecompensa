"""Build HTML, EPUB and PDF from the consolidated Risco & Recompensa Markdown.

PDF is rendered via Chrome (headless) so SVG figures are preserved at vector
fidelity. HTML is a standalone single-file with embedded CSS. EPUB is built
with ebooklib, with the cover and SVG figures embedded.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import markdown
from ebooklib import epub

ROOT = Path(__file__).parent
MD_FILE = ROOT / "Risco-e-Recompensa.md"
HTML_FILE = ROOT / "Risco-e-Recompensa.html"
EPUB_FILE = ROOT / "Risco-e-Recompensa.epub"
PDF_FILE = ROOT / "Risco-e-Recompensa.pdf"

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

CSS = """
@page { size: A4; margin: 22mm 20mm 22mm 20mm; }
body {
  font-family: "Georgia", "Times New Roman", serif;
  font-size: 11pt; line-height: 1.55; color: #1a1a1a;
  max-width: 780px; margin: 2em auto; padding: 0 1em; background: #fff;
}
h1 {
  font-size: 1.9em; margin-top: 1.6em;
  border-bottom: 2px solid #444; padding-bottom: 0.2em;
  page-break-before: always;
}
h1:first-of-type { page-break-before: avoid; }
h2 { font-size: 1.45em; margin-top: 1.4em; color: #2a2a2a; }
h3 { font-size: 1.2em; margin-top: 1.2em; color: #2a2a2a; }
h4 { font-size: 1.05em; }
p { text-align: justify; margin: 0.6em 0; }
img { max-width: 100%; height: auto; display: block; margin: 1em auto; }
blockquote {
  border-left: 3px solid #888; margin: 1em 0; padding: 0.4em 1em;
  background: #f5f5f5; color: #333; font-size: 0.95em;
}
hr { border: none; border-top: 1px solid #bbb; margin: 2em 0; }
table { border-collapse: collapse; margin: 1em auto; font-size: 0.95em; }
th, td { border: 1px solid #888; padding: 0.4em 0.7em; vertical-align: top; }
th { background: #eee; }
em { font-style: italic; }
strong { font-weight: bold; }
code {
  background: #f0f0f0; padding: 0 0.2em; border-radius: 2px;
  font-family: "Consolas", monospace; font-size: 0.95em;
}
.cover { text-align: center; page-break-after: always; }
.cover img { max-height: 95vh; width: auto; }
"""


def md_to_html_body(md_text: str) -> str:
    return markdown.markdown(
        md_text,
        extensions=["extra", "sane_lists", "toc", "smarty"],
        output_format="html5",
    )


# --- HTML -------------------------------------------------------------------

def write_html(html_body: str) -> None:
    full = (
        "<!DOCTYPE html>\n"
        '<html lang="pt-BR">\n<head>\n'
        '  <meta charset="utf-8">\n'
        "  <title>Risco &amp; Recompensa — O Negócio de Crédito ao Consumidor</title>\n"
        f"  <style>{CSS}</style>\n</head>\n<body>\n"
        f"{html_body}\n</body>\n</html>\n"
    )
    HTML_FILE.write_text(full, encoding="utf-8")
    print(f"  HTML  -> {HTML_FILE.name} ({HTML_FILE.stat().st_size:,} bytes)")


# --- EPUB -------------------------------------------------------------------

def split_chapters(html_body: str) -> list[tuple[str, str, str]]:
    # The Markdown TOC extension adds id="..." to the <h1>, so accept attributes there.
    pattern = re.compile(
        r'<p>\s*<a id="(?P<anchor>[^"]+)"></a>\s*</p>\s*'
        r'<h1[^>]*>(?P<title>.*?)</h1>',
        re.S,
    )
    matches = list(pattern.finditer(html_body))
    chapters: list[tuple[str, str, str]] = []
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(html_body)
        anchor = m.group("anchor")
        title = re.sub(r"<[^>]+>", "", m.group("title")).strip()
        chapters.append((anchor, title, html_body[start:end]))
    front = html_body[: matches[0].start()] if matches else ""
    if front:
        chapters.insert(0, ("front", "Folha de Rosto", front))
    return chapters


def build_epub(html_body: str) -> None:
    book = epub.EpubBook()
    book.set_identifier("risco-recompensa-1987-pt-br")
    book.set_title("Risco & Recompensa — O Negócio de Crédito ao Consumidor")
    book.set_language("pt-BR")
    book.add_author("David B. Lawrence")
    book.add_metadata("DC", "publisher", "Citicorp / Individual Bank (edição brasileira)")
    book.add_metadata("DC", "date", "1987")
    book.add_metadata(
        "DC", "description",
        "Transcrição fiel em Markdown da edição brasileira de 1987 "
        "(traduzida por Debbie McKey; revisão técnica de Claudio Heitor "
        "Moreira de Alvarenga).",
    )

    css_item = epub.EpubItem(
        uid="style", file_name="style/main.css",
        media_type="text/css", content=CSS.encode("utf-8"),
    )
    book.add_item(css_item)

    cover_path = ROOT / "images" / "cover.png"
    if cover_path.exists():
        book.set_cover("cover.png", cover_path.read_bytes())

    chapters = split_chapters(html_body)
    epub_chapters = []
    referenced_images: set[str] = set()
    img_pattern = re.compile(r'<img[^>]+src="([^"]+)"')

    for anchor, title, body_html in chapters:
        for src in img_pattern.findall(body_html):
            referenced_images.add(src)
        ch = epub.EpubHtml(
            title=title,
            file_name=f"{anchor}.xhtml",
            lang="pt-BR",
            content=(
                f'<?xml version="1.0" encoding="utf-8"?>\n'
                f'<html xmlns="http://www.w3.org/1999/xhtml" lang="pt-BR">\n'
                f'<head><title>{title}</title>'
                f'<link rel="stylesheet" type="text/css" href="style/main.css"/>'
                f'</head><body>{body_html}</body></html>'
            ).encode("utf-8"),
        )
        ch.add_item(css_item)
        book.add_item(ch)
        epub_chapters.append(ch)

    for src in sorted(referenced_images):
        path = ROOT / src
        if not path.exists():
            print(f"  ! missing image (skipped in EPUB): {src}")
            continue
        ext = path.suffix.lower()
        media = {
            ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".svg": "image/svg+xml", ".gif": "image/gif",
        }.get(ext, "application/octet-stream")
        book.add_item(epub.EpubItem(
            uid=f"img-{path.stem}", file_name=src,
            media_type=media, content=path.read_bytes(),
        ))

    book.toc = tuple(epub_chapters)
    book.spine = ["nav"] + epub_chapters
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    epub.write_epub(str(EPUB_FILE), book)
    print(f"  EPUB  -> {EPUB_FILE.name} ({EPUB_FILE.stat().st_size:,} bytes)")


# --- PDF (Chrome headless) --------------------------------------------------

def find_chrome() -> Path:
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return Path(c)
    raise RuntimeError("Chrome / Edge not found in standard locations")


def build_pdf() -> None:
    chrome = find_chrome()
    # Chrome --print-to-pdf reads the HTML file; URL must be a file:// path.
    abs_html = HTML_FILE.resolve()
    abs_pdf = PDF_FILE.resolve()
    # Use a temporary user-data-dir to avoid touching the user's profile.
    with tempfile.TemporaryDirectory(prefix="riscobook_chrome_") as tmpdir:
        cmd = [
            str(chrome),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={tmpdir}",
            f"--print-to-pdf={abs_pdf}",
            "--no-pdf-header-footer",
            "--virtual-time-budget=10000",
            f"file:///{abs_html.as_posix()}",
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if result.returncode != 0:
        print("  PDF   -> FAILED (Chrome stderr below)")
        print(result.stderr[-500:])
        return
    if PDF_FILE.exists():
        print(f"  PDF   -> {PDF_FILE.name} ({PDF_FILE.stat().st_size:,} bytes)  [Chrome headless, SVG preserved]")
    else:
        print("  PDF   -> FAILED (no output file)")


# ---------------------------------------------------------------------------

def main() -> None:
    import sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    print(f"Reading {MD_FILE.name}")
    md_text = MD_FILE.read_text(encoding="utf-8")
    print(f"  {len(md_text):,} chars, {md_text.count(chr(10)):,} lines")

    print("Converting Markdown -> HTML body")
    html_body = md_to_html_body(md_text)
    print(f"  {len(html_body):,} chars of HTML")

    write_html(html_body)
    build_epub(html_body)
    build_pdf()


if __name__ == "__main__":
    main()
