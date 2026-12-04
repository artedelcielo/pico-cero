# SPEC — Agua de Jamaica con Canela (`agua-jamaica`)

- **Resolución:** `1080×1920`, `30 fps`, duración `30.5s` (`28.48s` narración + `2.02s` hold final).
- **Zona segura vertical:** Top `168 px` libre; acción principal y títulos dentro de `y: 190..1220`; subtítulos karaoke en `bottom: 655px`; margen inferior `512 px` solo para piso/barra atmosférica.
- **Voz:** Voicebox `Cerebrito Voz Latina` (`assets/narration.wav`), sincronizado con timestamps de `assets/transcript.json`.
- **Escenas:**
  1. `scene-1-hook` (`0.00s – 4.15s`): Cocina iluminada + Mateo (rig SVG split-lighting, parpadeo, respiración, boca sincronizada) + refresco + medidor/cohete de glucosa.
  2. `scene-2-contrast` (`4.15s – 10.75s`): Mateo descarta refresco; entran flor de jamaica y ramas de canela sobre tabla de madera con sombreado y etiquetas limpias.
  3. `scene-3-prep` (`10.75s – 19.20s`): Estufa con olla esmaltada y flama viva + vapor animado + reloj `5 MIN` (`10.75–16.30s`), corte rápido a jarra de vidrio recibiendo líquido rubí, cubos de hielo y gotas de limón (`16.30–19.20s`).
  4. `scene-4-payoff` (`19.20s – 23.85s`): Mateo toma sorbo feliz + tarjeta con foto real `assets/agua_jamaica.jpg` + onda verde de glucosa estable.
  5. `scene-5-cta` (`23.85s – 30.50s`): Cierre de marca PicoCero™ con portada de la Guía Gratis (7 desayunos y cenas) y `picocero.lat`, sostenido 2 s tras el fin de la voz.
- **Reglas BANNED cumplidas:** Cero fondos vacíos oscuros con partículas flotantes genéricas, cero tarjetas apiladas idénticas en fila, cero animaciones de "respiración" en títulos o UI, cero primitivas planas sin sombreado/contacto, cero cuadros iniciales en negro.
