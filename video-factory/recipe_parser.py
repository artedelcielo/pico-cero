"""Shared parser for PicoCero MDX recipe files."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional


REPO_ROOT = Path(__file__).resolve().parent.parent
RECIPES_DIR = REPO_ROOT / "src" / "app" / "recetas"


@dataclass
class RecipeData:
    slug: str
    category: str
    title: str
    description: str
    image: str
    ingredients: List[str]
    steps: List[str]
    pro_tip: str = ""


def _extract_string_prop(text: str, prop: str) -> str:
    match = re.search(rf'\b{prop}\s*=\s*"([^"]*)"', text)
    if match:
        return match.group(1).strip()
    match_sq = re.search(rf"\b{prop}\s*=\s*'([^']*)'", text)
    return match_sq.group(1).strip() if match_sq else ""


def _extract_array_prop(text: str, prop: str) -> List[str]:
    match = re.search(rf"\b{prop}\s*=\s*\{{(\[.*?\])\s*\}}", text, re.DOTALL)
    if not match:
        return []
    raw_array = match.group(1)
    try:
        parsed = json.loads(raw_array)
        if isinstance(parsed, list):
            return [str(x).strip() for x in parsed if str(x).strip()]
    except json.JSONDecodeError:
        pass
    # Fallback regex for JS arrays with trailing commas or single quotes
    items = re.findall(r'"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'', raw_array)
    return [a or b for a, b in items if (a or b).strip()]


def parse_recipe_mdx(mdx_path: Path) -> Optional[RecipeData]:
    """Parse a single page.mdx recipe file into RecipeData."""
    text = mdx_path.read_text(encoding="utf-8", errors="ignore")
    rel = mdx_path.relative_to(RECIPES_DIR)
    parts = rel.parts
    if len(parts) < 3:
        return None

    category = parts[0]
    slug = f"{parts[0]}/{parts[1]}"
    title = _extract_string_prop(text, "title") or parts[1].replace("-", " ").title()
    description = _extract_string_prop(text, "description")
    if not description:
        desc_match = re.search(r'description:\s*"([^"]*)"', text)
        description = desc_match.group(1).strip() if desc_match else ""

    image = _extract_string_prop(text, "image")
    ingredients = _extract_array_prop(text, "ingredients")
    steps = _extract_array_prop(text, "steps") or _extract_array_prop(text, "instructions")
    pro_tip = _extract_string_prop(text, "proTip")

    return RecipeData(
        slug=slug,
        category=category,
        title=title,
        description=description,
        image=image,
        ingredients=ingredients,
        steps=steps,
        pro_tip=pro_tip,
    )


def load_all_recipes() -> List[RecipeData]:
    """Load all MDX recipes in src/app/recetas."""
    recipes: List[RecipeData] = []
    for mdx_file in sorted(RECIPES_DIR.glob("*/*/page.mdx")):
        parsed = parse_recipe_mdx(mdx_file)
        if parsed:
            recipes.append(parsed)
    return recipes


def clean_markdown(text: str) -> str:
    """Strip basic markdown bold/italic markers for plain PDF/script output."""
    cleaned = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    cleaned = re.sub(r"\*([^*]+)\*", r"\1", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()
