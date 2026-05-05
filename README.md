# Risco & Recompensa — Ebook em Markdown

Conversão fiel do livro escaneado *Risco & Recompensa — O Negócio de Crédito ao Consumidor* (David B. Lawrence / Citicorp / Individual Bank, edição brasileira de 1987) para Markdown.

> **Landing page:** [`index.html`](index.html) — capa, downloads dos 4 formatos e sumário linkado. É a página servida na raiz do site.

> **Versão final do livro — 4 formatos:**
>
> | Formato | Arquivo | Tamanho |
> |---|---|---|
> | Markdown | [Risco-e-Recompensa.md](Risco-e-Recompensa.md) | ~448 KB |
> | HTML | [Risco-e-Recompensa.html](Risco-e-Recompensa.html) | ~489 KB |
> | EPUB | [Risco-e-Recompensa.epub](Risco-e-Recompensa.epub) | ~397 KB |
> | PDF | [Risco-e-Recompensa.pdf](Risco-e-Recompensa.pdf) | ~3.9 MB |
>
> Versão de leitura: capa tipográfica nova, sumário linkado, 17 capítulos, **só as figuras vetoriais recriadas** (`images/redrawn/*.svg`) — sem marcas de edição/OCR (cabeçalhos `## PDF p. N — lado — Página X`, separadores `———`, blocos "Notas para validação" e placeholders de página em branco foram removidos).
>
> Pipeline de geração:
> - `python build_cover.py` — gera a capa tipográfica `images/cover.png`.
> - `python build_book.py` — consolida `chapters/*.md` no Markdown final, removendo todas as marcas de OCR e mantendo só as SVGs.
> - `python build_outputs.py` — converte o Markdown em HTML (single-file com CSS embutido), EPUB (com capa + capítulos navegáveis + SVGs embutidas) e PDF (via Chrome headless, preservando SVG vetorial).
>
> A versão "de trabalho" (com todos os marcadores OCR para validação) continua em `chapters/*.md`.

- **Original:** `Risco e Recompensa_convertido-compactado.pdf` (105 páginas escaneadas, sem OCR; cada página do PDF contém 2 páginas do livro lado a lado).
- **Páginas extraídas:** `pages/page_001.png` … `pages/page_105.png` (300 DPI). Versão reduzida ≤1900px em `pages_small/` (necessária para chamadas multimodais devido ao limite de 2000px da API).
- **Figuras recortadas:** `images/` (PNG do scan original) + `images/redrawn/` (recriações vetoriais SVG das figuras, lado a lado com os recortes).
- **Capítulos:** `chapters/`.
- **Prompt para conversão:** [CONVERT_CHAPTER.md](CONVERT_CHAPTER.md).

## Convenção de transcrição

- Texto literal do scan, ortografia e pontuação preservadas.
- `[?]` = leitura incerta.
- `[ilegível]` = não foi possível ler.
- `———` separa páginas do livro.
- `## PDF p. N — lado — Página X` cabeçalho de cada página.

## Status

- [x] PDF extraído em 300 DPI
- [x] Estrutura criada
- [x] PDF p. 1–6 (preliminares: créditos, Introdução à Edição Brasileira, Prefácio, Agradecimentos, Índice completo book p. 9–11) — OCR refeito
- [x] PDF p. 7–11 (Capítulo 1 — Introdução, book p. 13–20) — OCR refeito, com Figs. 1.1 e 1.2 + recriações SVG
- [x] PDF p. 11–19 (Capítulo 2 — Planejamento do Produto, book p. 21–36) — OCR refeito, com Figs. 2.1, 2.2 e 2.3 + recriações SVG
- [x] PDF p. 51–105 — **MAPEAMENTO + TRANSCRIÇÃO concluídos** (ver [MAPPING.md](MAPPING.md) e capítulos abaixo).
- [x] Cap 6 (final, book p. 100-107) — PDF 51-52 + 60-61
- [x] Cap 7 (book p. 109-127, gap 118-119) — PDF 62-70
- [x] Cap 8 (book p. 129-143) — PDF 53-55, 71-78
- [x] Cap 9 (book p. 145-148) — PDF 56, 79-81L
- [x] Cap 10 (book p. 149-155) — PDF 81R-84
- [x] Cap 11 (book p. 158-163, gap 156-157) — PDF 85-87
- [x] Cap 12 (book p. 165-179, gap 164) — PDF 58, 88-95
- [x] Cap 13 (book p. 180-188) — PDF 96-100L
- [x] Cap 14 (book p. 189-192) — PDF 100R-102L
- [x] Apêndice 39 Passos (book p. 193-196) — PDF 102R-104L
- [x] Bio do autor (book p. 197-198) — PDF 104R + PDF 59 rotacionado
- [x] Colofão — PDF 105

