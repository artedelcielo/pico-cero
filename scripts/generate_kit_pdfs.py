"""Generate BOTH PicoCero 2.0 Editorial Magazine PDFs via Chromium:
1. Free Lead Magnet PDF (`public/downloads/guia-gratis-5-antojos-picocero.pdf` + legacy alias)
2. Full Paid Product PDF (`deliverables/PicoCero_Sistema_Antojos_50_Recetas_PRO.pdf`)
"""
from __future__ import annotations

import base64
import html
import io
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List

from PIL import Image as PILImage

REPO_ROOT = Path(__file__).resolve().parent.parent
KIT_JSON = REPO_ROOT / "src" / "data" / "kit_v2_recipes.json"
RENDER_MJS = REPO_ROOT / "scripts" / "render_editorial_pdf.mjs"

OUT_LEAD_PRIMARY = REPO_ROOT / "public" / "downloads" / "guia-gratis-5-antojos-picocero.pdf"
OUT_LEAD_ALIAS = REPO_ROOT / "public" / "downloads" / "guia-7-desayunos-cenas-picocero.pdf"
OUT_PRO_KIT = REPO_ROOT / "deliverables" / "PicoCero_Sistema_Antojos_50_Recetas_PRO.pdf"

HOTMART_PRO_URL = "https://www.picocero.lat/#comprar"
WHATSAPP_URL = "https://wa.me/5212741418365?text=Hola%20PicoCero%2C%20quiero%20adquirir%20el%20Kit%20Completo%20de%2050%20Antojos%20%2B%20Bonos%20por%20Mercado%20Pago%20o%20transferencia."


