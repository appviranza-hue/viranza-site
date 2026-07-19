# Checklist de Publicação

Este site nasce em **modo privado** (`noindex, nofollow` + `robots.txt` bloqueando tudo). Não remover esse modo automaticamente — apenas um humano deve decidir a publicação.

## Pendências técnicas registradas durante a implementação

- [ ] Gerar `apple-touch-icon.png` no tamanho exato 180×180 (atualmente reaproveita um PNG de 256×256 do pacote da Viranza, por ausência de ferramenta de conversão).
- [ ] Exportar `assets/social/og-viranza.svg`, `og-fonte.svg` e `og-erp.svg` para PNG 1200×630 (apenas a fonte SVG foi criada nesta versão; nenhuma ferramenta de conversão estava disponível).
- [ ] Adicionar `<meta property="og:image">` apontando para os PNGs acima somente depois de gerados.
- [ ] Licenciar e ativar as fontes Space Grotesk e Inter em `assets/fonts/` (WOFF2) — atualmente o site usa stack de sistema.
- [ ] Confirmar/definir favicon oficial de forma definitiva (atualmente provisório, reaproveitando `viranza-app.ico`).

## Passos para publicação (quando aprovado)

- [ ] Remover `<meta name="robots" content="noindex,nofollow">` de todas as páginas.
- [ ] Atualizar `robots.txt` para permitir indexação.
- [x] Confirmar `<link rel="canonical">` em cada página com o domínio final — já apontava para `https://www.viranza.com.br` desde a implementação inicial; conferido de novo em 2026-07-19 na preparação para Cloudflare Pages.
- [x] Confirmar domínio definitivo de publicação — `viranza.com.br`, endereço principal `https://www.viranza.com.br` (informado ao Claude em 2026-07-19; zona ainda migrando para a Cloudflare, propagação em andamento).
- [x] Confirmar redes sociais oficiais antes de exibir links no rodapé/contato — Facebook, Instagram e TikTok confirmados e publicados em 2026-07-19 (ver seção "Canais de contato" abaixo). LinkedIn e Google Perfil da Empresa continuam **não publicados** (pendência própria, ver abaixo).
- [ ] Criar e testar a caixa postal `contato@viranza.com.br`. Removido de todo o conteúdo público em 2026-07-19 por ainda não existir — telefone e WhatsApp provisórios (`+55 32 99855-8787`) são o canal ativo enquanto isso. Só deve voltar ao site depois de criada e testada de verdade.
- [ ] Confirmar favicon definitivo.
- [ ] Confirmar OG PNG gerados e referenciados.
- [ ] Revisão jurídica da página de Privacidade.
- [ ] Revisão jurídica da página de Termos.
- [ ] Revisão da marca Fontê (identidade ainda candidata, P8.2B) antes de qualquer comunicação pública ampla.
- [ ] Testar todos os dispositivos/resoluções listados em `RESPONSIVE_REPORT.md`.
- [ ] Validar todos os links internos e externos.

## Passos de ativação Cloudflare Pages (quando aprovado)

Detalhamento completo em `docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md`. Nenhum destes passos foi executado — todos dependem de ação manual do usuário.

- [ ] Confirmar que a zona `viranza.com.br` está com status **Ativo** na Cloudflare (nameservers `anahi.ns.cloudflare.com`/`jobs.ns.cloudflare.com` propagados).
- [ ] Criar o projeto Cloudflare Pages via Direct Upload, enviando `pacote-cloudflare-pages-2026-07-19.zip` (ou a pasta equivalente).
- [ ] Validar o preview em `*.pages.dev` antes de conectar o domínio.
- [ ] Adicionar `www.viranza.com.br` como Custom Domain do projeto.
- [ ] Confirmar HTTPS ativo e certificado válido em `www.viranza.com.br`.
- [ ] Decidir e configurar o redirecionamento de `viranza.com.br` (apex) para `https://www.viranza.com.br` — via Redirect Rules/Bulk Redirects na zona, ou via `_redirects` condicional por Host se o apex for anexado ao mesmo projeto Pages.
- [ ] Só depois de HTTPS confirmado estável: avaliar adicionar `Strict-Transport-Security` a `site/_headers` (sem `preload` inicialmente).
- [ ] Ativar DNSSEC somente após a zona estar Ativa (não antes).
- [ ] Verificar os cabeçalhos HTTP reais (`_headers`) no primeiro deploy — não são verificáveis localmente.
- [ ] Quando houver e-mail definido para o domínio, substituir os registros defensivos atuais pelos registros reais do provedor escolhido.
- [ ] Só remover `noindex,nofollow` e liberar `robots.txt` após aprovação humana explícita, com todos os itens acima concluídos.

