# REVIEW — Agua de Jamaica con Canela (`agua-jamaica`)

## 1. Dirección creativa y opciones descartadas
- **Opción elegida (`STORYLINES.md` · A — "La Cocina de Mateo"):** Personaje 2D vector articulado (`Mateo`, ~35 años, iluminación lateral split-lighting) en cocina cálida mexicana (`#FBF4E9`, `#2E5A44`, `#9E1B3B`, `#FDE047`), combinando animación procedural GSAP/SVG en HyperFrames con la fotografía real de PicoCero (`assets/agua_jamaica.jpg`) y tipografía karaoke sincronizada con la voz.
- **Alternativas consideradas en `STORYLINES.md`:**
  - **B — "El Viaje de la Curva":** Línea continua de glucosa transformándose en mostrador, llama y onda estable. Descartada para esta pieza porque priorizaba lo abstracto frente a la cercanía de un personaje tomando e infusionando la bebida.
  - **C — "Laboratorio Botánico 3D-Flat":** Macro-infografía botánica de polifenoles y cinamaldehído. Reservada como enfoque futuro para cápsulas educativas técnicas; menos inmediata para el gancho cotidiano de antojo y refresco.

## 2. Verificación técnica y visual
- **Render final entregado:** `video-factory/output_videos/01_agua_jamaica_hyperframes.mp4` (`1080×1920`, H.264 `30 fps`, AAC stereo `48 kHz`, `30.50 s`, `10,773,810` bytes / `~10.3 MB`, `2,825,917 bps`).
- **Auditoría automatizada (`hyperframes check --json`, reporte `f248e348-c3ed-47c6-80ee-f68b1425a847`):**
  - `lint`: 0 errores, 0 advertencias (7 archivos escaneados).
  - `runtime`: 0 errores, 0 advertencias.
  - `contrast`: 33/33 verificados, 0 errores, 0 advertencias.
  - `craft`: 244/244 muestras (paso `0.125 s`), 0 errores, 0 advertencias.
  - `audio` (`check` + `hyperframes audio` sobre el MP4 final): `-15.5 LUFS` integrados, `-14.5 LUFS` máx. corto plazo, pico real `-1.1 dB`, `0` recortes/clipping, 0 advertencias. Voz activa hasta `28.468 s` + sostén silencioso final en CTA (`28.47 s – 30.50 s`).
  - `layout`: 0 errores, 3 advertencias de borde menor (`outside_safe_zone`):
    - `PICO GLUCOSA` (`scene-hook.html`, borde izquierdo TikTok, `x: 96.41`) — etiqueta dentro del medidor analógico en segundo plano.
    - `¿ANTOJO SIN PICOS?` (`scene-hook.html`, borde superior YT Shorts, `y: 287.22`) — título superior despejado de los botones de estado y sin solapamiento.
    - `Lista de súper + porciones mexicanas` (`scene-cta.html`, borde derecho TikTok, `right: 870.19`) — texto secundario dentro de la tarjeta blanca de la guía, legible en la vista previa móvil.
- **Inspección visual de cuadros tras corregir rig de Chef Mateo (`../CHEF_MATEO_RIG.md`):** Se revisaron fotogramas extraídos directamente del MP4 final (`0.0 s`, `0.5 s`, `1.0 s`, `1.5 s`, `2.6 s`, `4.35 s`, `19.35 s`, `24.0 s`), confirmando inicio centrado en `0.0 s` sin desplazamiento de cámara, cuello y hombros de Mateo 100% soldados en las 4 escenas donde aparece, aguja de `PICO GLUCOSA` girando exactamente sobre su eje central blanco de verde a rojo y separación limpia en todas las escenas.
- **Nota honesta sobre audio:** La mezcla de voz (`Voicebox` `Cerebrito Voz Latina`, `assets/narration.wav`) y efectos Openverse (`sfx_001.mp3`, `sfx_002.mp3`, `sfx_003.mp3`) fue **medida y validada mediante señal por CLI** (`hyperframes audio` / LUFS / envolvente / true peak); este agente no la escuchó por altavoces. Al no haber sesión iniciada en HeyGen (`hyperframes auth status`), no se generó música de fondo sintética ni de pago; puede agregarse después iniciando sesión (`npx hyperframes auth login`) o enlazando una pista local libre de derechos en un track bajo `-26 dB`.

## 3. Punto más mejorable para la siguiente iteración
- En la escena 4 (`scene-payoff.html`, `~19.2s–23.85s`), la gráfica `"CURVA DE GLUCOSA TRANQUILA"` ya muestra la línea roja punteada de contraste desde `t=21.5s` mientras el trazo verde sigue progresando; adelantar ~`0.4 s` la animación de trazado de la curva verde hará que se aprecie completa un instante antes del corte hacia el cierre de marca.
- Para escalar en lote al resto de recetas de `video-factory/`, conviene parametrizar texto, foto, audio y timestamps en una plantilla reutilizable de HyperFrames manteniendo el mismo rig y lenguaje visual.

## 4. Créditos de efectos de sonido (CC BY)
- `.media/audio/sfx/sfx_001.mp3`: "Suspense Whoosh/Transition" — `tyops` (CC BY 4.0, https://freesound.org/people/tyops/sounds/275143)
- `.media/audio/sfx/sfx_003.mp3`: "Pour3 - PERFECT COCKTAIL.wav" — `davethetech` (CC BY 3.0, https://freesound.org/people/davethetech/sounds/360438)
- `.media/audio/sfx/sfx_002.mp3`: `benzix2` (CC0)
