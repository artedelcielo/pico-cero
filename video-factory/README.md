# Fábrica Local de Videos PicoCero ($0 APIs de pago • RTX 4060)

Pipeline automático para producir Reels, TikToks y YouTube Shorts 9:16 (1080×1920) desde tus 176 recetas y tus clips/voces locales.

## Flujo diario en 3 pasos

### Paso 1: Generar guiones y prompts de Google Flow
```powershell
python video-factory\generate_scripts.py --limit 15 --category maestria-mexicana
```
Esto crea:
- `video-factory/output_scripts/*.txt` — guiones de 30–35s con gancho + ingredientes + CTA a `picocero.lat`.
- `video-factory/prompts_google_flow.txt` — prompts listos para copiar en Google Flow cuando tengas tu Plan Pro.

### Paso 2: Poner las voces (Voicebox o respaldo gratis)
- **Opción ideal (Voicebox):** Genera tus narraciones con Voicebox usando los textos de `output_scripts/` y guarda los archivos con el **mismo nombre** (ej. `01_chilaquiles_nopal.wav`) dentro de `video-factory/audio_input/`.
- **Opción automática 100% gratis:** Si quieres sacar audios al instante sin abrir Voicebox:
```powershell
python video-factory\generate_tts_fallback.py --limit 5 --voice es-MX-DaliaNeural
```
*(No sobrescribe los audios que ya hayas guardado desde Voicebox).*

### Paso 3: Renderizar videos 9:16 con tu RTX 4060
- *(Opcional)* Mete clips `.mp4` de cocina (de tus programas o de Google Flow) en `video-factory/clips_input/` y música suave en `video-factory/music_input/`. Si no metes clips, usa y anima automáticamente las fotos reales de cada platillo.
- Ejecuta:
```powershell
python video-factory\render_videos.py --limit 5
```
Los videos listos para subir quedan en `video-factory/output_videos/*.mp4`.
