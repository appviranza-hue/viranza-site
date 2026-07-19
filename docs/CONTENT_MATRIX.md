# Matriz de Conteúdo

Todo o texto usado nas páginas veio literalmente do comando da missão original (seções 23–33) — nenhum conteúdo foi inventado, resumido de forma a alterar sentido, ou substituído por texto genérico/lorem ipsum. Esta matriz mapeia onde cada bloco de conteúdo está implementado.

**Revisão v1 (2026-07-19):** o bloco Fontê da home e toda a página `/fonte/` foram reescritos pela missão "Revisão profunda e correção do conteúdo do Fontê — versão 1", para representar com mais profundidade a jornada operacional real da compra física no Brás (antes/durante/depois, decisão de rota, confiança da informação, fornecedor/presença/catálogo, públicos comprador/feirante/assessoria). Detalhamento completo, com classificação de cada afirmação (APROVADO/HIPÓTESE/etc.), em `docs/FONTE_PUBLIC_CONTENT_MATRIX.md`. As seções abaixo refletem o estado atual.

## Home (`/`)

| Seção | Título | CTA | Ativo visual | Restrição aplicada |
|---|---|---|---|---|
| Hero | "Tecnologia construída a partir do comércio real." | Conheça o Fontê / Conheça o Viranza ERP | Gráfico SVG de fluxos convergentes + ponto âmbar | Sem tela fictícia, sem foto genérica |
| Declaração | "A realidade vem antes da tecnologia." | — | — | — |
| Dois lados | "O comércio por fora. A operação por dentro." | — | Símbolo Fontê + símbolo Viranza lado a lado | Símbolos não fundidos; blurb Fontê atualizado na revisão v1 para "Preparação, percurso e conferência da compra." |
| Fontê | "O movimento do Brás, com mais contexto para decidir." (revisão v1) | Conheça o Fontê | Wordmark Fontê + símbolo, território `.fonte-scope`, trio Antes/Durante/Depois | Assinatura "Fontê, desenvolvido pela Viranza" obrigatória; CTA único, sem hipóteses complexas |
| Viranza ERP | "Da foto à decisão, toda a operação da sua loja conectada." | Conheça o Viranza ERP | Símbolo Viranza | Etiqueta "Em desenvolvimento" |
| Método | "Construído na realidade. Evoluído com o uso." | — | Lista numerada 1–5 | — |
| Visão | "Brás e moda são pontos de partida, não limites." | — | Seção escura institucional | — |
| Acompanhamento | "Acompanhe o que estamos construindo." | Falar com a Viranza | — | Nenhuma rede social inventada |

## Fontê (`/fonte/`)

**Reescrita por completo na revisão v1 (2026-07-19).** 12 seções, nesta ordem: Hero, A realidade da compra física, Antes/durante/depois, Decidir o próximo passo, Informação planejada e confirmada (com componentes conceituais de confiança — ícone + texto + cor), Fornecedor/presença/catálogo, Comprador/feirante/assessoria, Compra/conferência/continuidade, Projetado para o contexto real (com chips de estado de conexão), O que está em estudo (discreta, hipóteses não promovidas), Status de desenvolvimento (sem data de lançamento), Chamada final. Nenhuma hipótese proibida (Plano de Viagem, Caderno de Compras, Venda Rápida, mini-ERP, Compra Vinculada, carrinho compartilhado, integração com ERP, pagamento pelo Fontê) foi anunciada como pronta. Detalhamento afirmação a afirmação em `docs/FONTE_PUBLIC_CONTENT_MATRIX.md`.

## Viranza ERP (`/erp/`)

9 seções + catálogo completo + 4 seções finais, conforme item 25–27. O catálogo funcional (item 26) está implementado como 10 grupos em `<details>`, cobrindo as 37 áreas funcionais listadas no comando, cada uma com o status público correto (presente / em validação / em evolução) e as ressalvas obrigatórias (sem emissão fiscal completa, sem qualquer impressora, sem cashback integrado, sem WhatsApp automático, sem white-label completo, sem análise automática de crédito, sem restauração de backup garantida).

## Sobre, Contato, Privacidade, Termos, 404

Conteúdo implementado literalmente conforme itens 28–32 da missão. Nenhuma razão social foi declarada. Nenhuma cláusula abusiva foi criada.

**Atualização de canais de contato (2026-07-19):** ver `docs/PUBLICATION_CHECKLIST.md` e `docs/FINAL_IMPLEMENTATION_REPORT.md` para o detalhamento completo. Resumo: `/contato/` reestruturada com WhatsApp como canal principal, telefone provisório como alternativo, redes sociais confirmadas (Facebook, Instagram, TikTok) e endereço de contato; e-mail `contato@viranza.com.br` removido do conteúdo público por ainda não existir. `/privacidade/` e `/termos/` atualizadas para não afirmar mais contato exclusivo por e-mail.

## Rodapé global

Implementado conforme item 33: wordmark Viranza, frase institucional, links de Produtos/Empresa/Informações, aviso "Fontê e Viranza ERP estão em desenvolvimento", ano automático via `data-current-year` + `site.js`, e "Todos os direitos reservados" sem "Viranza Tecnologia Ltda.".

**Atualização (2026-07-19):** rodapé das 8 páginas ganhou uma 5ª coluna "Redes" (Facebook/Instagram/TikTok) e uma linha compacta de endereço de contato no bloco da marca. Na home, o bloco da marca carrega Microdata `Organization` com `sameAs` (as 3 redes) e `PostalAddress` estruturado — sem telefone, e-mail, LinkedIn ou Google Perfil, conforme instruído.

## Itens de conteúdo que a missão proibiu e que foram respeitados

- Nenhum cliente, depoimento, métrica, data de lançamento, preço, loja cadastrada, usuário ou integração foi inventado.
- Nenhuma função do ERP foi anunciada como concluída além do que a própria missão descreveu como "presente".
- Nenhuma tela fictícia do ERP foi criada para simular produto pronto — todo o hero e as seções usam SVG abstrato/tipografia, nunca screenshots.
