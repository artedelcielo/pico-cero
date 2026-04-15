import os
import re

def fix_mdx_quotes(directory):
    # Regex para identificar las props de RecipeLayout que usan arreglos de strings
    prop_pattern = re.compile(r'(ingredients|steps|chefSecrets|variations)=\{\[(.*?)\]\}', re.DOTALL)

    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".mdx"):
                file_path = os.path.join(root, file)
                
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                def replace_items(match):
                    prop_name = match.group(1)
                    items_content = match.group(2)
                    
                    # El objetivo es transformar 'item 1', 'item 2' -> "item 1", "item 2"
                    # Usamos una lógica que busca cualquier texto entre comillas simples
                    # y lo cambia a comillas dobles, escapando comillas dobles internas si existen.
                    
                    # Primero, buscamos items individuales. Como sabemos que usamos ', ' como separador:
                    # 'Item 1', 'Item 2'
                    
                    # Una forma segura es buscar todo lo que esté entre comillas simples que sea seguido por coma o cierre de corchete
                    # Pero para este caso específico generado por nosotros, podemos ser más directos.
                    
                    # Vamos a capturar el contenido real de cada string ignorando las comillas exteriores
                    # y re-envolviendo con comillas dobles.
                    
                    # Regex para encontrar strings entre comillas simples en el bloque
                    # Nota: esto asume que las comillas simples externas no están escapadas (que es nuestro caso)
                    new_items = []
                    # Buscamos patrones de strings: '...'
                    # Usamos un non-greedy match para no saltar entre items
                    raw_items = re.findall(r"'(.*?)'(?=\s*,|\s*\])", items_content + "]")
                    
                    for item in raw_items:
                        # Escapamos cualquier comilla doble interna para no romper la nueva string
                        clean_item = item.replace('"', '\\"')
                        new_items.append(f'"{clean_item}"')
                    
                    return f'{prop_name}={{[{", ".join(new_items)}]}}'

                new_content = prop_pattern.sub(replace_items, content)
                
                if new_content != content:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"ESTABILIZADO: {os.path.relpath(file_path, directory)} - OK")

if __name__ == "__main__":
    recipes_dir = os.path.abspath(r"src/app/recetas")
    fix_mdx_quotes(recipes_dir)
