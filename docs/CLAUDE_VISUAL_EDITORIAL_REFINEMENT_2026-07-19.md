# Revisão Visual e Editorial Final — Home, /fonte/, /erp/ (2026-07-19)

Continuação do site institucional Viranza já implementado e auditado (ver `docs/FINAL_IMPLEMENTATION_REPORT.md` e `docs/CODEX_INDEPENDENT_AUDIT_2026-07-19.md`). Esta missão fez um polimento visual e editorial final sobre esse estado já validado — sem reconstrução, sem mudança de arquitetura, sem alteração de posicionamento institucional, identidade de marca ou status funcional.

## 1. Método

1. Leitura integral de `AGENTS.md`, `docs/CHATGPT_HANDOFF_SITE.md`, `docs/CODEX_INDEPENDENT_AUDIT_2026-07-19.md`, `docs/FINAL_IMPLEMENTATION_REPORT.md`, `docs/RESPONSIVE_REPORT.md`, `docs/ACCESSIBILITY_REPORT.md`, `docs/FONTE_PUBLIC_CONTENT_MATRIX.md`, `docs/FUNCTIONAL_MATRIX.md`.
2. Confirmação de diretório (`C:\Projetos\viranza-site`) e estado do Git (branch `main`, working tree sem commits além do inicial, nada a preservar via stash).
3. Backup completo antes de qualquer edição.
4. Leitura completa das três páginas em escopo (`site/index.html`, `site/fonte/index.html`, `site/erp/index.html`) e de todo o CSS (`components.css`, `layout.css`, `pages.css`, `tokens.css`, `brand-fonte.css`) e `site.js`.
5. Exame visual real via Chrome headless local (`chrome.exe --headless=new --disable-gpu --no-sandbox --force-device-scale-factor=1 --screenshot`) em 320, 375, 390, 430, 768, 1023, 1024 e 1440 px, antes e depois das correções — capturas em `auditoria/claude-visual-review-2026-07-19/antes/` e `.../depois/`.
6. Correções objetivas de baixo risco aplicadas autonomamente, conforme autorizado por `AGENTS.md`.
7. Nova rodada de testes após as correções.

## 2. Achados e correções

### 2.1 Bug de especificidade CSS — `.catalog-list--single`

**Arquivo:** `site/styles/components.css`.

**Problema:** a classe modificadora `.catalog-list--single { grid-template-columns: 1fr; }` era definida antes, no arquivo, das regras `@media (min-width:640px)`/`@media (min-width:1024px)` que dão 2/3 colunas a `.catalog-list`. Com especificidade igual (uma classe, um seletor) e ordem de fonte perdendo, o efeito de coluna única só se sustentava abaixo de 640 px. Confirmado visualmente: em 430 px as listas ficavam corretas; em 768/1023/1024/1440 px, as mesmas listas — dentro de `.card`s estreitos — quebravam em 2 ou 3 colunas, cortando frases como "Preparar a viagem e decidir onde ir." em fragmentos ilegíveis.

**Onde aparecia:** `/fonte/`, seções "Antes, durante e depois da compra", "Nem toda informação serve para a mesma decisão" (Decidir o próximo passo), "Três operações diferentes" (Comprador/Feirante/Assessoria) e "O que está em estudo".

**Correção:** seletor combinado `.catalog-list.catalog-list--single { grid-template-columns: 1fr; }`, que vence por especificidade independentemente da ordem de fonte. Nenhum HTML foi alterado; nenhuma outra página usa essa classe.

**Classificação:** correção técnica objetiva de CSS, sem impacto de conteúdo. Não precisa ser confrontada com `FONTE_PUBLIC_CONTENT_MATRIX.md` porque nenhum texto mudou.

### 2.2 Bug de numeração — `/erp/`, seção "Da compra à decisão, cada etapa continua conectada."

**Arquivo:** `site/erp/index.html`.

**Problema:** a seção tinha dois `<ol class="journey-list">` adjacentes; o segundo trazia `start="6"` no HTML, mas `.journey-list { counter-reset: journey; }` reseta o contador CSS a cada elemento com essa classe, ignorando o atributo `start`. O resultado visual era "01 Analisar / 02 Decidir" em vez de "06 Analisar / 07 Decidir" — a própria intenção do HTML era anulada pelo CSS.

