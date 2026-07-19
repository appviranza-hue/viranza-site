# Matriz de Conteúdo Público do Fontê

Documento de rastreabilidade da missão "Revisão profunda e correção do conteúdo do Fontê na home e na página /fonte/ — versão 1" (2026-07-19). Registra, para cada afirmação pública relevante, a fonte, a classificação interna e as restrições que precisam continuar valendo enquanto o produto está em desenvolvimento.

## Princípios de leitura desta matriz

- **Conhecimento do fundador não é estatística.** Descrições de contexto de uso (madrugada, peso, uma mão, conexão instável etc.) vêm de conhecimento de campo do fundador, não de pesquisa quantitativa. Por isso a copy pública usa linguagem como "foi pensado para..." / "a experiência considera..." em vez de afirmações absolutas ou percentuais.
- **Hipótese não é função aprovada.** Nenhum item listado como HIPÓTESE nesta matriz pode ser promovido a "pronto", "disponível" ou "MVP" no site público sem nova decisão documentada.
- **Princípio de experiência não é prova de implementação.** Seções como "Informação planejada e confirmada" e "Projetado para o contexto real" descrevem requisitos e direções de desenvolvimento — não telas ou fluxos já construídos.
- **Posicionamento não é promessa técnica.** A frase de posicionamento interno ("O Fontê é o copiloto operacional da compra física no Brás...") orienta tom e prioridade, mas não implica que qualquer função específica esteja implementada.

## Classificações usadas

`APROVADO` · `HIPÓTESE` · `PENDENTE` · `VALIDAR EM CAMPO` · `RECOMENDAÇÃO` · `NÃO COMPROVADO`

## Decisão de título (hero /fonte/ e home)

| Opção | Clareza | Força institucional | SEO | Coerência visual | Decisão |
|---|---|---|---|---|---|
| "O Brás mais fácil de preparar, percorrer e conferir." | Alta — três verbos mapeiam direto para as 3 fases da jornada (antes/durante/depois) | Alta — mantém "mais fácil de" já usado na marca | Boa — cobre intenções de busca amplas ligadas a Brás/compra | Alta — cabe no `.hero h1` em 2–3 linhas nos breakpoints testados | **Escolhida** para H1 de `/fonte/` |
| "Prepare a viagem. Encontre a próxima parada. Compre com mais controle." | Alta, mas mais longa | Média — quebra o padrão "mais fácil de" | Boa, porém dispersa três ideias em vez de uma | Média — três orações competem por destaque | Descartada como H1; ideias reaproveitadas nas seções 3 e 4 |
| Título anterior: "O Brás mais fácil de descobrir, acompanhar e encontrar." | Média — "descoberta" não comunica a jornada física completa | Alta (era o título em produção) | Boa | Alta | Substituído — não representava preparação/percurso/conferência |

Título da home (seção `#fonte`) escolhido: **"O movimento do Brás, com mais contexto para decidir."** — mantém o registro institucional da home (mais curto que o H1 da página própria) e evita duplicar literalmente o H1 de `/fonte/`.

## Home — bloco Fontê (`#fonte`) e blurb em "Dois lados"

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| "O movimento do Brás, com mais contexto para decidir." | Comando da missão, item 13 (literal) | APROVADO | Sim | Manter assinatura "Fontê, desenvolvido pela Viranza" | Não | Home | #fonte |
| Texto "O Fontê está sendo desenvolvido para ajudar compradores, feirantes e assessorias..." | Comando da missão, item 13 (literal) | APROVADO | Sim | Nenhuma função específica citada como pronta | Não | Home | #fonte |
| Trio Antes / Durante / Depois (3 frases curtas) | Comando da missão, item 13 (literal) | APROVADO | Sim | Manter breve, sem cards pesados (não sobrecarregar a home) | Não | Home | #fonte |
| "Preparação, percurso e conferência da compra." (blurb comparativo com ERP) | Adaptação editorial desta revisão, alinhada ao item 2 (diagnóstico de comunicação genérica) | RECOMENDAÇÃO | Sim | Mantém-se curto; não introduz hipótese nova | Não | Home | Dois lados |
| CTA único "Conheça o Fontê" | Comando da missão, item 13 (literal) | APROVADO | Sim | CTA secundário "Acompanhe as novidades" removido deste bloco para não sobrecarregar | Não | Home | #fonte |

