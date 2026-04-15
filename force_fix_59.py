import os
import re

# DICCIONARIO DE INYECCIÓN QUIRÚRGICA MDX (PROPS)
FORCE_DATABASE = {
    r"src\app\recetas\comidas-saladas\omelette-fit\page.mdx": {
        "ingredients": ["3 Claras de huevo", "Espinacas frescas", "Champiñones rebanados", "Queso panela en cubos"],
        "steps": [
            "1. Preparación: Bate las claras con un tenedor hasta que hagan un poco de espuma.",
            "2. El Relleno: Saltea los champiñones y espinacas en un sartén con una gota de aceite.",
            "3. Cocción: Vierte las claras sobre la verdura. Cocina a fuego muy bajo para que no se queme.",
            "4. El Cierre: Agrega el queso panela, dobla a la mitad y espera a que el queso se caliente.",
            "5. Servir: Acompaña con una rebanada de aguacate. Es la cena de proteínas perfecta."
        ],
        "chefSecrets": ["Usa un sartén de teflón impecable para no necesitar casi nada de grasa.", "Agrega una pizca de cúrcuma a las claras para que el color sea amarillo intenso sin usar las yemas."],
        "variations": ["Agrégale puntas de espárragos.", "Usa queso de cabra para un sabor más gourmet."]
    },
    r"src\app\recetas\comidas-saladas\pechuga-espinaca\page.mdx": {
        "ingredients": ["Pechuga de pollo", "Espinacas frescas", "Queso crema light", "Ajo en polvo"],
        "steps": [
            "1. El Corte: Abre la pechuga en mariposa y sazona con sal y ajo.",
            "2. El Relleno: Coloca una cama generosa de espinacas y un toque de queso crema.",
            "3. El Cierre: Asegura con palillos para que no se escape el sabor.",
            "4. Cocción: Sella en el sartén y luego tapa para que se cocine con su propio vapor.",
            "5. Servir: Queda increíblemente jugosa. El queso crema se funde con la espinaca creando una salsa natural."
        ],
        "chefSecrets": ["No escatimes en la espinaca; al cocinarse se reduce muchísimo.", "Sella a fuego alto primero para que el pollo mantenga sus jugos por dentro."],
        "variations": ["Usa champiñones en el relleno.", "Sustituye el queso crema por queso de cabra."]
    },
    r"src\app\recetas\comidas-saladas\pozole-veggie\page.mdx": {
        "ingredients": ["Champiñones grandes troceados", "Maíz pozolero precocido", "Chile guajillo y ancho", "Espinacas picadas"],
        "steps": [
            "1. El Caldo: Hierve el maíz con ajo y cebolla hasta que florezca.",
            "2. El Color: Licúa los chiles hidratados y échalos al caldo colándolos bien.",
            "3. Sustituto de Carne: Agrega los champiñones y deja que hiervan 15 minutos para que absorban el sabor.",
            "4. El Toque Verde: Al final, echa las espinacas frescas. Le darán cuerpo y nutrientes.",
            "5. Tradición: Sirve con rábano, lechuga, orégano y mucho limón. ¡Sabe igualito al tradicional!"
        ],
        "chefSecrets": ["Agrega una rama de epazote al caldo para ese sabor auténtico de fonda mexicana.", "Tuesta un poco de chile de árbol si quieres que el caldo pique de verdad."],
        "variations": ["Usa setas deshebradas para que parezca carne de cerdo.", "Hazlo blanco omitiendo los chiles rojos."]
    },
    r"src\app\recetas\comidas-saladas\salmon-teriyaki-bowl\page.mdx": {
        "ingredients": ["Filete de salmón", "Salsa de soja light", "Jengibre rallado", "Pepino, edamames y rábano"],
        "steps": [
            "1. Marinado: Deja el salmón 10 minutos en una mezcla de soja y jengibre.",
            "2. Sellado Veloz: Pon el salmón en un sartén muy caliente 3 minutos por lado. Debe quedar meloso por fuera.",
            "3. La Base: Prepara un bowl con una cama de pepino en espiral o arroz de coliflor.",
            "4. Armado: Coloca el salmón arriba, agrega los edamames y el rábano laminado.",
            "5. Final: Baña con el resto del marinado reducido en el sartén. Visualmente es una joya."
        ],
        "chefSecrets": ["Usa semillas de sésamo negro para decorar; el contraste visual con el naranja del salmón es de restaurante Master Chef.", "No cocines de más el pescado o se volverá seco y fibroso."],
        "variations": ["Usa atún sellado.", "Agrégale cubos de mango para un toque tropical."]
    },
    r"src\app\recetas\comidas-saladas\pescado-limon\page.mdx": {
        "ingredients": ["Filete de pescado blanco", "Jugo de 2 limones", "Ajo picado", "Perejil fresco"],
        "steps": [
            "1. Sazonado: Frota el pescado con ajo y sal.",
            "2. El Sartén: Cocina a fuego medio con una gota de aceite de oliva.",
            "3. El Toque Cítrico: Cuando esté casi listo, vierte el jugo de limón sobre el filete.",
            "4. Aroma: Espolvorea el perejil fresco picado antes de sacar.",
            "5. Servir: Acompaña con una ensalada fresca. Es ligero, ácido y perfecto para el metabolismo."
        ],
        "chefSecrets": ["El pescado blanco se cocina muy rápido; 3 minutos por lado suelen ser suficientes.", "Usa perejil liso para un sabor más herbal y menos amargo."],
        "variations": ["Hazlo con tilapia o merluza.", "Agrégale rodajas de limón a la cocción."]
    },
    r"src\app\recetas\comidas-saladas\pimientos-rellenos-ternera\page.mdx": {
        "ingredients": ["2 Pimientos rojos grandes", "Carne molida de ternera 90/10", "Cebolla y ajo picados", "Queso mozzarella light"],
        "steps": [
            "1. El Barco: Corta los pimientos por la mitad y elimina las semillas.",
            "2. El Relleno: Saltea la ternera con la cebolla y el ajo hasta que dore.",
            "3. Rellenado: Pon la carne dentro de los pimientos y presiona bien.",
            "4. Gratinado: Cubre con queso mozzarella.",
            "5. Horno: Hornea 20 minutos a 180 grados hasta que el pimiento esté suave y el queso burbujee."
        ],
        "chefSecrets": ["Si quieres el pimiento más suave, dale 5 minutos de microondas antes de rellenarlo.", "Usa comino en la carne para resaltar el sabor de la ternera."],
        "variations": ["Usa carne de pavo molida.", "Agrégale quinoa a la carne."]
    },
    r"src\app\recetas\comidas-saladas\pollo-pesto-elite\page.mdx": {
        "ingredients": ["Pechuga de pollo", "Salsa pesto casera (albahaca, nuez y oliva)", "Tomates deshidratados", "Piñones"],
        "steps": [
            "1. La Base: Sella el pollo en cuadritos hasta que dore.",
            "2. El Color: Agrega el pesto y mezcla bien para que todo se impregne.",
            "3. El Contraste: Añade los tomates deshidratados picados.",
            "4. El Toque Elite: Tuesta los piñones y ponlos arriba al servir.",
            "5. Degustación: Un plato cargado de grasas buenas y proteína de alta calidad."
        ],
        "chefSecrets": ["No calientes demasiado el pesto o la albahaca perderá su color verde vibrante.", "Usa nuez de la india si no tienes piñones para una textura similar."],
        "variations": ["Ponle un poco de parmesano rallado.", "Usa salmón en lugar de pollo."]
    },
    r"src\app\recetas\comidas-saladas\sandwich-pepino\page.mdx": {
        "ingredients": ["Pan integral o keto", "Pepino laminado muy fino", "Queso crema light", "Eneldo"],
        "steps": [
            "1. Las Rebanadas: Unta el queso crema sobre el pan.",
            "2. El Pepino: Coloca las láminas de pepino de forma traslapada para que cubran todo.",
            "3. El Aroma: Espolvorea eneldo seco o fresco.",
            "4. El Cierre: Tapa con la otra rebanada y corta las orillas si quieres la elegancia clásica.",
            "5. Snack: Es el acompañamiento perfecto para un té o un almuerzo ligero."
        ],
        "chefSecrets": ["Usa un pelador de papas para hacer láminas de pepino perfectas y transparentes.", "Pon el pepino sobre papel absorbente un minuto antes de armar para que no moje el pan."],
        "variations": ["Agrégale salmón ahumado.", "Usa requesón en lugar de queso crema."]
    },
    r"src\app\recetas\comidas-saladas\tostadas-salpicon\page.mdx": {
        "ingredients": ["Carne de res deshebrada", "Lechuga, jitomate y cebolla morada", "Vinaigrette de limón y oliva", "Tostadas horneadas"],
        "steps": [
            "1. La Mezcla: Une la carne fría con la lechuga y el jitomate picados.",
            "2. El Sazón: Baña con la mezcla de limón, aceite de oliva, orégano y un toque de vinagre.",
            "3. El Crujiente: Reparte la mezcla sobre las tostadas horneadas.",
            "4. El Toque de Oro: Cubre con rebanadas de aguacate y un poco de rábano.",
            "5. Ritual: Es la comida más fresca y clásica para un día de calor."
        ],
        "chefSecrets": ["Deja que la carne repose 10 minutos con el limón antes de mezclar lo demás para que absorba el sabor.", "Usa cebolla morada desflemada en limón para que sea más suave al paladar."],
        "variations": ["Se puede hacer con pollo deshebrado.", "Agrega cubos de queso panela."]
    },
    r"src\app\recetas\desayunos\frittata-verduras\page.mdx": {
        "ingredients": ["4 Huevos", "Calabacita, pimiento y cebolla", "Queso feta", "Pizca de pimentón"],
        "steps": [
            "1. Salteado: Cocina las verduras en un sartén que pueda entrar al horno.",
            "2. El Huevo: Bate los huevos con el pimentón y viértelos sobre la verdura.",
            "3. El Queso: Distribuye el queso feta por toda la superficie.",
            "4. Hornear: Mete al horno a 200 grados por 10 minutos hasta que se infle y dore.",
            "5. Servir: Córtala en triángulos como si fuera una pizza. ¡Esponjosa y deliciosa!"
        ],
        "chefSecrets": ["Usa crema de coco (una cucharada) en el batido de huevo para una textura más aireada.", "No muevas la frittata una vez que eches el huevo; deja que cuaje solita."],
        "variations": ["Ponle espinacas.", "Usa champiñones."]
    },
    r"src\app\recetas\desayunos\muffins-huevo-elite\page.mdx": {
        "ingredients": ["Huevos", "Jamón de pavo picado", "Espinacas", "Pizca de sal y pimienta"],
        "steps": [
            "1. Preparación: Engrasa un molde para muffins.",
            "2. El Relleno: Pon un poco de jamón y espinacas en el fondo de cada molde.",
            "3. El Huevo: Bate los huevos y llena cada espacio.",
            "4. Horno: Hornea 15-20 minutos a 180 grados.",
            "5. Snack On-The-Go: Desmolda con cuidado. Son perfectos para llevar al trabajo o la escuela."
        ],
        "chefSecrets": ["Usa moldes de silicón; son la clave para que no se peguen y salgan perfectos.", "Deja que se enfríen 5 minutos antes de intentar desmoldar."],
        "variations": ["Agrégales tocino de pavo.", "Ponles un centro de queso ricotta."]
    },
    r"src\app\recetas\licuados-y-bebidas\smoothie-verde-detox\page.mdx": {
        "ingredients": ["Espinacas", "Manzana verde", "Pepino", "Jengibre y Limón"],
        "steps": [
            "1. Limpieza: Lava muy bien todos los vegetales.",
            "2. Picado: Corta la manzana y el pepino en trozos medianos.",
            "3. Licuado: Procesa todo con un vaso de agua mineral.",
            "4. Intensidad: Agrega el jengibre al final para que el picante sea fresco.",
            "5. Ritual: Bébelo de inmediato para aprovechar todas las enzimas activas."
        ],
        "chefSecrets": ["Ponle un par de hielos mientras licúas para que la fricción de las aspas no caliente los nutrientes.", "Usa piel de manzana; ahí es donde está la mayor concentración de fibra."],
        "variations": ["Agrégale apio.", "Usa agua de coco para hidratación extra."]
    },
    r"src\app\recetas\licuados-y-bebidas\smoothie-fresa-albahaca\page.mdx": {
        "ingredients": ["Fresas congeladas", "Hojas de albahaca fresca", "Leche de almendras", "Stevia"],
        "steps": [
            "1. El Frío: Pon las fresas congeladas en la licuadora.",
            "2. El Aroma: Agrega las hojas de albahaca (sin el tallo).",
            "3. El Crema: Vierte la leche de almendras.",
            "4. Batido: Licúa hasta que sea una seda rosada.",
            "5. Gourmet: Sirve con una fresa entera en el borde. El sabor es sofisticado y refrescante."
        ],
        "chefSecrets": ["La albahaca y la fresa son combinaciones clásicas de la alta cocina; usa albahaca italiana para mejor resultado.", "Si quieres más cuerpo, agrega una cucharada de yogur griego."],
        "variations": ["Usa frambuesas.", "Hazlo con agua mineral para un estilo 'mocktail'."]
    },
    r"src\app\recetas\panaderia-y-panques\pan-caja-integral\page.mdx": {
        "ingredients": ["Harina integral de trigo", "Levadura seca", "Aceite de oliva", "Semillas de chía"],
        "steps": [
            "1. Activación: Disuelve la levadura en agua tibia con un toque de miel.",
            "2. Amasado: Mezcla con la harina y el aceite. Amasa hasta que no se pegue a tus manos.",
            "3. Reposo: Deja leudar en un lugar cálido hasta que doble su tamaño.",
            "4. Molde: Pon la masa en un molde de caja y espera 20 minutos más.",
            "5. Horno: Hornea a 190 grados por 40 minutos. La corteza debe sonar sólida."
        ],
        "chefSecrets": ["Pincela la parte de arriba con clara de huevo y pega más semillas antes de hornear.", "Deja enfriar sobre una rejilla para que el vapor escape y no humedezca la base."],
        "variations": ["Usa harina de centeno.", "Agrégale nueces picadas."]
    },
    r"src\app\recetas\postres-sin-culpa\gelatina-frutos-rojos\page.mdx": {
        "ingredients": ["Frutos rojos (fresas, moras, arándanos)", "Gelatina sin sabor", "Agua", "Stevia"],
        "steps": [
            "1. El Coulis: Hierve la mitad de la fruta con un poco de agua y stevia hasta que suelte el jugo.",
            "2. Hidratación: Prepara la gelatina según las instrucciones del empaque.",
            "3. Mezcla: Une el coulis con el resto de la hidratación.",
            "4. El Toque Visual: Agrega la fruta entera en trozos antes de meter al refri.",
            "5. Final: Deja cuajar 4 horas. Es un postre lleno de color y antioxidantes."
        ],
        "chefSecrets": ["Pasa la mezcla por un colador si no quieres encontrar las semillas de las moras.", "Usa moldes individuales para que el desmolde sea más fácil y elegante."],
        "variations": ["Hazla bicolor con una capa de leche de coco.", "Usa fruta cristalizada arriba."]
    },
    r"src\app\recetas\comidas-saladas\pozole-veggie\page.mdx": {
        "ingredients": ["Champiñones grandes", "Maíz pozolero precocido", "Chile guajillo", "Rábanos y Lechuga"],
        "steps": [
            "1. El Caldo: Hierve el maíz con cebolla y ajo hasta que esté tierno.",
            "2. El Color: Licúa los chiles remojados y agrégalos al caldo.",
            "3. Sustituto: Añade los champiñones picados; su textura simula perfecto la carne.",
            "4. Aroma: Ponle una rama de epazote para ese sabor auténtico.",
            "5. Servir: Acompaña con tostadas horneadas y mucho limón."
        ],
        "chefSecrets": ["Agrega un poco de caldo de verduras concentrado para darle más profundidad al sabor.", "Tuesta los chiles antes de hidratarlos para un sabor más ahumado."],
        "variations": ["Usa setas en lugar de champiñones.", "Hazlo blanco sin chiles."]
    },
    r"src\app\recetas\panaderia-y-panques\pan-casero-aguacate\page.mdx": {
        "ingredients": ["Harina de almendra", "1 Aguacate muy maduro", "3 Huevos", "Levadura química"],
        "steps": [
            "1. El Puré: Machaca el aguacate hasta que no tenga grumos.",
            "2. Mezcla: Agrega los huevos y la harina de almendra. Revuelve bien.",
            "3. Sazón: Ponle una pizca de sal y ajo en polvo.",
            "4. Horno: Vierte en un molde y hornea 25 minutos a 180 grados.",
            "5. Sorpresa: Es un pan verde, esponjoso y cargado de grasas saludables."
        ],
        "chefSecrets": ["El aguacate debe estar muy maduro para que de la humedad necesaria a la masa sin usar aceite.", "Agrega semillas de girasol arriba para un toque crujiente."],
        "variations": ["Úsalo para sándwiches gourmet.", "Hazlo en moldes de muffins."]
    },
    r"src\app\recetas\desayunos\smoothie-bowl-espirulina\page.mdx": {
        "ingredients": ["Plátano congelado", "Espirulina azul", "Leche de coco", "Toppings: Fruta y coco"],
        "steps": [
            "1. Batido: Licúa el plátano con la leche y la espirulina hasta tener textura de helado.",
            "2. El Bowl: Sirve en un plato hondo frío.",
            "3. Arte: Decora con líneas de coco rallado y fruta fresca.",
            "4. Energía: Es un desayuno cargado de minerales y energía celular.",
            "5. Ritual: Consume de inmediato para disfrutar su textura cremosa."
        ],
        "chefSecrets": ["Usa plátanos que hayan estado muy maduros antes de congelar; son más dulces.", "No pongas demasiada espirulina; un poco pinta muchísimo y el sabor es sutil."],
        "variations": ["Usa mango en lugar de plátano.", "Agrégale proteína de vainilla."]
    },
    r"src\app\recetas\panaderia-y-panques\bagels-sesame\page.mdx": {
        "ingredients": ["Harina de almendras", "Queso mozzarella derretido", "Huevo", "Semillas de sésamo"],
        "steps": [
            "1. La Masa: Mezcla el queso derretido con la harina y el huevo.",
            "2. Forma: Haz donas con la masa (el clásico agujero al centro).",
            "3. Sésamo: Pasa la parte de arriba por semillas de sésamo blanco y negro.",
            "4. Horno: Hornea a 190 grados por 15 minutos hasta que doren.",
            "5. Disfrute: Córtalos a la mitad y rellena con queso crema y salmón."
        ],
        "chefSecrets": ["El secreto es que la masa esté tibia para poder darle forma sin que se pegue.", "Usa un cortador de galletas para que el agujero central quede perfecto."],
        "variations": ["Hazlos de cebolla deshidratada.", "Agrégales semillas de amapola."]
    }
}

