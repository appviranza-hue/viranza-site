from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
import textwrap
import zipfile
from pathlib import Path
from typing import Iterable, Tuple

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from shapely.geometry import LineString, Polygon, MultiPolygon
import cairosvg
from PIL import Image
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

ROOT = Path('/mnt/data/fonte-brand-kit-p8-2b-candidate')
if ROOT.exists():
    shutil.rmtree(ROOT)

DIRS = {
    'svg': ROOT / 'assets' / 'svg',
    'png_symbol_master': ROOT / 'assets' / 'png' / 'symbol-master',
    'png_symbol_micro': ROOT / 'assets' / 'png' / 'symbol-micro',
    'png_wordmark': ROOT / 'assets' / 'png' / 'wordmark',
    'platform': ROOT / 'assets' / 'platform',
    'docs': ROOT / 'docs',
    'web': ROOT / 'preview',
    'source': ROOT / 'source',
    'test': ROOT / 'test-materials',
}
for d in DIRS.values():
    d.mkdir(parents=True, exist_ok=True)

FONT_BOLD = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
FONT_MEDIUM = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'

COLORS = {
    'indigo': '#384FD1',
    'indigo_light': '#8B97FF',
    'white': '#FFFFFF',
    'black': '#111827',
    'surface_dark': '#0E1219',
    'card_dark': '#161B24',
    'text_dark': '#F2F4F7',
    'text2_dark': '#A7B0BD',
    'confirmed': '#16C784',
    'planned': '#FF9F1A',
    'attention': '#FFD166',
    'error': '#FF6470',
}

font_bold = TTFont(FONT_BOLD)
font_medium = TTFont(FONT_MEDIUM)


def glyph_name(font: TTFont, ch: str) -> str:
    cmap = font.getBestCmap()
    return cmap[ord(ch)]


def glyph_path(font: TTFont, ch: str, scale: float, x: float, baseline: float) -> tuple[str, float]:
    gs = font.getGlyphSet()
    g = gs[glyph_name(font, ch)]
    pen = SVGPathPen(gs)
    tpen = TransformPen(pen, (scale, 0, 0, -scale, x, baseline))
    g.draw(tpen)
    return pen.getCommands(), g.width * scale


def glyph_bounds(font: TTFont, ch: str) -> tuple[float, float, float, float]:
    gs = font.getGlyphSet()
    g = gs[glyph_name(font, ch)]
    pen = BoundsPen(gs)
    g.draw(pen)
    return pen.bounds


def polygon_to_path(poly: Polygon | MultiPolygon, transform=lambda x, y: (x, y)) -> str:
    polys = [poly] if isinstance(poly, Polygon) else list(poly.geoms)
    parts = []
    for p in polys:
        ext = list(p.exterior.coords)
        x0, y0 = transform(*ext[0])
        parts.append(f'M{x0:.3f},{y0:.3f}')
        for x, y in ext[1:]:
            tx, ty = transform(x, y)
            parts.append(f'L{tx:.3f},{ty:.3f}')
        parts.append('Z')
        for ring in p.interiors:
            pts = list(ring.coords)
            x0, y0 = transform(*pts[0])
            parts.append(f'M{x0:.3f},{y0:.3f}')
            for x, y in pts[1:]:
                tx, ty = transform(x, y)
                parts.append(f'L{tx:.3f},{ty:.3f}')
            parts.append('Z')
    return ''.join(parts)


def accent_geometry(micro: bool = False):
    # A2.2: encaixe óptico sem contato. Assimetria deliberada:
    # braço esquerdo menor, braço direito mais longo; sem ponto decorativo.
    if micro:
        pts = [(365, 1320), (505, 1515), (835, 1335)]
        width = 138
    else:
        pts = [(380, 1335), (510, 1510), (825, 1340)]
        width = 118
    return LineString(pts).buffer(width / 2, cap_style=1, join_style=1, resolution=24)