## Sumário (do livro original)

> *Reproduzido literalmente do índice do livro (PDF p. 5 direita, Página 9). Páginas a partir do Cap. 5 ainda a transcrever.*

| Capítulo | Página | Tema |
|---|---|---|
| 1 | 13 | Introdução ao Individual Bank |
| 2 | 21 | Planejamento do Produto |
| 3 | 37 | O Processo de Iniciação ao Crédito |
| 4 | 39 [?] | Iniciação ao Crédito — Mala Direta |
| … | … | *(restante do índice em PDF p. 6+)* |

## Sumário completo (do livro original)

| Capítulo | Página | Tema |
|---|---|---|
| 1 | 13 | Introdução ao Individual Bank |
| 2 | 21 | Planejamento do Produto |
| 3 | 37 | O Processo de Iniciação ao Crédito |
| 4 | 39 [?] | Iniciação ao Crédito — Mala Direta |
| 5 | 73 [?] | Iniciação ao Crédito — Scoragem (Credit Scoring / Application Scoring) |
| 6 | (a confirmar) | Manutenção de Contas |
| 7 | 109 | O Processo de Cobrança |
| 8 | (a confirmar) | Gerenciamento de uma Organização de Cobrança |
| 9 | 145 | Reconhecimento de Perdas |
| 10 | 149 | Questões Sobre o Gerenciamento de Risco |
| 11 | 157 | Sistema de Informações Gerenciais |
| 12 | 165 | Produtos Especializados — Empréstimos Indiretos |
| 13 | 181 | Produtos Especializados: Financiamento Para Imóveis (Hipotecas) |
| 14 | 189 | As Tendências do Amanhã |
| Apêndice | 193 | **39 Passos** para o Gerenciamento do Risco (sumário do livro fala em 59, mas o título da página é 39) |

## Capítulos transcritos

- [00 — Preliminares](chapters/00-preliminares.md) — créditos, Introdução à Edição Brasileira, Prefácio, Agradecimentos e Índice completo (book p. 9–11). OCR refeito em transcrição estritamente literal (`[?]` para incertezas, sem inferências).
- [01 — Introdução](chapters/01-introducao.md) — Capítulo 1, com Figuras 1.1 e 1.2 (recortes do scan + recriações SVG em `images/redrawn/`). OCR refeito.
- [02 — Planejamento do Produto](chapters/02-planejamento-produto.md) — Capítulo 2, com Figuras 2.1, 2.2 e 2.3 (recortes do scan + recriações SVG). OCR refeito.
- [03 — Iniciação ao Crédito](chapters/03-iniciacao-credito.md) — Capítulo 3.
- [04 — Mala Direta](chapters/04-mala-direta.md) — Capítulo 4.
- [05 — Scoragem](chapters/05-scoragem.md) — Capítulo 5.
- [06 — Manutenção de Contas](chapters/06-manutencao-contas.md) — Capítulo 6 completo até book p. 107 (book p. 108 ausente do scan).
- [07 — O Processo de Cobrança](chapters/07-processo-cobranca.md) — Capítulo 7 transcrito a partir de PDF 62-70 (book p. 109-117 e 120-127), com Figuras 7.1, 7.2, 7.3, 7.4 e o anúncio "Alívio de Dívida". Book p. 118-119 ausentes do scan.
- [08 — Gerenciamento da Organização de Cobrança](chapters/08-gerenciamento-cobranca.md) — Capítulo 8 (book p. 129-143), com Figuras 8.1 a 8.5.
- [09 — Reconhecimento de Perdas](chapters/09-reconhecimento-perdas.md) — Capítulo 9 (book p. 145-148).
- [10 — Questões Sobre o Gerenciamento de Risco](chapters/10-questoes-gerenciamento-risco.md) — Capítulo 10 (book p. 149-155).
- [11 — Sistema de Informações Gerenciais](chapters/11-sistema-informacoes.md) — Capítulo 11 (book p. 158-163), com Figuras 11.1 e 11.2. Book p. 156-157 ausentes do scan.
- [12 — Empréstimos Indiretos](chapters/12-emprestimos-indiretos.md) — Capítulo 12 (book p. 165-179). Book p. 164 ausente do scan.
- [13 — Financiamento Para Imóveis (Hipotecas)](chapters/13-financiamento-imoveis.md) — Capítulo 13 (book p. 180-188).
- [14 — As Tendências do Amanhã](chapters/14-tendencias-amanha.md) — Capítulo 14 (book p. 189-192), com Figura 14.1.
- [Apêndice — 39 Passos Para o Gerenciamento do Risco](chapters/15-apendice-39-passos.md) — book p. 193-197 (parte).
- [Sobre o Autor](chapters/16-bio-autor.md) — bio reconstruída de PDF 104 + PDF 59 rotacionado (book p. 197-198), com colofão (PDF 105).