def force_restore():
    for rel_path, data in FORCE_DATABASE.items():
        abs_path = os.path.abspath(os.path.join(os.getcwd(), rel_path))
        
        if not os.path.exists(abs_path):
            print(f"Skipping: {rel_path} (No existe)")
            continue
            
        with open(abs_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # 1. Reemplazar ingredientes (Sintaxis MDX Prop)
        ingredients_str = "ingredients={[" + ", ".join([f"'{i}'" for i in data["ingredients"]]) + "]}"
        content = re.sub(r'ingredients=\{.*?\}\s*\n?', ingredients_str + "\n", content, flags=re.DOTALL)
        
        # 2. Reemplazar pasos (Sintaxis MDX Prop)
        steps_str = "steps={[" + ", ".join([f"'{s}'" for s in data["steps"]]) + "]}"
        content = re.sub(r'steps=\{.*?\}\s*\n?', steps_str + "\n", content, flags=re.DOTALL)
        
        # 3. Inyectar chefSecrets y variations como props antes del cierre del layout
        props_injection = f"""  chefSecrets={{[{', '.join([f"'{s}'" for s in data['chefSecrets']])}]}}
  variations={{[{', '.join([f"'{v}'" for v in data['variations']])}]}}
"""
        # Verificar si ya tiene las props para no duplicar
        if "chefSecrets={" not in content:
            # Insertar antes del cierre del componente RecipeLayout (antes de >)
            # Buscamos el cierre de la etiqueta RecipeLayout que empieza en <RecipeLayout
            match = re.search(r'(<RecipeLayout.*?)(\s*>)', content, re.DOTALL)
            if match:
                content = content[:match.end(1)] + "\n" + props_injection + content[match.start(2):]
        
        with open(abs_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"QUIRÚRGICO: {rel_path} - OK")

if __name__ == "__main__":
    force_restore()