def custom_e_paths_icon(micro: bool = False) -> tuple[str, str]:
    # Normaliza o corpo do e e o acento para um viewBox 1000x1000.
    gs = font_bold.getGlyphSet()
    g = gs[glyph_name(font_bold, 'e')]
    # Corpo em coordenadas de fonte: bbox aproximada 58,-24,1096,1080.
    # Master ligeiramente mais leve; Micro ligeiramente maior e com abertura preservada.
    scale = 0.59 if not micro else 0.605
    tx = 178 if not micro else 165
    baseline = 910 if not micro else 918
    pen = SVGPathPen(gs)
    tpen = TransformPen(pen, (scale, 0, 0, -scale, tx, baseline))
    g.draw(tpen)
    body = pen.getCommands()

    acc = accent_geometry(micro)
    def tr(x, y):
        return (tx + x * scale, baseline - y * scale)
    accent = polygon_to_path(acc, tr)
    return body, accent


def svg_wrap(paths: Iterable[str], fill: str, viewbox='0 0 1000 1000', width=None, height=None, bg=None, title='Fontê') -> str:
    w_attr = f' width="{width}"' if width else ''
    h_attr = f' height="{height}"' if height else ''
    bg_rect = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    path_tags = ''.join(f'<path d="{p}" fill="{fill}" fill-rule="nonzero"/>' for p in paths)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}"{w_attr}{h_attr} role="img" aria-labelledby="title desc">
<title id="title">{title}</title><desc id="desc">Símbolo proprietário ê do Fontê.</desc>{bg_rect}{path_tags}</svg>'''


def write_text(path: Path, text: str):
    path.write_text(text, encoding='utf-8')


def render_svg(svg_path: Path, png_path: Path, width: int, height: int, background_color=None):
    cairosvg.svg2png(url=str(svg_path), write_to=str(png_path), output_width=width, output_height=height, background_color=background_color)


def make_symbol_svgs():
    master_body, master_accent = custom_e_paths_icon(False)
    micro_body, micro_accent = custom_e_paths_icon(True)
    variants = {
        'indigo': COLORS['indigo'],
        'indigo-light': COLORS['indigo_light'],
        'white': COLORS['white'],
        'black': COLORS['black'],
    }
    for name, color in variants.items():
        write_text(DIRS['svg'] / f'fonte-symbol-master-{name}.svg', svg_wrap([master_body, master_accent], color, title=f'Fontê símbolo master {name}'))
        write_text(DIRS['svg'] / f'fonte-symbol-micro-{name}.svg', svg_wrap([micro_body, micro_accent], color, title=f'Fontê símbolo micro {name}'))

    # SVG neutro com currentColor para implementação web.
    write_text(DIRS['svg'] / 'fonte-symbol-master-currentcolor.svg', svg_wrap([master_body, master_accent], 'currentColor', title='Fontê símbolo master'))
    write_text(DIRS['svg'] / 'fonte-symbol-micro-currentcolor.svg', svg_wrap([micro_body, micro_accent], 'currentColor', title='Fontê símbolo micro'))


def make_wordmark_svg(color: str, suffix: str, include_signature=False, signature_color=None):
    scale = 0.50
    baseline = 780
    x = 55
    paths = []
    tracking = -18
    for ch in 'font':
        p, adv = glyph_path(font_bold, ch, scale, x, baseline)
        paths.append(p)
        # Ajuste óptico: t um pouco mais próximo do ê.
        extra = -22 if ch == 't' else 0
        x += adv + tracking + extra

    # Corpo do ê em coordenadas de fonte, mesma escala do wordmark.
    gs = font_bold.getGlyphSet()
    g = gs[glyph_name(font_bold, 'e')]
    pen = SVGPathPen(gs)
    tpen = TransformPen(pen, (scale, 0, 0, -scale, x + 8, baseline))
    g.draw(tpen)
    paths.append(pen.getCommands())
    acc = accent_geometry(False)
    accent_path = polygon_to_path(acc, lambda ax, ay: (x + 8 + ax * scale, baseline - ay * scale))
    paths.append(accent_path)

    total_w = x + 8 + 1150 * scale + 55
    vb_h = 900
    svg = svg_wrap(paths, color, viewbox=f'0 0 {total_w:.1f} {vb_h}', title='Wordmark Fontê')
    # Opcional: assinatura em uma cor, convertida em curvas.
    if include_signature:
        # Reabre o SVG e insere paths da assinatura.
        s_scale = 0.17
        s_x = 63
        s_baseline = 1030
        sig_paths = []
        for ch in 'prepare. compre. confira.':
            if ch == ' ':
                s_x += 180 * s_scale
                continue
            try:
                p, adv = glyph_path(font_medium, ch, s_scale, s_x, s_baseline)
            except KeyError:
                continue
            sig_paths.append(p)
            s_x += adv - 2
        vb_h = 1100
        path_tags = ''.join(f'<path d="{p}" fill="{color}"/>' for p in paths)
        sig_fill = signature_color or color
        sig_tags = ''.join(f'<path d="{p}" fill="{sig_fill}"/>' for p in sig_paths)
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {max(total_w, s_x + 40):.1f} {vb_h}" role="img" aria-label="Fontê - prepare, compre, confira">{path_tags}{sig_tags}</svg>'''
    write_text(DIRS['svg'] / f'fonte-wordmark-{suffix}.svg', svg)


