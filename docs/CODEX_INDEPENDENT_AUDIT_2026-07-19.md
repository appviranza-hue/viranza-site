# Auditoria Independente Codex — 2026-07-19

## Escopo

Auditoria da implementação já existente, sem reconstrução, publicação, deploy, commit ou push. O modo privado foi preservado.

Foram confrontados:

- `AGENTS.md` e `docs/CHATGPT_HANDOFF_SITE.md`;
- implementação real em `site/`;
- matrizes e relatórios em `docs/`;
- auditorias e ativos em `auditoria/` e `referencias/`;
- guia oficial de marca do Fontê, incluindo as 3 páginas renderizadas de `fonte-brand-guide.pdf`;
- matriz funcional pública do Viranza ERP e o catálogo real em `/erp/`.

Não foi encontrado um arquivo separado que possa ser identificado como “inventário mestre das 37 áreas” além de `docs/FUNCTIONAL_MATRIX.md`, do handoff e do catálogo implementado em `site/erp/index.html`. Essa limitação de rastreabilidade permanece registrada.

## Estado real encontrado

- 8 páginas HTML: home, Fontê, ERP, Sobre, Contato, Privacidade, Termos e 404.
- Site estático, CSS modular e JavaScript mínimo.
- Viranza permanece como marca institucional; Fontê e ERP aparecem como produtos distintos.
- A página do Fontê possui 12 seções e mantém hipóteses em linguagem de estudo, sem apresentá-las como funções prontas.
- O ERP apresenta 10 grupos expansíveis, com status e ressalvas coerentes com a matriz funcional.
- Todas as páginas têm um H1, `lang="pt-BR"` e `noindex, nofollow`.
- `robots.txt` continua com `Disallow: /`.
- Nenhuma imagem quebrada ou erro de console foi encontrado.

## Divergências encontradas nos relatórios anteriores

1. O relatório de responsividade afirmava que o menu móvel estava correto em 430 px. No comportamento real, o painel abria com apenas 48 px de largura e criava rolagem horizontal em 320, 375, 390 e 430 px.
2. A página do Fontê apresentava overflow horizontal em 1024 e 1440 px por dimensionamento intrínseco de colunas CSS.
3. Os relatórios tratavam `<script type="application/ld+json" src="...">` como dados estruturados válidos. O navegador mantinha o elemento sem conteúdo; esse padrão não fornecia JSON-LD interpretável.
4. Havia referências a caminhos internos de `docs/` em comentários dentro da pasta pública `site/`.
5. Relatórios históricos em `auditoria/` ainda registram o site como “não iniciado”. Eles foram preservados como histórico e não representam o estado atual.

## Correções aplicadas

- Menu móvel reposicionado em relação ao cabeçalho completo, com largura integral, altura máxima e rolagem vertical controlada.
- Grades multi-coluna alteradas para `minmax(0, 1fr)`, eliminando overflow por conteúdo intrínseco.
- JSON-LD externo inválido removido da home.
- Dados estruturados básicos da organização mantidos por Microdata sem script inline, preservando a CSP estrita.
- Referências a documentos internos removidas dos comentários públicos.
- Nenhum texto de produto, status funcional, ativo de marca ou arquitetura foi alterado.

## Testes executados após as correções

### Navegador

- Home, `/fonte/` e `/erp/` em 320, 375, 390, 430, 768, 1024 e 1440 px.
- 21 combinações verificadas sem overflow horizontal e sem imagens quebradas.
- Menu aberto testado em todas as três páginas entre 320 e 430 px.
- Escape fecha o menu e devolve o foco ao controle de abertura.
- Os 10 grupos do catálogo ERP foram encontrados; o primeiro grupo abriu corretamente.
- As 8 páginas foram carregadas sem erros ou avisos de console.
- Microdata da organização foi encontrado com nome, URL e logo.

### Validação estática

- JavaScript validado com `node --check`.
- JSON e sitemap XML validados.
- Um H1, `noindex` e ausência de IDs duplicados confirmados nas 8 páginas.
- Links e recursos relativos verificados contra o sistema de arquivos.
- Nenhum estilo inline, evento inline ou script inline encontrado.
- Nenhum caminho local ou referência a `docs/`, `auditoria/` ou `backups/` permaneceu nos arquivos públicos verificados.

## Capturas

Capturas pós-correção estão em `auditoria/codex-audit-2026-07-19/` para home, Fontê e ERP em 430 e 1440 px, além do menu móvel aberto em 430 px.

## Conteúdo e promessas

- Não foram encontrados slogans proibidos, métricas, clientes, datas ou resultados inventados.
- Itens avançados do Fontê permanecem descritos como estudo, requisito ou direção, não como disponibilidade.
- Pagamentos permanecem externos ao Fontê.
- O ERP mantém ressalvas sobre emissão fiscal, importações, IA, hardware, backup, cashback, WhatsApp e white-label.
- O guia oficial confirma que a marca Fontê P8.2B é candidata e não representa registro ou exclusividade jurídica. O site não faz essas alegações.

## Pendências que exigem decisão ou fonte externa

- Validação jurídica e de campo da marca Fontê.
- Revisão jurídica de Privacidade e Termos.
- Confirmação do favicon, domínio e e-mail definitivos.
- Tipografia licenciada e PNGs Open Graph.
- Inventário mestre independente das 37 áreas do ERP, caso exista fora deste repositório.
- Medição de Web Vitals e dos headers reais somente em ambiente de staging, sem autorizar publicação pública.

## Confirmações

- `noindex, nofollow` foi mantido nas 8 páginas.
- `robots.txt` continua bloqueando indexação.
- Backups foram preservados.
- Nenhum deploy, publicação, commit ou push foi realizado.

## Adendo — refinamento visual e correção da navegação desktop

Uma segunda revisão visual identificou que a navegação principal de desktop ocupava espaço no layout, mas não era efetivamente pintada pelo navegador. A causa era o uso do conteúdo de um elemento `<details>` fechado como navegação desktop: as caixas ainda podiam ser medidas, porém os links permaneciam visualmente suprimidos.

Correção aplicada:

- navegação desktop explícita e independente do `<details>` móvel;
- menu móvel preservado até 1023 px;
- navegação desktop ativada a partir de 1024 px;
- mesmos destinos, rótulos e CTA preservados em todas as sete páginas com cabeçalho;
- nenhum texto de produto, promessa, marca ou arquitetura editorial alterado.

Regressão adicional:

- home, Fontê, ERP, Sobre, Contato, Privacidade e Termos verificadas em 430, 768, 1023, 1024 e 1440 px;
- 35 combinações sem overflow horizontal;
- menu móvel aberto verificado em 430 px;
- navegação desktop confirmada na árvore de acessibilidade em 1024 px;
- um H1 e `noindex, nofollow` confirmados nas sete páginas;
- breakpoint do JavaScript sincronizado com o CSS em 1023/1024 px.