**Correção:** os dois `<ol>` foram mesclados em um único `<ol class="journey-list mt-48">` de 7 itens (Comprar, Cadastrar, Organizar, Vender, Relacionar, Analisar, Decidir), removendo o `start="6"` redundante. O grid existente (`repeat(5, minmax(0,1fr))` a partir de 768 px) continua agrupando visualmente em 5 + 2, agora com numeração 01–07 correta. Nenhum texto de etapa foi alterado.

**Classificação:** correção técnica objetiva de HTML. Confrontado com `docs/FUNCTIONAL_MATRIX.md`: a seção "Jornada operacional" não faz parte do catálogo funcional (não tem status presente/validação/evolução associado, é só uma lista narrativa de etapas), então não havia risco de tocar em status funcional do ERP.

### 2.3 Inconsistência de conteúdo — submenu "Produtos"

**Arquivos:** `site/erp/index.html`, `site/sobre/index.html`, `site/contato/index.html`, `site/privacidade/index.html`, `site/termos/index.html`.

**Problema:** a auditoria Codex separou a navegação em duas estruturas (`.desktop-nav` explícita + `<details class="nav-panel">` móvel) com os mesmos destinos. Nessas 5 páginas, a estrutura mobile ainda trazia a descrição antiga do Fontê ("Movimento, descoberta e conexão no comércio.", texto de antes da revisão de conteúdo do Fontê), enquanto a estrutura desktop já tinha o texto atual ("Prepare, percorra e confira sua compra no Brás."). Um usuário via texto diferente do Fontê dependendo da largura da tela, na mesma página.

**Escopo:** a missão nomeava apenas home, `/fonte/` e `/erp/`, mas o cabeçalho é markup idêntico duplicado nas 8 páginas. Perguntei ao usuário se deveria corrigir só em `/erp/` ou nas 5 páginas afetadas; o usuário escolheu corrigir nas 5 (recomendado, por ser correção mecânica de uma linha sincronizando texto já aprovado que já existia corretamente no mesmo arquivo).

**Correção:** sincronizada a linha `<small>` do Fontê no `nav-panel` mobile para bater com o `.desktop-nav`, nas 5 páginas. Confirmado por grep: zero ocorrências do texto antigo restantes no site.

**Classificação:** correção de conteúdo objetiva (sincronização, não reescrita) confrontada com `docs/FONTE_PUBLIC_CONTENT_MATRIX.md` — o texto "Prepare, percorra e confira sua compra no Brás." já está registrado ali como APROVADO (linha do menu Produtos, revisão de conteúdo do Fontê v1); não é uma nova afirmação pública, é a mesma frase já aprovada, agora consistente nas 8 páginas.

### 2.4 Investigado, sem alteração — espaçamento antes da chamada final em `/fonte/`

Ao ver o full-page render, o espaço em branco entre a seção escura "Estamos construindo o Fontê por etapas." e "O Brás já está em movimento." pareceu grande. Inspeção do CSS mostrou que é a soma de `--section-padding-sm` (seção de status, sem variante `--md`) com `--section-padding-md` (seção final, com `.section--md`) — os mesmos tokens usados em transições equivalentes no resto do site, sem duplicação ou acúmulo indevido. Fica assim proporcionalmente maior só porque a seção de status tem pouco texto. **Não alterado** — não é um bug objetivo, seria uma decisão de redesign sem necessidade comprovada.

## 3. Revisão editorial (sem alterações de texto adicionais)

Revisão de hierarquia, repetição entre seções consecutivas e clareza de CTAs nas três páginas:

- Nenhuma repetição da mesma ideia em **seções consecutivas** foi encontrada. A frase de posicionamento do ERP ("Construído inicialmente para a complexidade da moda. Preparado para evoluir com o varejo.") aparece tanto no teaser da home quanto no hero de `/erp/` — isso é reaproveitamento intencional de uma frase de posicionamento aprovada (`docs/CHATGPT_HANDOFF_SITE.md` §4), não redundância editorial a remover.
- Os CTAs primário/secundário diferem de propósito entre páginas por design (home: "Conheça o Fontê"/"Conheça o Viranza ERP"; hero do Fontê: "Acompanhe as novidades"/"Conheça a Viranza"; hero do ERP: "Conheça a plataforma"/"Acompanhe o desenvolvimento") — cada um já é claro no seu contexto; nenhuma mudança foi necessária.
- Nenhum título, subtítulo ou CTA foi reescrito nesta revisão — os dois bugs encontrados eram estruturais (CSS/HTML), não de clareza de texto.

## 4. Testes executados e resultados