def make_wordmarks():
    make_wordmark_svg(COLORS['indigo'], 'indigo')
    make_wordmark_svg(COLORS['indigo_light'], 'indigo-light')
    make_wordmark_svg(COLORS['white'], 'white')
    make_wordmark_svg(COLORS['black'], 'black')
    make_wordmark_svg(COLORS['indigo'], 'lockup-indigo', include_signature=True, signature_color=COLORS['indigo'])
    make_wordmark_svg(COLORS['white'], 'lockup-white', include_signature=True, signature_color=COLORS['white'])


def make_pngs():
    sizes = [16, 24, 32, 48, 64, 128, 256, 512, 1024]
    for size in sizes:
        master_src = DIRS['svg'] / 'fonte-symbol-master-indigo.svg'
        micro_src = DIRS['svg'] / 'fonte-symbol-micro-indigo.svg'
        render_svg(master_src, DIRS['png_symbol_master'] / f'fonte-symbol-master-{size}.png', size, size)
        if size <= 32:
            render_svg(micro_src, DIRS['png_symbol_micro'] / f'fonte-symbol-micro-{size}.png', size, size)

    # White and light-indigo on transparent, key sizes.
    for name in ['white', 'indigo-light', 'black']:
        src = DIRS['svg'] / f'fonte-symbol-master-{name}.svg'
        for size in [32, 64, 128, 512, 1024]:
            render_svg(src, DIRS['png_symbol_master'] / f'fonte-symbol-master-{name}-{size}.png', size, size)

    # Wordmarks at practical widths, preserving aspect ratio.
    for variant in ['indigo', 'indigo-light', 'white', 'black', 'lockup-indigo', 'lockup-white']:
        src = DIRS['svg'] / f'fonte-wordmark-{variant}.svg'
        for width in [256, 512, 1024, 2048]:
            cairosvg.svg2png(url=str(src), write_to=str(DIRS['png_wordmark'] / f'fonte-wordmark-{variant}-{width}.png'), output_width=width)


