# Viranza — Site Institucional

Site institucional estático da Viranza: HTML5 semântico, CSS modular e JavaScript mínimo de aprimoramento progressivo. Sem build, sem backend, sem dependências externas.

A Viranza é a marca institucional. Dois produtos são apresentados a partir dela, cada um com posicionamento e identidade próprios:

- **Fontê** — apoio à compra física no comércio do Brás, em desenvolvimento.
- **Viranza ERP** — plataforma de gestão para o varejo, em desenvolvimento.

## Status: modo privado

**Este site está em `noindex,nofollow` e `robots.txt` bloqueia toda indexação.** Não é uma decisão temporária por esquecimento — é o estado esperado até que um humano aprove explicitamente a publicação. Antes de remover esse modo, siga o checklist completo em [`docs/PUBLICATION_CHECKLIST.md`](docs/PUBLICATION_CHECKLIST.md).

## Estrutura do repositório

```
site/     — diretório publicável (fonte de verdade para o Cloudflare Pages)
docs/     — documentação de processo, relatórios e histórico (não publicado)
AGENTS.md — regras permanentes para agentes/automação trabalhando neste repositório
```

`site/` é autossuficiente: contém tudo que é necessário para servir o site (páginas, estilos, script, ativos de marca, `robots.txt`, `sitemap.xml`, `_headers`). Nada fora de `site/` é necessário em tempo de execução.

## Como servir localmente

A maioria das páginas funciona abrindo `site/index.html` direto no navegador (`file://`), pois usam caminhos relativos. A página `site/404.html` usa caminhos absolutos a partir da raiz (necessário para funcionar em qualquer profundidade de URL no Cloudflare Pages) e só resolve corretamente servida por HTTP real:

```
python -m http.server --directory site 8080
```

e acesse `http://localhost:8080/`.

## Publicação

O diretório de saída publicável é **`site/`**. Hospedagem planejada: Cloudflare Pages. Ver [`docs/GITHUB_CLOUDFLARE_WORKFLOW.md`](docs/GITHUB_CLOUDFLARE_WORKFLOW.md) para o fluxo de integração via GitHub e [`docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md`](docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md) para a preparação técnica já validada (cabeçalhos, cache, pacote de upload manual alternativo).

**Não publique nem remova o `noindex` sem seguir [`docs/PUBLICATION_CHECKLIST.md`](docs/PUBLICATION_CHECKLIST.md) até o fim.**

## Documentação

Todo o histórico de implementação, auditorias, relatórios de acessibilidade/segurança/responsividade e matrizes de conteúdo está em [`docs/`](docs/).
