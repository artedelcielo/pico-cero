"""Generate short-form viral video scripts (30-40s) + Google Flow prompts from PicoCero MDX recipes."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

FACTORY_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(FACTORY_DIR))
from recipe_parser import RecipeData, clean_markdown, load_all_recipes  # noqa: E402

SCRIPTS_DIR = FACTORY_DIR / "output_scripts"
MANIFEST_PATH = FACTORY_DIR / "manifest.json"
FLOW_PROMPTS_PATH = FACTORY_DIR / "prompts_google_flow.txt"


HOOK_TEMPLATES = [
    "Si te dijeron que ya no puedes comer {short_name}, mira cómo prepararlo sin disparar tu azúcar.",
    "¿Antojo de {short_name} sin culpa? En 15 minutos queda listo con ingredientes de tu cocina.",
    "Deja de sufrir con comida aburrida: así se prepara {short_name} cuidando tu glucosa.",
]


def _pick_key_ingredients(ingredients: List[str]) -> str:
    filtered = [clean_markdown(i) for i in ingredients if not i.lower().startswith("porciones")]
    top = filtered[:4]
    return ", ".join(top)


def _pick_core_tip(recipe: RecipeData) -> str:
    if recipe.steps:
        first_two = " ".join(clean_markdown(s) for s in recipe.steps[:2])
        # Trim step numbering like "1."
        return first_two[:220].rstrip(" .") + "."
    return clean_markdown(recipe.description)


def build_script(recipe: RecipeData, idx: int) -> Dict[str, str]:
    hook = HOOK_TEMPLATES[idx % len(HOOK_TEMPLATES)].format(short_name=recipe.title.lower())
    ingredients_summary = _pick_key_ingredients(recipe.ingredients)
    core_tip = _pick_core_tip(recipe)

    narration = (
        f"{hook} "
        f"Solo necesitas: {ingredients_summary}. "
        f"{core_tip} "
        f"Así disfrutas el sabor de casa sin subidas bruscas. "
        f"Si quieres gratis nuestra guía con 7 desayunos y cenas fáciles, comenta RECETA o entra al enlace de mi perfil en PicoCero punto lat."
    )

    flow_prompt = (
        f"Vertical 9:16 photorealistic close-up overhead cooking shot of {recipe.title}, "
        f"warm natural morning kitchen light, steam rising, fresh ingredients on rustic wooden table, "
        f"home-cooked authentic Mexican style, shallow depth of field, handheld realistic smartphone UGC aesthetic, no text."
    )

    safe_id = f"{idx + 1:02d}_{recipe.slug.split('/')[-1].replace('-', '_')}"
    return {
        "id": safe_id,
        "slug": recipe.slug,
        "title": recipe.title,
        "category": recipe.category,
        "image": recipe.image,
        "hook": hook,
        "narration": narration,
        "flow_prompt": flow_prompt,
    }


def main():
    parser = argparse.ArgumentParser(description="Generate scripts from PicoCero recipes.")
    parser.add_argument("--limit", type=int, default=15, help="Number of scripts to generate")
    parser.add_argument(
        "--category",
        type=str,
        default="maestria-mexicana",
        help="Category filter ('all' for all categories)",
    )
    args = parser.parse_args()

    recipes = load_all_recipes()
    if args.category != "all":
        recipes = [r for r in recipes if r.category == args.category]

    selected = recipes[: args.limit]
    SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    for folder in ["audio_input", "clips_input", "music_input", "output_videos"]:
        (FACTORY_DIR / folder).mkdir(parents=True, exist_ok=True)

    manifest: Dict[str, Dict[str, str]] = {}
    flow_lines: List[str] = [
        "# PROMPTS LISTOS PARA GOOGLE FLOW (9:16 VERTICAL - 5 a 8 SEGUNDOS)",
        "# Pega uno por uno en Google Flow cuando actives tu Plan Pro y guarda los .mp4 en video-factory/clips_input/",
        "",
    ]

    for idx, rec in enumerate(selected):
        item = build_script(rec, idx)
        manifest[item["id"]] = item
        (SCRIPTS_DIR / f"{item['id']}.txt").write_text(item["narration"], encoding="utf-8")
        flow_lines.append(f"## {item['id']} — {item['title']}")
        flow_lines.append(item["flow_prompt"])
        flow_lines.append("")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    FLOW_PROMPTS_PATH.write_text("\n".join(flow_lines), encoding="utf-8")

    print(f"Generados {len(selected)} guiones en {SCRIPTS_DIR}")
    print(f"Manifest guardado en {MANIFEST_PATH}")
    print(f"Prompts Google Flow guardados en {FLOW_PROMPTS_PATH}")


if __name__ == "__main__":
    main()