def make_platform_assets():
    # iOS candidate icons: flat background, no gradient.
    for appearance, bg, symbol in [
        ('light', COLORS['indigo'], COLORS['white']),
        ('dark', COLORS['surface_dark'], COLORS['indigo_light']),
    ]:
        body, accent = custom_e_paths_icon(False)
        # Keep generous safe area by scaling the symbol to 72% and centering.
        group = f'<g transform="translate(140 140) scale(0.72)"><path d="{body}" fill="{symbol}"/><path d="{accent}" fill="{symbol}"/></g>'
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><rect width="1000" height="1000" rx="220" fill="{bg}"/>{group}</svg>'
        svg_path = DIRS['platform'] / f'ios-app-icon-{appearance}.svg'
        write_text(svg_path, svg)
        render_svg(svg_path, DIRS['platform'] / f'ios-app-icon-{appearance}-1024.png', 1024, 1024)

    # Android adaptive components.
    body, accent = custom_e_paths_icon(False)
    fg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108"><g transform="translate(15.12 15.12) scale(0.07776)"><path d="{body}" fill="#FFFFFF"/><path d="{accent}" fill="#FFFFFF"/></g></svg>'
    bg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108"><rect width="108" height="108" fill="{COLORS["indigo"]}"/></svg>'
    mono = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108"><g transform="translate(15.12 15.12) scale(0.07776)"><path d="{body}" fill="#000000"/><path d="{accent}" fill="#000000"/></g></svg>'
    write_text(DIRS['platform'] / 'android-foreground.svg', fg)
    write_text(DIRS['platform'] / 'android-background.svg', bg)
    write_text(DIRS['platform'] / 'android-monochrome.svg', mono)

    # Favicons and notification.
    for size in [16, 32]:
        src = DIRS['svg'] / ('fonte-symbol-micro-indigo.svg' if size <= 24 else 'fonte-symbol-master-indigo.svg')
        render_svg(src, DIRS['platform'] / f'favicon-{size}.png', size, size)
    render_svg(DIRS['svg'] / 'fonte-symbol-micro-white.svg', DIRS['platform'] / 'notification-24.png', 24, 24)


def make_tokens():
    tokens = {
        '$schema': 'https://json.schemastore.org/design-tokens.json',
        'brand': {
            'indigo': {'value': COLORS['indigo'], 'type': 'color'},
            'indigoOnDark': {'value': COLORS['indigo_light'], 'type': 'color'},
            'surfaceDark': {'value': COLORS['surface_dark'], 'type': 'color'},
            'textOnDark': {'value': COLORS['text_dark'], 'type': 'color'},
        },
        'semantic': {
            'confirmed': {'value': COLORS['confirmed'], 'type': 'color'},
            'planned': {'value': COLORS['planned'], 'type': 'color'},
            'attention': {'value': COLORS['attention'], 'type': 'color'},
            'error': {'value': COLORS['error'], 'type': 'color'},
        },
        'logo': {
            'microMaxCssPx': {'value': 24, 'type': 'dimension'},
            'masterMinCssPx': {'value': 32, 'type': 'dimension'},
        },
    }
    write_text(ROOT / 'brand-tokens.json', json.dumps(tokens, indent=2, ensure_ascii=False))
    css = f''':root {{
  --fonte-brand-indigo: {COLORS['indigo']};
  --fonte-brand-indigo-on-dark: {COLORS['indigo_light']};
  --fonte-surface-dark: {COLORS['surface_dark']};
  --fonte-text-on-dark: {COLORS['text_dark']};
  --fonte-confirmed: {COLORS['confirmed']};
  --fonte-planned: {COLORS['planned']};
  --fonte-attention: {COLORS['attention']};
  --fonte-error: {COLORS['error']};
}}

.fonte-logo {{ display:inline-block; color:var(--fonte-brand-indigo); }}
[data-theme="dark"] .fonte-logo {{ color:var(--fonte-brand-indigo-on-dark); }}
.fonte-logo img {{ display:block; width:100%; height:auto; }}
'''
    write_text(ROOT / 'brand-tokens.css', css)