## /fonte/ — Hero

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| H1 "O Brás mais fácil de preparar, percorrer e conferir." | Comando da missão, item 15 (direção recomendada) | APROVADO | Sim | Ver decisão de título acima | Não | /fonte/ | Hero |
| "reunindo localização, fornecedores, catálogos e informações com contexto de origem e recência" | Comando da missão, item 15 (literal) | APROVADO | Sim | Não afirma que todos os recursos já estão disponíveis | Não | /fonte/ | Hero |
| "Pensado para o ritmo real do Brás: madrugada, deslocamento, decisões rápidas, interrupções e conexão instável." | Conhecimento de campo do fundador, item 5/15 | APROVADO (como direção de produto) / conhecimento de campo, não estatística | Sim | Linguagem hedged ("pensado para") mantida | VALIDAR EM CAMPO | /fonte/ | Hero |
| "Gratuito para compradores, feirantes e assessorias que movimentam o Brás." | Adaptação do item 4 (públicos iniciais) | APROVADO | Sim | Núcleo de públicos não ampliado além do documentado | Não | /fonte/ | Hero |

## /fonte/ — A realidade da compra física / Antes-durante-depois / Decidir o próximo passo

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| Sequência "planejar o que procurar... conferir os valores" | Comando da missão, item 16 (literal) | APROVADO | Sim | Nenhuma | Não | /fonte/ | Realidade da compra física |
| Listas Antes/Durante/Depois (interesses, rua/galeria/box, contatos/prestação de contas) | Comando da missão, item 17 (literal, resumido em bullets curtos) | APROVADO | Sim | "prepare. compre. confira." mantida como narrativa secundária, não escondendo a profundidade | Não | /fonte/ | Antes, durante e depois |
| "O Fontê não calcula automaticamente a melhor rota nem estima lotação em tempo real." | Restrição explícita da missão, item 18 | APROVADO (disclaimer obrigatório) | Sim | Deve permanecer visível sempre que a seção existir | Não | /fonte/ | Decidir o próximo passo |
| Lista "onde está / o que existe naquela região / qual informação está confirmada..." | Comando da missão, item 18 (literal) | APROVADO | Sim | Nenhuma | Não | /fonte/ | Decidir o próximo passo |

## /fonte/ — Informação planejada e confirmada (componentes de confiança)

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| Definições de Planejado / Confirmado / Precisa ser conferido | Comando da missão, item 19 (literal) | APROVADO como princípio estrutural; PENDENTE quanto à implementação | Sim, com a nota de "em construção e validação" | Diferenciação usa texto + ícone + cor (nunca só cor); nenhuma tela fictícia | Não | /fonte/ | Informação planejada e confirmada |
| Chips "Sem internet / Aguardando sincronização / Conflito de informação" | Comando da missão, item 24 (subconjunto de conexão) | APROVADO como princípio estrutural; PENDENTE quanto à implementação | Sim, com a nota de requisito em desenvolvimento | Componentes conceituais abstratos, sem mockup de tela real | Não | /fonte/ | Projetado para o contexto real |

## /fonte/ — Fornecedor, presença e catálogo

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| "Mais do que um endereço" + lista fornecedor/presença/catálogo/contato | Comando da missão, item 20 (literal) | APROVADO | Sim | Nenhuma | Não | /fonte/ | Fornecedor, presença e catálogo |
| "O Fontê não promete atualização instantânea, catálogo completo ou disponibilidade garantida." | Restrição explícita da missão, item 20 | APROVADO (disclaimer obrigatório) | Sim | Deve permanecer visível | Não | /fonte/ | Fornecedor, presença e catálogo |

## /fonte/ — Comprador, feirante e assessoria

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| Descrições curtas dos 3 públicos (item 21, literal) | Comando da missão, item 21 | APROVADO | Sim | Linguagem simples, respeitosa; feirante não infantilizado, assessoria não tratada como comprador comum | Não | /fonte/ | Comprador, feirante e assessoria |
| Bullets de profundidade por público (ex.: "enviar fotos e aguardar aprovação", "reduzir perguntas repetidas", "manter rastreabilidade") | Síntese das listas dos itens 4 e 11 do comando, sem introduzir função nova | APROVADO como descrição de necessidade, não de função pronta | Sim | Cada bullet descreve uma necessidade do usuário, não uma tela/recurso já implementado | VALIDAR EM CAMPO | /fonte/ | Comprador, feirante e assessoria |
| Guias, motoristas, excursões | Item 11 do comando ("podem ser mencionados apenas como públicos que poderão ser considerados posteriormente") | PENDENTE | Não | Omitido do site nesta versão para não ampliar artificialmente o núcleo de públicos | Não aplicável | — | — |

