"""Generate a Canva-grade editorial Lead Magnet PDF from real PicoCero recipes via Chromium."""

from __future__ import annotations

import base64
import html
import io
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Tuple

from PIL import Image as PILImage

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "video-factory"))
from recipe_parser import RecipeData, clean_markdown, load_all_recipes  # noqa: E402


OUTPUT_PDF = REPO_ROOT / "public" / "downloads" / "guia-7-desayunos-cenas-picocero.pdf"
RENDER_MJS = REPO_ROOT / "scripts" / "render_editorial_pdf.mjs"
HOTMART_LINK = "https://go.hotmart.com/D104886444I?ap=c7c0&src=pdf_lead_magnet"
WHATSAPP_LINK = "https://wa.me/5212741418365"

FEATURED_SLUGS = [
    ("maestria-mexicana/chilaquiles-nopal", "Desayuno sin Picos"),
    ("maestria-mexicana/huevos-divorciados-nopal", "Desayuno Clásico"),
    ("maestria-mexicana/omelette-flor-calabaza", "Desayuno Ligero"),
    ("maestria-mexicana/tacos-lechu-pastor", "Cena Antojo"),
    ("maestria-mexicana/caldo-tlalpeno", "Comida o Cena"),
    ("maestria-mexicana/rajas-crema-pollo", "Cena Reconfortante"),
    ("maestria-mexicana/pescado-veracruzana", "Comida de Costa"),
]

GROCERY_CATEGORIES: List[Tuple[str, List[str]]] = [
    (
        "Verduras y Hierbas",
        [
            "8–10 nopales frescos",
            "1 manojo de flor de calabaza",
            "4 chiles poblanos y 2 serranos",
            "1 kg de jitomate y 2 cebollas",
            "1 lechuga romana u orejona",
            "2 calabacitas y 100 g ejotes",
            "2 aguacates Hass y limones",
            "Cilantro y epazote fresco",
        ],
    ),
    (
        "Proteínas",
        [
            "1 docena de huevos",
            "600 g de pechuga de pollo",
            "400 g de filete de pescado blanco",
            "300 g de lomo de cerdo (o pollo) para pastor",
        ],
    ),
    (
        "Lácteos y Despensa",
        [
            "250 g de queso panela o fresco",
            "1 bote chico de crema ligera",
            "Requesón fresco de canasta",
            "Aceite de aguacate o de oliva",
            "Ajo, comino, orégano, laurel y achiote",
            "Aceitunas verdes, alcaparras y chipotle",
        ],
    ),
]


def image_to_data_uri(img_path: Path, max_w: int = 1080, max_h: int = 720, quality: int = 80) -> str:
    """Resize and JPEG-compress a recipe photo into a lightweight base64 data URI."""
    if not img_path.exists():
        return ""
    with PILImage.open(img_path) as im:
        rgb = im.convert("RGB")
        rgb.thumbnail((max_w, max_h), PILImage.Resampling.LANCZOS)
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=quality, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def parse_step(step_text: str) -> Tuple[str, str]:
    """Split '1. Label: Rest of step' into ('Label', 'Rest of step')."""
    cleaned = re.sub(r"^\d+\.\s*", "", step_text.strip())
    if ":" in cleaned:
        label, rest = cleaned.split(":", 1)
        return label.strip(), rest.strip()
    return "", cleaned


