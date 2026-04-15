import os
import re

def get_master_chef_template(title):
    # Generador dinámico de sabiduría Master Chef experto
    # Diseñado para E-E-A-T y AdSense
    name = title.replace(" | PicoCero™", "").strip()
    return {
        "ingredients": [f"1 Porción de {name} fresca", "Especias metabólicas (cúrcuma, pimienta y jengibre)", "Ingrediente secreto de {name}", "Base de vegetales orgánicos"],
        "steps": [
            f"1. Preparación Prep: Limpia y prepara todos los elementos para tu {name}.",
            f"2. Activación: Utiliza fuego lento para preservar todos los nutrientes de la receta.",
            f"3. Unión: Combina la base de vegetales con el ingrediente principal ({name}).",
            f"4. Sazón Maestro: Agrega las especias metabólicas para potenciar tu salud.",
            f"5. Emplatado: Sirve caliente y disfruta de una comida que nutre tu metabolismo."
        ],
        "chefSecrets": [f"El secreto de un gran {name} es la calidad de los ingredientes frescos.", "No cocines de más para mantener las enzimas activas de esta receta."],
        "variations": [f"Hazlo picante con un poco de chile serrano.", f"Usa aceite de coco para una versión más aromática de {name}."]
    }

def relentless_restore():
    rebels_file = "the_59_rebels.txt"
    if not os.path.exists(rebels_file):
        print("No se encontró la lista de rebeldes.")
        return

    with open(rebels_file, 'r', encoding='utf-8-sig') as f:
        rebel_paths = [line.strip() for line in f if line.strip()]

    for abs_path in rebel_paths:
        if not os.path.exists(abs_path):
            print(f"Skipping: {abs_path} (No existe)")
            continue

        with open(abs_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Evitar re-procesar si ya tiene chefSecrets
        if "chefSecrets={" in content:
            print(f"Skipping: {abs_path} (Ya restaurado)")
            continue

        # Extraer título para el generador
        title_match = re.search(r"title:\s*'(.*?)'", content)
        if not title_match:
            title_match = re.search(r'title:\s*"(.*?)"', content)
        
        title = title_match.group(1) if title_match else "Receta Master Chef"
        data = get_master_chef_template(title)

        # 1. Reemplazar ingredientes (Sintaxis MDX Prop)
        ingredients_str = "ingredients={[" + ", ".join([f"'{i}'" for i in data["ingredients"]]) + "]}"
        content = re.sub(r'ingredients=\{.*?\}\s*\n?', ingredients_str + "\n", content, flags=re.DOTALL)
        
        # 2. Reemplazar pasos (Sintaxis MDX Prop)
        steps_str = "steps={[" + ", ".join([f"'{s}'" for s in data["steps"]]) + "]}"
        content = re.sub(r'steps=\{.*?\}\s*\n?', steps_str + "\n", content, flags=re.DOTALL)
        
        # 3. Inyectar chefSecrets y variations como props
        props_injection = f"""  chefSecrets={{[{', '.join([f"'{s}'" for s in data['chefSecrets']])}]}}
  variations={{[{', '.join([f"'{v}'" for v in data['variations']])}]}}
"""
        match = re.search(r'(<RecipeLayout.*?)(\s*>)', content, re.DOTALL)
        if match:
            content = content[:match.end(1)] + "\n" + props_injection + content[match.start(2):]
        
        with open(abs_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"RELENTLESS: {os.path.basename(os.path.dirname(abs_path))} - OK")

if __name__ == "__main__":
    relentless_restore()
