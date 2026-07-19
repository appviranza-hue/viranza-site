# Script de implementação controlada no Fontê

TÍTULO:

FONTÊ - INTEGRAÇÃO CONTROLADA DO KIT DE MARCA P8.2B

Trabalhe exclusivamente em:

`C:\Projetos\Fonte`

É proibido acessar qualquer outro projeto.

## Objetivo

Integrar o pacote `fonte-brand-kit-p8-2b-candidate` como nova base candidata de marca, sem apagar a identidade anterior antes da revisão visual.

## Regras

1. Ler `CLAUDE.md`, `PROJECT_RULES.md`, `DECISIONS.md`, acompanhamento e registro de execução.
2. Inspecionar a arquitetura real do repositório antes de escolher os destinos.
3. Não instalar dependências.
4. Não alterar funcionalidades do produto.
5. Não redesenhar o símbolo.
6. Não modificar os SVGs do pacote silenciosamente.
7. Não usar laranja, verde, amarelo ou vermelho no logotipo.
8. Em fundo claro, usar `#384FD1`.
9. Em fundo escuro, usar `#8B97FF` ou branco.
10. Em 16-24 CSS px, usar a versão Micro.
11. Em 32 CSS px ou mais, usar a versão Master.
12. Não ampliar a versão Micro em wordmark, placas ou splash.
13. Não fazer push.
14. Não declarar a marca juridicamente aprovada.

## Integração recomendada

Criar uma pasta isolada equivalente a:

`prototipo-campo/assets/brand/fonte/`

Copiar para ela:

- `assets/svg/`;
- `assets/png/`;
- `assets/platform/`;
- `brand-tokens.css`;
- `brand-tokens.json`;
- `README.md`;
- `docs/IMPLEMENTACAO.md`.

Caso a estrutura oficial possua outro diretório de assets, usar o local coerente e documentar a decisão.

## Primeira aplicação

Aplicar inicialmente somente em uma rota ou modo de revisão:

- cabeçalho;
- tela de abertura;
- favicon;
- ícone interno;
- exemplo de tema claro;
- exemplo de tema escuro.

Não substituir todas as aplicações antigas antes da aprovação visual da revisão.

## Acessibilidade

- wordmark visível: `alt="Fontê"`;
- símbolo decorativo ao lado do nome: `alt=""`;
- nunca usar apenas o logotipo como rótulo de botão;
- respeitar redução de movimento;
- manter contraste por tema;
- verificar 360x800, 390x844, 412x915 e 430x932.

## Testes

Executar:

1. carregamento de todos os SVGs;
2. transparência dos PNGs;
3. favicon 16 e 32 px;
4. Master e Micro lado a lado em escala real;
5. tema claro e escuro;
6. ausência de erros de console;
7. ausência de referências quebradas;
8. navegação existente sem regressão;
9. captura visual da aplicação da marca.

## Relatório

Informar:

1. raiz e branch;
2. arquivos lidos;
3. caminho escolhido para os assets;
4. arquivos copiados;
5. aplicações alteradas;
6. regra Master/Micro implementada;
7. resultados dos testes;
8. capturas geradas;
9. limitações;
10. confirmação de nenhum acesso a outro projeto;
11. confirmação de nenhum push;
12. confirmação de que a marca permanece candidata até campo e anterioridade.
