> **Arquivado em 2026-07-19** durante a preparação do repositório para GitHub. Este arquivo vivia em `site/README.md` — um README de desenvolvimento dentro da pasta publicável, o que não é apropriado para um diretório que o Cloudflare Pages serve publicamente. Movido para cá com o conteúdo original preservado sem alteração. As instruções atuais para rodar o site e entender a estrutura do repositório estão no `README.md` da raiz do projeto.

---

# Site Institucional Viranza — v1

Site estático (HTML5 + CSS + JavaScript mínimo), sem build, sem dependências externas, sem backend.

## Status atual

**Modo privado.** Todas as páginas têm `<meta name="robots" content="noindex, nofollow">` e `robots.txt` bloqueia toda indexação. Ver `../docs/PUBLICATION_CHECKLIST.md` antes de tornar o site público.

## Como visualizar localmente

Abra `index.html` diretamente no navegador (duplo clique ou `file://.../site/index.html`) — todas as páginas, exceto `404.html`, usam caminhos relativos e funcionam sem servidor.

Para ver `404.html` corretamente (ele usa caminhos absolutos de raiz, necessário para funcionar em qualquer URL não encontrada no Cloudflare Pages), sirva a pasta com um servidor local simples, por exemplo:

```
python -m http.server --directory site 8080
```

e acesse `http://localhost:8080/404.html`.

## Estrutura

- `index.html`, `fonte/`, `erp/`, `sobre/`, `contato/`, `privacidade/`, `termos/`, `404.html` — páginas.
- `assets/brand/` — SVGs oficiais da Viranza e do Fontê (cópias das referências auditadas, não os arquivos originais).
- `styles/` — CSS modular (reset, tokens, tipografia, marca, layout, componentes, páginas, utilitários).
- `scripts/site.js` — aprimoramento progressivo mínimo; todo o conteúdo funciona sem JavaScript.
- `_headers` — cabeçalhos de segurança para Cloudflare Pages.

## Identidade

Duas identidades coexistem de forma isolada: Viranza (institucional, dominante) e Fontê (produto, território isolado em `.fonte-scope`). Ver `../auditoria/relatorios/governanca-viranza-e-fonte.md` para as regras completas de separação.

## Documentação de implementação

Toda a documentação de processo (baseline, inventário de ativos, matrizes de conteúdo/funcionalidade, relatórios de acessibilidade/performance/responsividade/segurança) está em `../docs/`, fora desta pasta pública.
