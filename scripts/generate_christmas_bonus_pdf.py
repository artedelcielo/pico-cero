"""Generate PicoCero Bono #3 (Edicion Limitada Diciembre): Especial Posadas & Cena Navidena Sin Picos."""
from __future__ import annotations

import base64
import html
import io
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List

from PIL import Image as PILImage

REPO_ROOT = Path(__file__).resolve().parent.parent
RENDER_MJS = REPO_ROOT / "scripts" / "render_editorial_pdf.mjs"
OUT_CHRISTMAS_BONUS = REPO_ROOT / "deliverables" / "PicoCero_Bono_3_Navidad_Posadas.pdf"

HOTMART_PRO_URL = "https://www.picocero.lat/#comprar"
WHATSAPP_URL = (
    "https://wa.me/5212741418365?text=Hola%20PicoCero%2C%20quiero%20adquirir%20el%20Kit%20Completo%20de%2050%20Antojos%20%2B%20Bono%20Navidad."
)


def image_to_data_uri(rel_path: str, max_w: int = 840, max_h: int = 540, quality: int = 78) -> str:
    img_path = REPO_ROOT / "public" / rel_path.lstrip("/")
    if not img_path.exists():
        return ""
    with PILImage.open(img_path) as im:
        rgb = im.convert("RGB")
        rgb.thumbnail((max_w, max_h), PILImage.Resampling.LANCZOS)
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=quality, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def shared_css() -> str:
    return """
      @page { size: letter; margin: 0; }
      *, *::before, *::after { box-sizing: border-box; }
      html, body {
        margin: 0; padding: 0;
        font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
        color: #18181b; background: #fcf8f0;
        -webkit-print-color-adjust: exact; print-color-adjust: exact;
      }
      .page {
        width: 8.5in; height: 11in; position: relative; overflow: hidden;
        background: #fcf8f0; page-break-after: always; break-after: page;
      }
      .page:last-child { page-break-after: auto; break-after: auto; }
      .cover-page {
        background:
          radial-gradient(circle at 82% 16%, rgba(16, 185, 129, 0.24) 0%, rgba(16, 185, 129, 0) 48%),
          radial-gradient(circle at 14% 85%, rgba(159, 18, 57, 0.28) 0%, rgba(159, 18, 57, 0) 50%),
          linear-gradient(160deg, #0b2419 0%, #091d14 64%, #06120c 100%);
        color: #fffdf7;
      }
      .cover-frame {
        position: absolute; inset: 22px;
        border: 1.5px solid rgba(253, 224, 71, 0.42); border-radius: 22px;
        padding: 36px 42px; display: flex; flex-direction: column; justify-content: space-between;
      }
      .cover-top { display: flex; justify-content: space-between; align-items: center; }
      .brand-lockup { display: inline-flex; align-items: center; gap: 10px; font-size: 21px; font-weight: 900; letter-spacing: -0.02em; }
      .brand-badge-p { width: 28px; height: 28px; border-radius: 8px; background: #059669; color: #ffffff; display: inline-flex; align-items: center; justify-content: center; font-weight: 900; font-style: italic; font-size: 16px; }
      .brand-lockup span.c-accent { color: #34d399; }
      .edition-pill {
        padding: 6px 14px; border-radius: 999px;
        background: rgba(253, 224, 71, 0.16); border: 1.5px solid #fde047;
        color: #fde047; font-size: 11px; font-weight: 800; letter-spacing: 0.08em;
      }
      .cover-kicker { color: #fde047; font-size: 12px; font-weight: 800; letter-spacing: 0.14em; margin-bottom: 12px; }
      .cover-title {
        font-family: "Fraunces", Georgia, serif; font-size: 42px; font-weight: 900; line-height: 1.05;
        margin: 0 0 14px; color: #fffdf7;
      }
      .cover-title em { font-style: normal; color: #fde047; }
      .cover-sub { font-size: 15px; line-height: 1.52; color: #d6e4dc; max-width: 630px; margin: 0; }
      .cover-gallery {
        display: grid; grid-template-columns: 1.25fr 1fr; grid-template-rows: 175px 175px; gap: 14px; margin: 16px 0;
      }
      .gal-item {
        position: relative; border-radius: 18px; overflow: hidden;
        border: 2.5px solid rgba(253, 224, 71, 0.5); box-shadow: 0 16px 32px rgba(0, 0, 0, 0.38);
      }
      .gal-item.big { grid-row: 1 / span 2; }
      .gal-item img { width: 100%; height: 100%; object-fit: cover; display: block; }
      .gal-cap {
        position: absolute; left: 10px; bottom: 10px;
        background: rgba(9, 29, 20, 0.88); color: #fffdf7;
        font-size: 10.5px; font-weight: 800; padding: 5px 11px; border-radius: 999px;
        border: 1px solid rgba(253, 224, 71, 0.5);
      }
      .cover-badges { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
      .cb-card {
        background: rgba(255, 255, 255, 0.08); border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 12px; padding: 12px 14px;
      }
      .cb-card b { display: block; color: #fde047; font-size: 13px; margin-bottom: 3px; }
      .cb-card span { color: #d6e4dc; font-size: 11px; line-height: 1.35; display: block; }
      .cover-foot {
        display: flex; justify-content: space-between; align-items: center;
        border-top: 1px solid rgba(255, 255, 255, 0.16); padding-top: 12px;
        font-size: 11px; color: #a7c4b5;
      }
      .inner-wrap { padding: 38px 46px 58px; height: 100%; }
      .top-bar {
        display: flex; justify-content: space-between; align-items: center;
        border-bottom: 1.5px solid #e6decb; padding-bottom: 10px; margin-bottom: 18px;
      }
      .top-bar .tb-left { font-size: 11px; font-weight: 900; letter-spacing: 0.12em; color: #9f1239; }
      .top-bar .tb-right { font-size: 11px; font-weight: 700; color: #71717a; }
      .page-h1 { font-family: "Fraunces", Georgia, serif; font-size: 29px; font-weight: 900; color: #091d14; margin: 0 0 8px; line-height: 1.12; }
      .page-lead { font-size: 13.5px; line-height: 1.5; color: #3f3f46; margin: 0 0 18px; }
      .card-white {
        background: #ffffff; border: 1.2px solid #e5dec9; border-radius: 14px; padding: 14px 16px;
        box-shadow: 0 4px 14px rgba(24, 24, 27, 0.04);
      }
      .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 14px; }
      .step-num {
        display: inline-flex; width: 24px; height: 24px; border-radius: 999px;
        background: #0b2419; color: #fde047; font-size: 12px; font-weight: 900;
        align-items: center; justify-content: center; margin-bottom: 6px;
      }
      .step-title { font-size: 13.5px; font-weight: 900; color: #091d14; margin: 0 0 4px; }
      .step-body { font-size: 11.8px; line-height: 1.45; color: #3f3f46; margin: 0; }
      .hero-recipe {
        display: grid; grid-template-columns: 1fr; gap: 14px;
      }
      .photo-banner {
        width: 100%; height: 240px; border-radius: 18px; overflow: hidden; position: relative;
        border: 2px solid #e5dec9; box-shadow: 0 12px 26px rgba(9, 29, 20, 0.1);
      }
      .photo-banner img { width: 100%; height: 100%; object-fit: cover; display: block; }
      .photo-tag {
        position: absolute; top: 12px; left: 12px;
        background: #9f1239; color: #fffdf7; padding: 5px 12px; border-radius: 999px;
        font-size: 10.5px; font-weight: 900; letter-spacing: 0.08em;
      }
      .time-tag {
        position: absolute; bottom: 12px; right: 12px;
        background: rgba(9, 29, 20, 0.9); color: #fde047; padding: 5px 12px; border-radius: 999px;
        font-size: 11px; font-weight: 800;
      }
      .recipe-cols { display: grid; grid-template-columns: 0.92fr 1.08fr; gap: 16px; }
      .sec-label {
        font-size: 11px; font-weight: 900; letter-spacing: 0.1em; color: #059669;
        margin: 0 0 8px; text-transform: uppercase;
      }
      ul.ing-list { margin: 0; padding: 0; list-style: none; }
      ul.ing-list li {
        font-size: 12.2px; line-height: 1.44; color: #27272a;
        padding: 5px 0; border-bottom: 1px dashed #ebe4d3;
        display: flex; align-items: flex-start; gap: 7px;
      }
      ul.ing-list li::before { content: "✓"; color: #059669; font-weight: 900; }
      ol.step-list { margin: 0; padding-left: 18px; }
      ol.step-list li {
        font-size: 12.2px; line-height: 1.48; color: #27272a; margin-bottom: 7px;
      }
      .curve-box {
        background: #ecfdf5; border: 1.4px solid #a7f3d0; border-radius: 14px; padding: 12px 15px;
        margin-top: 12px;
      }
      .curve-box b { display: block; font-size: 11px; color: #065f46; letter-spacing: 0.08em; margin-bottom: 4px; }
      .curve-box p { margin: 0; font-size: 12px; line-height: 1.45; color: #064e3b; }
      .macros-row {
        display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px;
      }
      .m-pill {
        background: #ffffff; border: 1px solid #e5dec9; border-radius: 10px; padding: 7px 10px; text-align: center;
      }
      .m-pill span { display: block; font-size: 9.5px; color: #71717a; font-weight: 800; letter-spacing: 0.06em; }
      .m-pill b { font-size: 13px; color: #091d14; }
      .page-footer {
        position: absolute; left: 46px; right: 46px; bottom: 20px;
        display: flex; justify-content: space-between; align-items: center;
        border-top: 1px solid #e5dec9; padding-top: 8px;
        font-size: 10px; font-weight: 700; color: #71717a;
      }
    """