## Passos de preparação do repositório GitHub (quando aprovado)

Detalhamento completo em `docs/GITHUB_REPOSITORY_PREPARATION_2026-07-19.md` e `docs/GITHUB_CLOUDFLARE_WORKFLOW.md`.

- [ ] **Decidir o que fazer com o commit inicial já existente** (`b0516e5`, 552 arquivos de material bruto — `referencias/`, pacotes técnicos, ZIPs) antes do primeiro push: manter (repositório privado, aceitável como backup) ou reescrever o histórico para removê-lo. Ver `docs/GITHUB_REPOSITORY_PREPARATION_2026-07-19.md` §1 para as opções.
- [ ] Criar o repositório no GitHub como **privado**.
- [ ] Conferir a lista de 73 arquivos candidatos ao próximo commit (`docs/GITHUB_REPOSITORY_PREPARATION_2026-07-19.md` §5, item 2) antes de dar `git add`.
- [ ] Commit e push do branch `main` (ação humana, fora do escopo de qualquer missão automatizada até aqui).
- [ ] Conectar o Cloudflare Pages ao repositório via GitHub, seguindo `docs/GITHUB_CLOUDFLARE_WORKFLOW.md` (framework preset `None`, build command `exit 0`, output `site`).

## Canais de contato e endereço (2026-07-19)

### Confirmados

- Telefone e WhatsApp provisórios: `+55 32 99855-8787` / `https://wa.me/5532998558787` — publicados em `/contato/` e usados como canal principal (WhatsApp) e alternativo (telefone) enquanto um número profissional definitivo não é contratado.
- Facebook: `https://www.facebook.com/viranzatecnologia` — publicado em `/contato/` e no rodapé das 8 páginas.
- Instagram: `https://www.instagram.com/viranzatecnologia/` — idem.
- TikTok: `https://www.tiktok.com/@viranzatecnologia` — idem; nome visível é apenas "TikTok" (sem `@`), nome acessível completo "Viranza Tecnologia no TikTok" via `aria-label`.
- Endereço público de contato: `Av. Joaquim Antônio Ferreira, 470 — Centro, Recreio - MG, CEP 36740-000, Brasil` — publicado por extenso em `/contato/` (apresentado como "Endereço de contato", nunca como sede jurídica/social/fiscal) e em versão compacta no rodapé das 8 páginas. Estruturado como `PostalAddress` na Microdata `Organization` da home.
- Google Perfil da Empresa: já existe e está associado à Viranza no Google Maps, mas está em atualização — **nenhum link, botão "Como chegar", mapa incorporado ou avaliação foi publicado**; aguardando confirmação do usuário de que o perfil voltou a ficar correto e público.

### Pendentes

- [ ] Criação e teste real da caixa postal `contato@viranza.com.br`.
- [ ] Contratação de número de telefone/WhatsApp profissional definitivo (o atual é provisório).
- [ ] Substituição do telefone provisório pelo definitivo, em todas as ocorrências (`/contato/`, rodapé das 8 páginas).
- [ ] Criação de página empresarial do LinkedIn (o perfil `/in/` atual não é uma página empresarial confirmada — **não publicado no site**, registrado apenas internamente).
- [ ] Confirmação final do Google Perfil da Empresa (em atualização) e só então avaliar publicar link/mapa.
- [ ] Revisão jurídica de Privacidade e Termos (inalterada por esta atualização de canais).
- [ ] Imagens PNG de compartilhamento social (`og:image`/`twitter:image`) — continuam **não adicionadas**, aguardando arte aprovada.
- [ ] Razão social e CNPJ, quando definidos.