def image_to_data_uri(rel_path: str, max_w: int = 840, max_h: int = 540, quality: int = 76) -> str:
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
          radial-gradient(circle at 14% 85%, rgba(159, 18, 57, 0.24) 0%, rgba(159, 18, 57, 0) 50%),
          linear-gradient(160deg, #0b2419 0%, #091d14 64%, #06120c 100%);
        color: #fffdf7;
      }
      .cover-frame {
        position: absolute; inset: 22px;
        border: 1.5px solid rgba(253, 224, 71, 0.36); border-radius: 22px;
        padding: 36px 42px; display: flex; flex-direction: column; justify-content: space-between;
      }
      .cover-top { display: flex; justify-content: space-between; align-items: center; }
      .brand-lockup { display: inline-flex; align-items: center; gap: 10px; font-size: 21px; font-weight: 900; letter-spacing: -0.02em; }
      .brand-badge-p { width: 28px; height: 28px; border-radius: 8px; background: #059669; color: #ffffff; display: inline-flex; align-items: center; justify-content: center; font-weight: 900; font-style: italic; font-size: 16px; box-shadow: 0 4px 12px rgba(5,150,105,0.35); }
      .brand-lockup span.c-accent { color: #34d399; }
      .edition-pill {
        padding: 6px 14px; border-radius: 999px;
        background: rgba(253, 224, 71, 0.14); border: 1.5px solid #fde047;
        color: #fde047; font-size: 11px; font-weight: 800; letter-spacing: 0.08em;
      }
      .cover-kicker { color: #4ade80; font-size: 12px; font-weight: 800; letter-spacing: 0.14em; margin-bottom: 12px; }
      .cover-title {
        font-family: "Fraunces", Georgia, serif; font-size: 44px; font-weight: 900; line-height: 1.04;
        margin: 0 0 14px; color: #fffdf7;
      }
      .cover-title em { font-style: normal; color: #fde047; }
      .cover-sub { font-size: 15px; line-height: 1.52; color: #d6e4dc; max-width: 630px; margin: 0; }
      .cover-gallery {
        display: grid; grid-template-columns: 1.28fr 1fr; grid-template-rows: 175px 175px; gap: 14px; margin: 16px 0;
      }
      .gal-item {
        position: relative; border-radius: 18px; overflow: hidden;
        border: 2.5px solid rgba(253, 224, 71, 0.5); box-shadow: 0 16px 32px rgba(0, 0, 0, 0.38);
      }
      .gal-item.big { grid-row: 1 / span 2; }
      .gal-item img { width: 100%; height: 100%; object-fit: cover; display: block; }
      .gal-cap {
        position: absolute; left: 12px; bottom: 12px; padding: 5px 12px; border-radius: 999px;
        background: rgba(9, 25, 18, 0.9); border: 1px solid rgba(253, 224, 71, 0.45);
        color: #fffdf7; font-size: 11.5px; font-weight: 700;
      }
      .cover-bottom {
        display: flex; justify-content: space-between; align-items: center; padding-top: 14px;
        border-top: 1px solid rgba(255, 255, 255, 0.16);
      }
      .cover-perks { display: flex; gap: 16px; font-size: 12px; font-weight: 700; color: #e2ede6; }
      .cover-perks b { color: #4ade80; }
      .cover-url { padding: 7px 16px; border-radius: 999px; background: #fde047; color: #0b2419; font-size: 13px; font-weight: 800; }
      .top-accent { height: 8px; width: 100%; background: linear-gradient(90deg, #0b2419 0%, #10b981 55%, #e09f1f 100%); }
      .page-inner { padding: 26px 42px 58px; }
      .kicker { color: #059669; font-size: 10.8px; font-weight: 800; letter-spacing: 0.12em; margin-bottom: 4px; }
      .intro-title { font-family: "Fraunces", Georgia, serif; font-size: 28px; font-weight: 900; color: #0b2419; margin: 0 0 8px; }
      .intro-lead { font-size: 12.6px; line-height: 1.48; color: #475569; margin: 0 0 16px; }
      .page-footer {
        position: absolute; left: 42px; right: 42px; bottom: 18px; padding-top: 9px;
        border-top: 1px solid #e5dccb; display: flex; justify-content: space-between;
        font-size: 10px; font-weight: 600; color: #64748b;
      }
      .rules-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 18px; }
      .rule-card { background: #0b2419; color: #f8fafc; border-radius: 16px; padding: 14px 15px; border: 1.5px solid #1e4d37; }
      .rule-num { display: inline-block; padding: 3px 9px; border-radius: 999px; background: #fde047; color: #0b2419; font-size: 10.5px; font-weight: 800; margin-bottom: 7px; }
      .rule-card h3 { font-size: 13.5px; font-weight: 800; margin: 0 0 5px; color: #fff; }
      .rule-card p { font-size: 11px; line-height: 1.44; margin: 0; color: #cbd5e1; }
      .rec-header { display: flex; justify-content: space-between; align-items: flex-start; gap: 14px; margin-bottom: 10px; }
      .rec-title { font-family: "Fraunces", Georgia, serif; font-size: 27px; font-weight: 900; line-height: 1.08; color: #0b2419; margin: 0 0 5px; }
      .rec-desc { font-size: 12px; line-height: 1.4; color: #52525b; margin: 0; }
      .meta-pills { display: flex; gap: 8px; flex-shrink: 0; }
      .meta-badge { background: #0b2419; color: #fff; padding: 7px 12px; border-radius: 12px; text-align: center; border: 1.5px solid #fde047; }
      .meta-badge .m-lbl { display: block; font-size: 8.5px; font-weight: 800; color: #fde047; letter-spacing: 0.08em; }
      .meta-badge .m-val { font-size: 12px; font-weight: 800; white-space: nowrap; }
      .hero-photo-wrap {
        position: relative; height: 228px; width: 100%; border-radius: 16px; overflow: hidden;
        border: 3px solid #fff; box-shadow: 0 12px 24px rgba(11, 36, 25, 0.14); margin-bottom: 12px;
      }
      .hero-photo-wrap img { width: 100%; height: 100%; object-fit: cover; display: block; }
      .curve-banner {
        background: #ecfdf5; border: 1.5px solid #10b981; border-left: 5px solid #059669;
        border-radius: 12px; padding: 8px 13px; margin-bottom: 13px; font-size: 11.2px; line-height: 1.38; color: #064e3b;
      }
      .curve-banner strong { color: #0b2419; }
      .rec-cols { display: grid; grid-template-columns: 0.85fr 1.32fr; gap: 16px; align-items: start; }
      .ing-card { background: #f5efe2; border: 1.5px solid #dfd1b8; border-radius: 15px; overflow: hidden; }
      .card-head { background: #0b2419; color: #fde047; font-size: 12px; font-weight: 800; padding: 9px 13px; }
      .ing-list { list-style: none; padding: 11px 13px; margin: 0; display: flex; flex-direction: column; gap: 7px; }
      .ing-list li { display: flex; align-items: flex-start; gap: 8px; font-size: 11px; line-height: 1.35; color: #1f2937; }
      .ing-list .dot { width: 6.5px; height: 6.5px; border-radius: 50%; background: #9f1239; margin-top: 4.5px; flex-shrink: 0; }
      .steps-head { font-size: 13.5px; font-weight: 800; color: #0b2419; margin-bottom: 9px; padding-bottom: 4px; border-bottom: 2px solid #10b981; }
      .step-row { display: flex; align-items: flex-start; gap: 9px; margin-bottom: 9px; }
      .step-num {
        width: 21px; height: 21px; border-radius: 50%; background: #0b2419; color: #fde047;
        font-size: 10.5px; font-weight: 800; display: flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 1px;
      }
      .step-txt { font-size: 11.2px; line-height: 1.42; color: #27272a; }
      .tip-box {
        margin-top: 10px; background: #fef9c3; border: 1.5px solid #f59e0b; border-left: 5px solid #d97706;
        border-radius: 12px; padding: 8px 12px;
      }
      .tip-title { font-size: 11px; font-weight: 800; color: #92400e; margin-bottom: 2px; }
      .tip-box p { font-size: 10.8px; line-height: 1.38; color: #451a03; margin: 0; }
      .oxxo-grid { display: grid; grid-template-columns: 1fr; gap: 11px; }
      .oxxo-card { background: #fff; border: 1.5px solid #dfd1b8; border-radius: 15px; padding: 12px 15px; }
      .oxxo-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
      .oxxo-top h3 { font-size: 14.5px; font-weight: 800; color: #0b2419; margin: 0; }
      .oxxo-pill { padding: 3px 9px; border-radius: 999px; background: #0b2419; color: #fde047; font-size: 9.5px; font-weight: 800; }
      .oxxo-cols { display: grid; grid-template-columns: 1.15fr 0.9fr; gap: 14px; }
      .oxxo-box-title { font-size: 10.8px; font-weight: 800; margin-bottom: 4px; }
      .oxxo-eat .oxxo-box-title { color: #047857; }
      .oxxo-avoid .oxxo-box-title { color: #be123c; }
      .oxxo-ul { margin: 0; padding-left: 15px; font-size: 10.4px; line-height: 1.35; color: #334155; }
      .oxxo-ul li { margin-bottom: 3px; }
      .plan-table { width: 100%; border-collapse: collapse; font-size: 10px; background: #fff; border-radius: 12px; overflow: hidden; border: 1px solid #dfd1b8; }
      .plan-table th { background: #0b2419; color: #fde047; text-align: left; padding: 7px 9px; font-weight: 800; }
      .plan-table td { padding: 6.2px 9px; border-bottom: 1px solid #efe7d6; color: #1e293b; }
      .plan-table tr:nth-child(even) td { background: #faf6ed; }
      .groc-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 12px 0 18px; }
      .groc-card { background: #fff; border: 1.5px solid #dfd1b8; border-radius: 15px; overflow: hidden; }
      .groc-head { background: #143626; color: #fde047; font-size: 11.5px; font-weight: 800; padding: 8px 12px; }
      .groc-list { list-style: none; padding: 9px 11px; margin: 0; display: flex; flex-direction: column; gap: 6px; }
      .groc-list li { display: flex; align-items: flex-start; gap: 7px; font-size: 10.5px; line-height: 1.32; color: #1e293b; }
      .chk { width: 11px; height: 11px; border: 1.8px solid #10b981; border-radius: 3px; margin-top: 2px; flex-shrink: 0; }
      .offer-box {
        background: radial-gradient(circle at 90% 18%, rgba(253,224,71,0.16) 0%, rgba(253,224,71,0) 48%), linear-gradient(155deg, #0b2419 0%, #071710 100%);
        color: #fff; border-radius: 20px; border: 2.5px solid #fde047; padding: 22px 26px; box-shadow: 0 18px 36px rgba(11,36,25,0.22);
      }
      .offer-kicker { display: inline-block; padding: 4px 12px; border-radius: 999px; background: #9f1239; color: #fff; font-size: 10px; font-weight: 800; letter-spacing: 0.08em; margin-bottom: 9px; }
      .offer-title { font-family: "Fraunces", Georgia, serif; font-size: 24px; font-weight: 900; line-height: 1.12; margin: 0 0 8px; }
      .offer-title span { color: #fde047; }
      .offer-sub { font-size: 12px; line-height: 1.45; color: #d6e4dc; margin: 0 0 12px; }
      .offer-perks { display: grid; grid-template-columns: 1fr 1fr; gap: 7px 14px; margin-bottom: 16px; font-size: 11.4px; font-weight: 700; color: #ecfdf5; }
      .offer-perks b { color: #4ade80; }
      .cta-actions { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
      .btn-hotmart { display: inline-block; padding: 12px 20px; border-radius: 999px; background: #fde047; color: #0b2419; font-size: 13px; font-weight: 900; text-decoration: none; }
      .btn-wa { display: inline-block; padding: 10px 16px; border-radius: 999px; background: rgba(255,255,255,0.1); border: 1.5px solid #4ade80; color: #fff; font-size: 11.5px; font-weight: 700; text-decoration: none; }
      .idx-compact-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px 14px; font-size: 10.3px; }
      .idx-compact-row { display: flex; justify-content: space-between; align-items: center; padding: 4.5px 9px; background: #fff; border: 1px solid #e7decb; border-radius: 8px; }
      .idx-compact-row strong { color: #0b2419; }
      .idx-compact-pg { color: #9f1239; font-weight: 800; font-size: 9.8px; }
    """


V2_HERO_BUNDLE = "/images/v2/hero-bundle.jpg"
V2_LEAD_MOCKUP = "/images/v2/lead-guide-mockup.jpg"
V2_OVERRIDE_PHOTOS = {
    1: "/images/v2/pan-ajo-skillet.jpg",
    3: "/images/v2/pancakes-almendra.jpg",
    6: "/images/v2/chilaquiles-verdes.jpg",
    16: "/images/v2/tacos-pastor.jpg",
    19: "/images/v2/pizza-sarten.jpg",
    26: "/images/v2/tacos-pastor.jpg",
    31: "/images/v2/cheesecake-vasco.jpg",
    32: "/images/v2/brownie-fudge.jpg",
    33: "/images/v2/brownie-fudge.jpg",
    41: "/images/v2/frappe-moka.jpg",
    43: "/images/v2/frappe-moka.jpg",
}


def resolve_v2_photo(rec: dict) -> str:
    if rec["num"] in V2_OVERRIDE_PHOTOS:
        return V2_OVERRIDE_PHOTOS[rec["num"]]
    cat = rec["category"]
    t = rec["title"].lower()
    if "chilaquil" in t:
        return "/images/v2/chilaquiles-verdes.jpg"
    if "pizza" in t:
        return "/images/v2/pizza-sarten.jpg"
    if "taco" in t or "enchilada" in t or "pastor" in t:
        return "/images/v2/tacos-pastor.jpg"
    if "pancake" in t or "waffle" in t:
        return "/images/v2/pancakes-almendra.jpg"
    if "cheesecake" in t or "flan" in t:
        return "/images/v2/cheesecake-vasco.jpg"
    if "brownie" in t or "mousse" in t or "trufa" in t or "galleta" in t:
        return "/images/v2/brownie-fudge.jpg"
    if "bebida" in cat.lower() or "frappe" in t or "latte" in t or "chai" in t or "jamaica" in t:
        return "/images/v2/frappe-moka.jpg"
    return rec["image"]


def render_recipe_page(rec: dict, uri: str, page_num: int, total_pages: int) -> str:
    ing_html = "".join(f'<li><span class="dot"></span><span>{html.escape(i)}</span></li>' for i in rec["ingredients"])
    steps_html = "".join(
        f'<div class="step-row"><div class="step-num">{n}</div><div class="step-txt">{html.escape(s)}</div></div>'
        for n, s in enumerate(rec["steps"], 1)
    )
    return f"""
    <section class="page">
      <div class="top-accent"></div>
      <div class="page-inner">
        <div class="rec-header">
          <div>
            <div class="kicker">{html.escape(rec["category"].upper())} • PREPARACIÓN PASO A PASO</div>
            <h2 class="rec-title">{html.escape(rec["title"])}</h2>
            <p class="rec-desc">{html.escape(rec["desc"])}</p>
          </div>
          <div class="meta-pills">
            <div class="meta-badge"><span class="m-lbl">TIEMPO</span><span class="m-val">{html.escape(rec["prepTime"])}</span></div>
            <div class="meta-badge"><span class="m-lbl">RINDE</span><span class="m-val">{html.escape(rec["portions"])}</span></div>
          </div>
        </div>
        <div class="hero-photo-wrap"><img src="{uri}" alt="{html.escape(rec["title"])}" /></div>
        <div class="curve-banner"><strong>Criterio Glucémico PicoCero™:</strong> {html.escape(rec["curveNote"])}</div>
        <div class="rec-cols">
          <aside class="ing-card"><div class="card-head">Ingredientes Exactos</div><ul class="ing-list">{ing_html}</ul></aside>
          <div>
            <div class="steps-head">Preparación Paso a Paso</div>
            {steps_html}
            <div class="tip-box"><div class="tip-title">★ Ajuste Culinario del Chef</div><p>{html.escape(rec["tip"])}</p></div>
          </div>
        </div>
      </div>
      <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales — www.picocero.lat</span><span>Página {page_num} de {total_pages}</span></footer>
    </section>
    """


def render_bono_oxxo(oxxo: dict, page_num: int, total_pages: int) -> str:
    cards = []
    for sec in oxxo["sections"]:
        eat_li = "".join(f"<li>{html.escape(x)}</li>" for x in sec["eat"])
        avoid_li = "".join(f"<li>{html.escape(x)}</li>" for x in sec["avoid"])
        cards.append(
            f"""
            <div class="oxxo-card">
              <div class="oxxo-top"><h3>{html.escape(sec["place"])}</h3><span class="oxxo-pill">{html.escape(sec["badge"])}</span></div>
              <div class="oxxo-cols">
                <div class="oxxo-eat"><div class="oxxo-box-title">✓ QUÉ SÍ PEDIR / COMPRAR</div><ul class="oxxo-ul">{eat_li}</ul></div>
                <div class="oxxo-avoid"><div class="oxxo-box-title">✕ QUÉ EVITAR EN ESE LUGAR</div><ul class="oxxo-ul">{avoid_li}</ul></div>
              </div>
            </div>
            """
        )
    return f"""
    <section class="page">
      <div class="top-accent"></div>
      <div class="page-inner">
        <div class="kicker">BONO EXCLUSIVO #1 • VIDA SOCIAL Y PRISAS</div>
        <h2 class="intro-title">{html.escape(oxxo["title"])}</h2>
        <p class="intro-lead" style="margin-bottom: 12px;">{html.escape(oxxo["subtitle"])}</p>
        <div class="oxxo-grid">{''.join(cards)}</div>
      </div>
      <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales Sin Picos — www.picocero.lat</span><span>Página {page_num} de {total_pages}</span></footer>
    </section>
    """


def build_pro_html(data: dict) -> str:
    recipes = data["recipes"]
    bonuses = data["bonuses"]
    uris: Dict[int, str] = {r["num"]: image_to_data_uri(resolve_v2_photo(r), max_w=780, max_h=500, quality=76) for r in recipes}
    hero_uri = image_to_data_uri(V2_HERO_BUNDLE, max_w=920, max_h=620, quality=82)
    # Total pages: 1 Cover + 1 Rules + 2 Master Index (25 + 25) + 50 Recipes + 1 OXXO + 1 Plan14 + 1 Grocery/Close = 57 pages
    total_pages = 57

    idx_part1 = "".join(
        f'<div class="idx-compact-row"><span><strong>•</strong> {html.escape(r["title"])}</span><span class="idx-compact-pg">Pág. {r["num"] + 4}</span></div>'
        for r in recipes[:26]
    )
    idx_part2 = "".join(
        f'<div class="idx-compact-row"><span><strong>•</strong> {html.escape(r["title"])}</span><span class="idx-compact-pg">Pág. {r["num"] + 4}</span></div>'
        for r in recipes[26:]
    )
    recipe_pages = "".join(render_recipe_page(r, uris[r["num"]], r["num"] + 4, total_pages) for r in recipes)

    plan_rows = "".join(
        f"<tr><td><strong>{html.escape(d)}</strong></td><td>{html.escape(b)}</td><td>{html.escape(l)}</td><td>{html.escape(s)}</td></tr>"
        for d, b, l, s in bonuses["plan_14_dias"]["days"]
    )
    groc_cols = "".join(
        f'<div class="groc-card"><div class="groc-head">{html.escape(c)}</div><ul class="groc-list">'
        + "".join(f'<li><span class="chk"></span><span>{html.escape(i)}</span></li>' for i in items)
        + "</ul></div>"
        for c, items in bonuses["plan_14_dias"]["grocery"]
    )

    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>PicoCero™ — Sistema Antojos Reales Sin Picos (50 Recetas + Bonos)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet" />
  <style>{shared_css()}</style>
</head>
<body>
  <section class="page cover-page">
    <div class="cover-frame">
      <div class="cover-top">
        <div class="brand-lockup"><span class="brand-badge-p">P</span><div>PICO<span class="c-accent">CERO</span>™</div></div>
        <div class="edition-pill">EDICIÓN COMPLETA • PROPIEDAD DEL CLIENTE</div>
      </div>
      <div>
        <div class="cover-kicker">SISTEMA PRÁCTICO DE VIDA MODERNA • CERO DIETA TRISTE</div>
        <h1 class="cover-title">50 <em>Antojos Reales</em> en 5 a 15 Minutos Sin Picos de Azúcar</h1>
        <p class="cover-sub">Panes rápidos, comida de sartén y freidora de aire, postres fríos y bebidas mexicanas con criterio glucémico claro — más Guía para Comer Fuera de Casa y Plan de 14 Días.</p>
      </div>
      <div class="cover-gallery">
        <div class="gal-item big"><img src="{hero_uri}" alt="Edición PicoCero" /><div class="gal-cap">Edición Oficial • Sistema Antojos Reales</div></div>
        <div class="gal-item"><img src="{uris[6]}" alt="Chilaquiles Crujientes" /><div class="gal-cap">Desayuno • Chilaquiles Crujientes</div></div>
        <div class="gal-item"><img src="{uris[31]}" alt="Cheesecake Vasco" /><div class="gal-cap">Postres • Cheesecake Vasco</div></div>
      </div>
      <div class="cover-bottom">
        <div class="cover-perks"><span><b>✓</b> 50 Recetas Ilustradas</span><span><b>✓</b> Guía Fuera de Casa</span><span><b>✓</b> Plan 14 Días</span></div>
        <div class="cover-url">picocero.lat</div>
      </div>
    </div>
  </section>

  <section class="page">
    <div class="top-accent"></div>
    <div class="page-inner">
      <div class="kicker">MÉTODO PICOCERO • CRITERIO CLÍNICO EN TU COCINA</div>
      <h2 class="intro-title">Cómo Cocinar Rico Sin Disparar tu Glucosa</h2>
      <p class="intro-lead">No se trata de comer insípido ni sufrir en reuniones. Estas 3 reglas convierten casi cualquier antojo cotidiano en un plato amigable con tu curva de azúcar:</p>
      <div class="rules-grid">
        <div class="rule-card"><span class="rule-num">REGLA 01</span><h3>Orden Inteligente</h3><p>Inicia por verduras o proteína (ensalada, caldo, aguacate, huevo) antes de cualquier carbohidrato para aplanar el pico.</p></div>
        <div class="rule-card"><span class="rule-num">REGLA 02</span><h3>Sustituye Solo la Base</h3><p>Conserva tus salsas, chiles, quesos y especias mexicanas; cambia únicamente la harina blanca o totopo frito por almendra, coco, nopal o airfryer.</p></div>
        <div class="rule-card"><span class="rule-num">REGLA 03</span><h3>10 Minutos Post-Comida</h3><p>Caminar suave o recoger la cocina 10 minutos tras comer activa tus músculos para consumir glucosa sin picos ni bajones.</p></div>
      </div>
      <div class="oxxo-card">
        <div class="oxxo-top"><h3>Aviso Práctico Importante</h3><span class="oxxo-pill">EDUCATIVO</span></div>
        <p style="font-size:11.5px; line-height:1.5; color:#334155; margin:0;">Este sistema digital es una guía práctica de alimentación casera pensada para ayudarte a elegir mejores ingredientes y porciones en tu día a día. No sustituye diagnóstico, ajuste de medicamentos ni consulta médica personalizada.</p>
      </div>
    </div>
    <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales Sin Picos — www.picocero.lat</span><span>Página 2 de {total_pages}</span></footer>
  </section>

  <section class="page">
    <div class="top-accent"></div>
    <div class="page-inner">
      <div class="kicker">ÍNDICE MAESTRO (PARTE 1 DE 2)</div>
      <h2 class="intro-title">Bloques 1 &amp; 2 — Desayunos, Panes y Comidas</h2>
      <div class="idx-compact-grid">{idx_part1}</div>
    </div>
    <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales Sin Picos — www.picocero.lat</span><span>Página 3 de {total_pages}</span></footer>
  </section>

  <section class="page">
    <div class="top-accent"></div>
    <div class="page-inner">
      <div class="kicker">ÍNDICE MAESTRO (PARTE 2 DE 2)</div>
      <h2 class="intro-title">Bloques 3 &amp; 4 + Bonos Exclusivos</h2>
      <div class="idx-compact-grid" style="margin-bottom: 18px;">{idx_part2}</div>
      <div class="oxxo-card">
        <div class="oxxo-top"><h3>Herramientas Extras Incluidas en Este Manual</h3><span class="oxxo-pill">BONOS</span></div>
        <p style="font-size:11.5px; line-height:1.55; color:#334155; margin:0;">
          • <strong>Página 55:</strong> Bono #1 — Guía para Comer Fuera de Casa (Restaurantes, Eventos y Antojos de Paso)<br/>
          • <strong>Página 56:</strong> Bono #2 — Plan Express de 14 Días (Desayuno, Comida y Snack)<br/>
          • <strong>Página 57:</strong> Lista de Súper Semanal + Buscador Interactivo Web
        </p>
      </div>
    </div>
    <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales Sin Picos — www.picocero.lat</span><span>Página 4 de {total_pages}</span></footer>
  </section>

  {recipe_pages}

  {render_bono_oxxo(bonuses["oxxo_taquerias"], 55, total_pages)}

  <section class="page">
    <div class="top-accent"></div>
    <div class="page-inner">
      <div class="kicker">BONO EXCLUSIVO #2 • CERO ESTRÉS EN LA COCINA</div>
      <h2 class="intro-title">{html.escape(bonuses["plan_14_dias"]["title"])}</h2>
      <p class="intro-lead" style="margin-bottom: 10px;">{html.escape(bonuses["plan_14_dias"]["subtitle"])}</p>
      <table class="plan-table">
        <thead><tr><th>Día</th><th>Desayuno / Pan</th><th>Comida / Cena</th><th>Postre o Snack</th></tr></thead>
        <tbody>{plan_rows}</tbody>
      </table>
    </div>
    <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales Sin Picos — www.picocero.lat</span><span>Página 56 de {total_pages}</span></footer>
  </section>

  <section class="page">
    <div class="top-accent"></div>
    <div class="page-inner">
      <div class="kicker">BONO #2 (LISTA DE COMPRAS) + ACCESO WEB</div>
      <h2 class="intro-title">Lista de Súper Inteligente + Buscador Privado</h2>
      <div class="groc-grid">{groc_cols}</div>
      <div class="offer-box">
        <div class="offer-kicker">SOPORTE DIRECTO Y EXPLORADOR DE ANTOJOS</div>
        <h3 class="offer-title">Explora tus platos favoritos en <span>picocero.lat</span></h3>
        <p class="offer-sub">¿Solo tienes huevo, aguacate o pollo en el refri? Entra a <strong>www.picocero.lat</strong> para buscar ingredientes al instante o escríbenos por WhatsApp.</p>
        <div class="cta-actions">
          <a class="btn-hotmart" href="https://www.picocero.lat">VISITAR PICOCERO.LAT →</a>
          <a class="btn-wa" href="{WHATSAPP_URL}">💬 Soporte Directo por WhatsApp</a>
        </div>
      </div>
    </div>
    <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales Sin Picos — www.picocero.lat</span><span>Página 57 de {total_pages}</span></footer>
  </section>
</body>
</html>
"""


def build_lead_magnet_html(data: dict) -> str:
    # Select 5 flagship dishes matching V2 cohesive photography (#1 Pan Ajo, #3 Pancakes, #6 Chilaquiles, #32 Brownie/Mousse, #41 Frappe)
    picks = [r for r in data["recipes"] if r["num"] in (1, 3, 6, 32, 41)]
    uris = {r["num"]: image_to_data_uri(resolve_v2_photo(r), max_w=960, max_h=600, quality=80) for r in picks}
    lead_hero_uri = image_to_data_uri(V2_LEAD_MOCKUP, max_w=920, max_h=620, quality=82)
    total_pages = 8  # Cover + 5 Star Recipes + OXXO Preview + Own Product CTA
    rec_pages = "".join(render_recipe_page(r, uris[r["num"]], i + 2, total_pages) for i, r in enumerate(picks))

    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>Guía Gratis PicoCero: 5 Antojos Sin Picos</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet" />
  <style>{shared_css()}</style>
</head>
<body>
  <section class="page cover-page">
    <div class="cover-frame">
      <div class="cover-top">
        <div class="brand-lockup"><span class="brand-badge-p">P</span><div>PICO<span class="c-accent">CERO</span>™</div></div>
        <div class="edition-pill">MUESTRA GRATUITA • 5 ANTOJOS EXPRESS</div>
      </div>
      <div>
        <div class="cover-kicker">COCINA REAL DE HOY • LISTOS EN 5 A 12 MINUTOS</div>
        <h1 class="cover-title">5 Antojos <em>Prohibidos</em> que Puedes Comer Sin Disparar tu Glucosa</h1>
        <p class="cover-sub">Pan de ajo gratinado, waffles de canela, chilaquiles crujientes, brownie/mousse en 5 minutos y bebida sin picos + Mini Guía para Comer Fuera de Casa.</p>
      </div>
      <div class="cover-gallery">
        <div class="gal-item big"><img src="{lead_hero_uri}" alt="Guía Express PicoCero" /><div class="gal-cap">Edición Gratuita • Guía Express PicoCero</div></div>
        <div class="gal-item"><img src="{uris[1]}" alt="Pan de Ajo" /><div class="gal-cap">Pan de Ajo en Sartén (8 min)</div></div>
        <div class="gal-item"><img src="{uris[32]}" alt="Postre Cacao" /><div class="gal-cap">Postre Cacao Real (5 min)</div></div>
      </div>
      <div class="cover-bottom">
        <div class="cover-perks"><span><b>✓</b> 5 Recetas Modernas</span><span><b>✓</b> Guía Fuera de Casa</span><span><b>✓</b> Cero Dieta Triste</span></div>
        <div class="cover-url">picocero.lat</div>
      </div>
    </div>
  </section>

  {rec_pages}

  {render_bono_oxxo(data["bonuses"]["oxxo_taquerias"], 7, total_pages)}

  <section class="page">
    <div class="top-accent"></div>
    <div class="page-inner">
      <div class="kicker">DA EL SIGUIENTE PASO HOY</div>
      <h2 class="intro-title">¿Quieres las 50 Recetas Completas + el Plan de 14 Días?</h2>
      <p class="intro-lead">Estas 5 muestras son solo el 10% del <strong>Sistema Antojos Reales Sin Picos</strong>. Llévate el manual completo con las 50 recetas paso a paso, tablas glucémicas de nutriólogo y los 2 bonos exclusivos.</p>
      <div class="rules-grid" style="margin-bottom: 18px;">
        <div class="rule-card"><span class="rule-num">15 PLATOS</span><h3>Desayunos &amp; Panes</h3><p>Bagels de almendra, focaccia, shakshuka verde, muffins portátiles y arepas de coco.</p></div>
        <div class="rule-card"><span class="rule-num">15 PLATOS</span><h3>Airfryer &amp; Comidas</h3><p>Alitas búfalo, tacos dorados, hamburguesa pan nube, salmón y lasaña express.</p></div>
        <div class="rule-card"><span class="rule-num">20 PLATOS</span><h3>Postres &amp; Bebidas</h3><p>Cheesecake, flan casero, brownies de cacao, matcha latte y snacks crujientes.</p></div>
      </div>
      <div class="offer-box">
        <div class="offer-kicker">OFERTA DIRECTA DE LANZAMIENTO PICOCERO™</div>
        <h3 class="offer-title">Sistema Completo: <span>50 Recetas + 2 Bonos</span> por $16.99 USD</h3>
        <p class="offer-sub">Pago único (o $299 MXN en México vía Mercado Pago / transferencia). Acceso inmediato para leer en tu celular o imprimir, con 7 días de garantía total.</p>
        <div class="offer-perks">
          <span><b>✓</b> 50 Recetas modernas de 5–15 min</span>
          <span><b>✓</b> Bono #1: Guía para Comer Fuera de Casa</span>
          <span><b>✓</b> Bono #2: Plan 14 Días + Súper</span>
          <span><b>✓</b> Garantía total de 7 días</span>
        </div>
        <div class="cta-actions">
          <a class="btn-hotmart" href="{HOTMART_PRO_URL}">QUIERO EL SISTEMA COMPLETO ($16.99 USD) →</a>
          <a class="btn-wa" href="{WHATSAPP_URL}">💬 Pagar por Mercado Pago / WhatsApp</a>
        </div>
      </div>
    </div>
    <footer class="page-footer"><span>PicoCero™ • Sistema Antojos Reales Sin Picos — www.picocero.lat</span><span>Página 8 de {total_pages}</span></footer>
  </section>
</body>
</html>
"""


def render_html_to_pdf(html_str: str, out_pdf: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_str)
        tmp_path = Path(tmp.name)
    try:
        subprocess.run(["node", str(RENDER_MJS), str(tmp_path), str(out_pdf)], check=True)
    finally:
        if tmp_path.exists():
            os.remove(tmp_path)


def main() -> None:
    data = json.loads(KIT_JSON.read_text(encoding="utf-8"))
    lead_html = build_lead_magnet_html(data)
    pro_html = build_pro_html(data)

    render_html_to_pdf(lead_html, OUT_LEAD_PRIMARY)
    OUT_LEAD_ALIAS.write_bytes(OUT_LEAD_PRIMARY.read_bytes())
    render_html_to_pdf(pro_html, OUT_PRO_KIT)

    print("Lead Magnet PDF:", OUT_LEAD_PRIMARY, OUT_LEAD_PRIMARY.stat().st_size, "bytes")
    print("Full Paid Product PDF:", OUT_PRO_KIT, OUT_PRO_KIT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
