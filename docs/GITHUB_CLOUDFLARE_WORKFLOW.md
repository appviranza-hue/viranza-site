# Fluxo GitHub → Cloudflare Pages (2026-07-19)

Documento de referência para a integração contínua entre o repositório GitHub e o Cloudflare Pages. Nenhum passo aqui foi executado — é o roteiro para quando o usuário decidir configurar manualmente.

Este fluxo **complementa** (não substitui) o pacote de upload manual já validado em `docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md`. Aquele pacote continua útil como alternativa sem Git ou como plano B; este documento descreve a via recomendada para manutenção contínua, com histórico e revisão antes de cada mudança ir ao ar.

## 1. Repositório GitHub

- **Visibilidade: privado.** O site ainda está em modo `noindex,nofollow`; nada aqui deve ficar público antes da aprovação humana registrada em `docs/PUBLICATION_CHECKLIST.md`. Mesmo depois da publicação do site, o repositório pode continuar privado — a Cloudflare acessa repositórios privados normalmente via GitHub App, sem exigir que o repositório seja público.
- **Branch de produção: `main`.** É o branch que o Cloudflare Pages vai observar para deploys de produção.
- Antes de criar o repositório remoto, confirmar que o primeiro commit contém exatamente o conjunto de arquivos revisado em `docs/GITHUB_REPOSITORY_PREPARATION_2026-07-19.md` — ver a pendência registrada ali sobre o commit inicial já existente.

## 2. Conectar o Cloudflare Pages ao GitHub

No painel da Cloudflare → **Workers & Pages** → **Criar aplicação** → aba **Pages** → **Conectar ao Git**:

1. Autorizar a Cloudflare a acessar o GitHub (App do GitHub, escopo limitado ao(s) repositório(s) selecionado(s) — não usar um token de acesso pessoal amplo).
2. Selecionar o repositório privado da Viranza.
3. Branch de produção: `main`.
4. Configuração de build:
   - **Framework preset:** `None` — o site é HTML/CSS/JS estático, sem framework e sem etapa de build real.
   - **Build command:** `exit 0` — o Cloudflare Pages, no modo conectado ao Git, exige algum comando de build; `exit 0` é um comando válido que não faz nada e sempre retorna sucesso, apropriado quando não há build de verdade.
   - **Build output directory:** `site` — é o diretório que a Cloudflare vai publicar a cada deploy.
   - Variáveis de ambiente: nenhuma necessária hoje (site sem backend, sem chaves, sem serviço externo).
5. Salvar e implantar. O primeiro deploy cria automaticamente um subdomínio de pré-visualização `*.pages.dev`.

## 3. Domínio

Depois do primeiro deploy funcionando no subdomínio `*.pages.dev`, seguir o checklist de conexão de `www.viranza.com.br` já documentado em `docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md` (seção 7) — nada muda nesse processo por causa da integração Git.

## 4. Processo de atualização futura

1. Editar arquivos localmente (dentro de `site/` para mudanças publicáveis, ou `docs/` para documentação).
2. Testar localmente (servir `site/` com um servidor HTTP real, não só `file://`) antes de qualquer commit.
3. Revisar o diff (ver seção 6 abaixo).
4. Commit no branch `main` (ou em um branch de trabalho, se preferir revisar via Pull Request antes de mesclar em `main`).
5. Push para o GitHub.
6. O Cloudflare Pages detecta o push automaticamente e inicia um novo deploy de produção — não é necessário nenhum passo manual no painel da Cloudflare depois que a integração está configurada.
7. Conferir o deploy (o Cloudflare mostra o status e gera uma URL de preview única por deploy, além de atualizar o domínio de produção quando o build termina).

**Branches diferentes de `main`** (se o usuário optar por usar Pull Requests) geram automaticamente deploys de preview em subdomínios próprios — úteis para revisar uma mudança antes de mesclar, sem afetar o domínio de produção.

## 5. Rollback

O Cloudflare Pages mantém o histórico de deploys anteriores. Duas formas de reverter uma publicação problemática:

- **Pelo painel da Cloudflare:** aba de deployments do projeto → selecionar um deploy anterior bem-sucedido → "Rollback to this deployment" (ou opção equivalente). Isso volta o domínio de produção para os arquivos daquele deploy imediatamente, sem precisar mexer no Git.
- **Pelo Git:** `git revert` do(s) commit(s) problemático(s) (nunca `git reset`/force-push em `main` depois que o histórico já foi compartilhado com a Cloudflare) e push do branch — isso gera um novo commit que desfaz a mudança e dispara um novo deploy automático.

O rollback pelo painel é mais rápido para reverter um deploy quebrado agora; o `git revert` é mais correto quando se quer que o histórico do repositório reflita a reversão de forma permanente. Nenhuma dessas ações deve ser tomada sem que um humano decida — commit, push e reversões em produção não são passos automáticos.

## 6. Revisão obrigatória antes de qualquer push

Antes de dar push em `main` (ou abrir/mesclar um Pull Request), confirmar:

- [ ] `git status` e `git diff` revisados — nenhuma mudança inesperada incluída.
- [ ] Nenhum arquivo de `backups/`, `auditoria/`, `pacote-cloudflare-pages-*`, `originais/`, `referencias/` ou os pacotes ZIP de material bruto está sendo commitado (devem continuar fora do rastreamento — ver `.gitignore`).
- [ ] Nenhuma credencial, token, chave, arquivo `.env` ou dado pessoal está no diff.
- [ ] `noindex,nofollow` continua presente nas 8 páginas de `site/`, a menos que a remoção tenha sido explicitamente aprovada seguindo `docs/PUBLICATION_CHECKLIST.md`.
- [ ] `site/robots.txt` continua bloqueado, com a mesma ressalva acima.
- [ ] `site/_headers` está presente e válido (ver `docs/CLOUDFLARE_PAGES_PREPARATION_2026-07-19.md` para o formato esperado).
- [ ] Se o commit alterar `site/`, o site foi testado localmente antes.

## 7. Proibição de credenciais no Git

Este projeto é um site estático sem backend, sem chaves de API e sem segredos legítimos a versionar. Ainda assim, como regra permanente:

- Nunca commitar arquivos `.env`, tokens, senhas, certificados (`.pem`, `.key`) ou qualquer credencial real — mesmo em um repositório privado. Repositórios privados podem virar públicos por engano, ser clonados por colaboradores, ou ter seu histórico exposto por outros meios; a proteção correta é nunca commitar o segredo, não confiar na visibilidade do repositório.
- Se qualquer integração futura exigir uma credencial (ex.: uma API de terceiros), ela deve ser configurada como variável de ambiente/secret na própria Cloudflare (painel do projeto Pages → Settings → Environment variables), nunca em um arquivo versionado.
- `.gitignore` já bloqueia `.env`, `.env.*`, `*.pem`, `*.key`, `id_rsa*` e padrões de nome contendo `credentials`/`secrets` — ver `.gitignore` na raiz.
- Se uma credencial for commitada por engano, trocar/revogar a credencial imediatamente é mais importante do que tentar removê-la do histórico do Git — uma vez commitada e enviada ao GitHub, deve ser tratada como comprometida.