## /fonte/ — Compra, conferência e continuidade

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| "Fotografias, preços, cores, tamanhos... podem se perder entre conversas, anotações e fornecedores diferentes." | Comando da missão, item 22 (literal) | APROVADO | Sim | Nenhuma | Não | /fonte/ | Compra, conferência e continuidade |
| Lista WhatsApp / registro / conferência / subtotal / total / prestação de contas | Comando da missão, item 22 (literal) | APROVADO como direção; HIPÓTESE quanto a qualquer módulo nomeado | Sim, sem nomear "Caderno de Compras" ou "Compra Vinculada" | Nomes internos de hipótese (Caderno de Compras, Compra Vinculada) permanecem fora do site público | Não | /fonte/ | Compra, conferência e continuidade |

## /fonte/ — Projetado para o contexto real

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| Uma mão / Em movimento / Madrugada e luz forte / Conexão instável / Interrupção e retomada / Fadiga | Comando da missão, item 23 (literal) | APROVADO como requisito central de desenvolvimento | Sim | Não afirmar que o app final já atende perfeitamente a todos esses estados | VALIDAR EM CAMPO | /fonte/ | Projetado para o contexto real |

## /fonte/ — O que está em estudo

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| "Formas mais avançadas de organizar compras" | Generalização não promocional do comando, item 25, cobrindo hipóteses como Caderno de Compras e Venda Rápida sem nomeá-las | HIPÓTESE | Sim, apenas nesta seção discreta | Nunca mover para outra seção sem reclassificação | Não | /fonte/ | O que está em estudo |
| "Colaboração entre compradores" | Generalização do item 4 ("compras compartilhadas... não deve ser promovido como função aprovada") | HIPÓTESE | Sim, apenas nesta seção discreta | Não nomear "carrinho compartilhado" ou "Compra Vinculada" | Não | /fonte/ | O que está em estudo |
| "Conexão futura com outros sistemas" | Generalização do comando, item 25, evitando citar Viranza ERP como integração confirmada | HIPÓTESE | Sim, apenas nesta seção discreta | Não mencionar Viranza ERP como integração confirmada | Não | /fonte/ | O que está em estudo |
| "Pagamentos permanecerão externos ao Fontê." | Restrição explícita da missão, item 8/25 | APROVADO (restrição obrigatória) | Sim | Nunca anunciar pagamento dentro do Fontê | Não | /fonte/ | O que está em estudo |

## /fonte/ — Status de desenvolvimento e chamada final

| Conteúdo | Fonte | Classificação | Pode ser publicado? | Restrição | Teste de campo necessário | Página | Seção |
|---|---|---|---|---|---|---|---|
| "Ainda não existe uma data pública de lançamento." | Comando da missão, item 26 (literal) | APROVADO | Sim | Não incluir data, nem estimativa | Não | /fonte/ | Status de desenvolvimento |
| "O conhecimento de campo orienta a construção, mas decisões importantes precisam ser testadas..." | Comando da missão, item 26 (literal) | APROVADO | Sim | Reforça que conhecimento do fundador não substitui validação | Não | /fonte/ | Status de desenvolvimento |

## Itens verificados como ausentes do site público (proibidos pela missão)

Plano de Viagem, Caderno de Compras, Venda Rápida, mini-ERP para feirante, QR Code fixo/temporário, Compra Vinculada, Sessão de Compra Vinculada, carrinho compartilhado, registro/conferência bilateral automática, importação/exportação para ERP, integração com Viranza ERP, pagamento dentro do Fontê, disponibilidade em lojas de aplicativo, percentuais ou estatísticas inventadas, telas fictícias do produto. Verificação por busca textual registrada em `docs/FINAL_IMPLEMENTATION_REPORT.md` (adendo da revisão v1).
