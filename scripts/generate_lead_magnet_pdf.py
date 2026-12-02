"""Generate the free Lead Magnet PDF ('Guía de 7 Desayunos y Cenas sin Picos') from real PicoCero recipes."""

from __future__ import annotations

import io
import sys
from pathlib import Path
from typing import List

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "video-factory"))
from recipe_parser import RecipeData, clean_markdown, load_all_recipes  # noqa: E402


OUTPUT_PDF = REPO_ROOT / "public" / "downloads" / "guia-7-desayunos-cenas-picocero.pdf"
HOTMART_LINK = "https://go.hotmart.com/D104886444I?ap=c7c0&src=pdf_lead_magnet"
WHATSAPP_LINK = "https://wa.me/5212741418365"

FEATURED_SLUGS = [
    "maestria-mexicana/chilaquiles-nopal",
    "maestria-mexicana/huevos-divorciados-nopal",
    "maestria-mexicana/omelette-flor-calabaza",
    "maestria-mexicana/tacos-lechu-pastor",
    "maestria-mexicana/caldo-tlalpeno",
    "maestria-mexicana/rajas-crema-pollo",
    "maestria-mexicana/pescado-veracruzana",
]

GROCERY_CATEGORIES = [
    (
        "Verduras y Hierbas",
        [
            "8–10 nopales frescos",
            "1 manojo de flor de calabaza o espinaca",
            "4 chiles poblanos y 2 chiles serranos",
            "1 kg de jitomate maduro y 2 cebollas blancas",
            "1 lechuga romana o orejona firme",
            "2 calabacitas, 100g de ejotes y cilantro/epazote",
            "2 aguacates maduros y limones",
        ],
    ),
    (
        "Proteínas",
        [
            "1 docena de huevos",
            "600g de pechuga de pollo (deshebrada y en tiras)",
            "400g de filete de pescado blanco (tilapia/huachinango)",
            "400g de lomo de cerdo o pollo para adobo al pastor",
        ],
    ),
    (
        "Lácteos y Despensa",
        [
            "250g de queso panela o queso fresco bajo en grasa",
            "1 bote chico de crema ligera o yogur griego natural",
            "Aceite de aguacate o de oliva extra virgen",
            "Ajo, comino, orégano, laurel, achiote y vinagre",
        ],
    ),
]


def make_cropped_image(img_path: Path, max_w: float, max_h: float) -> Image | None:
    if not img_path.exists():
        return None
    with PILImage.open(img_path) as im:
        rgb = im.convert("RGB")
        rgb.thumbnail((960, 640), PILImage.Resampling.LANCZOS)
        w, h = rgb.size
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=82, optimize=True)
        buf.seek(0)
    ratio = min(max_w / w, max_h / h)
    return Image(buf, width=w * ratio, height=h * ratio)


