# Handoff Mestre — Site Viranza para Codex

**Versão:** 1.0  
**Data:** 2026-07-19  
**Repositório:** `C:\Projetos\viranza-site`  
**Publicação:** prévia privada; manter `noindex,nofollow`.

## 1. Objetivo

Este documento transfere ao Codex o contexto necessário para continuar o site Viranza sem reconstruir o trabalho já feito pelo Claude.

O Codex deve:
1. ler este documento e o `AGENTS.md`;
2. inspecionar o repositório e os relatórios;
3. auditar antes de alterar;
4. corrigir autonomamente problemas objetivos;
5. não publicar, não fazer deploy e não remover `noindex`;
6. parar apenas diante de risco destrutivo, conflito estratégico ou decisão humana indispensável.

## 2. Estado atual conhecido

O Claude já implementou o site e realizou uma revisão específica do Fontê.

Segundo o relatório exibido ao usuário:
- `site/index.html`: bloco Fontê da home reescrito;
- `site/fonte/index.html`: página Fontê reestruturada em 12 seções;
- metadados da página Fontê atualizados;
- componentes conceituais criados sem telas fictícias;
- `docs/CONTENT_MATRIX.md`, `docs/FINAL_IMPLEMENTATION_REPORT.md`, `docs/RESPONSIVE_REPORT.md` e `docs/PUBLICATION_CHECKLIST.md` atualizados;
- criado `docs/FONTE_PUBLIC_CONTENT_MATRIX.md`;
- hipóteses internas não aprovadas excluídas ou reclassificadas;
- HTML verificado, com um H1 por página e sem IDs duplicados;
- links relativos verificados;
- screenshots salvos em `auditoria/fonte-content-revision-v1/`;
- `noindex,nofollow` mantido;
- nenhum deploy, commit ou push realizado;
- backup preservado.

O Codex deve verificar tudo no repositório e não tratar esse resumo como prova absoluta.

## 3. Fontes de verdade

Ordem:
1. arquivos e comportamento reais do repositório;
2. relatórios recentes em `docs/` e `auditoria/`;
3. este documento;
4. inventário funcional mais recente do Viranza ERP;
5. manual oficial do Fontê;
6. pacotes e relatórios de identidade;
7. materiais históricos.

Se houver conflito, prefira a fonte mais recente e comprovável, registre o problema e só pare se isso afetar estratégia, marca, promessa pública ou arquitetura.

## 4. Arquitetura institucional

### Viranza
Empresa e marca institucional.

Posicionamento:
> Tecnologia construída a partir do comércio real.

### Fontê
Produto gratuito, independente e endossado.

Assinatura:
> Fontê, desenvolvido pela Viranza.

Não é módulo do ERP, mini-ERP aprovado, marketplace genérico ou funil publicitário disfarçado.

### Viranza ERP
Plataforma profissional de gestão.

Posicionamento:
> Da foto à decisão, toda a operação da sua loja conectada.

Especialização:
> Construído inicialmente para a complexidade da moda. Preparado para evoluir com o varejo.

Princípio:
> A IA prepara. Você decide.

## 5. Governança visual

Viranza domina domínio, cabeçalho, rodapé, favicon, metadados, navegação e páginas institucionais.

Fontê possui página, seção, wordmark, símbolo e tokens próprios, isolados.

Proibido:
- fundir símbolos;
- reconstruir logotipos;
- criar logotipo do ERP;
- misturar tokens;
- declarar registro ou exclusividade jurídica;
- copiar identidade interna de outro produto.

## 6. Contexto funcional oficial do Fontê

O Fontê deve apoiar a compra física no Brás, incluindo:
- preparação da viagem;
- localização em ruas, galerias, shoppings, corredores e boxes;
- decisão sobre onde entrar;
- planejado versus confirmado;
- fornecedores e catálogos;
- fotos de produtos;
- consulta de preço, cores, tamanhos e grades;
- compartilhamento por WhatsApp;
- aprovação por outra pessoa;
- retorno ao fornecedor;
- quantidades, subtotais e conferência;
- organização de várias compras;
- prestação de contas;
- reencontro do fornecedor.