def build_editorial_html(items: List[Tuple[RecipeData, str]]) -> str:
    """Construct a 10-page Canva-grade magazine HTML document."""
    uris = [image_to_data_uri(REPO_ROOT / "public" / rec.image.lstrip("/")) for rec, _ in items]

    chef_svg = """
    <svg viewBox="0 0 120 120" width="68" height="68" aria-hidden="true">
      <circle cx="60" cy="60" r="56" fill="#0b2419" stroke="#fde047" stroke-width="3"/>
      <path d="M24 108 C24 82 36 72 60 72 C84 72 96 82 96 108 Z" fill="#2d5a43"/>
      <path d="M44 74 L42 108 L78 108 L76 74 Z" fill="#f7efe2"/>
      <rect x="51" y="58" width="18" height="22" rx="7" fill="#c9855b"/>
      <rect x="37" y="24" width="46" height="44" rx="20" fill="#de9e74"/>
      <path d="M35 41 C33 23 44 15 60 15 C76 15 87 23 85 41 C80 33 74 30 60 29 C48 29 41 33 35 41 Z" fill="#1e242f"/>
      <circle cx="50" cy="46" r="3.2" fill="#1e242f"/>
      <circle cx="70" cy="46" r="3.2" fill="#1e242f"/>
      <path d="M51 56 Q60 63 69 55" stroke="#6f3622" stroke-width="2.6" fill="none" stroke-linecap="round"/>
    </svg>
    """

    index_cards = []
    for idx, ((rec, cat), uri) in enumerate(zip(items, uris), 1):
        index_cards.append(
            f"""
            <div class="idx-card">
              <img src="{uri}" alt="{html.escape(rec.title)}" />
              <div class="idx-meta">
                <span class="idx-cat">{idx:02d} • {html.escape(cat)}</span>
                <div class="idx-title">{html.escape(rec.title)}</div>
              </div>
              <span class="idx-pg">Pág. {idx + 2}</span>
            </div>
            """
        )

    recipe_pages = []
    for idx, ((rec, cat), uri) in enumerate(zip(items, uris), 1):
        portions = "2 personas"
        ing_items = []
        for raw_ing in rec.ingredients:
            clean_ing = clean_markdown(raw_ing)
            if clean_ing.lower().startswith("porciones:"):
                portions = clean_ing.split(":", 1)[1].strip()
            else:
                ing_items.append(f'<li><span class="dot"></span><span>{html.escape(clean_ing)}</span></li>')

        step_blocks = []
        tip_block = ""
        step_num = 1
        for raw_step in rec.steps:
            label, body = parse_step(clean_markdown(raw_step))
            if label.lower().startswith("tip") or label.lower().startswith("toque"):
                tip_block = f"""
                <div class="tip-box">
                  <div class="tip-title">★ {html.escape(label)} de Chef Mateo</div>
                  <p>{html.escape(body)}</p>
                </div>
                """
            else:
                lbl_html = f"<strong>{html.escape(label)}:</strong> " if label else ""
                step_blocks.append(
                    f"""
                    <div class="step-row">
                      <div class="step-num">{step_num}</div>
                      <div class="step-txt">{lbl_html}{html.escape(body)}</div>
                    </div>
                    """
                )
                step_num += 1

        recipe_pages.append(
            f"""
            <section class="page recipe-page">
              <div class="top-accent"></div>
              <div class="page-inner">
                <div class="rec-header">
                  <div>
                    <div class="kicker">RECETA #{idx:02d} • {html.escape(cat.upper())}</div>
                    <h2 class="rec-title">{html.escape(rec.title)}</h2>
                    <p class="rec-desc">{html.escape(clean_markdown(rec.description))}</p>
                  </div>
                  <div class="portion-badge">
                    <span class="p-lbl">PORCIONES</span>
                    <span class="p-val">{html.escape(portions)}</span>
                  </div>
                </div>

                <div class="hero-photo-wrap">
                  <img src="{uri}" alt="{html.escape(rec.title)}" />
                  <div class="hero-tag">Cocina Mexicana Sin Picos • PicoCero™</div>
                </div>

                <div class="rec-cols">
                  <aside class="ing-card">
                    <div class="card-head">Ingredientes de Mercado</div>
                    <ul class="ing-list">
                      {''.join(ing_items)}
                    </ul>
                  </aside>

                  <div class="steps-col">
                    <div class="steps-head">Preparación Paso a Paso</div>
                    {''.join(step_blocks)}
                    {tip_block}
                  </div>
                </div>
              </div>

              <footer class="page-footer">
                <span>PicoCero™ • Cocina Mexicana Sin Picos — www.picocero.lat</span>
                <span>Página {idx + 2} de 10</span>
              </footer>
            </section>
            """
        )

    grocery_cols = []
    for cat_name, g_items in GROCERY_CATEGORIES:
        li_html = "".join(f'<li><span class="chk"></span><span>{html.escape(x)}</span></li>' for x in g_items)
        grocery_cols.append(
            f"""
            <div class="groc-card">
              <div class="groc-head">{html.escape(cat_name)}</div>
              <ul class="groc-list">{li_html}</ul>
            </div>
            """
        )

    return f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <title>Guía Gratis PicoCero: 7 Desayunos y Cenas Mexicanas sin Picos</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap"
      rel="stylesheet"
    />
    <style>
      @page {{
        size: letter;
        margin: 0;
      }}
      *, *::before, *::after {{
        box-sizing: border-box;
      }}
      html, body {{
        margin: 0;
        padding: 0;
        font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
        color: #18181b;
        background: #fcf8f0;
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
      }}
      .page {{
        width: 8.5in;
        height: 11in;
        position: relative;
        overflow: hidden;
        background: #fcf8f0;
        page-break-after: always;
        break-after: page;
      }}
      .page:last-child {{
        page-break-after: auto;
        break-after: auto;
      }}

      /* ---------------- PAGE 1: EDITORIAL COVER ---------------- */
      .cover-page {{
        background:
          radial-gradient(circle at 82% 16%, rgba(16, 185, 129, 0.22) 0%, rgba(16, 185, 129, 0) 48%),
          radial-gradient(circle at 14% 85%, rgba(159, 18, 57, 0.22) 0%, rgba(159, 18, 57, 0) 50%),
          linear-gradient(160deg, #0b2419 0%, #091d14 64%, #06120c 100%);
        color: #fffdf7;
      }}
      .cover-frame {{
        position: absolute;
        inset: 22px;
        border: 1.5px solid rgba(253, 224, 71, 0.34);
        border-radius: 22px;
        padding: 36px 42px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
      }}
      .cover-top {{
        display: flex;
        justify-content: space-between;
        align-items: center;
      }}
      .brand-lockup {{
        display: inline-flex;
        align-items: center;
        gap: 10px;
        font-size: 21px;
        font-weight: 800;
        letter-spacing: -0.02em;
      }}
      .brand-dot {{
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: #10b981;
        box-shadow: 0 0 0 5px rgba(16, 185, 129, 0.25);
      }}
      .brand-lockup span {{ color: #4ade80; }}
      .edition-pill {{
        padding: 6px 14px;
        border-radius: 999px;
        background: rgba(253, 224, 71, 0.14);
        border: 1.5px solid #fde047;
        color: #fde047;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 0.08em;
      }}
      .cover-hero-text {{
        margin-top: 12px;
      }}
      .cover-kicker {{
        color: #4ade80;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 0.14em;
        margin-bottom: 12px;
      }}
      .cover-title {{
        font-family: "Fraunces", Georgia, serif;
        font-size: 46px;
        font-weight: 900;
        line-height: 1.04;
        margin: 0 0 14px;
        color: #fffdf7;
      }}
      .cover-title em {{
        font-style: normal;
        color: #fde047;
      }}
      .cover-sub {{
        font-size: 15.5px;
        line-height: 1.55;
        color: #d6e4dc;
        max-width: 620px;
        margin: 0;
      }}
      .cover-gallery {{
        display: grid;
        grid-template-columns: 1.28fr 1fr;
        grid-template-rows: 175px 175px;
        gap: 14px;
        margin: 18px 0;
      }}
      .gal-item {{
        position: relative;
        border-radius: 18px;
        overflow: hidden;
        border: 2.5px solid rgba(253, 224, 71, 0.5);
        box-shadow: 0 16px 32px rgba(0, 0, 0, 0.38);
      }}
      .gal-item.big {{
        grid-row: 1 / span 2;
      }}
      .gal-item img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
      }}
      .gal-cap {{
        position: absolute;
        left: 12px;
        bottom: 12px;
        padding: 5px 12px;
        border-radius: 999px;
        background: rgba(9, 25, 18, 0.88);
        border: 1px solid rgba(253, 224, 71, 0.45);
        color: #fffdf7;
        font-size: 11.5px;
        font-weight: 700;
      }}
      .cover-bottom {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-top: 14px;
        border-top: 1px solid rgba(255, 255, 255, 0.16);
      }}
      .cover-perks {{
        display: flex;
        gap: 18px;
        font-size: 12.5px;
        font-weight: 700;
        color: #e2ede6;
      }}
      .cover-perks b {{ color: #4ade80; }}
      .cover-url {{
        padding: 7px 16px;
        border-radius: 999px;
        background: #fde047;
        color: #0b2419;
        font-size: 13px;
        font-weight: 800;
      }}

      /* ---------------- SHARED INNER PAGE CHROME ---------------- */
      .top-accent {{
        height: 8px;
        width: 100%;
        background: linear-gradient(90deg, #0b2419 0%, #10b981 55%, #e09f1f 100%);
      }}
      .page-inner {{
        padding: 28px 42px 62px;
      }}
      .kicker {{
        color: #059669;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 0.12em;
        margin-bottom: 5px;
      }}
      .page-footer {{
        position: absolute;
        left: 42px;
        right: 42px;
        bottom: 20px;
        padding-top: 10px;
        border-top: 1px solid #e5dccb;
        display: flex;
        justify-content: space-between;
        font-size: 10.5px;
        font-weight: 600;
        color: #64748b;
      }}

      /* ---------------- PAGE 2: RULES + VISUAL INDEX ---------------- */
      .intro-title {{
        font-family: "Fraunces", Georgia, serif;
        font-size: 29px;
        font-weight: 900;
        color: #0b2419;
        margin: 0 0 8px;
      }}
      .intro-lead {{
        font-size: 13px;
        line-height: 1.5;
        color: #475569;
        margin: 0 0 18px;
      }}
      .rules-grid {{
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-bottom: 22px;
      }}
      .rule-card {{
        background: #0b2419;
        color: #f8fafc;
        border-radius: 16px;
        padding: 14px 15px;
        border: 1.5px solid #1e4d37;
      }}
      .rule-num {{
        display: inline-block;
        padding: 3px 9px;
        border-radius: 999px;
        background: #fde047;
        color: #0b2419;
        font-size: 11px;
        font-weight: 800;
        margin-bottom: 8px;
      }}
      .rule-card h3 {{
        font-size: 13.5px;
        font-weight: 800;
        margin: 0 0 6px;
        color: #ffffff;
      }}
      .rule-card p {{
        font-size: 11.2px;
        line-height: 1.45;
        margin: 0;
        color: #cbd5e1;
      }}
      .idx-heading {{
        font-family: "Fraunces", Georgia, serif;
        font-size: 20px;
        font-weight: 900;
        color: #0b2419;
        margin: 0 0 10px;
      }}
      .idx-grid {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 10px;
        margin-bottom: 18px;
      }}
      .idx-card {{
        display: flex;
        align-items: center;
        gap: 11px;
        background: #ffffff;
        border: 1.5px solid #e6dcc8;
        border-radius: 14px;
        padding: 8px 11px;
      }}
      .idx-card img {{
        width: 54px;
        height: 54px;
        border-radius: 10px;
        object-fit: cover;
        flex-shrink: 0;
      }}
      .idx-meta {{
        flex: 1;
        min-width: 0;
      }}
      .idx-cat {{
        display: block;
        font-size: 10px;
        font-weight: 800;
        color: #059669;
        text-transform: uppercase;
        letter-spacing: 0.05em;
      }}
      .idx-title {{
        font-size: 12.8px;
        font-weight: 800;
        color: #0b2419;
        line-height: 1.2;
      }}
      .idx-pg {{
        font-size: 10.5px;
        font-weight: 800;
        color: #9f1239;
        background: #ffe4e6;
        padding: 4px 8px;
        border-radius: 999px;
        white-space: nowrap;
      }}
      .chef-note {{
        display: flex;
        align-items: center;
        gap: 14px;
        background: #f5efe2;
        border: 1.5px solid #e2d5bd;
        border-radius: 16px;
        padding: 12px 16px;
      }}
      .chef-note-txt h4 {{
        font-size: 12.5px;
        font-weight: 800;
        color: #0b2419;
        margin: 0 0 3px;
      }}
      .chef-note-txt p {{
        font-size: 11.2px;
        line-height: 1.4;
        color: #475569;
        margin: 0;
      }}

      /* ---------------- PAGES 3–9: RECIPE SPREADS ---------------- */
      .rec-header {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 16px;
        margin-bottom: 12px;
      }}
      .rec-title {{
        font-family: "Fraunces", Georgia, serif;
        font-size: 29px;
        font-weight: 900;
        line-height: 1.08;
        color: #0b2419;
        margin: 0 0 5px;
      }}
      .rec-desc {{
        font-size: 12.5px;
        line-height: 1.42;
        color: #52525b;
        margin: 0;
      }}
      .portion-badge {{
        flex-shrink: 0;
        background: #0b2419;
        color: #ffffff;
        padding: 8px 14px;
        border-radius: 14px;
        text-align: center;
        border: 1.5px solid #fde047;
      }}
      .portion-badge .p-lbl {{
        display: block;
        font-size: 9px;
        font-weight: 800;
        color: #fde047;
        letter-spacing: 0.08em;
      }}
      .portion-badge .p-val {{
        font-size: 12.5px;
        font-weight: 800;
      }}
      .hero-photo-wrap {{
        position: relative;
        height: 248px;
        width: 100%;
        border-radius: 18px;
        overflow: hidden;
        border: 3px solid #ffffff;
        box-shadow: 0 12px 26px rgba(11, 36, 25, 0.14);
        margin-bottom: 16px;
      }}
      .hero-photo-wrap img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
      }}
      .hero-tag {{
        position: absolute;
        right: 12px;
        bottom: 12px;
        padding: 5px 12px;
        border-radius: 999px;
        background: rgba(11, 36, 25, 0.88);
        color: #fde047;
        font-size: 10.5px;
        font-weight: 800;
      }}
      .rec-cols {{
        display: grid;
        grid-template-columns: 0.84fr 1.32fr;
        gap: 18px;
        align-items: start;
      }}
      .ing-card {{
        background: #f5efe2;
        border: 1.5px solid #dfd1b8;
        border-radius: 16px;
        overflow: hidden;
      }}
      .card-head {{
        background: #0b2419;
        color: #fde047;
        font-size: 12.5px;
        font-weight: 800;
        padding: 10px 14px;
        letter-spacing: 0.02em;
      }}
      .ing-list {{
        list-style: none;
        padding: 12px 14px;
        margin: 0;
        display: flex;
        flex-direction: column;
        gap: 8px;
      }}
      .ing-list li {{
        display: flex;
        align-items: flex-start;
        gap: 8px;
        font-size: 11.4px;
        line-height: 1.38;
        color: #1f2937;
      }}
      .ing-list .dot {{
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #9f1239;
        margin-top: 5px;
        flex-shrink: 0;
      }}
      .steps-head {{
        font-size: 14px;
        font-weight: 800;
        color: #0b2419;
        margin-bottom: 10px;
        padding-bottom: 5px;
        border-bottom: 2px solid #10b981;
      }}
      .step-row {{
        display: flex;
        align-items: flex-start;
        gap: 10px;
        margin-bottom: 10px;
      }}
      .step-num {{
        width: 22px;
        height: 22px;
        border-radius: 50%;
        background: #0b2419;
        color: #fde047;
        font-size: 11px;
        font-weight: 800;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        margin-top: 1px;
      }}
      .step-txt {{
        font-size: 11.5px;
        line-height: 1.44;
        color: #27272a;
      }}
      .step-txt strong {{
        color: #0b2419;
      }}
      .tip-box {{
        margin-top: 10px;
        background: #fef9c3;
        border: 1.5px solid #f59e0b;
        border-left: 5px solid #d97706;
        border-radius: 12px;
        padding: 9px 12px;
      }}
      .tip-title {{
        font-size: 11.5px;
        font-weight: 800;
        color: #92400e;
        margin-bottom: 3px;
      }}
      .tip-box p {{
        font-size: 11px;
        line-height: 1.4;
        color: #451a03;
        margin: 0;
      }}

      /* ---------------- PAGE 10: GROCERY + HOTMART CTA ---------------- */
      .groc-grid {{
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin: 14px 0 20px;
      }}
      .groc-card {{
        background: #ffffff;
        border: 1.5px solid #dfd1b8;
        border-radius: 16px;
        overflow: hidden;
      }}
      .groc-head {{
        background: #143626;
        color: #fde047;
        font-size: 12px;
        font-weight: 800;
        padding: 9px 12px;
      }}
      .groc-list {{
        list-style: none;
        padding: 10px 12px;
        margin: 0;
        display: flex;
        flex-direction: column;
        gap: 7px;
      }}
      .groc-list li {{
        display: flex;
        align-items: flex-start;
        gap: 7px;
        font-size: 11px;
        line-height: 1.35;
        color: #1e293b;
      }}
      .chk {{
        width: 12px;
        height: 12px;
        border: 1.8px solid #10b981;
        border-radius: 3px;
        margin-top: 2px;
        flex-shrink: 0;
      }}
      .offer-box {{
        background:
          radial-gradient(circle at 90% 18%, rgba(253, 224, 71, 0.16) 0%, rgba(253, 224, 71, 0) 48%),
          linear-gradient(155deg, #0b2419 0%, #071710 100%);
        color: #ffffff;
        border-radius: 22px;
        border: 2.5px solid #fde047;
        padding: 24px 28px;
        box-shadow: 0 18px 36px rgba(11, 36, 25, 0.24);
      }}
      .offer-kicker {{
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        background: #9f1239;
        color: #ffffff;
        font-size: 10.5px;
        font-weight: 800;
        letter-spacing: 0.08em;
        margin-bottom: 10px;
      }}
      .offer-title {{
        font-family: "Fraunces", Georgia, serif;
        font-size: 25px;
        font-weight: 900;
        line-height: 1.12;
        margin: 0 0 10px;
      }}
      .offer-title span {{ color: #fde047; }}
      .offer-sub {{
        font-size: 12.5px;
        line-height: 1.48;
        color: #d6e4dc;
        margin: 0 0 14px;
      }}
      .offer-perks {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 8px 14px;
        margin-bottom: 18px;
        font-size: 11.8px;
        font-weight: 700;
        color: #ecfdf5;
      }}
      .offer-perks b {{ color: #4ade80; }}
      .cta-actions {{
        display: flex;
        align-items: center;
        gap: 14px;
        flex-wrap: wrap;
      }}
      .btn-hotmart {{
        display: inline-block;
        padding: 13px 22px;
        border-radius: 999px;
        background: #fde047;
        color: #0b2419;
        font-size: 13.5px;
        font-weight: 900;
        text-decoration: none;
        box-shadow: 0 8px 20px rgba(253, 224, 71, 0.28);
      }}
      .btn-wa {{
        display: inline-block;
        padding: 11px 16px;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.1);
        border: 1.5px solid #4ade80;
        color: #ffffff;
        font-size: 12px;
        font-weight: 700;
        text-decoration: none;
      }}
    </style>
  </head>
  <body>
    <!-- PAGE 1: EDITORIAL COVER -->
    <section class="page cover-page">
      <div class="cover-frame">
        <div class="cover-top">
          <div class="brand-lockup">
            <span class="brand-dot"></span>
            <div>Pico<span>Cero</span>™</div>
          </div>
          <div class="edition-pill">GUÍA PRÁCTICA GRATUITA</div>
        </div>

        <div class="cover-hero-text">
          <div class="cover-kicker">COCINA MEXICANA INTELIGENTE • SIN PICOS DE AZÚCAR</div>
          <h1 class="cover-title">7 Desayunos y Cenas <em>Mexicanas</em> que Cuidan tu Glucosa</h1>
          <p class="cover-sub">
            Platillos reales de fonda y hogar mexicano hechos con ingredientes económicos de mercado, porciones claras y lista de súper semanal para disfrutar en familia.
          </p>
        </div>

        <div class="cover-gallery">
          <div class="gal-item big">
            <img src="{uris[0]}" alt="{html.escape(items[0][0].title)}" />
            <div class="gal-cap">Receta #1 • {html.escape(items[0][0].title)}</div>
          </div>
          <div class="gal-item">
            <img src="{uris[1]}" alt="{html.escape(items[1][0].title)}" />
            <div class="gal-cap">{html.escape(items[1][0].title)}</div>
          </div>
          <div class="gal-item">
            <img src="{uris[6]}" alt="{html.escape(items[6][0].title)}" />
            <div class="gal-cap">{html.escape(items[6][0].title)}</div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-perks">
            <span><b>✓</b> 7 Recetas ilustradas</span>
            <span><b>✓</b> Lista de súper incluida</span>
            <span><b>✓</b> Sazón 100% mexicano</span>
          </div>
          <div class="cover-url">picocero.lat</div>
        </div>
      </div>
    </section>

    <!-- PAGE 2: GOLDEN RULES + VISUAL INDEX -->
    <section class="page">
      <div class="top-accent"></div>
      <div class="page-inner">
        <div class="kicker">ANTES DE PRENDER LA ESTUFA • MÉTODO PICOCERO</div>
        <h2 class="intro-title">Las 3 Reglas de Oro Sin Dejar de Disfrutar</h2>
        <p class="intro-lead">
          No necesitas comer triste ni comprar productos caros para mantener estable tu glucosa. Aplica estos tres ajustes sencillos antes de cada plato:
        </p>

        <div class="rules-grid">
          <div class="rule-card">
            <span class="rule-num">REGLA 01</span>
            <h3>Empieza por Fibra y Proteína</h3>
            <p>Comer primero verduras (nopal, caldos, ensalada) y proteína (huevo, pollo o pescado) amortigua el azúcar y frena la curva de glucosa.</p>
          </div>
          <div class="rule-card">
            <span class="rule-num">REGLA 02</span>
            <h3>Cambia la Base, No el Sazón</h3>
            <p>Cambia tortilla frita o harina blanca por nopal asado o lechuga firme. Las salsas, chiles, epazote y limón casi no aportan carbohidratos.</p>
          </div>
          <div class="rule-card">
            <span class="rule-num">REGLA 03</span>
            <h3>Camina 10 Minutos</h3>
            <p>Dar una caminata suave de 10 minutos después de desayunar o cenar ayuda a tus músculos a absorber la glucosa de forma natural.</p>
          </div>
        </div>

        <h3 class="idx-heading">Índice Visual de tus 7 Recetas</h3>
        <div class="idx-grid">
          {''.join(index_cards)}
        </div>

        <div class="chef-note">
          {chef_svg}
          <div class="chef-note-txt">
            <h4>Mensaje de Chef Mateo • PicoCero™</h4>
            <p>
              Todas estas recetas fueron pensadas con ingredientes que encuentras en cualquier mercado o tiendita de México.
              Aviso informativo: esta guía es educativa para cocinar en casa y no sustituye las indicaciones de tu médico.
            </p>
          </div>
        </div>
      </div>
      <footer class="page-footer">
        <span>PicoCero™ • Cocina Mexicana Sin Picos — www.picocero.lat</span>
        <span>Página 2 de 10</span>
      </footer>
    </section>

    {''.join(recipe_pages)}

    <!-- PAGE 10: GROCERY LIST + HOTMART OFFER -->
    <section class="page">
      <div class="top-accent"></div>
      <div class="page-inner">
        <div class="kicker">ORGANIZA TU SEMANA EN EL MERCADO</div>
        <h2 class="intro-title">Lista de Súper Económica</h2>
        <p class="intro-lead" style="margin-bottom: 8px;">
          Con esta compra preparas las 7 recetas completas de la guía sin desperdiciar comida ni gastar en ingredientes importados:
        </p>

        <div class="groc-grid">
          {''.join(grocery_cols)}
        </div>

        <div class="offer-box">
          <div class="offer-kicker">PACK COMPLETO • 7 DÍAS DE GARANTÍA EN HOTMART</div>
          <h3 class="offer-title">¿Te gustó esta muestra? Llévate <span>200 Recetas + 5 Bonos</span></h3>
          <p class="offer-sub">
            Accede al recetario digital completo de PicoCero por un pago único de <strong>$12.99 USD</strong> y olvídate de pensar qué cocinar cada día.
          </p>
          <div class="offer-perks">
            <span><b>✓</b> Desayunos, comidas y cenas mexicanas</span>
            <span><b>✓</b> Panes sin trigo y postres sin culpa</span>
            <span><b>✓</b> Plan práctico de jugoterapia y bebidas</span>
            <span><b>✓</b> Menús semanales listos para descargar</span>
          </div>
          <div class="cta-actions">
            <a class="btn-hotmart" href="{HOTMART_LINK}">QUIERO LAS 200 RECETAS ($12.99 USD) →</a>
            <a class="btn-wa" href="{WHATSAPP_LINK}">💬 ¿Dudas? Escríbenos por WhatsApp</a>
          </div>
        </div>
      </div>
      <footer class="page-footer">
        <span>PicoCero™ • Cocina Mexicana Sin Picos — www.picocero.lat</span>
        <span>Página 10 de 10</span>
      </footer>
    </section>
  </body>
</html>
"""


def generate_pdf() -> Path:
    all_recipes = {r.slug: r for r in load_all_recipes()}
    items: List[Tuple[RecipeData, str]] = [
        (all_recipes[slug], cat) for slug, cat in FEATURED_SLUGS if slug in all_recipes
    ]
    html_str = build_editorial_html(items)

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_str)
        tmp_html = Path(tmp.name)

    try:
        subprocess.run(
            ["node", str(RENDER_MJS), str(tmp_html), str(OUTPUT_PDF)],
            check=True,
        )
    finally:
        if tmp_html.exists():
            os.remove(tmp_html)

    return OUTPUT_PDF


if __name__ == "__main__":
    out = generate_pdf()
    print(f"PDF editorial generado correctamente: {out} ({out.stat().st_size} bytes)")
