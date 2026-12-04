# Regla Maestra del Personaje — Chef Mateo (PicoCero · HyperFrames)

Este estándar es obligatorio para **todos los videos futuros** de PicoCero donde aparezca el personaje 2D **Chef Mateo**, para evitar separaciones de cuello, hombros o saltos de cámara entre sub-composiciones.

## 1. Aislamiento estricto de sub-composiciones (`<template>`)
- **Prohibido usar `id="root"` o clases genéricas sin prefijo** (`.stage-cam`, `.mateo-head`, etc.) dentro de `compositions/*.html`. En un único DOM de render (`drawElement`), un fallback a `document.getElementById("root")` puede capturar la escena 1 y aplicar transforms de otras escenas sobre el segundo `0.0 s`.
- Cada escena debe usar `data-scene="<nombre>"` y prefijos propios (`.hk-*`, `.ct-*`, `.pr-*`, `.pp-*`, `.cta-*`).
- Resolver la raíz en JS siempre con:
  `var root = (scriptEl && scriptEl.closest && scriptEl.closest('[data-scene="<nombre>"]')) || document.querySelector('[data-scene="<nombre>"]');`
- El `.clip` interior de cada sub-composición siempre usa `data-start="0"` (tiempo local).

## 2. Anatomía y juntas selladas de Chef Mateo
- **Paleta oficial:** Chamarra verde `#2d5a43` / sombra `#1e402f`, mandil crema `#f7efe2` → `#dccbb2`, piel con iluminación lateral `#de9e74` / sombra `#be7c53`, cabello `#1e242f`.
- **Respiración unificada (`...-mateo-body`):** Envolver torso, cuello, brazos y cabeza en **un solo `<g>`** y animar `y: 0 → -5` suave con la cintura extendida al menos `25 px` por debajo de la barra/piso (`y=1005` detrás de barra `y=968`), dibujando la barra **después** de Mateo. Nunca usar `scaleY` independiente en el torso sin incluir los brazos y cabeza.
- **Cuello soldado sin huecos:** El cuello (`rect rx="22"`) vive dentro del torso, traslapando `≥35 px` hacia abajo dentro del cuello/mandil y `≥40 px` hacia arriba detrás de la mandíbula. **No levantar la cabeza verticalmente (`y`)** al animar sorpresa o asentimiento; solo rotar en su pivote de mandíbula.
- **Pivotes exactos en SVG (Cero separación en hombros, cabeza y agujas):**
  - Nunca usar `transformOrigin: "430px 660px"` directo en un `<g>` SVG desplazado del origen (CSS mide `px` desde el `bbox` top-left y no desde el `viewBox`).
  - Usar siempre un grupo contenedor trasladado al punto exacto de articulación `<g transform="translate(pivotX, pivotY)">` + grupo hijo animado con `<circle cx="0" cy="0" r="R" fill="transparent" />` (donde `R` envuelve toda la extremidad/aguja) + `transformOrigin: "50% 50%"` animando **exclusivamente `rotation`** (nunca `x`/`y` en hombros).
  - La unión del hombro debe iniciar `≥20 px` **dentro** de la silueta verde del torso para mantener continuidad en cualquier ángulo.
