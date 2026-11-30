---
name: academia-iron-gym
description: Sistema de design para a landing page da Iron Gym.
metadata:
  type: reference
---

# Design System: Iron Gym

Este documento descreve o sistema de design utilizado na landing page da Iron Gym, seguindo padrões de design de alta fidelidade (Impeccable).

## Token System

Baseado em tokens CSS CSS, com paleta dark e sotaque em vermelho.

```css
:root {
  --p-bg: #0e0f11;
  --p-surface: #17191c;
  --p-ink: #f5f3f1;
  --p-muted: #a9adb3;
  --p-accent: #d71f2b;
  --p-accent-ink: #ffffff;
  --p-action: #d71f2b;
  --p-action-ink: #ffffff;
  --p-inv-bg: #f5f3f1;
  --p-inv-surface: #e2e1df;
  --p-inv-ink: #0e0f11;
  --p-inv-muted: #5b5b5c;
  --p-inv-accent: #d71f2b;
  --p-inv-accent-ink: #ffffff;
  --p-inv-action: #d71f2b;
  --p-inv-action-ink: #ffffff;
  --font-display: "Chakra Petch", system-ui, sans-serif;
  --font-text: "Outfit", system-ui, sans-serif;
  --display-weight: 700;
  --display-tracking: -0.01em;
}
```

## Componentes

- **Hero (split):** Layout de duas colunas, texto à esquerda, imagem destacada à direita.
- **Botões:** `btn--primary` (preenchido em vermelho), `btn--secondary` (bordas).
- **Cartões:** Containers com fundo `surface`, bordas nítidas (`data-radius="sharp"`).
- **Moments:** Sistema de animação, incluindo `picture-develops` para imagens de seção.
- **Navegação:** Split navigation com logo, links de seção e call-to-action de agendamento.
