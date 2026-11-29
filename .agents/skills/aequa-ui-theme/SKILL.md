---
name: aequa-ui-theme
description: >-
  Use this skill when designing or building UI components, templ views, HTMX partials,
  Alpine.js interactions, or CSS themes for Aequa. Enforces ultra-minimalism, multi-theme
  CSS variables (sage-mineral, deep-indigo), and Rioplatense Spanish microcopy.
---

# Sistema de Diseño y UI Multi-Tema – Aequa

Guía para construir interfaces en `templ` + HTMX + Alpine.js + Tailwind CSS respetando [`docs/IDENTIDAD-VISUAL.md`](../../../docs/IDENTIDAD-VISUAL.md) y los mockups en `docs/`.

## Principios Obligatorios

1. **Ultra-minimalismo:** Abundante espacio en blanco, jerarquía tipográfica clara, un solo foco por pantalla/drawer. Sin dashboards recargados ni métricas vanidosas.
2. **Multi-tema estricto (Cero hex hardcodeados):**
   - Nunca escribir colores `#hex` directamente en archivos `.templ`.
   - Usar únicamente clases/tokens semánticos vinculados a `[data-theme="..."]` en `assets/css/themes.css`:
     - `--bg-canvas`, `--bg-surface`, `--color-primary`, `--color-accent`, `--text-primary`, `--text-muted`, `--border-subtle`.
   - Temas iniciales soportados: `sage-mineral` (default) y `deep-indigo`.
3. **Patrón HTMX + Alpine.js:**
   - **HTMX:** navegación (`hx-boost="true"`), formularios, búsqueda incremental, swaps de calendario y drawers. El servidor Go (`templ`) devuelve fragmentos HTML limpios cuando `HX-Request: true`.
   - **Alpine.js:** únicamente estado efímero local (abrir/cerrar dropdowns, preview en vivo de `data-theme`, toasts, confirmación inline).
4. **Estados completos de UI:**
   - Toda vista debe contemplar: estado vacío (*empty state* amable y accionable), indicador de carga (`hx-indicator`), foco visible accesible (AA) y mensaje de error claro en español rioplatense.

## Verificación

- Ejecutar `templ generate` y compilar CSS con Tailwind CLI (`tailwindcss -i assets/css/input.css -o assets/css/app.css --minify`).
- Verificar visualmente la pantalla en ambos temas (`sage-mineral` y `deep-indigo`).