def make_preview_html():
    size_cells = ''.join(
        '<figure><img src="../assets/png/symbol-{variant}/fonte-symbol-{variant}-{size}.png" width="{size}" height="{size}" alt="Símbolo Fontê {size}px"><figcaption>{size}px - {label}</figcaption></figure>'.format(
            variant='micro' if s <= 24 else 'master',
            size=s,
            label='Micro' if s <= 24 else 'Master',
        )
        for s in [16, 24, 32, 48, 64, 128]
    )
    css = """
body{font-family:Inter,Arial,sans-serif;margin:0;background:#f5f7fb;color:#111827}
main{max-width:1100px;margin:auto;padding:32px}
section{background:#fff;border:1px solid #d6dae3;border-radius:16px;padding:24px;margin:20px 0}
.dark{background:__SURFACE_DARK__;color:__TEXT_DARK__}
.grid{display:flex;gap:28px;align-items:end;flex-wrap:wrap}
figure{margin:0;text-align:center;min-width:90px}
figcaption{margin-top:8px;font-size:12px;color:#64748b}
.dark figcaption{color:#a7b0bd}
img.pixel{image-rendering:auto;max-width:none}
.logo{max-width:560px;width:100%}
code{background:#eef2ff;padding:2px 6px;border-radius:4px}
""".replace('__SURFACE_DARK__', COLORS['surface_dark']).replace('__TEXT_DARK__', COLORS['text_dark'])
    html = '''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fontê - inspeção de marca</title>
<style>{css}</style></head>
<body><main><h1>Fontê - kit de marca P8.2B candidato</h1><p>Master A2.2 e versão Micro para inspeção em escala real. Nada está juridicamente aprovado antes de campo e anterioridade.</p>
<section><h2>Wordmark</h2><img class="logo" src="../assets/svg/fonte-wordmark-indigo.svg" alt="Fontê"></section>
<section class="dark"><h2>Wordmark em fundo escuro</h2><img class="logo" src="../assets/svg/fonte-wordmark-indigo-light.svg" alt="Fontê"></section>
<section><h2>Redução real</h2><div class="grid">{size_cells}</div><p>Os arquivos pequenos são exibidos pelo navegador com o tamanho físico indicado. Avalie sem zoom.</p></section>
<section class="dark"><h2>Contraste noturno</h2><div class="grid"><figure><img src="../assets/png/symbol-master/fonte-symbol-master-indigo-light-64.png" width="64" height="64"><figcaption>#8B97FF</figcaption></figure><figure><img src="../assets/png/symbol-master/fonte-symbol-master-white-64.png" width="64" height="64"><figcaption>Branco</figcaption></figure></div></section>
<section><h2>Regra Master/Micro</h2><p><strong>16-24 CSS px:</strong> Micro. <strong>32 CSS px ou mais:</strong> Master. Entre 25-31px, começar pela Micro e validar no componente real.</p></section>
</main></body></html>'''.format(css=css, size_cells=size_cells)
    write_text(DIRS['web'] / 'index.html', html)

