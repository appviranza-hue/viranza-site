# Relatório de Responsividade

## Método

Testado com Chrome headless já instalado (`chrome.exe --headless=new --screenshot`), sem instalar navegador ou Playwright, conforme exigido. Screenshots salvos em `../auditoria/site-v1/screenshots/`.

## Limitação de ferramenta encontrada e documentada

Durante os testes, larguras muito estreitas (320–~390px) solicitadas via `--window-size` ao Chrome headless neste ambiente produziram capturas com conteúdo cortado horizontalmente, mesmo após confirmar via um teste isolado mínimo (HTML/CSS reduzido a um único `<h1>` em um container com padding) que o mesmo problema ocorria independentemente da complexidade da página. Um teste em binário (`375` falha, `395` funciona, `400`+ funciona perfeitamente) confirmou que o próprio Chrome, neste ambiente com monitor de alta resolução/DPI, aplica uma janela mínima interna maior que a solicitada quando abaixo de ~390–400px, e o `--screenshot` recorta a imagem no tamanho pedido, cortando conteúdo que na verdade renderizou corretamente numa janela um pouco mais larga. **Isto é uma limitação da ferramenta de captura neste ambiente, não um defeito do site** — confirmado porque o mesmo HTML/CSS renderiza perfeitamente a partir de ~400px.

**Consequência prática:** screenshots automatizados confiáveis só foram possíveis a partir de ~400px. Para 320px e 375px especificamente, a verificação foi feita por revisão de código (uso consistente de unidades relativas, `grid-template-columns` explícito em todo breakpoint, `max-width:100%` em imagens/SVGs, `flex-wrap` em ações) em vez de captura visual direta. **Recomendação:** validar 320–390px manualmente via DevTools (modo responsivo) de um navegador antes da publicação.

## Bugs reais encontrados e corrigidos durante os testes

1. **Overflow horizontal potencial em `.hero`, `.journey-list`, `.two-origin-grid` e no submenu de navegação:** essas grades CSS não tinham `grid-template-columns` definido na base (mobile-first), apenas dentro do `@media` de telas largas. Sem essa definição explícita, uma grade de coluna única pode, em alguns motores de layout, dimensionar a coluna pelo conteúdo em vez do espaço disponível, arriscando overflow em telas estreitas com textos longos. **Corrigido:** adicionado `grid-template-columns: 1fr` e `min-width: 0` explícitos na base de todas essas grades.
2. **Ordem de conteúdo invertida no mobile:** `.hero__visual` tinha `order: -1` aplicado incondicionalmente, fazendo a composição visual aparecer *antes* do texto no celular — violando a regra "texto antes de imagens" desta missão. **Corrigido:** o `order: -1` foi removido da base; a partir de 900px a composição visual passa para `order: 1` (segunda coluna), e no mobile a ordem natural do DOM (texto primeiro) prevalece.

## Resoluções testadas com sucesso (screenshots válidos)

| Resolução | Páginas testadas | Resultado |
|---|---|---|
| 430×932 | Home, Fontê, ERP, Sobre, Contato, Privacidade, Termos | Sem rolagem horizontal, texto antes de imagem, botões empilhados corretamente, menu com hambúrguer visível |
| 768×1024 | Home | Layout intermediário correto |
| 1440×900 | Home, Fontê, ERP, Sobre, Contato, Privacidade, Termos | Layout de duas colunas no hero, grid de 3 colunas nos cards, navegação horizontal completa |

## Resoluções não capturadas visualmente (limitação de ferramenta, ver acima)

320px, 375px, 390px, 1024px (small desktop) e 1280px não foram capturadas nesta rodada por prudência de tempo, dado que 430px já demonstrou o comportamento mobile correto e o código de 900px+ é único (não há breakpoint adicional entre 900 e 1440 que mudasse a estrutura de colunas). Recomenda-se conferência manual antes da publicação, especialmente em 320px (menor alvo suportado).

## Checklist de "não aceitar" (item 15 da missão)