Públicos iniciais:
1. comprador;
2. feirante;
3. assessoria.

Fluxos estáveis:
1. preparação manual da viagem;
2. busca e decisão sobre entrar numa rua;
3. mapa e próxima parada;
4. fornecedor e catálogo;
5. presença e catálogo do dia do feirante.

Hipóteses que não podem ser promovidas como MVP:
- Plano de Viagem;
- Caderno de Compras;
- Venda Rápida;
- mini-ERP;
- QR fixo ou temporário;
- Compra Vinculada;
- Sessão de Compra Vinculada;
- carrinho compartilhado;
- integração com ERPs;
- pagamento dentro do Fontê.

Pagamento permanece externo.

Condições de uso:
- uma mão ocupada;
- movimento;
- madrugada;
- luz forte;
- fadiga;
- carrinho pesado;
- excesso de estímulos;
- pressa;
- interrupções;
- conexão instável;
- aparelhos pequenos;
- retomada posterior.

Estados relevantes:
- normal;
- carregando;
- vazio;
- erro;
- sem internet;
- aguardando sincronização;
- conteúdo antigo;
- cobertura parcial;
- permissão negada;
- sucesso;
- conflito.

Classificações internas:
- APROVADO;
- HIPÓTESE;
- PENDENTE;
- VALIDAR EM CAMPO;
- RECOMENDAÇÃO;
- NÃO COMPROVADO.

## 7. Direção de experiência do Fontê

Direção provisória:
> Tecnologia Urbana Premium

Premium significa precisão, confiança, rapidez, clareza, acabamento, controle, legibilidade e consistência.

Não significa luxo, elitismo, preto com dourado ou ostentação.

Evitar:
- toldos e tendas;
- bege, marrom e sépia predominantes;
- estética artesanal;
- emojis como sistema;
- aparência antiga;
- caricatura do comércio popular;
- excesso de cartões, cápsulas e sombras;
- glassmorphism;
- visual de ERP adaptado ao celular;
- linguagem infantil.

O conteúdo principal deve dominar:
- mapa;
- produto;
- fotografia;
- preço;
- quantidade;
- localização;
- recência;
- próxima ação;
- total.

## 8. Contexto funcional do Viranza ERP

O inventário mestre possui 37 áreas com diferentes estados.

Pode receber destaque, com linguagem honesta:
- produtos, cores, tamanhos, grades e variantes;
- AI Product Studio com revisão humana;
- estoque e inventário;
- PDV;
- clientes e CRM;
- crediário;
- condicionais;
- compras e fornecedores;
- compras no Brás;
- etiquetas 50 × 75 mm em duas colunas;
- financeiro;
- vendedores;
- backup.

Exigem status de validação ou evolução:
- importação XML, PDF/DANFE, imagem, ZIP e múltiplos arquivos;
- inteligência de vendas;
- dashboard e Central de Comando;
- automações;
- precificação;
- restauração;
- comissões;
- relatórios avançados;
- Centro de Qualidade;
- Central de Saúde;
- fidelidade avançada;
- comunicação;
- notificações avançadas;
- suporte e diagnóstico;
- white-label.

Proibido afirmar:
- emissão fiscal completa;
- IA concluída em todos os módulos;
- automação total;
- qualquer impressora;
- etiqueta 80 × 25 aprovada;
- cashback avançado integrado;
- WhatsApp automático completo;
- relatórios avançados concluídos;
- white-label completo;
- backup infalível;
- segurança certificada;
- conciliação ou contabilidade completa.

Prova objetiva permitida:
> Etiqueta 50 × 75 mm em duas colunas, validada fisicamente com a Elgin L42 Pro Full.

## 9. Arquitetura pública

- `/`
- `/fonte/`
- `/erp/`
- `/sobre/`
- `/contato/`
- `/privacidade/`
- `/termos/`
- `/404.html`

