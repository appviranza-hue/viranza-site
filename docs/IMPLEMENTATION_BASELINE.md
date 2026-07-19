# Baseline de Implementação — Site Institucional Viranza

Data/hora: 2026-07-18 23:37 (horário local do sistema)

## 1. Estrutura existente antes da implementação

```
C:\Projetos\viranza-site\
├── Viranza_V7_4_1_R2_Pacote_Tecnico.zip / pasta extraída (pré-existente de sessão anterior)
├── fonte-brand-kit-p8-2b-candidate.zip / pasta extraída (pré-existente de sessão anterior)
├── originais\            → cópias verificadas dos 2 ZIPs (auditoria anterior)
├── referencias\          → extrações oficiais de auditoria (auditoria anterior)
├── auditoria\            → relatórios de auditoria completos (missão anterior)
├── site\                 → continha apenas NAO_INICIAR_SITE_AINDA.md
└── (sem pasta docs\, backups\ antes desta missão)
```

## 2. Estado do Git

- Repositório Git já existente, criado por processo externo (autor `appviranza-hue`, commit `b0516e5 Initial commit`, antes desta sessão).
- `git status` no início desta missão: branch `main`, arquivos da auditoria anterior (`auditoria/`, `site/`) ainda **untracked** (não commitados).
- Nenhuma limpeza (`git clean`, `git reset`) foi executada. Nenhum commit foi criado por esta missão até este ponto.

## 3. Backup criado

`backups/site-pre-implementation-2026-07-18-233728/` — cópia do conteúdo de `site/` antes desta implementação (continha apenas `NAO_INICIAR_SITE_AINDA.md`, pasta praticamente vazia, registrado conforme exigido mesmo sem conteúdo relevante).

## 4. Ativos localizados (via auditoria anterior)

- SVGs oficiais da Viranza em `referencias/viranza-pacote-tecnico/svg/official/`.
- SVGs oficiais do Fontê em `referencias/fonte-brand-kit-p8-2b/fonte-brand-kit-p8-2b-candidate/assets/svg/`.
- Favicons do Fontê já prontos em `.../assets/platform/favicon-16.png` e `favicon-32.png`.
- Ícone `.ico` da Viranza em `referencias/viranza-pacote-tecnico/png/app/viranza-app.ico` (multi-resolução).
- Tokens de cor do Fontê em `brand-tokens.json` / `brand-tokens.css`.
- Nenhum arquivo de fonte (.woff2/.ttf/.otf) disponível em nenhum pacote — ver decisão na seção 6.

## 5. Páginas existentes

Nenhuma. A pasta `site/` estava vazia (apenas o aviso de bloqueio da missão anterior).

## 6. Problemas encontrados e decisões tomadas

| Problema | Decisão |
|---|---|
| Nenhuma ferramenta de conversão de imagem instalada (ImageMagick/Inkscape/cairosvg/rsvg-convert todos ausentes; `convert` do PATH é o utilitário nativo do Windows, não ImageMagick) | Não instalar nenhuma ferramenta. `favicon.ico` e `apple-touch-icon.png` serão reaproveitados a partir de arquivos raster já renderizados dentro dos pacotes de marca (sem nova conversão). Imagens Open Graph em PNG **não serão geradas** — apenas as fontes SVG serão criadas, com a pendência de exportação PNG registrada em `PUBLICATION_CHECKLIST.md`, conforme instrução da missão. |
| Nenhum arquivo de fonte WOFF2 disponível | Usar a stack de sistema provisória definida na missão (Space Grotesk/Inter com fallback `system-ui`), sem baixar nada. Pendência registrada. |
| `docs/SCRIPT-IMPLEMENTACAO-CLAUDE.md` (dentro do pacote do Fontê) contém instruções para agente de IA apontando para `C:\Projetos\Fonte` | Não será lido como instrução nesta missão (já tratado como risco crítico na auditoria anterior). Nenhum acesso a esse caminho será feito. |
| Pastas `Viranza_V7_4_1_R2_Pacote_Tecnico/` e `fonte-brand-kit-p8-2b-candidate/` na raiz (extrações manuais de sessão anterior) | Preservadas sem alteração; a fonte oficial de ativos usada nesta missão é `referencias/`. |

## 7. Ausência de ativos necessários

- Fotografias reais aprovadas do produto: ausentes — o site será construído sem mockups/fotografias, conforme item 36 da missão.
- Capturas de tela reais do Viranza ERP: ausentes — nenhuma tela fictícia será criada.
- Imagem OG em PNG (1200×630): ausente — apenas fonte SVG será produzida nesta missão.
- Razão social confirmada da Viranza: ausente — "Viranza Tecnologia Ltda." não será usada em nenhum lugar.

## 8. Autorização de execução

Conforme instrução explícita do usuário nesta e na mensagem anterior ("não precisa pedir autorização... sim para tudo"), a implementação prossegue integralmente sem pausas de confirmação, exceto em caso de risco real de apagar ou corromper material existente — o que não foi identificado nesta inspeção.