def make_docs():
    readme = f'''# Fontê - Kit de Marca P8.2B (candidato)

Este pacote materializa a direção escolhida para o Fontê:

- símbolo: `ê` A2.2 com encaixe óptico;
- wordmark: `fontê`, sem símbolo duplicado à esquerda;
- cor institucional: `{COLORS['indigo']}` em fundo claro;
- fundo escuro: `{COLORS['indigo_light']}` ou branco;
- versão Micro: 16-24 CSS px;
- versão Master: 32 CSS px ou mais.

## Status

Base pronta para implementação controlada e validação. A produção pública permanece condicionada a:

1. teste de reconhecimento e memorabilidade;
2. legibilidade no Brás (madrugada, LED e sol);
3. pesquisa de anterioridade INPI/WIPO e avaliação jurídica;
4. validação final de acessibilidade.

## Arquivos principais

- `assets/svg/fonte-symbol-master-currentcolor.svg`
- `assets/svg/fonte-symbol-micro-currentcolor.svg`
- `assets/svg/fonte-wordmark-indigo.svg`
- `assets/svg/fonte-wordmark-indigo-light.svg`
- `brand-tokens.css`
- `brand-tokens.json`
- `preview/index.html`

## Implementação recomendada

Copiar o conteúdo para uma pasta isolada, por exemplo:

`assets/brand/fonte/`

Não remover a identidade anterior antes de concluir uma revisão visual e um teste de regressão.
'''
    write_text(ROOT / 'README.md', readme)

    implementation = '''# Implementação no Fontê

## Regra de variante

- 16-24 CSS px: use `fonte-symbol-micro-*`.
- 32 CSS px ou mais: use `fonte-symbol-master-*`.
- 25-31 CSS px: comece com Micro e compare no componente real.
- Wordmark, placas e materiais institucionais: sempre Master.

## Tema

- fundo claro: `#384FD1`;
- fundo escuro: `#8B97FF` ou branco;
- monocromia: preto ou branco;
- não usar laranja, verde, amarelo ou vermelho na marca.

## HTML responsivo

Use `<picture>` para alternar Micro/Master:

```html
<picture class="fonte-logo-symbol">
  <source media="(max-width: 24px)" srcset="fonte-symbol-micro-currentcolor.svg">
  <img src="fonte-symbol-master-currentcolor.svg" alt="Fontê">
</picture>
```

Na prática, o tamanho do componente costuma ser conhecido pelo código. Prefira selecionar o ativo explicitamente em vez de depender de media query de viewport.

## Acessibilidade

- `alt="Fontê"` para o wordmark quando ele for o nome visível da marca;
- `alt=""` quando o símbolo for decorativo e o nome já estiver escrito;
- nunca usar o logotipo como único rótulo de um botão;
- manter contraste e área de respiro;
- não animar o símbolo sem respeitar `prefers-reduced-motion`.

## Rollout

1. criar uma rota/tela de revisão da nova marca;
2. aplicar primeiro em cabeçalho, splash e favicon;
3. comparar claro/escuro e 360-430px;
4. verificar cache de favicon e PWA;
5. só depois substituir aplicações físicas e materiais públicos.
'''
    write_text(DIRS['docs'] / 'IMPLEMENTACAO.md', implementation)

    validation = '''# Protocolo de validação da marca Fontê

## Amostra direcional

16 participantes:

- 4 compradores profissionais;
- 4 compradores ocasionais/sacoleiras;
- 4 feirantes;
- 4 pessoas de assessoria ou atividade relacionada.

Incluir usuários Android e iPhone, pessoas que nunca viram o Fontê e ao menos dois feirantes com baixa familiaridade digital.

## Reconhecimento imediato

Mostrar o símbolo por aproximadamente 1 segundo.

- alvo: 12/16 reconhecem uma letra `e`, `ê` ou associam ao Fontê após a exposição;
- no máximo 3/16 respondem casa, telhado ou seta;
- nenhuma interpretação incorreta domina um perfil.

## Busca em miniatura

Mostrar o símbolo entre 20 distratores em 24px.

- mediana inferior a 2 segundos;
- no máximo 2 erros;
- repetir em claro, escuro e monocromático.

## Memória 24h

- alvo: 11/16 reconhecem o Fontê entre distratores;
- registrar a confiança da resposta.

## Campo

Testar placa e adesivo em madrugada, LED e sol. Registrar distância, tempo, erro e comentários.

## Jurídico

Pesquisar nome, wordmark e símbolo no INPI, WIPO e bases complementares. Ausência de resultado não é garantia de registrabilidade.
'''
    write_text(DIRS['docs'] / 'VALIDACAO-CAMPO.md', validation)

    attribution = '''# Nota de construção e licenciamento

O símbolo e o wordmark deste pacote são vetores candidatos produzidos para o projeto Fontê.

A estrutura tipográfica de `font` foi construída a partir de contornos customizados da família Inter Display, licenciada sob SIL Open Font License. Nenhum arquivo de fonte é redistribuído neste pacote.

O `ê` final foi tratado como caractere proprietário candidato, com acento A2.2 e versão Micro. A exclusividade jurídica depende de pesquisa de anterioridade e avaliação especializada.
'''
    write_text(DIRS['docs'] / 'NOTA-LICENCIAMENTO.md', attribution)


