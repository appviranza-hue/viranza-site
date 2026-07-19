# Relatório de Acessibilidade

Referência de implementação: WCAG 2.2 nível AA.

## Estrutura semântica

| Item | Status |
|---|---|
| `lang="pt-BR"` em todas as páginas | ✅ Confirmado por grep em 8/8 páginas |
| Exatamente 1 `<h1>` por página | ✅ Confirmado por grep em 8/8 páginas |
| Landmarks (`header`, `nav`, `main`, `footer`) | ✅ Presentes em todas as páginas |
| Skip link ("Pular para o conteúdo principal") | ✅ Primeiro elemento focável de cada página, aponta para `#main` |
| Hierarquia de headings | ✅ H1 único por página, H2 por seção, H3/H4 dentro de cards — sem saltos de nível observados |

## Navegação e teclado

- Menu principal e submenu "Produtos" implementados com `<details>/<summary>` nativos — funcionam com Tab/Enter/Espaço sem nenhum JavaScript.
- `scripts/site.js` adiciona apenas: fechar o menu com Escape (devolvendo foco ao botão que o abriu) e fechar ao clicar fora — aprimoramento, não requisito.
- Catálogo funcional do ERP (10 grupos) também usa `<details>/<summary>` nativo, conforme exigido pela missão em vez de acordeões customizados via JS.
- `:focus-visible` definido globalmente com contorno de 3px em `--viranza-movement-blue` (ou `--fonte-indigo-dark-mode` dentro do território Fontê), com `outline-offset` para não colar no texto.

## Textos alternativos e elementos decorativos

- Todas as tags `<img>` do site têm atributo `alt` (confirmado por grep — nenhuma imagem sem `alt`).
- Símbolos puramente decorativos ao lado de wordmarks completos usam `alt=""` (ex.: símbolo Viranza ao lado do wordmark) — o nome já está escrito por extenso ao lado.
- Gráfico decorativo do hero (`.flow-graphic` SVG inline) tem `aria-hidden="true"` e `role="presentation"`.
- Wordmark do Fontê usa `alt="Fontê"` quando é o nome visível da marca, conforme a própria documentação de marca do produto (`docs/IMPLEMENTACAO.md` do pacote Fontê).

## Contraste de cor — problema real encontrado e corrigido

Durante a revisão, foi identificado que o rótulo "eyebrow" (ex.: "Viranza Tecnologia" acima do H1) usava `--color-accent` (`#F5A623`, Âmbar Resultado) como cor de texto sobre fundo branco. Cálculo de contraste (fórmula WCAG): **≈2,05:1 — reprovado** (mínimo exigido: 4,5:1 para texto normal). Esta é exatamente a situação que a própria missão alertou para evitar ("nunca como texto pequeno sobre branco").

**Correção aplicada:** criada a classe `.eyebrow-accent`, usando `--color-accent-text` (`#A65F00`, Âmbar Texto — cor documentada no pacote da Viranza especificamente para "rótulos ou destaques pontuais"). Novo contraste calculado: **≈5,0:1 — aprovado** para texto normal em AA. Aplicado nas 3 ocorrências (`index.html`, `sobre/index.html`, `404.html`).

Outras combinações de cor verificadas por cálculo (fórmula de luminância relativa WCAG):

| Combinação | Contraste aproximado | Resultado |
|---|---|---|
| Texto principal (`#0B1E3A`) sobre branco | >15:1 | ✅ AAA |
| Links (`#1E56D6`) sobre branco | ≈6,0:1 | ✅ AA |
| Botão primário: texto branco sobre `#1E56D6` | ≈6,0:1 | ✅ AA |
| Âmbar Texto (`#A65F00`) sobre branco | ≈5,0:1 | ✅ AA |
| Índigo Fontê (`#384FD1`) sobre branco | ≈6,2:1 | ✅ AA |
| Índigo claro Fontê (`#8B97FF`) sobre superfície escura Fontê (`#0E1219`) | ≈6,7:1 | ✅ AA |
| Rodapé: texto 72% branco sobre `#0B1E3A` | ≈8,6:1 | ✅ AAA |
| Âmbar Resultado (`#F5A623`) como ponto decorativo pequeno (8px, não-texto) | N/A | ✅ Uso correto — só como indicador visual, nunca como texto |