## Mapeamento PDF 51-105

PDFs estão fora de ordem nessa faixa. Antes de fazer OCR de qualquer página acima de PDF 51, consultar [MAPPING.md](MAPPING.md) para a tabela completa PDF→livro, duplicatas e ordem de OCR por capítulo.

## Lacunas reais no scan de origem (após mapeamento)

| Trecho | Páginas do livro ausentes | Conteúdo |
|---|---|---|
| Cap 6 fim | 108 | Última página entre o *Resumo* do Cap 6 (107) e a abertura do Cap 7 (109) |
| Cap 7 | 118 – 119 | Final de *Persuasão (nº 5)* + *Instrumentos para negociações* + início de *Acompanhamento* |
| Cap 11 abertura | 156 – 157 | Final Cap 10 + abertura Cap 11 (*Sistema de Informações Gerenciais*) |
| Cap 11/12 transição | 164 | 1 página entre fim do Cap 11 e abertura do Cap 12 |

PDF 59 está rotacionada 180° e contém book p. 198 (continuação da bio do autor). Versão rotacionada salva em `pages/page_059_rot.png` e `pages_small/page_059_rot.png`.

## Como publicar (GitHub Pages)

O repositório já está pronto para servir como site estático no GitHub Pages.

1. **Criar o repositório remoto** (uma única vez). Da raiz do projeto:
   ```bash
   gh repo create RiscoRecompensa --public --source=. --remote=origin --push
   ```
   Para repo privado, troque `--public` por `--private`. Se preferir clicar, crie em github.com/new e depois:
   ```bash
   git remote add origin git@github.com:SEU_USUARIO/RiscoRecompensa.git
   git push -u origin main
   ```

2. **Habilitar Pages**: em **Settings → Pages**, escolher **Source: Deploy from a branch**, branch `main`, pasta `/ (root)`. Em ~1 minuto o site estará em `https://SEU_USUARIO.github.io/RiscoRecompensa/`.

3. **Atualizações** futuras: edite os capítulos em `chapters/`, rode `python build_book.py && python build_outputs.py` para regerar os 4 arquivos finais, depois `git commit -am "..." && git push`.

### Domínio personalizado (opcional)

- Crie um arquivo `CNAME` na raiz com seu domínio (ex.: `risco-e-recompensa.exemplo.com`).
- No DNS aponte um registro `CNAME` para `SEU_USUARIO.github.io`.

### Alternativa: Cloudflare Pages

Se preferir não usar GitHub Pages, conecte o mesmo repo em [pages.cloudflare.com](https://pages.cloudflare.com): build command vazio, output directory `/`. Resultado igual, com CDN global e analytics gratuitos.

### Considerações de direitos

O livro original carrega "Todos os direitos reservados ao Citicorp" (1987). Considere:
- **Repo privado** se você é o único interessado (Pages em repo privado requer plano pago do GitHub).
- **Repo público com finalidade de preservação histórica/estudo** — é o que `index.html` declara no rodapé. Inclua um e-mail de contato para takedown.
- **Limitar acesso** com Cloudflare Access (gratuito até 50 usuários) se for compartilhar internamente.

## Original em inglês (referência, não usado para preencher lacunas)

- *Risk and Reward — the Craft of Consumer Lending*, David B. Lawrence, Citicorp, 1984 — original desta edição brasileira.
- *Handbook of Consumer Lending*, David B. Lawrence, Prentice Hall, 1992 — revisão posterior.
- *Managing a Consumer Lending Business*, David Lawrence & Arlene Solomon, 2002 / 2013 — sucessor.