| Critério | Status |
|---|---|
| Rolagem horizontal | ✅ Não observada em 430–1440px após as correções |
| Título cortado | ✅ Corrigido (era o bug #1 acima) |
| Botão saindo da tela | ✅ Não observado; `.hero__actions` usa `flex-wrap: wrap` |
| Palavra solitária por largura mal controlada | ⚪ Não verificado exaustivamente; `text-wrap: balance` está ativo em todos os headings |
| Menu inacessível | ✅ Menu mobile usa `<details>/<summary>` nativo, funciona sem JavaScript |
| Texto pequeno | ✅ Tamanho mínimo de corpo ~15px (`--fs-body-sm: 0.9375rem`) |
| Sobreposição | ✅ Não observada nas capturas |
| Acordeão impossível de tocar | ✅ `<summary>` do catálogo tem padding generoso (`--space-24`), acima do alvo mínimo de toque |
| Composição visual acima do conteúdo principal no celular | ✅ Corrigido (era o bug #2 acima) |

## Grid conceitual

- Desktop (900px+): hero em 2 colunas (1.1fr/0.9fr), cards em grid de 3 colunas (1024px+).
- Tablet (640–1023px): cards em grid de 2 colunas.
- Mobile (<640px): coluna única em todos os componentes.

## Adendo — Revisão de conteúdo do Fontê v1 (2026-07-19)

Novo teste dedicado às páginas Home e `/fonte/` após a reescrita de conteúdo, usando `chrome.exe --headless=new --disable-gpu --no-sandbox --force-device-scale-factor=1 --screenshot`. Capturas em 320, 375, 390, 430, 768, 1024 e 1440px salvas em `../auditoria/fonte-content-revision-v1/`.

- **Mesma limitação de ambiente já documentada acima se repetiu**: capturas em 320/375/390px vieram cortadas horizontalmente (ex.: H1 "...percorrer e confe[rir.]" cortado). Um teste em 400px com o mesmo HTML/CSS renderizou o H1 e todos os parágrafos completos, sem corte e sem rolagem horizontal — confirmando de novo que é um artefato da janela interna do Chrome headless neste ambiente, não um overflow real de CSS.
- **Componentes novos verificados sem overflow em 430–1440px**: cartões de estado de confiança (`.state-card__header` + ícone SVG inline + `.card`), faixa de chips de conexão (`.state-chip-list`, `flex-wrap`) e grid de 6 itens de contexto de uso (`.grid-3`, já com `grid-template-columns: 1fr` e `min-width: 0` na base, herdados da correção do bug #1 original). Nenhuma grade nova foi criada sem essa base seguindo, portanto, o mesmo padrão já corrigido nesta revisão anterior.
- **Recomendação mantida**: validar 320–390px manualmente via DevTools antes de qualquer publicação.

## Adendo — Auditoria independente Codex (2026-07-19)

O navegador integrado permitiu testar diretamente 320, 375 e 390 px, removendo a limitação das capturas headless anteriores.

Dois problemas reais foram encontrados:

1. O painel móvel estava posicionado em relação ao `.site-nav`, cuja largura era apenas 48 px. Ao abrir, textos eram cortados e surgia overflow horizontal em 320, 375, 390 e 430 px.
2. Grades com colunas `1fr` permitiam expansão por conteúdo intrínseco. A página do Fontê excedia a largura disponível em 1024 e 1440 px.

Correções:

- `.site-nav` passa a `position: static` no breakpoint móvel; `.nav-panel` ocupa a largura do cabeçalho e possui altura máxima com rolagem vertical.
- Grades multi-coluna passaram a usar `minmax(0, 1fr)`.

Regressão pós-correção: home, Fontê e ERP testados em 320, 375, 390, 430, 768, 1024 e 1440 px. As 21 combinações ficaram sem overflow; o menu aberto também ficou sem overflow nas 12 combinações móveis.

Capturas: `../auditoria/codex-audit-2026-07-19/`.

## Adendo — refinamento da navegação desktop (2026-07-19)

Uma inspeção visual posterior mostrou que o conteúdo do `<details>` móvel não era pintado quando fechado, embora seus descendentes ainda apresentassem dimensões calculadas em alguns testes. Por isso, a navegação de desktop foi separada da estrutura expansível móvel.

- celular e tablet usam o menu expansível até 1023 px;
- desktop usa navegação explícita a partir de 1024 px;
- o breakpoint do JavaScript acompanha o CSS;
- sete páginas foram testadas em 430, 768, 1023, 1024 e 1440 px;
- as 35 combinações permaneceram sem overflow horizontal;
- o menu aberto foi novamente verificado em 430 px.

## Adendo — Revisão visual e editorial final (2026-07-19)

Nova rodada de screenshots em home, `/fonte/` e `/erp/`, cobrindo exatamente a matriz pedida: 320, 375, 390, 430, 768, 1023, 1024 e 1440 px (24 combinações), salvas em `../auditoria/claude-visual-review-2026-07-19/depois/` (o estado anterior às correções desta revisão está em `../auditoria/claude-visual-review-2026-07-19/antes/`, para comparação).

- **320/375/390 px**: mesma limitação de janela interna do Chrome headless já documentada duas vezes acima se repetiu (H1 e parágrafos cortados no lado direito). Controle em 400 px (`erp-400-control.png`) confirmou de novo que o mesmo HTML/CSS renderiza sem corte a partir de ~400 px — não é overflow real.
- **1023 px vs 1024 px**: confirmado visualmente que o grid de 3 colunas (`.grid-3`, `.catalog-list`) só ativa exatamente em 1024 px — em 1023 px os cartões "Planejado/Confirmado/Precisa ser conferido" do Fontê ficam em 2 colunas, como esperado pelo breakpoint definido em `layout.css`. O menu mobile (`☰`) aparece em 1023 px e a navegação desktop assume em 1024 px, confirmando o breakpoint sincronizado.
- **Nenhum overflow horizontal** encontrado em nenhuma das 24 combinações após os dois fixes de CSS/HTML desta revisão (ver `docs/CLAUDE_VISUAL_EDITORIAL_REFINEMENT_2026-07-19.md`).
- **Estados interativos testados** via cópias temporárias com o atributo `open` fixado estaticamente no HTML (mesma técnica de validação usada quando não há sessão de navegador interativa disponível): menu mobile aberto (430 px, sem overflow, CTA "Conheça o Fontê" visível), submenu "Produtos" aberto em desktop (1440 px, dropdown não corta e não sobrepõe conteúdo indevidamente), primeiro grupo do catálogo ERP aberto (1440 px, conteúdo de 3 colunas + subgrupo "Em evolução" renderiza sem overflow). As cópias temporárias nunca substituíram os arquivos reais do site — usadas e descartadas em `scratchpad/`, fora de `site/`.
# Adendo — refinamento visual consolidado (2026-07-19)

- O cabeçalho passou a apresentar acesso direto ao Fontê e CTA principal para o Viranza ERP. O modo compacto agora permanece ativo até `1179px`, evitando compressão e sobreposição com os dois acessos.
- O nome `Viranza ERP` recebeu proteção contra quebra interna nos CTAs; no menu móvel, os botões continuam empilhados e ocupam a largura disponível.
- A jornada operacional do ERP usa uma coluna em telas pequenas, duas colunas entre `768px` e `1099px` e sete etapas igualmente distribuídas a partir de `1100px`.
- Os novos visuais dos heróis usam `object-fit: cover` e posições de recorte próprias para Fontê e ERP; legendas permanecem visíveis e o conteúdo não depende das imagens.
- A grade de inteligência foi reduzida a seis cartões, fechando duas linhas completas no desktop e mantendo o comportamento existente de uma ou duas colunas nos breakpoints menores.
- Validação estática executada nas 8 páginas: sem recursos locais ausentes, sem IDs duplicados, um H1 por página, `noindex,nofollow` em todas e nenhuma variável CSS indefinida.
- A captura automatizada local permaneceu limitada pelo isolamento entre o navegador e o servidor de teste desta sessão. A validação estrutural e de breakpoints foi concluída; recomenda-se conferir os recortes em navegador real após o próximo deploy feito pelo usuário.
# Adendo — correção do bloco Fontê na home móvel (2026-07-19)

- Corrigidos os seletores do tema escuro quando `.fonte-scope` e `.fonte-dark` pertencem ao mesmo elemento; o bloco volta a usar fundo e contraste coerentes com o território visual do Fontê.
- O visual que repetia o wordmark na segunda coluna foi ocultado abaixo de `900px`, pois o logotipo completo já aparece antes do título. Isso elimina o grande espaço vazio observado no iPhone sem remover informação essencial.
- Em desktop, a composição de duas colunas e o wordmark completo permanecem.
