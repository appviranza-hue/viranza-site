# Manifesto de Ativos — Site Institucional

Todos os ativos abaixo foram copiados (não movidos) das referências auditadas em `referencias/`. Nenhuma geometria de SVG foi alterada. Nenhum arquivo original foi modificado.

## Viranza — `site/assets/brand/viranza/`

| Ativo | Origem | Versão | Formato | Uso | Status |
|---|---|---|---|---|---|
| viranza-symbol-color.svg | referencias/viranza-pacote-tecnico/svg/official | V7.4.1-R2 | SVG | Favicon, símbolo em fundo claro, header mobile | Aprovado (auditoria anterior) |
| viranza-symbol-negative.svg | idem | V7.4.1-R2 | SVG | Símbolo em fundo escuro | Aprovado |
| viranza-symbol-mono-dark.svg / mono-light.svg | idem | V7.4.1-R2 | SVG | Usos monocromáticos pontuais | Aprovado |
| viranza-symbol-micro-color.svg / micro-negative.svg | idem | V7.4.1-R2 | SVG | Tamanhos 16-23px | Aprovado |
| viranza-wordmark-integrated-color.svg | idem | V7.4.1-R2 | SVG | Wordmark do cabeçalho (fundo claro) | Aprovado |
| viranza-wordmark-integrated-negative.svg | idem | V7.4.1-R2 | SVG | Wordmark em seções escuras / rodapé | Aprovado |
| viranza-wordmark-integrated-mono-dark.svg | idem | V7.4.1-R2 | SVG | Reserva monocromática | Aprovado |
| viranza-lockup-slogan-color.svg / -negative.svg | idem | V7.4.1-R2 | SVG | Uso institucional amplo (não usado no header por proporção) | Disponível, não aplicado nesta v1 |

## Fontê — `site/assets/brand/fonte/` (P8.2B Candidate)

| Ativo | Origem | Uso | Status |
|---|---|---|---|
| fonte-symbol-master-currentcolor.svg | referencias/fonte-brand-kit-p8-2b/.../assets/svg | Símbolo herdando cor via CSS (tema claro/escuro) | Candidato, conforme auditoria |
| fonte-symbol-master-indigo.svg / -indigo-light.svg | idem | Símbolo em cor fixa | Candidato |
| fonte-symbol-master-white.svg / -black.svg | idem | Monocromia | Candidato |
| fonte-symbol-micro-currentcolor.svg | idem | Tamanhos 16-24px | Candidato |
| fonte-wordmark-indigo.svg / -indigo-light.svg / -white.svg / -black.svg | idem | Wordmark "fontê" | Candidato |
| fonte-wordmark-lockup-indigo.svg / -white.svg | idem | Lockup símbolo+wordmark no hero da página /fonte/ | Candidato |

## Ícones e Favicon

| Ativo final | Origem | Decisão |
|---|---|---|
| `site/favicon.svg` | cópia de viranza-symbol-color.svg | Vetorial, símbolo oficial. **Provisório** — a missão de auditoria já registrou que a escolha do favicon não é uma designação final da marca. |
| `site/favicon.ico` | `referencias/viranza-pacote-tecnico/png/app/viranza-app.ico` (arquivo já renderizado no próprio pacote da marca, multi-resolução 16/32px+) | Reaproveitado sem nova conversão — nenhuma ferramenta de conversão foi instalada, conforme registrado em `IMPLEMENTATION_BASELINE.md` |
| `site/apple-touch-icon.png` | `referencias/viranza-pacote-tecnico/png/app/viranza-app-256px.png` | Tamanho ideal para apple-touch-icon é 180×180; usado 256×256 já existente (navegadores redimensionam). **Pendência registrada em PUBLICATION_CHECKLIST.md** para gerar o tamanho exato quando houver ferramenta apropriada disponível. |

## Imagens Open Graph (`site/assets/social/`)

Criadas apenas como **fonte SVG** (1200×630), sem exportação para PNG — nenhuma ferramenta de conversão de imagem está disponível neste ambiente. Os metadados `<meta property="og:image">` **não apontam** para nenhum arquivo PNG inexistente, conforme exigido pela missão. Pendência de exportação registrada em `PUBLICATION_CHECKLIST.md`.

- `assets/social/og-viranza.svg`
- `assets/social/og-fonte.svg`
- `assets/social/og-erp.svg`

## Tipografia

Nenhum arquivo de fonte (WOFF2/TTF/OTF) estava disponível nos pacotes auditados. Nenhum download foi realizado. O CSS usa a stack de sistema provisória definida na missão (`typography.css`), preparado para ativar `@font-face` de Space Grotesk/Inter quando os arquivos licenciados estiverem disponíveis em `site/assets/fonts/` (pasta criada e vazia nesta versão).

## Tokens de cor do Fontê

`brand-fonte.css` foi escrito manualmente a partir dos valores documentados em `brand-tokens.json`/`brand-tokens.css` do pacote do Fontê (não foi copiado literalmente o arquivo original, para manter namespace e convenção consistentes com o restante do projeto — os valores numéricos são idênticos aos documentados).

## Visuais de produto — uso temporário (2026-07-19)

### Fontê — `site/assets/images/fonte/`

| Ativo | Origem | Uso | Status |
|---|---|---|---|
| `fonte-jornada-conceitual-v1.png` | Gerado nesta sessão a pedido do usuário | Painel panorâmico da jornada móvel | Conceito visual; não representa versão pública nem disponibilidade funcional |
| `fonte-mapa-conceitual-v1.png` | Gerado nesta sessão a pedido do usuário | Exploração visual de mapa e categorias de vendedores | Conceito visual; não representa mapa real, dados reais ou função confirmada |

Os dois ativos são apresentados apenas dentro de uma seção explicitamente identificada como “Conceito de experiência”, acompanhados de ressalva textual. Não são tratados como screenshots do produto.

### Viranza ERP — `site/assets/images/erp/`

| Ativo | Origem | Uso | Status |
|---|---|---|---|
| `erp-inventario-teste-v1.png` | Captura fornecida pelo usuário | Estoque e inventário | Tela real do ambiente de teste |
| `erp-condicional-teste-v1.png` | Captura fornecida pelo usuário | Condicionais | Tela real do ambiente de teste |
| `erp-etiquetas-teste-v1.png` | Captura fornecida pelo usuário | Etiquetas | Tela real do ambiente de teste |
| `erp-compras-importacao-teste-v1.png` | Captura fornecida pelo usuário | Compras e importação | Tela real do ambiente de teste; fluxo descrito como em validação |

Foram deliberadamente excluídas as capturas que exibiam nomes, números de telefone, usuário pessoal, loja identificável ou dados de clientes. As imagens selecionadas são temporárias e deverão ser substituídas por um ambiente demonstrativo sanitizado antes da liberação para indexação.