def build_styles():
    base = getSampleStyleSheet()
    emerald = colors.HexColor("#065f46")
    accent = colors.HexColor("#10b981")
    gold = colors.HexColor("#b45309")
    dark = colors.HexColor("#0f172a")
    muted = colors.HexColor("#475569")

    styles = {
        "kicker": ParagraphStyle(
            "Kicker",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            textColor=accent,
            spaceAfter=8,
        ),
        "cover_title": ParagraphStyle(
            "CoverTitle",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=26,
            leading=31,
            textColor=dark,
            spaceAfter=12,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=12.5,
            leading=18,
            textColor=muted,
            spaceAfter=14,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=17,
            leading=22,
            textColor=emerald,
            spaceBefore=6,
            spaceAfter=8,
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=base["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=16,
            textColor=dark,
            spaceBefore=8,
            spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15,
            textColor=dark,
            spaceAfter=5,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            leftIndent=12,
            textColor=dark,
            spaceAfter=3,
        ),
        "cta": ParagraphStyle(
            "CTA",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=11.5,
            leading=16,
            textColor=gold,
            spaceBefore=6,
            spaceAfter=6,
        ),
    }
    return styles, emerald, accent, dark


def add_page_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(0.7 * inch, 0.45 * inch, "PicoCero | Cocina Mexicana y Casera Sin Picos de Azúcar — www.picocero.lat")
    canvas.drawRightString(letter[0] - 0.7 * inch, 0.45 * inch, f"Página {doc.page}")
    canvas.restoreState()


def generate_pdf() -> Path:
    all_recipes = {r.slug: r for r in load_all_recipes()}
    selected: List[RecipeData] = [all_recipes[s] for s in FEATURED_SLUGS if s in all_recipes]

    OUTPUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.7 * inch,
        title="Guía Gratis PicoCero: 7 Desayunos y Cenas Mexicanas sin Picos",
        author="PicoCero",
    )

    styles, emerald, accent, dark = build_styles()
    story = []

    # --- PORTADA / BIENVENIDA ---
    story.append(Paragraph("GUÍA PRÁCTICA GRATUITA • PICOCERO", styles["kicker"]))
    story.append(
        Paragraph(
            "7 Desayunos y Cenas Mexicanas que Cuidan tu Azúcar (con Lista de Súper)",
            styles["cover_title"],
        )
    )
    story.append(
        Paragraph(
            "No necesitas comer triste ni comprar ingredientes raros para cuidar tu glucosa. "
            "En esta guía tienes 7 platillos reales de cocina mexicana hechos con ingredientes de mercado "
            "para disfrutar con tranquilidad en familia.",
            styles["subtitle"],
        )
    )

    rule_data = [
        [Paragraph("<b>Las 3 Reglas de Oro Antes de Cocinar</b>", styles["h3"])],
        [
            Paragraph(
                "1. <b>Empieza por fibra y proteína:</b> Si comes primero verduras (nopal, ensalada, caldos) "
                "y proteína (huevo, pollo, pescado), tu curva de glucosa sube mucho más lento.",
                styles["body"],
            )
        ],
        [
            Paragraph(
                "2. <b>Cambia solo la base, no el sabor:</b> Sustituye tortilla frita o harina blanca por nopal asado, "
                "lechuga firme o coliflor. El sazón mexicano (salsas, chiles, epazote, limón) casi no tiene carbohidratos.",
                styles["body"],
            )
        ],
        [
            Paragraph(
                "3. <b>Camina 10 minutos después de comer:</b> Ayuda a tus músculos a usar la glucosa de la comida de forma natural.",
                styles["body"],
            )
        ],
    ]
    rule_table = Table(rule_data, colWidths=[7.1 * inch])
    rule_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#ecfdf5")),
                ("BOX", (0, 0), (-1, -1), 1, accent),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
            ]
        )
    )
    story.append(rule_table)
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Índice de las 7 Recetas", styles["h3"]))
    for idx, rec in enumerate(selected, 1):
        story.append(Paragraph(f"{idx}. {rec.title}", styles["bullet"]))

    story.append(Spacer(1, 0.15 * inch))
    story.append(
        Paragraph(
            "Aviso informativo: Esta guía es educativa y práctica para cocinar en casa. "
            "No sustituye la consulta ni las indicaciones de tu médico.",
            styles["subtitle"],
        )
    )
    story.append(PageBreak())

    # --- 7 RECETAS ---
    for idx, rec in enumerate(selected, 1):
        story.append(Paragraph(f"RECETA #{idx} • COCINA MEXICANA SIN PICOS", styles["kicker"]))
        story.append(Paragraph(rec.title, styles["h2"]))
        if rec.description:
            story.append(Paragraph(clean_markdown(rec.description), styles["subtitle"]))

        img_rel = rec.image.lstrip("/")
        img_file = REPO_ROOT / "public" / img_rel
        img_flow = make_cropped_image(img_file, 3.2 * inch, 2.1 * inch)
        if img_flow:
            story.append(img_flow)
            story.append(Spacer(1, 0.12 * inch))

        story.append(Paragraph("Ingredientes:", styles["h3"]))
        for ing in rec.ingredients:
            story.append(Paragraph(f"• {clean_markdown(ing)}", styles["bullet"]))

        story.append(Paragraph("Preparación paso a paso:", styles["h3"]))
        for step in rec.steps:
            story.append(Paragraph(clean_markdown(step), styles["body"]))

        if idx < len(selected):
            story.append(PageBreak())

    # --- LISTA DE SÚPER + PÁGINA DE VENTA ---
    story.append(PageBreak())
    story.append(Paragraph("ORGANIZA TU SEMANA", styles["kicker"]))
    story.append(Paragraph("Lista de Súper Económica", styles["h2"]))
    story.append(
        Paragraph(
            "Con esta compra semanal preparas las 7 recetas sin desperdiciar comida ni gastar en productos importados:",
            styles["body"],
        )
    )
    for cat_name, items in GROCERY_CATEGORIES:
        story.append(Paragraph(cat_name, styles["h3"]))
        for item in items:
            story.append(Paragraph(f"[  ] {item}", styles["bullet"]))

    story.append(Spacer(1, 0.25 * inch))

    cta_box = [
        [Paragraph("<b>¿Te gustó esta muestra? Llévate el Pack Completo de 200 Recetas + 5 Bonos</b>", styles["h3"])],
        [
            Paragraph(
                "Incluye desayunos, comidas, cenas, panes sin trigo, postres sin culpa, plan de jugoterapia "
                "y guía para organizar tus comidas. Pago único de <b>$12.99 USD</b> con <b>7 días de garantía en Hotmart</b>.",
                styles["body"],
            )
        ],
        [
            Paragraph(
                f'<link href="{HOTMART_LINK}"><u>👉 HAZ CLIC AQUÍ PARA VER EL PACK COMPLETO ($12.99 USD)</u></link>',
                styles["cta"],
            )
        ],
        [
            Paragraph(
                f'¿Dudas antes de comprar? <link href="{WHATSAPP_LINK}"><u>Escríbenos directo por WhatsApp</u></link>.',
                styles["body"],
            )
        ],
    ]
    cta_table = Table(cta_box, colWidths=[7.1 * inch])
    cta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fffbeb")),
                ("BOX", (0, 0), (-1, -1), 1.5, colors.HexColor("#d97706")),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                ("LEFTPADDING", (0, 0), (-1, -1), 14),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14),
            ]
        )
    )
    story.append(cta_table)

    doc.build(story, onFirstPage=add_page_footer, onLaterPages=add_page_footer)
    return OUTPUT_PDF


if __name__ == "__main__":
    out = generate_pdf()
    print(f"PDF generado correctamente: {out} ({out.stat().st_size} bytes)")