CHRISTMAS_RECIPES: List[Dict[str, object]] = [
    {
        "num": "01",
        "title": "Buñuelos Crujientes de Almendra y Canela",
        "time": "12 min",
        "portions": "4 piezas",
        "photo": "/images/v2/navidad-bunuelos.jpg",
        "ingredients": [
            "1 taza (100 g) de harina de almendra fina",
            "80 g de queso mozzarella rallado (derretido)",
            "1 huevo grande + 1/2 cdita de polvo para hornear",
            "1 cda de aceite de coco o mantequilla ghee",
            "2 cdas de monk fruit granulado + 1 cdita de canela molida",
        ],
        "steps": [
            "Derrite el mozzarella 30 s en microondas y mezcla rápido con harina de almendra, huevo y polvo para hornear hasta formar masa suave.",
            "Divide en 4 bolitas, aplana entre dos papeles encerados hasta dejar discos muy delgados.",
            "Dora en sartén con aceite de coco a fuego medio-bajo 2 minutos por lado o en airfryer 6 min a 180 °C hasta que queden bien crujientes.",
            "Escurre en papel y espolvorea de inmediato con la mezcla de monk fruit y canela.",
        ],
        "curveNote": "Cero harina de trigo ni azúcar glas. La almendra y el queso aportan fibra, proteína y grasa que evitan el pico de glucosa después de cenar.",
        "tip": "Si quieres el toque clásico de feria, rocía 1 cucharada de jarabe sin azúcar sabor maple o ponche tibio encima.",
        "macros": {"netCarbs": "3g", "protein": "11g", "fiber": "3g", "impact": "Muy Bajo"},
    },
    {
        "num": "02",
        "title": "Ponche Navideño Ligero Sin Jarabes",
        "time": "15 min",
        "portions": "4 tazas",
        "photo": "/images/v2/navidad-ponche.jpg",
        "ingredients": [
            "1 litro de agua natural + 2 cdas de flor de jamaica seca",
            "2 rajas grandes de canela + 3 clavos de olor",
            "3 tejocotes picados + 2 guayabas medianas en cuartos",
            "1/2 manzana verde en láminas delgadas (opcional)",
            "2 a 3 cdas de monk fruit dorado al gusto",
        ],
        "steps": [
            "Hierve el agua con la canela, clavos de olor y flor de jamaica durante 6 minutos para sacar todo el aroma y color.",
            "Agrega los tejocotes y las guayabas (sin exceso de caña ni pasas) y cocina a fuego suave 8 minutos más.",
            "Retira del fuego, endulza con monk fruit al gusto y sirve bien caliente en jarrito de barro.",
            "Disfruta primero las tazas calientes con moderación de fruta sólida.",
        ],
        "curveNote": "El ponche tradicional concentra piloncillo, azúcar, caña y tamarindo azucarado. Esta versión conserva 100% el aroma navideño sin piloncillo añadido.",
        "tip": "Toma 1 taza tibia después de cenar proteína para cerrar la noche satisfecho.",
        "macros": {"netCarbs": "5g", "protein": "1g", "fiber": "3g", "impact": "Bajo"},
    },
    {
        "num": "03",
        "title": "Chocolate Caliente Especiado Sin Picos",
        "time": "5 min",
        "portions": "2 tazas",
        "photo": "/images/v2/navidad-chocolate.jpg",
        "ingredients": [
            "2 tazas de leche de almendra sin azúcar (o mitad agua / mitad coco)",
            "2 cdas colmadas de cacao puro 100% sin azúcar",
            "1/2 cdita de canela en polvo + 1/2 cdita de extracto de vainilla",
            "1 a 2 cdas de monk fruit al gusto",
            "1 pizca de sal marina + 1 cda de crema para batir opcional",
        ],
        "steps": [
            "Calienta la leche en pocillo a fuego medio hasta que empiece a humear sin hervir fuerte.",
            "Agrega el cacao puro, canela, vainilla, sal y monk fruit.",
            "Bate vigorosamente con molinillo o batidor de mano 45 segundos hasta lograr espuma densa.",
            "Sirve caliente con una raja de canela.",
        ],
        "curveNote": "Una tablilla comercial aporta más de 18 g de azúcar por taza. Con cacao puro + grasa limpia de almendra/crema obtienes saciedad sin rebote.",
        "tip": "Si lo tomas en una posada fría, acompáñalo con un puñito de nueces pecanas.",
        "macros": {"netCarbs": "3g", "protein": "4g", "fiber": "4g", "impact": "Muy Bajo"},
    },
    {
        "num": "04",
        "title": "Ensalada Navideña Cremosa Sin Azúcar",
        "time": "8 min",
        "portions": "4 porciones",
        "photo": "/images/v2/navidad-ensalada.jpg",
        "ingredients": [
            "1 manzana verde en cubitos con cáscara (aporta fibra)",
            "2 tallos de apio fresco picados fino",
            "1/2 taza de nuez pecana troceada",
            "3/4 taza de yogur griego natural sin azúcar + 2 cdas de crema ácida",
            "1 cda de monk fruit + pizca de canela o vainilla",
        ],
        "steps": [
            "Mezcla en un tazón el yogur griego, la crema ácida, el monk fruit y una gota de vainilla hasta tener un aderezo sedoso.",
            "Incorpora el apio picado, la manzana verde en cubos y las nueces pecanas.",
            "Refrigera 10 minutos antes de llevar a la mesa navideña.",
            "Sirve como acompañamiento fresco junto al pavo o lomo.",
        ],
        "curveNote": "Cambiamos leche condensada y piña en almíbar por yogur griego proteico, fibra de apio y nuez pecana crocante.",
        "tip": "Nadie en la mesa nota la diferencia y te evita 35 g de azúcar escondida por plato.",
        "macros": {"netCarbs": "6g", "protein": "7g", "fiber": "3g", "impact": "Bajo"},
    },
]


