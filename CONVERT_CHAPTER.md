# Prompt — Conversão página a página (Risco & Recompensa)

> Use este prompt como instrução ao Claude para processar um lote de páginas. Substitua `{INICIO}` e `{FIM}` pelo intervalo desejado (ex.: 6–15).

---

## Instrução

Você está convertendo o livro escaneado **"Risco & Recompensa"** (Citicorp / David B. Lawrence) para um ebook em Markdown. O PDF original está em `Risco e Recompensa_convertido-compactado.pdf` (105 páginas, totalmente escaneado, sem OCR). As páginas já foram extraídas em 300 DPI para `pages/page_001.png` … `pages/page_105.png`.

**IMPORTANTE: cada página do PDF contém DUAS páginas do livro lado a lado** (verso à esquerda, recto à direita). Trate-as como páginas distintas.

### Sua tarefa para este lote

Processar páginas **PDF {INICIO} a {FIM}**.

1. **Leia cada PNG** com a ferramenta Read (`pages/page_NNN.png`).
2. **Transcreva LITERALMENTE** o texto de cada página do livro, preservando ortografia, pontuação, acentuação e capitalização originais.
3. **NUNCA invente, complete, "corrija" ou parafraseie**. Se um trecho está duvidoso, marque com `[?]` logo após a palavra. Se está ilegível, escreva `[ilegível]`. Se a página está em branco, escreva `*(página em branco — verso)*`.
4. **Identifique gráficos, tabelas e figuras** (qualquer elemento visual não-textual). Para cada um:
   - Recorte da página original como PNG e salve em `images/fig_<pagina>_<seq>.png` usando o script auxiliar (ver "Recorte de figuras" abaixo).
   - No markdown, insira `![Figura — <descrição curta literal do título/legenda>](../images/fig_<pagina>_<seq>.png)` no ponto exato em que aparece no fluxo de leitura.
   - Transcreva LITERALMENTE a legenda da figura logo abaixo (sem inventar). Se a figura tem texto interno (rótulos, números), transcreva-os em uma lista após a imagem como "**Conteúdo da figura:**".
5. **Formatação Markdown**:
   - Títulos do livro → `#`, `##`, `###` conforme hierarquia visível (caixa-alta grande = `#`, itálico decorativo = `##`).
   - Itálico do original → `*itálico*`. Negrito → `**negrito**`.
   - Listas com marcadores → `-`. Listas numeradas → `1.`, `2.`, …
   - Notas de rodapé → preservar como bloco `> **Nota (C.A.):** …` ou `> **Nota:** …` conforme convenção do livro (introdução).
   - Use `———` (3 em-dashes) para separar páginas do livro dentro do mesmo arquivo.
6. **Cabeçalho de cada página** no Markdown:
   ```
   ## PDF p. {N} — esquerda — Página {X} do livro
   ```
   ou
   ```
   ## PDF p. {N} — direita — Página {Y} do livro
   ```
   O número da página do livro está no rodapé da própria página — transcreva exatamente esse número.
7. **Salve a saída** em `chapters/<NN>-<slug>.md`. Se o lote pertence a um capítulo nomeado, use o slug do capítulo (ex.: `01-introducao.md`, `02-planejamento-produto.md`). Se atravessa capítulos, divida em arquivos separados, um por capítulo.
8. **Ao final do arquivo**, adicione bloco `> **Notas para validação:**` listando:
   - Trechos marcados com `[?]` que merecem conferência.
   - Decisões tomadas (ex.: "tabela X foi recortada como imagem porque não foi possível reconstruir em Markdown").
   - Figuras extraídas com referência ao PNG.

### Recorte de figuras (script auxiliar)

Quando identificar uma figura, gráfico ou tabela complexa, use Python + PyMuPDF para recortar:

```python
import fitz
doc = fitz.open('Risco e Recompensa_convertido-compactado.pdf')
page = doc[N-1]  # página PDF (0-indexed)
zoom = 300/72
mat = fitz.Matrix(zoom, zoom)
# Coordenadas em pontos PDF (não em pixels). Inspecione visualmente.
clip = fitz.Rect(x0, y0, x1, y1)
pix = page.get_pixmap(matrix=mat, alpha=False, clip=clip)
pix.save(f'images/fig_{N:03d}_{seq}.png')
```

Para descobrir coordenadas, você pode:
- Abrir o PNG já extraído em `pages/page_NNN.png` (300 DPI, então 1 pt PDF ≈ 4.166 px PNG).
- Identificar pixel bounds da figura no PNG e dividir por 4.166 para obter pontos PDF.

### Regras invioláveis

- **Não inventar nada.** Na dúvida, marcar `[?]` ou `[ilegível]`.
- **Não traduzir, não modernizar, não corrigir erros do original.** Se o livro escreve "lentares" ou "freqüenta" com trema, mantenha.
- **Não resumir.** Cópia integral.
- **Não incluir comentários seus** dentro do texto transcrito. Comentários só vão no bloco final "Notas para validação".
- **Atualize `README.md`** ao concluir um capítulo, adicionando a entrada no índice.

### Estrutura final do projeto

```
RiscoRecompensa/
├── Risco e Recompensa_convertido-compactado.pdf   (original)
├── README.md                                       (índice + sumário)
├── CONVERT_CHAPTER.md                              (este prompt)
├── pages/                                          (PNGs 300 DPI das 105 páginas do PDF)
├── images/                                         (figuras recortadas)
└── chapters/
    ├── 00-preliminares.md   (PDF 1–5: créditos, intro tradutor, prefácio, agradecimentos, índice)
    ├── 01-introducao.md     (Cap. 1, p. 13)
    ├── 02-planejamento-produto.md  (Cap. 2, p. 21)
    └── …
```

---

## Como o usuário aciona

```
Processe PDF {INICIO}-{FIM} seguindo CONVERT_CHAPTER.md
```

Ex.: `Processe PDF 6-15 seguindo CONVERT_CHAPTER.md`