A home apresenta Viranza antes dos produtos.

A página Fontê deve explicar utilidade operacional real sem prometer hipóteses.

A página ERP deve mostrar cadastro por foto, moda, jornada conectada, IA assistiva, dashboard, catálogo funcional, operação física, segurança, transparência e expansão.

## 10. Voz e conteúdo

A comunicação deve ser clara, humana, prática, profissional e transparente.

Evitar:
- “o mais completo”;
- “líder de mercado”;
- “revolucione”;
- “100% automatizado”;
- “resultado garantido”;
- clientes, métricas, datas, preços ou integrações inventadas.

## 11. Regras técnicas

- site estático;
- HTML semântico;
- CSS modular;
- JavaScript mínimo;
- sem backend;
- sem banco;
- sem analytics e pixels inicialmente;
- sem dependências externas desnecessárias;
- conteúdo essencial sem JavaScript;
- acessibilidade e responsividade estruturais;
- sem telas fictícias;
- sem fotos genéricas.

Manter:
- `noindex,nofollow`;
- `robots.txt` bloqueado;
- nenhuma publicação;
- nenhum push;
- nenhum caminho local público;
- nenhum documento interno em `site/`.

## 12. Documentos a localizar

- `AGENTS.md`;
- `docs/IMPLEMENTATION_BASELINE.md`;
- `docs/CONTENT_MATRIX.md`;
- `docs/FUNCTIONAL_MATRIX.md`;
- `docs/FONTE_PUBLIC_CONTENT_MATRIX.md`;
- `docs/ASSET_MANIFEST.md`;
- `docs/ACCESSIBILITY_REPORT.md`;
- `docs/PERFORMANCE_REPORT.md`;
- `docs/RESPONSIVE_REPORT.md`;
- `docs/SECURITY_REPORT.md`;
- `docs/PUBLICATION_CHECKLIST.md`;
- `docs/FINAL_IMPLEMENTATION_REPORT.md`;
- relatórios de marca;
- auditorias e screenshots;
- backups.

Se algo não existir, registrar a ausência.

## 13. Próxima missão do Codex

Objetivo:
Auditar a implementação atual e continuar apenas com correções objetivas, sem reconstruir do zero.

Ordem:
1. confirmar diretório e Git;
2. ler `AGENTS.md` e este handoff;
3. inventariar páginas e assets;
4. ler relatórios;
5. executar o site localmente;
6. auditar home, `/fonte/` e `/erp/`;
7. verificar promessas indevidas;
8. testar responsividade;
9. testar acessibilidade;
10. verificar console, links e recursos;
11. confirmar noindex e ausência de publicação;
12. corrigir problemas objetivos de baixo risco;
13. atualizar relatórios;
14. entregar resumo final.

Não fazer:
- reconstrução total;
- copy genérica;
- promoção de hipóteses;
- funções inventadas;
- telas fictícias;
- remoção de backups;
- comandos destrutivos;
- publicação.

Parar apenas para:
- decisão de marca;
- conflito de fonte;
- alteração jurídica;
- remoção relevante de conteúdo aprovado;
- mudança de arquitetura;
- ação destrutiva;
- credencial externa;
- risco de publicação.

## 14. Critérios de aceite

- Viranza compreendida antes dos produtos;
- Fontê e ERP distintos;
- Fontê explicado pela utilidade operacional;
- hipóteses não promovidas;
- famílias do ERP representadas;
- status honestos;
- nenhuma promessa inventada;
- identidade preservada;
- noindex mantido;
- links funcionando;
- sem erros relevantes;
- sem rolagem horizontal real;
- teclado e foco funcionais;
- conteúdo essencial sem JS;
- nenhum arquivo interno publicado;
- relatórios atualizados;
- backup preservado.

## 15. Autonomia

Trabalhe continuamente dentro do repositório.

Não interrompa para leitura, busca, edição comum, testes, screenshots, atualização de relatórios ou correções reversíveis.

Interrompa apenas nos riscos estratégicos descritos acima.