def build_html() -> str:
    bunuelos_uri = image_to_data_uri("/images/v2/navidad-bunuelos.jpg")
    ponche_uri = image_to_data_uri("/images/v2/navidad-ponche.jpg")
    choco_uri = image_to_data_uri("/images/v2/navidad-chocolate.jpg")
    ensalada_uri = image_to_data_uri("/images/v2/navidad-ensalada.jpg")

    pages: List[str] = []

    # Page 1: Cover
    pages.append(
        f"""
        <section class="page cover-page">
          <div class="cover-frame">
            <div class="cover-top">
              <div class="brand-lockup"><span class="brand-badge-p">P</span>PICO<span class="c-accent">CERO</span></div>
              <div class="edition-pill">BONO #3 • EDICIÓN LIMITADA DICIEMBRE</div>
            </div>
            <div>
              <div class="cover-kicker">ESPECIAL POSADAS, NOCHEBUENA Y RECALENTADO</div>
              <h1 class="cover-title">Navidad &amp; Posadas<br><em>Sin Picos de Glucosa</em></h1>
              <p class="cover-sub">No tienes que cenar lechuga en diciembre ni llegar asustado a enero. Aquí tienes las 4 fórmulas festivas y el protocolo exacto de orden en la mesa para disfrutar con tu familia.</p>
            </div>
            <div class="cover-gallery">
              <div class="gal-item big"><img src="{bunuelos_uri}" alt="Buñuelos"/><span class="gal-cap">Buñuelos de Almendra</span></div>
              <div class="gal-item"><img src="{ponche_uri}" alt="Ponche"/><span class="gal-cap">Ponche Sin Jarabes</span></div>
              <div class="gal-item"><img src="{choco_uri}" alt="Chocolate"/><span class="gal-cap">Chocolate Especiado</span></div>
            </div>
            <div class="cover-badges">
              <div class="cb-card"><b>Protocolo Nochebuena</b><span>Qué comer primero en posadas, pavo, lomo y romeritos</span></div>
              <div class="cb-card"><b>4 Fórmulas Festivas</b><span>Buñuelos, ponche, chocolate y ensalada en 5–15 min</span></div>
              <div class="cb-card"><b>Guía Recalentado</b><span>Cómo disfrutar el 25 y el 1° de enero sin rebote</span></div>
            </div>
            <div class="cover-foot">
              <span>PicoCero™ • Complemento Oficial del Sistema 50 Antojos</span>
              <span>Uso práctico para toda la familia</span>
            </div>
          </div>
        </section>
        """
    )

    # Page 2: Protocolo Nochebuena & Posadas + SVG curve
    pages.append(
        f"""
        <section class="page">
          <div class="inner-wrap">
            <div class="top-bar">
              <span class="tb-left">PROTOCOLO DE SUPERVIVENCIA • DICIEMBRE</span>
              <span class="tb-right">Página 2 de 7</span>
            </div>
            <h1 class="page-h1">El Orden Secreto en Posadas y Nochebuena</h1>
            <p class="page-lead">En diciembre no pierdes por el pavo o el lomo; el pico ocurre cuando llegas con hambre y arrancas con ponche dulce, pan blanco o botana frita con el estómago vacío.</p>
            <div class="grid-3">
              <div class="card-white">
                <span class="step-num">1</span>
                <h3 class="step-title">Primero: Fibra o Verde</h3>
                <p class="step-body">Antes del plato fuerte, come una porción de ensalada verde, nopales, apio o romeritos (sin exceso de papa). Crea una red protectora en tu intestino.</p>
              </div>
              <div class="card-white">
                <span class="step-num">2</span>
                <h3 class="step-title">Segundo: Proteína + Grasa</h3>
                <p class="step-body">Pavo, lomo al horno, pierna, bacalao o carne asada de posada. Esta combinación frena el vaciamiento gástrico y te da saciedad real.</p>
              </div>
              <div class="card-white">
                <span class="step-num">3</span>
                <h3 class="step-title">Al Final: El Toque Festivo</h3>
                <p class="step-body">Si quieres probar pasta, relleno o postre navideño, déjalo al último. Mismo platillo, pero con una curva muchísimo más plana y sin sueño pesado.</p>
              </div>
            </div>

            <div class="card-white" style="margin-bottom: 14px;">
              <div class="sec-label" style="margin-bottom: 6px;">Comparativa Visual: Misma Cena Navideña, Distinto Orden</div>
              <svg viewBox="0 0 680 170" width="100%" height="165" xmlns="http://www.w3.org/2000/svg">
                <rect x="0" y="0" width="680" height="170" rx="12" fill="#fcfaf5"/>
                <line x1="50" y1="138" x2="645" y2="138" stroke="#d4d4d8" stroke-width="1.5"/>
                <line x1="50" y1="22" x2="50" y2="138" stroke="#d4d4d8" stroke-width="1.5"/>
                <path d="M55,126 C115,122 150,26 205,28 C255,30 285,134 345,132 C410,130 480,120 635,124" fill="none" stroke="#be123c" stroke-width="3.5" stroke-dasharray="6 4"/>
                <path d="M55,126 C140,120 200,90 270,88 C355,86 445,104 635,112" fill="none" stroke="#059669" stroke-width="4"/>
                <rect x="380" y="18" width="250" height="46" rx="8" fill="#ffffff" stroke="#e5dec9"/>
                <line x1="392" y1="33" x2="418" y2="33" stroke="#be123c" stroke-width="3" stroke-dasharray="5 3"/>
                <text x="426" y="37" font-size="11" font-weight="700" fill="#881337">Pan / Ponche primero (Pico + Sueño)</text>
                <line x1="392" y1="50" x2="418" y2="50" stroke="#059669" stroke-width="3.5"/>
                <text x="426" y="54" font-size="11" font-weight="700" fill="#065f46">Orden PicoCero™ (Curva Estable)</text>
                <text x="58" y="154" font-size="10.5" font-weight="700" fill="#71717a">Inicio cena</text>
                <text x="200" y="154" font-size="10.5" font-weight="700" fill="#71717a">45 min</text>
                <text x="390" y="154" font-size="10.5" font-weight="700" fill="#71717a">90 min</text>
                <text x="570" y="154" font-size="10.5" font-weight="700" fill="#71717a">2 horas</text>
              </svg>
            </div>

            <div class="grid-3" style="grid-template-columns: 1fr 1fr; margin-bottom: 0;">
              <div class="card-white">
                <div class="sec-label">Qué pedir en barra de posada</div>
                <p class="step-body"><strong>Sí conviene:</strong> agua mineral con limón y sal, té caliente, café negro o americano, o si brindas: 1 copa de vino tinto seco o tequila derecho con agua mineral (nunca jugos ni refrescos).</p>
              </div>
              <div class="card-white">
                <div class="sec-label">El truco post-cena (10 min)</div>
                <p class="step-body">Después de cenar, ayuda a recoger platos, camina 10 minutos platicando o baila 2 canciones. Usar tus músculos absorbe glucosa directo sin esfuerzo extra.</p>
              </div>
            </div>
          </div>
          <div class="page-footer">
            <span>PicoCero™ • Bono #3 Edición Navidad</span>
            <span>Protocolo Posadas &amp; Nochebuena</span>
          </div>
        </section>
        """
    )

    # Pages 3-6: 4 Christmas Recipes
    photo_map = {
        "/images/v2/navidad-bunuelos.jpg": bunuelos_uri,
        "/images/v2/navidad-ponche.jpg": ponche_uri,
        "/images/v2/navidad-chocolate.jpg": choco_uri,
        "/images/v2/navidad-ensalada.jpg": ensalada_uri,
    }

    for idx, rec in enumerate(CHRISTMAS_RECIPES, start=3):
        uri = photo_map[str(rec["photo"])]
        ing_html = "".join(f"<li>{html.escape(i)}</li>" for i in rec["ingredients"])  # type: ignore[arg-type]
        steps_html = "".join(f"<li>{html.escape(s)}</li>" for s in rec["steps"])  # type: ignore[arg-type]
        macros = rec["macros"]  # type: ignore[assignment]
        pages.append(
            f"""
            <section class="page">
              <div class="inner-wrap">
                <div class="top-bar">
                  <span class="tb-left">RECETA NAVIDEÑA #{html.escape(str(rec['num']))}</span>
                  <span class="tb-right">Página {idx} de 7</span>
                </div>
                <div class="hero-recipe">
                  <div class="photo-banner">
                    <img src="{uri}" alt="{html.escape(str(rec['title']))}"/>
                    <span class="photo-tag">EDICIÓN DICIEMBRE • SIN PICOS</span>
                    <span class="time-tag">⏱ {html.escape(str(rec['time']))} • {html.escape(str(rec['portions']))}</span>
                  </div>
                  <h1 class="page-h1" style="margin-bottom: 2px;">{html.escape(str(rec['title']))}</h1>
                  <div class="recipe-cols">
                    <div class="card-white">
                      <div class="sec-label">Ingredientes Exactos</div>
                      <ul class="ing-list">{ing_html}</ul>
                      <div class="macros-row">
                        <div class="m-pill"><span>CARBS NET</span><b>{html.escape(str(macros['netCarbs']))}</b></div>
                        <div class="m-pill"><span>PROTEÍNA</span><b>{html.escape(str(macros['protein']))}</b></div>
                        <div class="m-pill"><span>FIBRA</span><b>{html.escape(str(macros['fiber']))}</b></div>
                        <div class="m-pill"><span>IMPACTO</span><b>{html.escape(str(macros['impact']))}</b></div>
                      </div>
                    </div>
                    <div>
                      <div class="card-white">
                        <div class="sec-label">Preparación Paso a Paso</div>
                        <ol class="step-list">{steps_html}</ol>
                        <p class="step-body" style="margin-top:8px; padding-top:8px; border-top:1px solid #ebe4d3;"><strong>Tip PicoCero:</strong> {html.escape(str(rec['tip']))}</p>
                      </div>
                      <div class="curve-box">
                        <b>CRITERIO GLUCÉMICO</b>
                        <p>{html.escape(str(rec['curveNote']))}</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
              <div class="page-footer">
                <span>PicoCero™ • Bono #3 Edición Navidad</span>
                <span>Página {idx}</span>
              </div>
            </section>
            """
        )

    # Page 7: Recalentado + Closing
    pages.append(
        f"""
        <section class="page">
          <div class="inner-wrap">
            <div class="top-bar">
              <span class="tb-left">25 DE DICIEMBRE &amp; 1° DE ENERO</span>
              <span class="tb-right">Página 7 de 7</span>
            </div>
            <h1 class="page-h1">Guía Rápida del Recalentado Inteligente</h1>
            <p class="page-lead">El 25 de diciembre y el 1° de enero son días de recalentado delicioso. Con estos 3 ajustes disfrutas lo que sobró de la cena sin pesadez ni picos:</p>
            <div class="grid-3">
              <div class="card-white">
                <span class="step-num">1</span>
                <h3 class="step-title">Tacos en Hoja o Nopal</h3>
                <p class="step-body">En lugar de 4 bolillos para tu torta de pavo o bacalao, usa láminas de jícama, lechuga orejona o 1 nopal asado. Conservas todo el sabor del guiso.</p>
              </div>
              <div class="card-white">
                <span class="step-num">2</span>
                <h3 class="step-title">Desayuno Proteico</h3>
                <p class="step-body">Nunca desayunes recalentado dulce o pan con café solo. Arranca el día con 2 huevos + pavo/lomo deshebrado + aguacate para estabilizar toda la tarde.</p>
              </div>
              <div class="card-white">
                <span class="step-num">3</span>
                <h3 class="step-title">Retoma en Enero</h3>
                <p class="step-body">El 2 de enero abre tu <strong>Bono #2 (Plan de 14 Días)</strong> del Manual PRO y sigue los menús paso a paso sin estrés ni dietas extremas.</p>
              </div>
            </div>
            <div class="card-white" style="background: #0b2419; color: #fffdf7; border-color: #fde047; padding: 24px 26px; margin-top: 12px;">
              <div class="cover-kicker" style="margin-bottom: 6px;">TU SISTEMA COMPLETO ESTÁ LISTO</div>
              <h2 style="font-family:'Fraunces',Georgia,serif; font-size:24px; margin:0 0 8px; color:#fffdf7;">¿Dudas con algún ingrediente o sustitución en tu ciudad?</h2>
              <p style="font-size:13px; line-height:1.5; color:#d6e4dc; margin:0 0 14px;">Escríbenos directo por WhatsApp y te ayudamos a adaptar cualquier receta de Navidad o del Manual PRO con lo que tengas en tu súper local.</p>
              <a href="{WHATSAPP_URL}" style="display:inline-block; background:#fde047; color:#091d14; font-weight:900; font-size:13px; padding:11px 22px; border-radius:999px; text-decoration:none;">Escribir a Soporte PicoCero™ →</a>
            </div>
          </div>
          <div class="page-footer">
            <span>PicoCero™ • Sistema Antojos Reales Sin Picos</span>
            <span>Edición Limitada Diciembre</span>
          </div>
        </section>
        """
    )

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>Bono #3 Especial Navidad y Posadas — PicoCero™</title>
  <style>{shared_css()}</style>
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""


def main() -> None:
    OUT_CHRISTMAS_BONUS.parent.mkdir(parents=True, exist_ok=True)
    html_text = build_html()
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(html_text)
        tmp_html = Path(tf.name)
    try:
        res = subprocess.run(
            ["node", str(RENDER_MJS), str(tmp_html), str(OUT_CHRISTMAS_BONUS)],
            capture_output=True,
            text=True,
            check=True,
        )
        print(res.stdout.strip())
    finally:
        tmp_html.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