## Revisões de conteúdo registradas

- **2026-07-19 — Revisão de conteúdo do Fontê v1**: bloco Fontê da home e página `/fonte/` reescritos por completo (ver `docs/FINAL_IMPLEMENTATION_REPORT.md` §23 e `docs/FONTE_PUBLIC_CONTENT_MATRIX.md`). `noindex` permanece ativo; nenhuma publicação foi realizada.
- **2026-07-19 — Auditoria independente Codex**: corrigidos menu móvel, overflow de grids, dados estruturados e referências internas em arquivos públicos. Matriz responsiva testada de 320 a 1440 px. `noindex` permanece ativo; nenhum deploy, publicação, commit ou push foi realizado.
- **2026-07-19 — Revisão visual e editorial final**: dois bugs objetivos de CSS/HTML corrigidos em `/fonte/` e `/erp/`, mais sincronização de conteúdo do submenu em 5 páginas. Ver `docs/CLAUDE_VISUAL_EDITORIAL_REFINEMENT_2026-07-19.md`. `noindex` inalterado; nenhuma publicação.
- **2026-07-19 — Preparação para Cloudflare Pages**: `site/_headers` corrigido (CSP apertada, `Cache-Control` adicionado); pacote publicável montado fora de `site/` (`pacote-cloudflare-pages-2026-07-19/` e `.zip`), com hashes conferidos e testado localmente. Ver `docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md`. Nenhum projeto Cloudflare foi criado, nenhum arquivo foi enviado, nenhum DNS foi alterado, `noindex` permanece ativo.
- **2026-07-19 — Correção pontual em `_headers`**: herança duplicada de `Cache-Control` corrigida com a sintaxe oficial `! Cache-Control`; pacote recriado e hashes conferidos de novo. `noindex` inalterado; nenhuma publicação.
- **2026-07-19 — Preparação do repositório GitHub**: `.gitignore` e `README.md` criados; `site/README.md`/`NAO_INICIAR_SITE_AINDA.md` movidos para `docs/` como arquivos arquivados; `docs/GITHUB_CLOUDFLARE_WORKFLOW.md` criado. **Achado pendente de decisão humana**: o commit inicial já existente contém 552 arquivos de material bruto — ver `docs/GITHUB_REPOSITORY_PREPARATION_2026-07-19.md` §1. Nenhum `git add`, commit, push ou repositório remoto foi criado; `noindex` permanece ativo.
- **2026-07-19 — Atualização de canais de contato**: WhatsApp e telefone provisórios, Facebook, Instagram e TikTok publicados em `/contato/` e no rodapé das 8 páginas; endereço de contato publicado; e-mail `contato@viranza.com.br` removido de todo o conteúdo público (ainda não existe); Microdata `Organization` da home ganhou `sameAs` e `PostalAddress`. Ver seção "Canais de contato e endereço" acima. `noindex` inalterado; nenhuma publicação. **Nota de estado do repositório**: durante os testes desta missão foi constatado que o repositório já tem um segundo commit (`de8032f`, "Prepare Viranza website for Cloudflare Pages") e um remoto `origin` configurado (`github.com/appviranza-hue/viranza-site.git`) — ambos feitos pelo usuário fora desta sessão, não por esta ou por missões anteriores. As edições desta missão permanecem apenas no diretório de trabalho, sem `git add` nem commit.

## Observação

Nenhuma dessas pendências bloqueia a existência técnica do site em modo privado — todas são prontas para revisão humana antes da ativação pública.