| Teste | Resultado |
|---|---|
| 320/375/390/430/768/1023/1024/1440 px × home/`/fonte/`/`/erp/` (24 combinações) | Sem overflow horizontal real. 320–390 px seguem com o artefato de janela interna do Chrome headless já documentado (controle em 400 px confirma que não é overflow de CSS). |
| Breakpoint 1023/1024 px | Confirmado: `.grid-3`/`.catalog-list` viram 3 colunas só em 1024 px; menu mobile (☰) em 1023 px, navegação desktop em 1024 px. |
| Menu mobile aberto (430 px) | Painel ocupa a largura do cabeçalho, sem overflow, CTA "Conheça o Fontê" visível. |
| Submenu "Produtos" aberto (desktop, 1440 px) | Dropdown renderiza corretamente, sem overflow, com as duas descrições de produto já sincronizadas. |
| Primeiro grupo do catálogo ERP aberto (1440 px) | Conteúdo em 3 colunas + subgrupo "Em evolução" renderiza sem overflow. |
| Teclado/foco | Verificado por revisão de código — elementos nativos `<details>/<summary>` inalterados, `:focus-visible` global inalterado; nenhuma sessão interativa gravada disponível neste ambiente (mesma limitação já registrada em `ACCESSIBILITY_REPORT.md`). |
| Console/imagens quebradas/links relativos | Checados programaticamente nas 8 páginas — nenhuma quebra. |
| Exatamente 1 `<h1>` por página | Confirmado nas 8 páginas. |
| `noindex, nofollow` | Confirmado nas 8 páginas. `robots.txt` mantém `Disallow: /`. |
| IDs duplicados | Nenhum, nas 8 páginas. |
| Balanceamento de tags (`div`,`section`,`details`,`ul`,`ol`,`main`,`header`,`footer`,`nav`) | OK nas 7 páginas com cabeçalho. |
| `node --check site/scripts/site.js` | OK (arquivo não foi alterado). |
| `site.webmanifest` (JSON) | Válido. |
| `sitemap.xml` | Tags `<url>` balanceadas, declaração XML presente. |

## 5. Conteúdo e arquitetura deliberadamente preservados

- Todos os 10 grupos `<details>` do catálogo ERP, seus status públicos e ressalvas (`docs/FUNCTIONAL_MATRIX.md`) — zero texto alterado.
- Toda a classificação de hipóteses do Fontê (`docs/FONTE_PUBLIC_CONTENT_MATRIX.md`) — "O que está em estudo" continua como única seção com linguagem de hipótese; nenhum nome interno proibido foi introduzido; nenhuma hipótese foi promovida.
- Frases de posicionamento institucional literais: tagline Viranza, assinatura "Fontê, desenvolvido pela Viranza.", "Construído inicialmente para a complexidade da moda. Preparado para evoluir com o varejo.", "A IA prepara. Você decide."
- A reestruturação de navegação da auditoria Codex (`.desktop-nav` explícita + `<details>` mobile, breakpoint 1023/1024 px) e os fixes de overflow com `minmax(0,1fr)` — estendidos (sincronização de texto), nunca revertidos.
- Logotipos, símbolos, tokens de cor de marca (Viranza e Fontê, isolados em `.fonte-scope`), `noindex,nofollow`, `robots.txt`.

## 6. Pendências que exigem decisão humana

Nenhuma nova pendência foi criada por esta revisão. As pendências pré-existentes continuam registradas em `docs/PUBLICATION_CHECKLIST.md` (fontes licenciadas, PNGs de Open Graph, revisão jurídica, validação de marca Fontê, domínio/e-mail/favicon definitivos) — nenhuma delas foi resolvida nem afetada por este trabalho.

## 7. Backup

`backups/visual-editorial-refinement-2026-07-19-2026-07-19-144808/` — cópia de `site/index.html`, `site/fonte/index.html`, `site/erp/index.html`, `site/sobre/index.html`, `site/contato/index.html`, `site/privacidade/index.html`, `site/termos/index.html`, `site/styles/components.css` e dos três relatórios atualizados, no estado imediatamente anterior a esta revisão.

## 8. Confirmações

- `noindex, nofollow` mantido nas 8 páginas; `robots.txt` continua com `Disallow: /`.
- Nenhum deploy, publicação, commit ou push foi realizado.
- O Viranza ERP não foi alterado além da correção estrutural de numeração (nenhum texto, status ou ressalva de conteúdo).