def make_pdf_brand_guide():
    out = DIRS['docs'] / 'fonte-brand-guide.pdf'
    c = canvas.Canvas(str(out), pagesize=landscape(A4))
    W, H = landscape(A4)
    c.setTitle('Fontê - Guia de marca P8.2B candidato')

    def header(title, subtitle=''):
        c.setFillColor(colors.HexColor(COLORS['surface_dark']))
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont('Helvetica-Bold', 26)
        c.drawString(20*mm, H-22*mm, title)
        if subtitle:
            c.setFillColor(colors.HexColor(COLORS['text2_dark']))
            c.setFont('Helvetica', 11)
            c.drawString(20*mm, H-30*mm, subtitle)

    # Page 1
    header('Fontê - marca candidata P8.2B', 'A2.2 Master + Micro | Instrumento | implementação controlada')
    word_png = DIRS['png_wordmark'] / 'fonte-wordmark-white-1024.png'
    c.drawImage(str(word_png), 20*mm, 90*mm, width=125*mm, preserveAspectRatio=True, mask='auto')
    c.setFillColor(colors.HexColor(COLORS['indigo_light']))
    c.setFont('Helvetica-Bold', 16)
    c.drawString(165*mm, 160*mm, 'Regras centrais')
    c.setFillColor(colors.white)
    c.setFont('Helvetica', 11)
    lines = [
        '• Símbolo: ê A2.2, sem ponto decorativo.',
        '• 16-24px: versão Micro.',
        '• 32px ou mais: versão Master.',
        '• Fundo claro: #384FD1.',
        '• Fundo escuro: #8B97FF ou branco.',
        '• Não usar cores semânticas na marca.',
        '• Não aprovado publicamente antes de campo e INPI/WIPO.',
    ]
    y = 149*mm
    for line in lines:
        c.drawString(165*mm, y, line)
        y -= 9*mm
    c.showPage()

    # Page 2 exact size samples
    c.setFillColor(colors.white)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(colors.HexColor(COLORS['black']))
    c.setFont('Helvetica-Bold', 22)
    c.drawString(20*mm, H-22*mm, 'Redução e seleção de variante')
    x = 20*mm
    base_y = 125*mm
    for size in [16,24,32,48,64,128]:
        variant = 'micro' if size <= 24 else 'master'
        p = DIRS[f'png_symbol_{variant}'] / f'fonte-symbol-{variant}-{size}.png'
        draw_size = max(size, 24) * 0.75
        c.drawImage(str(p), x, base_y, width=draw_size, height=draw_size, mask='auto')
        c.setFont('Helvetica', 9)
        c.drawCentredString(x+draw_size/2, base_y-5*mm, f'{size}px {variant.title()}')
        x += 38*mm
    c.setFont('Helvetica-Bold', 14)
    c.drawString(20*mm, 75*mm, 'Critérios eliminatórios de campo')
    c.setFont('Helvetica', 10.5)
    criteria = [
        '1. Lê como e/ê/Fontê após exposição curta.',
        '2. Casa, telhado ou seta não dominam as respostas.',
        '3. Circunflexo não é confundido com til ou agudo.',
        '4. Contraforma continua aberta em 16-24px.',
        '5. Master e Micro continuam parecendo a mesma marca.',
    ]
    y=65*mm
    for line in criteria:
        c.drawString(24*mm, y, line); y-=8*mm
    c.showPage()

    # Page 3 implementation
    header('Implementação e validação', 'O pacote serve como base de integração, não como aprovação jurídica final')
    c.setFont('Helvetica-Bold', 16)
    c.setFillColor(colors.HexColor(COLORS['indigo_light']))
    c.drawString(20*mm, 160*mm, 'Rollout recomendado')
    c.setFillColor(colors.white)
    c.setFont('Helvetica', 11)
    steps = [
        '1. Copiar assets para uma pasta isolada.',
        '2. Aplicar primeiro em tela de revisão, favicon e cabeçalho.',
        '3. Verificar tema claro, tema escuro e tamanhos 360-430px.',
        '4. Usar Micro em 16-24px e Master em 32px+.',
        '5. Rodar teste de reconhecimento e memória com 16 participantes.',
        '6. Abrir pesquisa de anterioridade INPI/WIPO.',
        '7. Bloquear materiais públicos até concluir as duas validações.',
    ]
    y=149*mm
    for s in steps:
        c.drawString(24*mm,y,s); y-=10*mm
    c.setFillColor(colors.HexColor(COLORS['attention']))
    c.setFont('Helvetica-Bold', 13)
    c.drawString(20*mm, 55*mm, 'Status: candidato de implementação. Não significa registro ou exclusividade jurídica.')
    c.save()


