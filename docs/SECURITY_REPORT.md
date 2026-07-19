# Relatório de Segurança

## Cabeçalhos HTTP (`site/_headers`, formato Cloudflare Pages)

| Cabeçalho | Valor | Motivo |
|---|---|---|
| `X-Content-Type-Options` | `nosniff` | Evita que o navegador reinterprete o tipo MIME de um arquivo |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Limita vazamento de URL completa para terceiros |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` | Desativa APIs sensíveis não usadas pelo site |
| `X-Frame-Options` | `DENY` | Impede que o site seja carregado dentro de um `<iframe>` de terceiros (clickjacking) |
| `Content-Security-Policy` | ver abaixo | Restringe origens de scripts, estilos, fontes e objetos |

### CSP aplicada

```
default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none';
img-src 'self' data:; font-src 'self'; style-src 'self'; script-src 'self'; form-action 'self'
```

Sem `'unsafe-inline'` em `script-src` ou `style-src`. Todos os estilos inline (`style="..."`) foram removidos e substituídos por classes utilitárias/CSS reais. A auditoria independente de 2026-07-19 corrigiu a tentativa anterior de carregar JSON-LD por `src`, que não fornecia dados estruturados interpretáveis. A home agora usa Microdata no conteúdo visível do rodapé, sem script inline e sem exceção na CSP. A busca por `style="`, scripts inline e atributos `on*=` não encontrou ocorrências.

## Recursos externos

- Nenhuma requisição a domínio externo em nenhuma página (sem Google Fonts, sem CDN de JS/CSS, sem analytics, sem pixels de publicidade) — consistente com `default-src 'self'`.
- Nenhum `<iframe>`, `<object>` ou `<embed>` usado.

## Segredos e caminhos locais

- Nenhuma chave, token ou segredo está presente em nenhum arquivo da pasta `site/`.
- Nenhum caminho local do tipo `C:\...` está presente em nenhum arquivo público — verificado na Fase 15 (busca de termos proibidos).

## Arquivos públicos

- A pasta `site/` contém apenas os arquivos necessários à publicação (páginas, estilos, scripts, ativos de marca copiados, manifestos). Nenhum arquivo de auditoria, relatório interno ou documento de pesquisa de marca foi copiado para dentro de `site/`.
- `docs/` (documentação de processo) permanece **fora** da pasta pública `site/`.

## Formulários

Não existe nenhum formulário no site nesta versão — `form-action 'self'` na CSP é uma medida preventiva para o futuro, não uma proteção de um formulário existente hoje.

## Modo privado

- `robots.txt` bloqueia toda indexação (`Disallow: /`).
- Toda página tem `<meta name="robots" content="noindex, nofollow">`.
- Ver `PUBLICATION_CHECKLIST.md` para os passos de remoção controlada desse modo.

## Testado

A CSP foi verificada por revisão estática de código (nenhum script/estilo inline restante, nenhuma origem externa referenciada). **Não foi testada em navegador real com o header `_headers` efetivamente aplicado**, pois isso depende do deploy real no Cloudflare Pages (localmente, abrir os arquivos via `file://` não aplica cabeçalhos HTTP). Recomenda-se validar a CSP no primeiro deploy de staging, verificando o console do navegador por eventuais bloqueios inesperados antes da publicação pública.

## Adendo — Auditoria independente Codex (2026-07-19)

- As 8 páginas foram carregadas localmente sem erros ou avisos de console.
- Nenhum caminho local ou referência a `docs/`, `auditoria/` ou `backups/` permaneceu nos arquivos públicos verificados.
- Links e recursos relativos foram resolvidos contra o sistema de arquivos sem falhas.
- O teste dos headers reais permanece pendente e não autoriza deploy ou publicação.

## Adendo — Preparação para Cloudflare Pages (2026-07-19)

`site/_headers` foi revisado e corrigido. Detalhamento completo em `docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md`; resumo aqui:

- **CSP apertada** com base em confrontação real (não cópia genérica): `img-src` perdeu `data:` (busca por `data:` em todo `site/` não encontrou nenhum uso); ganhou `frame-src 'none'`, `worker-src 'none'` e `manifest-src 'self'` explícitos (nenhum iframe/object/embed, nenhum Service Worker/Worker, manifest servido da mesma origem). `'unsafe-inline'` continua ausente de `script-src`/`style-src`.
- **Cache-Control adicionado** (não existia antes): `no-cache` para HTML (revalidação sempre, já que os arquivos não são versionados por hash e o site está em fase de iteração pré-lançamento); `max-age` moderado (1h para CSS/JS, 24h para `assets/`) sem `immutable`, exatamente porque os nomes de arquivo não carregam hash de conteúdo.
- **Continua valendo a limitação já registrada acima**: os cabeçalhos reais só podem ser confirmados após um deploy real no Cloudflare Pages — testes locais (`file://` ou servidor estático simples) não aplicam a camada de headers do Cloudflare. Recomenda-se verificar com `curl -I` ou DevTools → Network no primeiro deploy de staging.
- **Pacote de entrega auditado** quanto a segredos e caminhos locais: nenhuma chave, token, segredo ou caminho `C:\...` encontrado; nenhum arquivo de `docs/`, `auditoria/`, `backups/` ou `.git` presente no pacote — confirmado por varredura recursiva. Dois arquivos internos de desenvolvimento (`README.md`, `NAO_INICIAR_SITE_AINDA.md`) que existiam dentro de `site/` foram deliberadamente excluídos do pacote publicável.
- Nenhuma alteração de DNS, domínio, projeto Cloudflare ou publicação foi feita — esta é só a preparação técnica dos arquivos.

## Adendo — Correção pontual: herança duplicada de `Cache-Control` (2026-07-19)

Uma auditoria independente identificou que o `Cache-Control` do bloco global `/*` (`no-cache`) e o `Cache-Control` dos blocos mais específicos (`/styles/*`, `/scripts/*`, `/assets/*`, favicons, `/site.webmanifest`) não eram mutuamente exclusivos. Confirmado contra a documentação oficial vigente do Cloudflare Pages: quando múltiplos blocos casam com a mesma URL e repetem o mesmo nome de cabeçalho, **os valores são unidos por vírgula**, produzindo diretivas contraditórias como `Cache-Control: no-cache, public, max-age=3600, must-revalidate`.

**Correção:** adicionada a linha de remoção `! Cache-Control` (sintaxe oficial) no início de cada um dos 7 blocos específicos, antes do valor pretendido. Validado por simulação programática do algoritmo de correspondência de blocos para 17 rotas representativas — todas resolvem para exatamente um valor de `Cache-Control`, nenhuma contraditória. Nenhum outro cabeçalho de `_headers` estava sujeito ao mesmo problema (nenhum outro nome é redefinido em mais de um bloco). Detalhamento completo em `docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md` §3.3.1.

Pacote de entrega (`pacote-cloudflare-pages-2026-07-19/` e `.zip`) recriado integralmente com o `_headers` corrigido; 52/52 hashes conferidos de novo contra `site/`. `noindex,nofollow` e `robots.txt` inalterados. Nenhum upload, deploy, publicação, commit, push ou alteração de DNS.
