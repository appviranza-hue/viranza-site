# Matriz Funcional — Viranza ERP

Mapeamento dos 10 grupos funcionais (cobrindo as 37 áreas do catálogo mestre, item 26 da missão) para o que está publicado em `/erp/#catalogo`. O texto completo de cada área está no HTML; esta matriz resume status e restrições.

| # | Grupo público | Status técnico declarado | Status público exibido | Local na página | Restrição pública aplicada |
|---|---|---|---|---|---|
| 1 | Produtos e cadastro inteligente | Presente + Centro de Qualidade em evolução | "Presente na plataforma em desenvolvimento" | `#catalogo` grupo 1 | Centro de Qualidade marcado como evolução, não concluído |
| 2 | Estoque e inventário | Presente e em validação | "Presente e em validação" | grupo 2 | Nota de validação de fluxos críticos |
| 3 | Vendas, PDV, recibos e atendimento | Presente e em validação | "Presente e em validação" | grupo 3 | Fidelidade avançada no PDV marcada como evolução |
| 4 | Clientes, CRM, crediário e condicionais | Presente e em validação | "Presente e em validação" | grupo 4 | Nenhuma análise automática de crédito ou cobrança automática anunciada |
| 5 | Compras, fornecedores, Brás, importação e fiscal | Parte integrada, parte em validação | "Parte integrada, parte em validação" | grupo 5 | Sem emissão fiscal completa; sem garantia de leitura perfeita de documentos |
| 6 | Financeiro, precificação, vendedores e equipe | Presente e em validação | "Presente e em validação" | grupo 6 | Sem conciliação completa; sem certificação integral de comissões; sem contabilidade completa |
| 7 | Dashboard, inteligência, IA e automação | Parte presente, parte validação, parte evolução | "Parte presente, parte em validação e parte em evolução" | grupo 7 | IA nunca apresentada como concluída em todos os módulos ou autônoma |
| 8 | Etiquetas, impressão e hardware | 50×75mm validado fisicamente; demais em validação | "50 × 75 mm validado fisicamente; demais fluxos em validação por equipamento" | grupo 8 | Apenas Elgin L42 Pro Full / 50×75mm citada como prova; nenhuma outra impressora ou formato anunciado |
| 9 | Segurança, atividades, backup, ajuda e continuidade | Parte presente, parte reconstrução, parte evolução | "Parte presente, parte em reconstrução e parte em evolução" | grupo 9 | Sem promessa de restauração garantida; sem suporte remoto completo |
| 10 | Fidelidade, comunicação, configurações e evolução | Versão básica presente; avançado em evolução | "Versão básica presente; funções avançadas em evolução" | grupo 10 | Sem cashback integrado; sem WhatsApp automático; sem white-label completo |

## Cobertura

Todas as 37 áreas funcionais listadas no comando da missão (seção 26) estão representadas dentro dos 10 grupos acima — nenhuma foi omitida. A contagem de sub-itens (ex.: "lista de produtos", "filtros", "cadastro" etc.) está preservada integralmente no HTML de cada grupo (`erp/index.html`), não resumida ou reduzida.

## Protagonismo do cadastro por foto

Conforme item 41 (critérios de aceite), a Seção 3 da página ERP ("Transforme uma foto em um cadastro pronto para revisão") tem destaque próprio antes do catálogo completo, com a jornada de 5 passos e a frase de princípio "A IA prepara. Você revisa e decide." — não é apenas mais um item de lista.

## IA com revisão humana explícita

A Seção 6 ("Inteligência aplicada à operação. Decisões sob seu controle.") declara explicitamente os princípios: assistência, explicação, revisão humana, permissões, nenhum efeito crítico silencioso — e fecha com "A inteligência ajuda a preparar, interpretar e recomendar. A decisão continua sendo sua." A grade visual foi limitada a seis contextos operacionais; "Suporte" foi retirado desse conjunto para não sugerir uma capacidade equivalente enquanto orientação e diagnóstico permanecem em evolução.

## Teste pendente

Nenhum teste funcional de backend/produto real foi executado (não há backend nesta versão — é um site institucional estático). "Teste pendente" aqui se refere a: confirmação humana de que a descrição textual de cada área corresponde ao estado real do produto Viranza ERP (fora do escopo desta missão, que constrói apenas o site).