## Redução de movimento

- `prefers-reduced-motion: reduce` respeitado em dois níveis: regra global em `reset.css` (zera durações de animação/transição) e a animação de entrada do gráfico do hero só é aplicada dentro de `@media (prefers-reduced-motion: no-preference)` — usuários com redução de movimento ativada veem o gráfico já no estado final (linhas completas, ponto âmbar visível), sem nenhuma animação.
- Nenhuma animação contínua, nenhum parallax, nenhuma rotação de logotipo, nenhuma partícula.

## ARIA

- Nenhuma ARIA redundante foi adicionada a elementos semânticos nativos (`<details>`, `<summary>`, `<nav>`, `<button>` nativo via `<summary>`) — o estado expandido/recolhido é exposto automaticamente pelo navegador a partir do atributo `open`.
- `aria-label` usado apenas onde o texto visível não é suficiente (ex.: logotipo-link "Viranza — página inicial", botão hambúrguer "Abrir menu de navegação").
- `aria-hidden="true"` em ícones puramente decorativos (hambúrguer ☰, símbolos duplicados ao lado de wordmarks).

## Alvos de toque

- Botões (`.btn-primary`, `.btn-secondary`) e o botão de menu têm `min-height: 44px` (`--tap-target-min`), consistente com a recomendação de alvo mínimo de toque.

## Formulários

Não aplicável nesta versão — não existe nenhum formulário no site, conforme exigido pela missão.

## Pendências

- Verificação de contraste foi feita por cálculo manual da fórmula WCAG, não por ferramenta automatizada de auditoria (ex.: axe, Lighthouse) — nenhuma foi instalada, conforme regra de não instalar dependências. Recomenda-se rodar uma auditoria automatizada complementar antes da publicação pública.
- Teste de navegação por teclado foi verificado por leitura de código (uso de elementos nativos), não por sessão interativa gravada.

## Adendo — Auditoria independente Codex (2026-07-19)

- O menu móvel foi testado por interação real.
- `Escape` fecha o menu e devolve o foco ao `<summary>` de abertura.
- O painel corrigido mantém o conteúdo legível e dentro da largura da viewport entre 320 e 430 px.
- Os 10 grupos do catálogo ERP continuam operáveis por `<details>/<summary>` nativos; a abertura de um grupo foi confirmada no navegador.
- Uma auditoria automatizada completa por axe/Lighthouse continua pendente.

## Adendo — navegação responsiva (2026-07-19)

A navegação desktop agora possui estrutura própria e aparece na árvore de acessibilidade a partir de 1024 px. O `<details>` com o controle “Abrir menu de navegação” permanece exclusivo de celular e tablet e fica oculto em desktop. Os destinos e rótulos são equivalentes nas duas representações; apenas uma delas é exposta em cada breakpoint por `display: none`.

A árvore de acessibilidade foi conferida em 430 e 1024 px. Em 430 px, apenas o controle móvel é exposto antes da abertura. Em 1024 px, Produtos, Nossa visão, Sobre, Contato e o CTA Conheça o Fontê aparecem na navegação principal.

## Adendo — Revisão visual e editorial final (2026-07-19)

Verificação visual dos estados abertos de `<details>` (menu mobile, submenu "Produtos", primeiro grupo do catálogo ERP) confirmou que o conteúdo revelado permanece dentro da largura da viewport e legível nas três páginas revisadas — sem alteração nos elementos nativos (`<details>/<summary>`) nem no comportamento de `Escape`/foco já documentado, que não foi tocado nesta revisão.

Os dois bugs de CSS/HTML corrigidos nesta revisão (especificidade de `.catalog-list--single` e numeração de `.journey-list`) não alteraram nenhum atributo de acessibilidade — nenhuma `aria-*`, `alt`, ordem de heading ou elemento semântico foi tocado; apenas `grid-template-columns` (CSS) e a estrutura de duas listas mescladas em uma (HTML, mesmos textos e mesma tag `<li>`).

Verificação de teclado e foco continua baseada em revisão de código (elementos nativos `<details>/<summary>`, `:focus-visible` global inalterado), não em sessão interativa gravada — mesma limitação já registrada acima. Uma auditoria automatizada completa por axe/Lighthouse continua pendente.
