# Preparação para Cloudflare Pages (2026-07-19)

Preparação técnica do site institucional Viranza para hospedagem no Cloudflare Pages (plano gratuito), sem criar projeto, sem enviar arquivos, sem alterar DNS e sem publicar. A ativação final é manual e depende de decisão humana.

## 1. Contexto recebido

- Domínio definitivo: `viranza.com.br`. Endereço principal planejado: `https://www.viranza.com.br`.
- Domínio migrando do DNS do Registro.br para a Cloudflare. Nameservers configurados: `anahi.ns.cloudflare.com` e `jobs.ns.cloudflare.com`. Zona ainda em propagação.
- Hospedagem inicial: plano gratuito do Cloudflare Pages.
- Nenhum e-mail, subdomínio ou serviço externo ativo hoje.

Nenhum desses fatos foi alterado por esta missão — são apenas o pano de fundo que orientou as decisões abaixo.

## 2. Estado confirmado antes de editar

- Diretório: `C:\Projetos\viranza-site`. Git: branch `main`, 1 commit (`b0516e5 Initial commit`), nenhum arquivo desta missão estava commitado antes de começar.
- Backup completo criado em `backups/cloudflare-pages-preparation-2026-07-19-20260719-152502/` (cópia de `site/` inteiro + `docs/SECURITY_REPORT.md`, `docs/PUBLICATION_CHECKLIST.md`, `docs/FINAL_IMPLEMENTATION_REPORT.md`) antes de qualquer alteração.
- Auditoria do estado existente: `site/_headers` já existia com um bom conjunto de cabeçalhos de segurança (ver `docs/SECURITY_REPORT.md`), mas sem nenhuma diretiva de cache. `site/_redirects` não existia. `site/404.html` já usa caminhos absolutos a partir da raiz (`/...`), correto para funcionar em qualquer profundidade de URL não encontrada. `site/robots.txt` já bloqueia tudo (`Disallow: /`). `sitemap.xml` e as tags `canonical`/`og:url` de todas as páginas **já apontavam para `https://www.viranza.com.br`** — nenhum ajuste de endereço canônico foi necessário, pois o domínio placeholder usado desde a implementação inicial já era o domínio definitivo.
- `site/` continha dois arquivos de uso interno do desenvolvimento (`README.md`, `NAO_INICIAR_SITE_AINDA.md`) que nunca foram pensados para ficar publicamente acessíveis em produção — tratados na montagem do pacote (seção 4).

## 3. `site/_headers` — corrigido

Formato Cloudflare Pages (bloco de caminho seguido de linhas de cabeçalho indentadas), validado programaticamente (8 blocos de caminho, todas as linhas de cabeçalho no formato `Nome: valor`, arquivo com 948 bytes, bem abaixo do limite de 100 KiB por arquivo `_headers`).

### 3.1 Cabeçalhos de segurança (mantidos, já corretos)