def make_field_test_pdf():
    out = DIRS['test'] / 'fonte-field-test.pdf'
    c = canvas.Canvas(str(out), pagesize=A4)
    W, H = A4
    c.setTitle('Fontê - teste de reconhecimento de marca')

    def title(t, sub=''):
        c.setFillColor(colors.HexColor(COLORS['black']))
        c.setFont('Helvetica-Bold', 22)
        c.drawString(18*mm, H-20*mm, t)
        if sub:
            c.setFont('Helvetica', 10)
            c.setFillColor(colors.HexColor('#475569'))
            c.drawString(18*mm, H-27*mm, sub)

    title('Fontê - teste de reconhecimento', 'Candidato A2.2 | não mostrar o nome antes da primeira resposta')
    sym = DIRS['png_symbol_master'] / 'fonte-symbol-master-black-512.png'
    c.drawImage(str(sym), 65*mm, 120*mm, width=80*mm, height=80*mm, mask='auto')
    c.setFont('Helvetica', 12)
    c.setFillColor(colors.black)
    questions = [
        '1. O que você viu?',
        '2. Parece uma letra? Qual?',
        '3. Parece casa, telhado, seta, til ou outro símbolo?',
        '4. Que tipo de aplicativo você imagina?',
    ]
    y=105*mm
    for q in questions:
        c.drawString(18*mm,y,q); y-=8*mm
        c.line(18*mm,y,192*mm,y); y-=12*mm
    c.showPage()

    title('Registro do participante')
    fields = ['Código:', 'Perfil:', 'Faixa etária:', 'Android/iPhone:', 'Familiaridade digital:', 'Resposta espontânea:', 'Tempo de busca:', 'Erros:', 'Reconhecimento após 24h:', 'Comentários:']
    y=250*mm
    c.setFont('Helvetica', 11)
    for f in fields:
        c.drawString(18*mm,y,f)
        c.line(60*mm,y-1*mm,192*mm,y-1*mm)
        y-=18*mm
    c.save()


def verify_pdfs():
    # Rendering done after build via external script.
    pass


def make_manifest_and_zip():
    records=[]
    for p in sorted(ROOT.rglob('*')):
        if p.is_file() and p.name not in {'manifest.sha256','manifest.json'}:
            h=hashlib.sha256(p.read_bytes()).hexdigest()
            records.append({'path': str(p.relative_to(ROOT)).replace('\\','/'), 'bytes': p.stat().st_size, 'sha256': h})
    write_text(ROOT/'manifest.json', json.dumps({'package':'fonte-brand-kit-p8-2b-candidate','status':'candidate','files':records}, indent=2, ensure_ascii=False))
    write_text(ROOT/'manifest.sha256', '\n'.join(f"{r['sha256']}  {r['path']}" for r in records)+'\n')
    zip_path=Path('/mnt/data/fonte-brand-kit-p8-2b-candidate.zip')
    if zip_path.exists(): zip_path.unlink()
    with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(ROOT.rglob('*')):
            if p.is_file():
                z.write(p, p.relative_to(ROOT.parent))
    return zip_path


def main():
    make_symbol_svgs()
    make_wordmarks()
    make_pngs()
    make_platform_assets()
    make_tokens()
    make_preview_html()
    make_docs()
    make_pdf_brand_guide()
    make_field_test_pdf()
    # Copy the generator into the source folder for reproducibility.
    shutil.copy2(__file__, DIRS['source'] / 'build_brand_kit.py')
    zip_path=make_manifest_and_zip()
    print(ROOT)
    print(zip_path)

if __name__=='__main__':
    main()
