"""Build consolidated, reader-friendly Risco & Recompensa Markdown.

Strips all OCR/edition scaffolding: per-page headers (`## PDF p. N — ...`),
the `———` page separators, the validation-notes blocks at the end of every
chapter, and the blank-page placeholders. Keeps only the redrawn SVG figures
(drops the scan-bitmap PNGs and their "Conteúdo da figura:" descriptions
when those describe a figure that has a redrawn version).
"""
from pathlib import Path
import re

ROOT = Path(__file__).parent
CHAPTERS = ROOT / "chapters"
OUT = ROOT / "Risco-e-Recompensa.md"

CHAPTER_ORDER = [
    ("00-preliminares.md",            "Preliminares",                                                    "preliminares"),
    ("01-introducao.md",              "Capítulo 1 — Introdução ao Individual Bank",                       "cap-1"),
    ("02-planejamento-produto.md",    "Capítulo 2 — Planejamento do Produto",                             "cap-2"),
    ("03-iniciacao-credito.md",       "Capítulo 3 — O Processo de Iniciação ao Crédito",                  "cap-3"),
    ("04-mala-direta.md",             "Capítulo 4 — Iniciação ao Crédito: Mala Direta",                   "cap-4"),
    ("05-scoragem.md",                "Capítulo 5 — Iniciação ao Crédito: Scoragem",                      "cap-5"),
    ("06-manutencao-contas.md",       "Capítulo 6 — Manutenção de Contas",                                "cap-6"),
    ("07-processo-cobranca.md",       "Capítulo 7 — O Processo de Cobrança",                              "cap-7"),
    ("08-gerenciamento-cobranca.md",  "Capítulo 8 — Gerenciamento da Organização de Cobrança",            "cap-8"),
    ("09-reconhecimento-perdas.md",   "Capítulo 9 — Reconhecimento de Perdas",                            "cap-9"),
    ("10-questoes-gerenciamento-risco.md", "Capítulo 10 — Questões Sobre o Gerenciamento de Risco",       "cap-10"),
    ("11-sistema-informacoes.md",     "Capítulo 11 — Sistema de Informações Gerenciais",                  "cap-11"),
    ("12-emprestimos-indiretos.md",   "Capítulo 12 — Produtos Especializados: Empréstimos Indiretos",     "cap-12"),
    ("13-financiamento-imoveis.md",   "Capítulo 13 — Produtos Especializados: Financiamento Para Imóveis","cap-13"),
    ("14-tendencias-amanha.md",       "Capítulo 14 — As Tendências do Amanhã",                            "cap-14"),
    ("15-apendice-39-passos.md",      "Apêndice — 39 Passos Para o Gerenciamento do Risco",               "apendice"),
    ("16-bio-autor.md",               "Sobre o Autor",                                                    "autor"),
]

FRONT_MATTER = """![Capa](images/cover.png)

# Risco & Recompensa
## *O Negócio de Crédito ao Consumidor*

**David B. Lawrence** — Citicorp / Individual Bank

*Edição brasileira — 1987*

---

> Tradução: Debbie McKey
> Revisão técnica, notas de rodapé e Introdução: Claudio Heitor Moreira de Alvarenga
> Revisão: Mouton Benedito da Silva
> Coordenação: Humberto Lago

> Todos os direitos reservados ao Citicorp.

---

"""


# --- Cleanup helpers --------------------------------------------------------

# Per-page headings inserted by the OCR workflow. Variants seen:
#   "## PDF p. 7 — esquerda — Página 12 do livro"
#   "## PDF p. 7 — esquerda — Página de Créditos *(verso da capa)*"
#   "## PDF p. 7 — esquerda — *(página em branco — verso)*"
#   "## PDF p. 55 [duplicata PDF 76] — esquerda — Página 138 do livro"
#   "## PDF p. 55 \[duplicata PDF 76\] — esquerda — ..."  (escaped brackets)
#   "## PDF p. 59 (rotacionado 180°) — esquerda — ..."
RE_PAGE_HEADER = re.compile(
    r"^##\s+PDF\s+p\.\s*\d+(?:\s*[\[\(\\][^—\n]*)?\s+—\s+(?:esquerda|direita)\s+—\s+.*\n+",
    re.M,
)

# `———` page separators (3 em-dashes), with optional trailing whitespace.
RE_PAGE_SEPARATOR = re.compile(r"^\s*———+\s*$\n?", re.M)

# Working notes occasionally placed near a chapter intro (e.g. "Transcrição
# literal do scan (PDF p. 7 a 11)..."). Drop blockquote lines that mention
# "PDF p." since they're meta about the OCR.
RE_OCR_INTRO_QUOTE = re.compile(r"^>\s*Transcrição literal do scan[^\n]*\n+", re.M)

# Trailing "Notas para validação" blockquote — they begin with `> ## Notas...`
# (or sometimes `> **Notas para validação:**`) and run to end of file.
RE_VALIDATION_BLOCK = re.compile(
    r"\n+>\s*##\s*Notas para validação[\s\S]*$|"
    r"\n+>\s*\*\*Notas para validação:?\*\*[\s\S]*$",
    re.M,
)

# Blank-page placeholders mid-text, e.g. "*(página em branco — verso)*".
RE_BLANK_PAGE = re.compile(r"^\s*\*\(página em branco[^)]*\)\*\s*$\n?", re.M)