| Cabeçalho | Valor | Confrontado com |
|---|---|---|
| `X-Content-Type-Options` | `nosniff` | Nenhum recurso depende de sniffing de tipo MIME |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Nenhum link externo sensível |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` | Nenhuma dessas APIs é usada |
| `X-Frame-Options` | `DENY` | Nenhum uso legítimo de iframe do site em terceiros |

### 3.2 CSP — apertada com base no uso real de recursos

Antes: `default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; img-src 'self' data:; font-src 'self'; style-src 'self'; script-src 'self'; form-action 'self'`

Depois: `default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; frame-src 'none'; worker-src 'none'; manifest-src 'self'; img-src 'self'; font-src 'self'; style-src 'self'; script-src 'self'; form-action 'self'`

Mudanças e evidência (buscas em todo `site/`):

- **`img-src 'self' data:` → `img-src 'self'`**: busca por `data:` em todos os `.html`/`.css` não encontrou nenhuma ocorrência — nenhuma imagem embutida como data URI existe hoje. `data:` era uma permissão não utilizada; removida.
- **`+ frame-src 'none'`**: busca por `<iframe`, `<object`, `<embed` não encontrou nenhuma ocorrência — reforça explicitamente o que `frame-ancestors 'none'` já impede na direção oposta.
- **`+ worker-src 'none'`**: `scripts/site.js` não registra nenhum Service Worker nem cria `new Worker(...)` — confirmado por leitura do arquivo (53 linhas, só manipula `<details>` e o ano do rodapé).
- **`+ manifest-src 'self'`**: `site.webmanifest` é referenciado via `<link rel="manifest">` a partir da mesma origem; a diretiva explícita documenta essa dependência em vez de depender do fallback silencioso de `default-src`.
- **`font-src 'self'`, `style-src 'self'`, `script-src 'self'` mantidos sem `'unsafe-inline'`**: confirmado (de novo) que não há `style="..."`, `<style>` inline, `<script>` inline nem atributos `on*=` em nenhuma página.

Nenhuma diretiva foi copiada de forma genérica — cada uma foi confrontada com o código real antes de decidir.

### 3.3 Cache — adicionado (não existia antes), corrigido em 2026-07-19 (correção pontual)

Os arquivos de CSS/JS/SVG do site **não têm hash no nome** (ex.: `styles/components.css`, não `components.a1b2c3.css`), então um `Cache-Control` agressivo com `immutable` seria inseguro: uma edição futura não invalidaria o cache do navegador do visitante. Por isso:

- **HTML** (regra padrão em `/*`): `Cache-Control: no-cache` — sempre revalida, garante que uma correção publicada apareça na próxima visita.
- **`/styles/*`, `/scripts/*`**: `Cache-Control: public, max-age=3600, must-revalidate` (1 hora) — ganho de cache moderado sem risco de servir uma versão desatualizada por muito tempo.
- **`/assets/*`, favicons, `/site.webmanifest`**: `Cache-Control: public, max-age=86400, must-revalidate` (24 h para `/assets/*`) ou 1 hora (`site.webmanifest`) — ativos de marca mudam raramente, mas continuam sem `immutable`.

**Limitação já documentada em `docs/SECURITY_REPORT.md` e que continua valendo**: não é possível verificar localmente se o Cloudflare aplica esses cabeçalhos exatamente como escrito (`file://` e o servidor Node usado nos testes locais não simulam a camada de headers do Cloudflare Pages). Recomenda-se conferir os cabeçalhos reais (`curl -I` ou DevTools → Network) no primeiro deploy de staging, antes de qualquer tráfego público.

#### 3.3.1 Correção pontual — herança duplicada de `Cache-Control` (2026-07-19)

**Achado de auditoria independente:** a versão original desta seção definia `Cache-Control: no-cache` no bloco global `/*` e um `Cache-Control` diferente em cada bloco mais específico (`/styles/*`, `/scripts/*`, `/assets/*`, favicons, `/site.webmanifest`), sem remover o valor herdado do bloco global antes. Confirmado contra a documentação oficial vigente do Cloudflare Pages (`developers.cloudflare.com/pages/configuration/headers/`): quando uma URL casa com múltiplos blocos e o mesmo nome de cabeçalho é definido mais de uma vez, **os valores são unidos por vírgula** — não há "o mais específico vence" para cabeçalhos repetidos sem remoção explícita. Isso produziria, por exemplo, `Cache-Control: no-cache, public, max-age=3600, must-revalidate` para `/styles/components.css` — uma diretiva contraditória (pede para nunca cachear e para cachear por 1h ao mesmo tempo), que navegadores/CDNs tratam de forma imprevisível.

**Correção aplicada:** adicionada a linha `! Cache-Control` (sintaxe oficial de remoção — ponto de exclamação seguido de espaço e do nome do cabeçalho) no início de cada um dos 7 blocos mais específicos, imediatamente antes do `Cache-Control` pretendido, limpando o valor herdado do bloco `/*` antes de definir o novo:

```
/styles/*
  ! Cache-Control
  Cache-Control: public, max-age=3600, must-revalidate
```

(mesmo padrão repetido em `/scripts/*`, `/assets/*`, `/favicon.svg`, `/favicon.ico`, `/apple-touch-icon.png` e `/site.webmanifest`.)

**Validação da correção:** simulação programática do algoritmo de correspondência de blocos + acumulação/remoção de cabeçalhos descrito pela documentação oficial, para as 17 rotas representativas do site (7 páginas HTML + 404 + CSS + JS + SVG de marca + 4 favicons/manifest + `robots.txt` + `sitemap.xml`). **Resultado: todas as 17 rotas resolvem para exatamente um valor de `Cache-Control`, nenhuma contraditória.** Nenhum outro cabeçalho foi afetado (nenhum deles é redefinido em mais de um bloco).

Nenhum texto, HTML, CSS além de `_headers`, JavaScript, marca ou função de produto foi alterado nesta correção pontual — apenas as 7 linhas `! Cache-Control` foram adicionadas.

## 4. `site/_redirects` — avaliado, não criado

Nenhuma regra seria seguramente implementável agora:

- O único redirecionamento efetivamente necessário no futuro é `viranza.com.br` → `https://www.viranza.com.br` (apex → www). Isso é um redirecionamento **entre domínios**, não uma regra de caminho dentro de um único site — no Cloudflare, isso normalmente é feito por **Bulk Redirects / Redirect Rules no nível da zona DNS**, ou por um `_redirects` com regra condicional por `Host` **somente se** o domínio apex for anexado ao mesmo projeto Pages que serve `www`. Nenhuma dessas duas arquiteturas foi decidida ainda (a zona ainda está propagando), então criar a regra agora seria adivinhar uma decisão de infraestrutura que cabe ao usuário. Documentado como pendência na seção 8.
- Não há URLs legadas, maiúsculas/minúsculas inconsistentes ou caminhos antigos que precisem de redirecionamento — o site é novo, todas as páginas já usam a mesma convenção de URL (`/pagina/` com barra final).
- Regras de redirecionamento não afetariam os testes locais (servidor estático local ignora `_redirects`), então não há conflito com "não crie redirecionamentos que dificultem os testes locais" — mas, na ausência de necessidade comprovada, nenhuma foi criada.

## 5. Pacote de entrega

**Local:** `pacote-cloudflare-pages-2026-07-19/` (pasta) e `pacote-cloudflare-pages-2026-07-19.zip` (arquivo), ambos na raiz do repositório, **fora** de `site/`.

**Conteúdo:** cópia exata de `site/`, **menos** `README.md` e `NAO_INICIAR_SITE_AINDA.md` (notas internas de desenvolvimento, nunca destinadas ao público). 52 arquivos. Nenhum arquivo de `docs/`, `auditoria/`, `backups/` ou `.git` está presente — confirmado programaticamente (varredura recursiva por esses nomes de pasta, zero ocorrências).

**Pacote recriado integralmente em 2026-07-19** após a correção pontual de `_headers` (seção 3.3.1). Único arquivo com hash diferente do inventário original: `_headers` (948 → 1074 bytes, pelas 7 linhas `! Cache-Control` adicionadas). Todos os outros 51 arquivos permanecem byte a byte idênticos.

**Hash do ZIP (SHA-256), após a correção:** `c3d8ac71b9ab0d561c6bae71ae7213d0fb353ce215a60875cd23a8a4c62ec34d`

~~Hash anterior à correção (obsoleto, mantido apenas para rastreabilidade): `27026c380842bf25779b06fe28e0c63689c238e6ee92b2de4cbcdb413ea3c321`~~

### 5.1 Inventário completo (arquivo, tamanho em bytes, SHA-256) — atualizado após a correção pontual

```
404.html                                                     2517  a2577a0e7617720e87b74c558485e54ebd5d1907e642b562741cb398fae8f71c
_headers                                                     1074  328d5bbc74d38906e4e3b13aaf7e98fdb8331e804fe854fc1b97b7d5bfe13345
apple-touch-icon.png                                         6390  bbec3753f0c86402d4cb2a2ee1d1c1265c03748a1cf0b378730628fe6fc76b60
assets/brand/fonte/fonte-symbol-master-black.svg             2864  9199c302a4bd7e1a31e98cda8d61f699e984c00168b9a81504120333093c863d
assets/brand/fonte/fonte-symbol-master-currentcolor.svg      2868  378549ff41c467d93216b749b14586fac0db5ea4915f4d9e3b35356022e4e4bf
assets/brand/fonte/fonte-symbol-master-indigo-light.svg      2871  373e5624123b70b003a7eda5aaa652736e993dd10b244e709cea4f229824c28a
assets/brand/fonte/fonte-symbol-master-indigo.svg            2865  7c714243da56248dc978e2ddbead01e8a49d535fda6728d501a5361647fd123d
assets/brand/fonte/fonte-symbol-master-white.svg             2864  54779a9ac58382ada71d9cbe74bfb4aff7ef5b2c0909184a4b6a344bb8eb9868
assets/brand/fonte/fonte-symbol-micro-currentcolor.svg       2759  783fb46e0ba0ea76bf9ba5f4e9f77699f11833da713bb26044d96c4d9703bdeb
assets/brand/fonte/fonte-wordmark-black.svg                  3763  7864ce81896eb0b14622af0a6527cdbdcc184f4effed8e7a0e074055c2efd479
assets/brand/fonte/fonte-wordmark-indigo-light.svg           3763  d407c625d54592f54795a7ff2f48ce3e9e5a04a5e8f00d9f3782b1eb67b01d3a
assets/brand/fonte/fonte-wordmark-indigo.svg                 3763  800e992fdfd7220ff9d213b23f33198cc3781c23e208bef3be8538cf428341a8
assets/brand/fonte/fonte-wordmark-lockup-indigo.svg         14924  feab6fb4616adee76adbd1a40c801a21a725fac52b122cfc3e14996ab051b4ab
assets/brand/fonte/fonte-wordmark-lockup-white.svg          14924  9dc978dc2df12daf9c9ef40dc46659e5406bd4998bba76e23660673dc13c1e47
assets/brand/fonte/fonte-wordmark-white.svg                  3763  89de33f3e06af4ebd246670b303c3d265359ac7ec840c29096794e0d317cf09e
assets/brand/viranza/viranza-lockup-slogan-color.svg         8746  679ee91c01e34198912d2f000e9eefa6eba98bc52bc077e6b0b2d15259e5f3ad
assets/brand/viranza/viranza-lockup-slogan-negative.svg      8755  71629ec78bb08a7dca47ed946e326d61aef8af99e056ba8a5c50c23a1138bd8d
assets/brand/viranza/viranza-symbol-color.svg                 299  de42f6192f983f7a99d1512fd0cad947615b5f26e40091786c81941065e4b9f4
assets/brand/viranza/viranza-symbol-micro-color.svg           313  6b37e225477fe7fde214282059b21d7fa087bd963994b830936ec91778bad61a
assets/brand/viranza/viranza-symbol-micro-negative.svg        313  e7967e79fd7c2d854366a01b9447fdab70140ffbddff6d94e0b48a297969a2cb
assets/brand/viranza/viranza-symbol-mono-dark.svg             254  7b1a28e2fc0ce9c50f4ab0150ea437b38dd8dceb55685c7f0c5e02432de0b644
assets/brand/viranza/viranza-symbol-mono-light.svg            253  8eacf5d2d381310f865f07e543c3ce24455c3bd8a13bdcee5298c2acbdb2146a
assets/brand/viranza/viranza-symbol-negative.svg              299  9b3378faa679a4a313b9db5af0b2c9d3f5e70423f0418eb0d6c547e515d87723
assets/brand/viranza/viranza-wordmark-integrated-color.svg   1585  611f82138a45b1a11363eacd5fecef8b464391af88b4130909fc48c03d70302a
assets/brand/viranza/viranza-wordmark-integrated-mono-dark.svg 1533 a62f6f8ab83fb19156a4354e5803afb110070c1a415f217cefbebaa92fa69c24
assets/brand/viranza/viranza-wordmark-integrated-negative.svg 1585 0b8dc5c39e6ea7de2d2221908cabbb01d9aeb9d0c4169cab0545d70d78f5153c
assets/data/organization.jsonld                               213  a5f649f990ca5d2e4558e43ddefdf9dbdaab4218d836d0e79073358d79837822
assets/social/og-erp.svg                                      1062  87a10ce01ef8141e6dabb49bbe2eec118f015187ca5b6f04c90d4d8255ddcf32
assets/social/og-fonte.svg                                    1186  d65f4056aa21ffe8dbd2ac86175d69966192017176617f82bcf24d849e471cf7
assets/social/og-viranza.svg                                   900  99b7ecadeab39fd661ca65182cc1100cb8b9d314eec26bc6487e5b1947eda935
contato/index.html                                            7974  2093655200a1d5bec48e0ff04d720917f4c923c446523b5caa76a04316ff43a9
erp/index.html                                               35590  0ef89da0287a21aacb8a3b5298860a39b48ebee69782963b7dec69b55921f35a
favicon.ico                                                  20193  2104cb041b9eeb6f73e107e77ba02c660f0fb538eb37f3f2f2592df367d8fb62
favicon.svg                                                    299  de42f6192f983f7a99d1512fd0cad947615b5f26e40091786c81941065e4b9f4
fonte/index.html                                             20837  6cabe800fa9161d605a6a21c706ebec046dea640c6239c847ca5389aac006a71
index.html                                                   14950  5879d68e59778bbdb7fa7a3d6a63001a9753a47cbbb879f9aee921bc627e4169
privacidade/index.html                                        8079  2775801698940e8cc853ba5b71aa659e60b28d628ecb2f62bebc35ff62550cfa
robots.txt                                                      26  331ea9090db0c9f6f597bd9840fd5b171830f6e0b3ba1cb24dfa91f0c95aedc1
scripts/site.js                                               1710  43e11233bb2b29c1f3907447d299b7dd9a418f2591e367cbe03150cb8e767922
site.webmanifest                                               435  2f54b31aae5be04c4fa6ab05e9ac18c187d08f24f4af56fd8d4a46c0d456dc1f
sitemap.xml                                                    517  e0b488d16b5c225e2a94d65f4d96ef10e393c303a7773417799bf6a045f49ebd
sobre/index.html                                              9347  d116a13b881c37c874c76b4c81efaef1e720b45297f2433164425bed633cdb38
styles/brand-fonte.css                                        3207  3d15594bab2001abfdf575f61f69141f223135f07fec43bffdb388a5ad275701
styles/brand-viranza.css                                      2768  7d40b12c46409bb975b4b1efd6745da441b428d179bc0925365eae5ef60664db
styles/components.css                                        13931  7cf3566a48a8f5ce874a3f9f885695d90744e2440b1b0b21dffea634e36ceb25
styles/layout.css                                             2493  dbe645b6b94e8194c806270d3e9993ea51d06e8a88cf3b8f3210ff9f6710cac2
styles/pages.css                                              1913  07e9fb7b2ccffdf954abf8206b9f1234b333aaf63932984d1720ab4426d0850e
styles/reset.css                                              1129  2778fcf07b6131e37183537c30e1bbf6bf8379dbb6d1cbc6376ba2cce179aeb7
styles/tokens.css                                             1493  f24b0bbe95840f4f1b82abcdcd1dbd341b655fe30b26e0e8a227e77f11f0935c
styles/typography.css                                         2355  c12bd0ab9b94b81ca6e553177b7f00ae5cd7c89de0f4eae3c6d6fa72fe90e2a8
styles/utilities.css                                           847  2e58e8a59ed20cdb1177cb0575a07879f1aaa23c8d0b509bc272444f8f23d50d
termos/index.html                                             7990  9771a869195c2fe6537c69c571428cf18a577fa40a960f2faef9db96d6fb612d
```

### 5.2 Comparação de hashes com `site/`

Script comparou o hash SHA-256 de cada um dos 52 arquivos do pacote com o arquivo correspondente em `site/` (ignorando `README.md` e `NAO_INICIAR_SITE_AINDA.md`, ausentes do pacote por decisão deliberada). **Resultado após a correção pontual: 52/52 idênticos, zero divergência.** O pacote é bit a bit igual ao `site/` já com o `_headers` corrigido, exceto pelos dois arquivos internos excluídos.

Nota: `assets/data/organization.jsonld` está presente no pacote mas não é referenciado por nenhuma página (a home usa Microdata desde a auditoria Codex, ver `docs/CODEX_INDEPENDENT_AUDIT_2026-07-19.md`) — é um arquivo de referência preservado intencionalmente, sem conteúdo sensível, incluído sem risco.

## 6. Instruções de upload manual (Cloudflare Pages)

Nenhum destes passos foi executado — são instruções para o usuário seguir manualmente quando decidir publicar:

1. Acessar o painel da Cloudflare → **Workers & Pages** → **Criar aplicação** → aba **Pages** → **Fazer upload direto** (Direct Upload).
2. Nomear o projeto (sugestão: `viranza-site` ou `viranza-www`).
3. Enviar o conteúdo de `pacote-cloudflare-pages-2026-07-19.zip` (ou arrastar a pasta `pacote-cloudflare-pages-2026-07-19/`) — o Cloudflare aceita ZIP ou pasta na tela de Direct Upload.
4. Aguardar o build/deploy (é upload estático puro, sem etapa de build — não há `package.json` nem comando de build a configurar).
5. O Cloudflare atribuirá um subdomínio temporário `*.pages.dev` para pré-visualização — **essa URL de preview também será pública e indexável por padrão**; como `noindex,nofollow` está em todas as páginas e `robots.txt` bloqueia tudo, ela não será indexada, mas ainda assim é acessível a quem tiver o link. Recomenda-se tratá-la como não definitiva.
6. Só depois de validar o preview, seguir para a conexão do domínio (seção 7).

## 7. Checklist de conexão de `www.viranza.com.br`

- [ ] Confirmar que a zona `viranza.com.br` está **ativa** na Cloudflare (nameservers `anahi.ns.cloudflare.com`/`jobs.ns.cloudflare.com` propagados e reconhecidos pelo Registro.br — checar status "Ativo" no painel Cloudflare, não apenas "Pendente").
- [ ] No projeto Cloudflare Pages criado (seção 6), ir em **Custom domains** → adicionar `www.viranza.com.br`.
- [ ] Cloudflare deve criar automaticamente o registro DNS necessário (CNAME para `<projeto>.pages.dev`) dentro da própria zona já gerenciada por ela — **nenhuma alteração manual de DNS deveria ser necessária** se a zona já está na Cloudflare, mas confirmar no painel antes de assumir.
- [ ] Aguardar emissão do certificado TLS automático (Cloudflare Universal SSL) — normalmente minutos, pode levar até 24h.
- [ ] Confirmar HTTPS funcionando (cadeado válido, sem aviso de certificado) antes de qualquer divulgação do endereço.
- [ ] Só então avaliar Strict-Transport-Security (ver seção 8.4).

## 8. Configurações futuras registradas (nenhuma executada)

### 8.1 Projeto Cloudflare Pages
Criar via Direct Upload (não Git-connected, já que não há repositório remoto configurado) — ver seção 6. Decisão de nome do projeto e de conectar ou não a um repositório Git remoto no futuro fica com o usuário.

### 8.2 Domínio `www.viranza.com.br`
Ver checklist da seção 7.

### 8.3 Redirecionamento do domínio raiz (`viranza.com.br` → `https://www.viranza.com.br`)
Duas abordagens possíveis, a decidir pelo usuário quando a zona estiver ativa:
- **Redirect Rules / Bulk Redirects** no painel Cloudflare (nível de zona DNS) — não exige tocar no projeto Pages nem no pacote; é a forma mais comum para redirecionar apex→www quando ambos os domínios estão na mesma conta Cloudflare.
- **`_redirects` com regra condicional por `Host`** dentro deste projeto Pages — só é viável se o domínio apex `viranza.com.br` for adicionado como Custom Domain ao **mesmo** projeto Pages que serve `www`. Se essa arquitetura for a escolhida, a regra a adicionar em `site/_redirects` seria equivalente a `https://viranza.com.br/* https://www.viranza.com.br/:splat 301` (sintaxe exata a confirmar contra a documentação vigente da Cloudflare no momento da implementação).

Nenhuma das duas foi implementada nesta missão — depende de qual arquitetura o usuário escolher e da zona estar ativa.

### 8.4 HTTPS / Strict-Transport-Security
Cloudflare Pages serve HTTPS automaticamente via certificado gerenciado. **HSTS não foi adicionado a `_headers` nesta missão** porque a zona ainda está propagando e o domínio ainda não está confirmadamente servindo por HTTPS de forma estável — ativar `Strict-Transport-Security` prematuramente é arriscado (é uma diretiva que o navegador armazena e passa a exigir HTTPS para visitas futuras). Recomendação para quando o HTTPS estiver confirmado e estável no domínio definitivo: adicionar `Strict-Transport-Security: max-age=15552000` (180 dias) primeiro, **sem** `includeSubDomains` nem `preload`, monitorar por algumas semanas, e só então considerar ampliar.

### 8.5 DNSSEC
**Somente após a zona estar ativa** (não "Pendente") — ativar DNSSEC antes da propagação completa pode causar falhas de resolução. Nenhuma ação de DNS foi tomada nesta missão.

### 8.6 Registros defensivos de e-mail
Não existe e-mail configurado hoje; nenhum registro (SPF/DKIM/DMARC ou MX defensivo) foi criado, alterado ou removido nesta missão. Quando um serviço de e-mail for definido para `viranza.com.br`, os registros defensivos atuais (se existirem na zona) precisarão ser substituídos pelos registros reais do provedor escolhido — decisão e execução futuras, fora do escopo desta missão de preparação do site.

### 8.7 Remoção futura de `noindex`
Só mediante aprovação humana explícita, conforme já registrado em `docs/PUBLICATION_CHECKLIST.md`. Esta missão não alterou esse estado em nenhuma das 8 páginas nem em `robots.txt`.

## 9. Testes executados

| Teste | Resultado |
|---|---|
| Servir o pacote localmente | Servidor estático mínimo em Node (`http` nativo, sem dependências — `python -m http.server` não estava de fato disponível neste ambiente, só um stub da Microsoft Store) em `http://127.0.0.1:8099/`. |
| 8 páginas carregam | Todas as 7 páginas de conteúdo + `404.html` retornaram HTTP 200 (ou 404 correto, ver abaixo) e título correto. |
| Página 404 | Caminho inexistente retorna HTTP 404 com o conteúdo de `404.html`, incluindo os recursos absolutos (`/favicon.svg`, `/styles/*.css`, `/scripts/site.js`) carregando corretamente via HTTP real (diferente de `file://`, onde caminhos absolutos não resolvem). |
| Imagens/recursos quebrados | Checagem programática de todos os `href`/`src` relativos e absolutos das 8 páginas do pacote contra o sistema de arquivos do pacote — nenhum quebrado. |
| Referências externas ao pacote | Nenhuma — mesma checagem confirma que todo recurso referenciado existe dentro do próprio pacote. |
| Exatamente 1 `<h1>` por página | Confirmado nas 8 páginas do pacote. |
| `noindex,nofollow` | Confirmado nas 8 páginas do pacote. |
| `robots.txt` bloqueado | `Disallow: /` confirmado no pacote. |
| JavaScript | `node --check scripts/site.js` — OK. |
| JSON | `site.webmanifest` e `assets/data/organization.jsonld` — parseados sem erro. |
| XML | `sitemap.xml` — tags `<url>` balanceadas (7/7), declaração XML presente. |
| `_headers` | Formato validado programaticamente (8 blocos de caminho, sintaxe `Nome: valor` e `! Nome` em todas as linhas de cabeçalho), 1074 bytes. Simulação de correspondência de rotas (17 rotas representativas) confirmou exatamente um valor efetivo de `Cache-Control` por rota após a correção pontual da seção 3.3.1 — nenhuma combinação contraditória por vírgula. |
| `_redirects` | Não existe no pacote (decisão documentada na seção 4) — nada a validar. |
| Menu mobile, submenu Produtos, catálogo ERP | Verificado por renderização com o atributo `open` fixado estaticamente nas cópias do pacote (mesma técnica usada na revisão visual anterior, ver `docs/CLAUDE_VISUAL_EDITORIAL_REFINEMENT_2026-07-19.md`) — painel mobile, dropdown do submenu e primeiro grupo do catálogo renderizam sem overflow. |
| 430 / 1023 / 1024 / 1440 px em home, `/fonte/`, `/erp/` (12 combinações) | Capturado via Chrome headless apontando para o servidor local real (não `file://`) — sem overflow horizontal em nenhuma combinação. Capturas em `auditoria/cloudflare-pages-preparation-2026-07-19/`. |
| Listagem integral do pacote | Seção 5.1 acima — 52 arquivos. |
| Hashes do pacote vs. `site/` | Seção 5.2 acima — 52/52 idênticos. |
| Ausência de `docs/`, `auditoria/`, `backups/`, `.git` no pacote | Confirmado por varredura recursiva — zero ocorrências. |

## 10. Confirmações

- `noindex,nofollow` preservado nas 8 páginas (tanto em `site/` quanto no pacote).
- `robots.txt` continua com `Disallow: /`.
- Nenhuma indexação foi liberada.
- **Nenhum deploy, upload, publicação, commit, push ou login na Cloudflare foi realizado.**
- **Nenhuma alteração de DNS, nameservers, DNSSEC ou domínio foi feita.**
- Nenhum projeto Cloudflare Pages foi criado.
- Nenhuma dependência foi instalada (servidor de teste local usa só o módulo `http` nativo do Node, já presente no ambiente).
- Nenhum texto, identidade visual, marca, posicionamento ou função de produto foi alterado — as únicas mudanças de conteúdo desta missão são de configuração de infraestrutura (`_headers`) e organização de arquivos (pacote de entrega).
- Backup em `backups/cloudflare-pages-preparation-2026-07-19-20260719-152502/`.

## 11. Correção pontual — herança duplicada de `Cache-Control` (2026-07-19)

Registrado em detalhe na seção 3.3.1. Resumo: achado de auditoria independente confirmado contra a documentação oficial do Cloudflare Pages; corrigido com a sintaxe oficial de remoção (`! Cache-Control`) nos 7 blocos específicos de `site/_headers`; pacote e ZIP recriados integralmente; 52/52 hashes conferidos de novo; simulação de 17 rotas confirma exatamente uma política de `Cache-Control` por rota. `noindex,nofollow` e `robots.txt` inalterados. Nenhum upload, deploy, publicação, commit, push ou alteração de DNS.
