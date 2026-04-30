import os
import re

def inject_og_metadata(directory):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file == 'page.mdx':
                file_path = os.path.join(root, file)
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Extraer título, descripción e imagen existentes
                title_match = re.search(r"title:\s*'([^']*)'", content)
                desc_match = re.search(r"description:\s*\"([^\"]*)\"", content)
                image_match = re.search(r"image=\"([^\"]*)\"", content) # De RecipeLayout props
                
                if title_match and desc_match:
                    title = title_match.group(1)
                    description = desc_match.group(1)
                    image = image_match.group(1) if image_match else "/images/hero_home.png"
                    
                    # Si ya tiene openGraph, saltar
                    if 'openGraph:' in content:
                        continue
                        
                    og_metadata = f"""  openGraph: {{
    title: '{title}',
    description: "{description}",
    images: ['https://picocero.lat{image}'],
    type: 'article',
  }},
  twitter: {{
    card: 'summary_large_image',
    title: '{title}',
    description: "{description}",
    images: ['https://picocero.lat{image}'],
  }},"""
                    
                    # Insertar después de la descripción en el objeto metadata
                    new_metadata = f"  description: \"{description}\",\n{og_metadata}"
                    new_content = content.replace(f"  description: \"{description}\",", new_metadata)
                    
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"OG Metadata inyectado en: {file_path}")

if __name__ == "__main__":
    inject_og_metadata('src/app/recetas')