# Match an image line referring to a scan PNG followed (after blank lines and
# an optional "*Recriação:*" label) by an image line referring to the redrawn
# SVG: keep only the SVG and reuse the descriptive caption from the scan PNG.
RE_SCAN_BEFORE_SVG = re.compile(
    r"!\[(?P<scan_caption>[^\]]*)\]\(\.\./images/(?!redrawn/)[^)]+\.(?:png|jpe?g)\)"
    r"(?:\s*\n)+"
    r"(?:\s*\*Recriação:?\*\s*\n(?:\s*\n)+)?"
    r"!\[(?P<svg_caption>[^\]]*)\]\(\.\./images/redrawn/(?P<svg_file>[^)]+)\)",
    re.M,
)

# Stand-alone scan PNG image (no redrawn SVG follows, e.g. anúncio).
# We only drop these if they're inside the *redrawn* set — otherwise keep them.
HAS_REDRAWN_VARIANT = {
    "fig_1_1", "fig_1_2",
    "fig_2_1", "fig_2_2", "fig_2_3",
    "fig_3_1", "fig_3_2", "fig_3_3", "fig_3_5",
    "fig_4_1",
    "fig_5_1", "fig_5_2", "fig_5_3",
    "fig_6_1", "fig_6_2", "fig_6_3", "fig_6_4",
    "fig_7_1", "fig_7_2", "fig_7_3", "fig_7_4", "fig_7_anuncio",
    "fig_8_1", "fig_8_2", "fig_8_3", "fig_8_4", "fig_8_5",
    "fig_11_1", "fig_11_2",
    "fig_14_1",
}

RE_ANY_IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")

# "Conteúdo da figura:" descriptive blocks — keep them (useful for accessibility),
# but compress consecutive blank lines that result from removing scan images.
RE_MULTI_BLANK_LINES = re.compile(r"\n{3,}")


def clean_caption(caption: str) -> str:
    """Drop trailing '(recriação)' marker from a caption."""
    return re.sub(r"\s*\(recriação\)\s*$", "", caption).strip()


def collapse_scan_then_svg(text: str) -> str:
    """For pairs `<scan PNG>\\n\\n<redrawn SVG>` keep only the SVG.

    The descriptive caption of the scan PNG (e.g. "Figura 3.1 — Fluxo Típico
    de Proposta de Crédito (não pré-analisada)") is preserved on the SVG; the
    "(recriação)" placeholder caption from the SVG line is discarded.
    """
    def repl(m: re.Match) -> str:
        return f'![{m.group("scan_caption")}](../images/redrawn/{m.group("svg_file")})'
    return RE_SCAN_BEFORE_SVG.sub(repl, text)


def drop_orphan_scan_images(text: str) -> str:
    """Drop scan PNG images whose figure has a redrawn variant, plus the
    `cover_final.png` colophon scan (we now have a clean tipographic cover)."""
    def repl(m: re.Match) -> str:
        path = m.group(2)
        if path.startswith("../images/") and not path.startswith("../images/redrawn/"):
            stem = Path(path).stem
            if stem == "cover_final":
                return ""  # the colophon scan is replaced by the new cover.png
            base = re.match(r"(fig_\d+_[a-z0-9]+|fig_\d+_anuncio)", stem)
            key = base.group(1) if base else stem
            key = re.sub(r"_alivio_divida$", "", key)
            if key in HAS_REDRAWN_VARIANT:
                return ""
        return m.group(0)
    return RE_ANY_IMAGE.sub(repl, text)


def cleanup_chapter(body: str) -> str:
    body = re.sub(r"^#\s+.*\n+", "", body, count=1)        # drop file H1
    body = RE_VALIDATION_BLOCK.sub("", body)
    body = RE_OCR_INTRO_QUOTE.sub("", body)
    body = RE_PAGE_HEADER.sub("", body)
    body = RE_BLANK_PAGE.sub("", body)
    body = collapse_scan_then_svg(body)
    body = drop_orphan_scan_images(body)
    # Drop any leftover "*Recriação:*" labels (outside or inside blockquotes)
    # and "(recriação)" caption suffixes.
    body = re.sub(r"^\s*>?\s*\*Recriação:?\*\s*$\n?", "", body, flags=re.M)
    body = re.sub(r"!\[([^\]]*?)\s*\(recriação\)([^\]]*)\]", r"![\1\2]", body)
    body = RE_PAGE_SEPARATOR.sub("", body)
    body = RE_MULTI_BLANK_LINES.sub("\n\n", body)
    return body.strip() + "\n"


def normalize_paths(text: str) -> str:
    return text.replace("](../images/", "](images/")


def build_toc() -> str:
    lines = ["## Sumário", ""]
    for fname, title, anchor in CHAPTER_ORDER:
        lines.append(f"- [{title}](#{anchor})")
    lines.append("")
    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parts = [FRONT_MATTER, build_toc()]
    for fname, title, anchor in CHAPTER_ORDER:
        body = (CHAPTERS / fname).read_text(encoding="utf-8")
        body = cleanup_chapter(body)
        body = normalize_paths(body)
        parts.append("\n\n")
        parts.append(f'<a id="{anchor}"></a>\n\n# {title}\n\n')
        parts.append(body.rstrip())
        parts.append("\n\n---\n")
    OUT.write_text("".join(parts), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
