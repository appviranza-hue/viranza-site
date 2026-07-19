# Relatório de Desempenho

## Peso dos arquivos

| Recurso | Tamanho |
|---|---|
| CSS total (9 arquivos) | ≈27,6 KB não comprimido |
| JavaScript (`scripts/site.js`) | ≈1,7 KB não comprimido |
| HTML — home (`index.html`) | ≈13,6 KB |
| HTML — Fontê | ≈11,2 KB |
| HTML — ERP (a maior página, catálogo completo de 37 áreas) | ≈34 KB |
| HTML — Sobre / Contato / Privacidade / Termos | 7–8,5 KB cada |
| HTML — 404 | ≈2,5 KB |
| SVGs de marca usados (`assets/brand/`) | ≈84 KB no total (todas as variantes copiadas; cada página carrega apenas 2–4 delas) |

**Orçamento da missão:** JavaScript próprio < 30 KB — ✅ atingido (1,7 KB, ~5% do orçamento). CSS total < 120 KB — ✅ atingido (27,6 KB, ~23% do orçamento).

## Requisições

- A home carrega 9 arquivos CSS separados (reset, tokens, typography, brand-viranza, brand-fonte, layout, components, pages, utilities) — mantidos modulares para legibilidade e manutenção nesta v1. Como o site roda em Cloudflare Pages (HTTP/2), múltiplos arquivos pequenos são multiplexados na mesma conexão sem penalidade significativa de latência serial. **Otimização futura recomendada:** concatenar os 9 arquivos em 1 antes da publicação pública, para reduzir o número de requisições.
- Nenhuma requisição a domínios externos (sem Google Fonts, sem CDN, sem analytics, sem pixels) — confirmado por revisão de código.
- Nenhum vídeo carregado na primeira dobra.

## Fontes

Nenhuma fonte web foi carregada (`@font-face` permanece comentado em `typography.css`, pronto para ativação futura). O site usa exclusivamente a pilha de fontes do sistema operacional (`system-ui`, `-apple-system`, `Segoe UI` etc.), eliminando qualquer requisição de fonte e o risco de FOIT/FOUT nesta versão.

## Imagens

- Todos os logotipos e símbolos são SVG vetorial (leves, nítidos em qualquer resolução, sem necessidade de versões @2x/@3x).
- As imagens (`<img>`) que carregam esses SVGs têm atributos `width`/`height` explícitos, reservando espaço no layout e prevenindo Cumulative Layout Shift (CLS).
- Nenhuma imagem grande de fundo ou fotografia é carregada — a composição do hero é um SVG inline construído com `<path>`, sem peso adicional de arquivo.
- `loading="lazy"` não foi necessário nesta versão porque não há imagens abaixo da primeira dobra além de ícones SVG leves já citados; itens adicionados futuramente abaixo da dobra devem usar lazy loading, conforme a missão exige.

## JavaScript

- Um único arquivo, carregado com `defer` em todas as páginas — não bloqueia a renderização inicial.
- Sem bibliotecas de terceiros, sem framework, sem polyfills.
- Toda a funcionalidade essencial (navegação, catálogo, conteúdo) funciona com JavaScript desativado — verificado por revisão de código: menu usa `<details>`, catálogo usa `<details>`, links são `<a href>` reais.

## CSS

- Nenhuma biblioteca de animação externa.
- Uso de `clamp()` para tipografia fluida em vez de múltiplas media queries de `font-size`.
- Sombras discretas (`--shadow-sm`, `--shadow-md`), sem uso pesado de `box-shadow` em cascata.
- Uma única animação de entrada (SVG do hero), de curta duração (1,1s + 0,4s), executada uma única vez, desativada sob `prefers-reduced-motion`.

## Estimativas de Web Vitals

Não foi possível medir LCP/INP/CLS reais nesta sessão (exigiria Lighthouse ou ferramenta de campo, não instalada). Estimativa qualitativa com base no peso dos recursos e ausência de JavaScript bloqueante:

- **LCP:** provável elemento candidato é o H1 do hero (texto, não imagem) — tende a ser rápido por não depender de download de imagem grande nem de fonte web externa.
- **CLS:** baixo risco — imagens com `width`/`height` reservados, sem inserção dinâmica de conteúdo via JS antes da interação do usuário.
- **INP:** baixo risco — JavaScript mínimo (1,7 KB), sem manipulação pesada do DOM.

**Pendência:** medir com ferramenta real (Lighthouse/PageSpeed Insights) após a publicação em ambiente de staging, antes da publicação pública definitiva.
