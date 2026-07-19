# Implementação no Fontê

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
