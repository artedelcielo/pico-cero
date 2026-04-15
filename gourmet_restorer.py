import os
import re

# Base de datos de contenido gourmet (Muestra inicial para el lote 1-10)
# Se expandirá dinámicamente durante la ejecución
RECIPE_DATABASE = {
    "albondigas-ternera-champis": {
        "ingredients": ["400g Ternera molida magra", "200g Champiñones picados finamente", "1 Huevo orgánico", "Ajo y cebolla en polvo", "Perejil fresco picado", "Salsa de tomate casera sin azúcar"],
        "steps": ["1. Mezcla la ternera con los champiñones picados y el perejil.", "2. Forma albóndigas del tamaño de una nuez con las manos.", "3. Sella en una sartén con un toque de aceite de oliva.", "4. Baña con la salsa de tomate y cocina a fuego lento por 15 min.", "5. Sirve con una lluvia de perejil fresco."]
    },
    "bacalao-costra-almendras": {
        "ingredients": ["2 Lomos de bacalao fresco", "50g Almendra triturada", "1 Clara de huevo", "Ralladura de limón", "Pizca de pimentón dulce", "Espárragos trigueros para acompañar"],
        "steps": ["1. Seca bien los lomos de bacalao con papel de cocina.", "2. Barniza la parte superior con la clara de huevo batida.", "3. Presiona la mezcla de almendras y limón sobre el pescado.", "4. Hornea a 180°C durante 12-15 minutos hasta que la costra dore.", "5. Acompaña con los espárragos salteados."]
    },
    "bacalao-eneldo-pure": {
        "ingredients": ["2 Lomos de bacalao", "1 Coliflor pequeña (para el puré)", "Eneldo fresco picado", "1 Cucharada de aceite de coco o mantequilla ghee", "Sal del Himalaya y pimienta blanca", "Nuez moscada"],
        "steps": ["1. Cocina la coliflor al vapor hasta que esté muy suave.", "2. Tritura la coliflor con el aceite de coco y nuez moscada hasta obtener un puré sedoso.", "3. Cocina el bacalao al grill con abundante eneldo fresco.", "4. Monta el pescado sobre la cama de puré caliente.", "5. Decora con más eneldo y un hilo de aceite virgen."]
    },
    "brochetas-pollo": {
        "ingredients": ["2 Pechugas de pollo en cubos", "Pimiento rojo y verde en cuadros", "Cebolla morada", "Hierbas provenzales (tomillo, romero, orégano)", "Aceite de oliva extra virgen", "Brochetas de madera"],
        "steps": ["1. Marina el pollo con aceite de oliva y las hierbas durante 30 min.", "2. Arma las brochetas intercalando pollo, pimiento y cebolla.", "3. Cocina en una plancha bien caliente volteando cada 4 minutos.", "4. Asegúrate de que el pollo esté dorado y los vegetales al dente.", "5. Sirve con una pizca de sal gruesa por encima."]
    },
    "brochetas-pollo-limon": {
        "ingredients": ["500g Muslos de pollo deshuesados", "Jugo y ralladura de 2 limones amarillos", "Diente de ajo machacado", "Romero fresco", "Pizca de cúrcuma", "Calabacines troceados"],
        "steps": ["1. Mezcla el jugo de limón, ajo y romero para crear el adobo.", "2. Barniza el pollo y los calabacines generosamente.", "3. Ensarta en las brochetas de manera equilibrada.", "4. Cocina a fuego medio-alto hasta que el jugo del pollo salga claro.", "5. Termina con la ralladura de limón fresca antes de servir."]
    },
    "calabacitas-mexicana": {
        "ingredients": ["4 Calabacitas criollas picadas", "2 Jitomates maduros", "1/2 Cebolla blanca", "1 Taza de granos de elote orgánico", "Chile serrano (opcional)", "Cilantro fresco"],
        "steps": ["1. Sofríe la cebolla y el ajo hasta que estén transparentes.", "2. Agrega el jitomate y los elotes, cocina hasta que suelten jugo.", "3. Añade las calabacitas y un cuarto de taza de agua.", "4. Tapa y cocina a fuego medio por 8 minutos.", "5. Decora con cilantro y sirve caliente."]
    },
    "caldo-pollo": {
        "ingredients": ["1 Pollo entero orgánico troceado", "2 Litros de agua filtrada", "Apio", "Zanahoria", "Poro", "Cilantro", "Jengibre fresco"],
        "steps": ["1. Coloca el pollo y los vegetales en una olla grande con agua fría.", "2. Lleva a ebullición y retira la espuma de la superficie.", "3. Agrega el jengibre y baja el fuego al mínimo.", "4. Cocina durante 45-60 minutos para extraer todos los nutrientes.", "5. Cuela y sirve el caldo con vegetales frescos picados."]
    },
    "cerdo-curry-verde": {
        "ingredients": ["500g Lomo de cerdo en cubos", "2 Cucharadas de pasta de curry verde", "400ml Leche de coco light", "Bambú en tiras", "Albahaca tailandesa", "Brócoli"],
        "steps": ["1. Sella el cerdo en un wok bien caliente hasta dorar.", "2. Añade la pasta de curry y sofríe por un minuto.", "3. Vierte la leche de coco y mezcla bien.", "4. Agrega los vegetales y cocina por 10 minutos a fuego medio.", "5. Sirve con hojas de albahaca fresca y una pizca de chile."]
    },
    "ceviche-glow": {
        "ingredients": ["300g Pescado blanco fresco (Lenguado o Tilapia)", "Jugo de 5 limones", "Cebolla morada", "Cilantro", "Aguacate", "Pepino"],
        "steps": ["1. Corta el pescado en cubos pequeños y uniformes.", "2. Cubre con el jugo de limón y marina en frío por 15 min.", "3. Agrega la cebolla en plumas y el pepino picado.", "4. Incorpora el cilantro y el aguacate suavemente.", "5. Sirve inmediatamente bien frío sobre una cama de lechuga."]
    },
    "conejo-al-ajillo": {
        "ingredients": ["1 Conejo troceado", "10 Dientes de ajo laminados", "1/2 Taza de vino blanco seco", "Tomillo fresco", "Aceite de oliva extra virgen", "Pizca de sal"],
        "steps": ["1. Dorar los ajos en aceite de oliva y retirar una vez estén crujientes.", "2. En el mismo aceite, sella el conejo hasta que esté bien dorado.", "3. Agrega el tomillo y vierte el vino blanco.", "4. Tapa y cocina a fuego lento por 20 minutos.", "5. Regresa los ajos dorados a la olla y sirve."]
    },
    "crema-calabacita": {
        "ingredients": ["3 Calabacitas tiernas", "1/2 Taza de leche de almendra sin azúcar", "1/4 de Cebolla", "Caldo de pollo casero", "Queso panela en cubos"],
        "steps": ["1. Hierve las calabacitas con la cebolla en el caldo hasta que suavicen.", "2. Licúa con la leche de almendra hasta obtener una consistencia sedosa.", "3. Calienta en una olla a fuego bajo sin dejar que hierva.", "4. Sirve con cubos de queso panela y una pizca de pimienta."]
    },
    "crema-calabaza-glow": {
        "ingredients": ["500g Calabaza de Castilla", "Pizca de jengibre fresco", "Crema de coco", "Semillas de calabaza tostadas", "Curry en polvo"],
        "steps": ["1. Rostiza la calabaza en el horno con un poco de aceite de oliva hasta que ablande.", "2. Licúa la pulpa con la crema de coco y el jengibre.", "3. Ajusta la consistencia con un toque de agua o caldo.", "4. Sirve caliente decorada con las semillas tostadas."]
    },
    "crema-esparragos-silk": {
        "ingredients": ["1 Manojo de espárragos trigueros", "1 Puerco (solo la parte blanca)", "Crema agria ligera", "Pizca de nuez moscada", "Caldo de vegetales"],
        "steps": ["1. Saltea el puerro picado y los espárragos (reserva las puntas).", "2. Añade el caldo y cocina por 10 minutos.", "3. Licúa, cuela y regresa al fuego agregando la crema.", "4. Decora con las puntas de espárrago salteadas."]
    },
    "curri-garbanzos-bioenergia": {
        "ingredients": ["2 Tazas de garbanzos cocidos", "Pasta de curry rojo", "Espincas frescas", "Pimiento amarillo", "Leche de coco"],
        "steps": ["1. Sofríe la pasta de curry con el pimiento troceado.", "2. Agrega los garbanzos y la leche de coco.", "3. Deja reducir la salsa a fuego lento.", "4. Añade las espinacas al último minuto para que solo marchiten."]
    },
    "enchiladas-suizas-light": {
        "ingredients": ["Tortillas de nopal", "Pechuga de pollo deshebrada", "Salsa verde de tomatillo", "Yogur griego sin azúcar (como crema)", "Queso ligero para gratinar"],
        "steps": ["1. Pasa las tortillas por la salsa verde caliente.", "2. Rellena con el pollo y enrolla.", "3. Cubre con más salsa, el yogur griego y el queso.", "4. Gratina en el horno por 5 minutos.", "5. Sirve con cebolla morada y cilantro."]
    },
    "ensalada-atun-yogur": {
        "ingredients": ["Atún en agua", "Yogur griego natural", "Apio picado", "Mostaza de Dijon", "Manzana verde en cubos"],
        "steps": ["1. Drena perfectamente el atún.", "2. Mezcla el yogur con la mostaza, sal y pimienta.", "3. Incorpora el atún, el apio y la manzana.", "4. Sirve sobre hojas de lechuga romana fresca."]
    },
    "ensalada-nopal": {
        "ingredients": ["Nopales cocidos y picados", "Jitomate", "Cebolla", "Cilantro", "Queso canela", "Orégano seco"],
        "steps": ["1. Mezcla los nopales limpios con el jitomate y cebolla picada.", "2. Agrega el cilantro fresco y desmorona el queso por encima.", "3. Aliña con aceite de oliva, vinagre de manzana y orégano.", "4. Deja marinar 10 minutos antes de servir."]
    },
    "ensalada-pollo-vitality": {
        "ingredients": ["Pechuga de pollo al grill", "Mezcla de verdes", "Nueces de la india", "Fresas frescas", "Vinagreta de balsámico"],
        "steps": ["1. Corta el pollo en tiras delgadas.", "2. Coloca en un bowl los verdes con las fresas laminadas.", "3. Agrega las nueces y el pollo.", "4. Rocía con la vinagreta justo antes de consumir."]
    },
    "estofado-pollo-verduras": {
        "ingredients": ["Muslos de pollo", "Chayote", "Zanahoria", "Calabacita", "Tomate picado", "Ejotes"],
        "steps": ["1. Sella el pollo hasta que la piel esté dorada.", "2. Agrega los vegetales en trozos medianos.", "3. Incorpora el tomate y media taza de agua.", "4. Tapa y cocina a fuego lento hasta que los vegetales estén tiernos."]
    },
    "estofado-res-lento": {
        "ingredients": ["Chambarete de res", "Cebollitas cambray", "Champiñones enteros", "Vino tinto", "Hierbas de olor"],
        "steps": ["1. Sella los cubos de res en una olla pesada.", "2. Agrega las cebollitas y los champiñones.", "3. Vierte el vino tinto y deja evaporar el alcohol.", "4. Cocina a fuego mínimo por 2 horas hasta que la carne se deshaga."]
    },
    "fajitas-pollo": {
        "ingredients": ["Pechuga de pollo en tiras", "Pimientos tricolor", "Cebolla blanca", "Sazonador de fajitas (comino, pimentón, ajo)", "Limón"],
        "steps": ["1. Saltea la cebolla y los pimientos hasta que estén suaves.", "2. Agrega el pollo y el sazonador.", "3. Cocina a fuego alto para que doren ligeramente.", "4. Termina con un chorrito de limón."]
    },
    "fajitas-portobello-poblano": {
        "ingredients": ["Hongos Portobello fileteados", "Chile poblano en rajas", "Elote tierno", "Cebolla", "Salsa de soja baja en sodio"],
        "steps": ["1. Saltea el poblano con el elote primero.", "2. Agrega los hongos portobello y la cebolla.", "3. Sazona con la soja y cocina hasta que los hongos suavicen.", "4. Sirve con tortillas de maíz."]
    },
    "filete-res-mantequilla": {
        "ingredients": ["Medallón de filete de res", "Mantequilla ghee", "Ajo entero", "Romero fresco", "Sal de grano"],
        "steps": ["1. Sella el filete por ambos lados a fuego muy alto.", "2. Baja el fuego y agrega la mantequilla, el ajo y el romero.", "3. Baña constantemente la carne con la mantequilla derretida.", "4. Reposa 5 minutos antes de cortar."]
    },
    "lasana-calabacin-master": {
        "ingredients": ["Calabacín en láminas largas", "Carne molida de pavo", "Salsa marinara casera", "Queso ricotta", "Queso mozzarella"],
        "steps": ["1. Dora el pavo con la salsa marinara.", "2. En un molde, alterna capas de calabacín, pavo y quesos.", "3. Repite hasta llenar el molde.", "4. Hornea a 190°C por 25 minutos."]
    },
    "lomo-mostaza-eneldo": {
        "ingredients": ["Lomo de cerdo", "Mostaza antigua", "Eneldo seco", "Ajo", "Miel de agave (mínima)"],
        "steps": ["1. Unta el lomo con la mezcla de mostaza, ajo y eneldo.", "2. Sella en sartén y luego hornea.", "3. Cocina hasta que alcance los 63°C internos.", "4. Rebana y sirve caliente."]
    },
    "medallones-ternera-pimienta": {
        "ingredients": ["Medallones de ternera", "Pimienta negra recién molida", "Crema ligera", "Caldo de carne", "Coñac (opcional)"],
        "steps": ["1. Presiona la pimienta sobre la carne.", "2. Cocina los medallones al término deseado.", "3. Haz la salsa con el caldo y la crema en el mismo sartén.", "4. Sirve bañando la carne."]
    },
    "mole-olla": {
        "ingredients": ["Carne de res con hueso", "Chile guajillo", "Xoconostle", "Ejotes", "Elote", "Calabaza"],
        "steps": ["1. Cuece la carne con el elote primero.", "2. Licúa los chiles remojados y cuela sobre el caldo.", "3. Agrega el resto de vegetales y el xoconostle.", "4. Cocina hasta que todo esté suave."]
    },
    "omelette-fit": {
        "ingredients": ["Claras de huevo", "Espinacas", "Champiñones", "Queso cottage", "Pizca de sal"],
        "steps": ["1. Bate las claras y vierte en sartén antiadherente.", "2. Rellena con espinacas y champiñones.", "3. Agrega el queso cottage y dobla al centro.", "4. Cocina un minuto más y sirve."]
    },
    "paella-coliflor-elite": {
        "ingredients": ["Coliflor rallada (arroz)", "Camarones", "Mejillones", "Azafrán", "Pimientos", "Chícharos"],
        "steps": ["1. Saltea los mariscos y reserva.", "2. Sofríe el arroz de coliflor con el azafrán.", "3. Agrega un toque de caldo y los vegetales.", "4. Regresa los mariscos al final para calentar."]
    },
    "pasta-pesto": {
        "ingredients": ["Pasta integral o de legumbres", "Albahaca fresca", "Piñones", "Aceite de oliva", "Parmesano"],
        "steps": ["1. Licúa albahaca, aceite y piñones para el pesto.", "2. Cuece la pasta al dente.", "3. Mezcla con el pesto y el queso.", "4. Sirve decorado con albahaca extra."]
    },
    "pavo-horno-provenza": {
        "ingredients": ["Pechuga de pavo entera", "Hierbas de provenza", "Ajo", "Mantequilla ghee", "Vino blanco"],
        "steps": ["1. Unta el pavo con la mantequilla y hierbas.", "2. Hornea a 180°C bañando con vino blanco.", "3. Cocina hasta que esté jugoso por dentro.", "4. Reposa y rebana."]
    },
    "pechuga-espinaca": {
        "ingredients": ["Pechuga de pollo", "Espinacas baby", "Queso crema ligero", "Nuez moscada"],
        "steps": ["1. Abre la pechuga en mariposa.", "2. Rellena con espinacas y queso.", "3. Cierra con palillos y sella a la plancha.", "4. Termina la cocción a fuego bajo."]
    },
    "pechuga-rellena-ricotta": {
        "ingredients": ["Pechuga de pollo", "Queso ricotta", "Tomates deshidratados", "Albahaca"],
        "steps": ["1. Mezcla ricotta, tomates y albahaca.", "2. Rellena la pechuga.", "3. Hornea con un toque de aceite de oliva.", "4. Sirve con ensalada verde."]
    },
    "pescado-limon": {
        "ingredients": ["Filete de pescado blanco", "Limón amarillo", "Perejil", "Ajo", "Aceite de oliva"],
        "steps": ["1. Sazona el pescado con limón y ajo.", "2. Cocina a la plancha 3 min por lado.", "3. Esparce perejil fresco al final.", "4. Acompaña con arroz de coliflor."]
    },
    "pescado-papillote": {
        "ingredients": ["Pescado blanco", "Zanahoria en juliana", "Calabacín", "Puerro", "Papel para hornear"],
        "steps": ["1. Coloca el pescado sobre los vegetales en el papel.", "2. Cierra herméticamente el paquete.", "3. Hornea 15 min a 200°C.", "4. Abre con cuidado para disfrutar los aromas."]
    },
    "pimiento-quinoa": {
        "ingredients": ["Pimientos morrones", "Quinoa cocida", "Chícharos", "Maíz", "Especias"],
        "steps": ["1. Vacía los pimientos.", "2. Mezcla quinoa con vegetales y especias.", "3. Rellena los pimientos.", "4. Hornea hasta que el pimiento esté suave."]
    },
    "pimientos-rellenos-ternera": {
        "ingredients": ["Pimientos rojos", "Ternera molida", "Cebolla", "Comino", "Queso ligero"],
        "steps": ["1. Sofríe la ternera con cebolla y comino.", "2. Rellena los pimientos con la mezcla.", "3. Cubre con un poco de queso.", "4. Gratina en el horno a 200°C."]
    },
    "pollo-harissa-brocoli": {
        "ingredients": ["Pollo en cubos", "Pasta Harissa", "Brócoli en ramilletes", "Yogur griego", "Menta"],
        "steps": ["1. Marina el pollo con harissa y yogur.", "2. Hornea junto con el brócoli.", "3. Cocina hasta que el pollo esté tierno.", "4. Sirve con menta fresca."]
    },
    "pollo-limon-hierbas": {
        "ingredients": ["Pollo entero o piezas", "Limón", "Tomillo", "Romero", "Ajo"],
        "steps": ["1. Frota el pollo con las hierbas y limón.", "2. Hornea a fuego medio.", "3. Baña con sus propios jugos.", "4. Sirve con vegetales asados."]
    },
    "pollo-parmesana-fit": {
        "ingredients": ["Pechuga de pollo", "Harina de almendras", "Parmesano rallado", "Salsa de tomate casera"],
        "steps": ["1. Empaniza el pollo con almendra y parmesano.", "2. Hornea hasta que esté crujiente.", "3. Cubre con salsa de tomate y más queso.", "4. Gratina y sirve."]
    },
    "pollo-pesto-elite": {
        "ingredients": ["Pechuga de pollo", "Pesto de albahaca casero", "Piñones", "Tomates cherry"],
        "steps": ["1. Sella la pechuga a la plancha.", "2. Cubre con abundante pesto.", "3. Agrega los tomates cherry alrededor.", "4. Cocina 5 min más a fuego bajo."]
    },
    "pozole-veggie": {
        "ingredients": ["Setas deshebradas", "Maíz pozolero", "Chile guajillo", "Rábanos", "Orégano"],
        "steps": ["1. Cuece el maíz con ajo y cebolla.", "2. Agrega la salsa de chiles rojos.", "3. Incorpora las setas y hierve 20 min.", "4. Sirve con los acompañamientos tradicionales."]
    },
    "rollitos-jamon": {
        "ingredients": ["Jamón de pavo", "Queso panela", "Espárragos", "Aderezo ligero"],
        "steps": ["1. Envuelve el queso y un espárrago con el jamón.", "2. Sella ligeramente en la sartén.", "3. Sirve como snack o cena ligera.", "4. Acompaña con dip de yogur."]
    },
    "salmon-emerald": {
        "ingredients": ["Salmón fresco", "Espinacas", "Crema de coco", "Eneldo"],
        "steps": ["1. Cocina el salmón al grill.", "2. Haz una salsa cremosa con espinacas y coco.", "3. Baña el salmón con la salsa verde.", "4. Decora con eneldo fresco."]
    },
    "salmon-esparragos-prime": {
        "ingredients": ["Salmón", "Espárragos", "Mantequilla de ajo", "Limón"],
        "steps": ["1. Coloca salmón y espárragos en una charola.", "2. Baña con mantequilla de ajo y limón.", "3. Hornea 12 min a 200°C.", "4. Sirve caliente."]
    },
    "salmon-teriyaki-bowl": {
        "ingredients": ["Salmón en lajas", "Salsa teriyaki sin azúcar", "Brócoli", "Zanahoria", "Arroz de coliflor"],
        "steps": ["1. Glasea el salmón con teriyaki.", "2. Saltea los vegetales vivaces.", "3. Monta sobre el arroz de coliflor.", "4. Decora con semillas de sésamo."]
    },
    "salteado-tofu-quantum": {
        "ingredients": ["Tofu extra firme", "Brócoli", "Pimiento", "Salsa de soja", "Jengibre"],
        "steps": ["1. Presiona el tofu para quitar agua y corta en cubos.", "2. Saltea hasta que dore.", "3. Agrega vegetales, soja y jengibre.", "4. Cocina a fuego alto 3 min."]
    },
    "sandwich-pepino": {
        "ingredients": ["Pepino en láminas gruesas", "Queso crema", "Eneldo", "Salmón ahumado"],
        "steps": ["1. Usa el pepino como pan.", "2. Unta queso crema con eneldo.", "3. Agrega el salmón ahumado.", "4. Cierra con otra lámina de pepino."]
    },
    "sopa-lentejas": {
        "ingredients": ["Lentejas", "Tocino de pavo", "Plátano macho (mínimo)", "Cilantro"],
        "steps": ["1. Cuece las lentejas con ajo y cebolla.", "2. Agrega el tocino dorado.", "3. Incorpora el resto de ingredientes.", "4. Sirve espesa y caliente."]
    },
    "sopa-letras-integral": {
        "ingredients": ["Pasta de letras integral", "Tomate fresco", "Caldo de pollo", "Espinaca picada"],
        "steps": ["1. Fríe la pasta ligeramente.", "2. Agrega el puré de tomate y caldo.", "3. Cocina hasta que la pasta esté suave.", "4. Añade espinaca al final."]
    },
    "sopa-tomate-albahaca": {
        "ingredients": ["Tomates rostizados", "Albahaca fresca", "Ajo", "Caldo vegetariano"],
        "steps": ["1. Licúa los tomates rostizados con albahaca y ajo.", "2. Calienta con el caldo.", "3. Logra una textura cremosa.", "4. Sirve con un hilo de aceite de oliva."]
    },
    "ternera-vino-tinto": {
        "ingredients": ["Ternera en cubos", "Vino tinto", "Cebolla perla", "Zanahoria"],
        "steps": ["1. Sella la ternera.", "2. Agrega vegetales y vino.", "3. Cocina a fuego lento por 1 hora.", "4. Reduce la salsa hasta que espese."]
    },
    "tilapia-costra-coco": {
        "ingredients": ["Tilapia", "Coco rallado sin azúcar", "Huevo", "Pimentón"],
        "steps": ["1. Pasa el pescado por huevo y coco.", "2. Hornea hasta que el coco esté dorado.", "3. Sirve con ensalada de mango y pepino.", "4. Disfruta el toque tropical."]
    },
    "tinga-healthy": {
        "ingredients": ["Pechuga de pollo deshebrada", "Cebolla", "Chile chipotle", "Tomate"],
        "steps": ["1. Sofríe mucha cebolla fileteada.", "2. Agrega el tomate y chipotle licuados.", "3. Incorpora el pollo.", "4. Deja sazonar hasta que seque un poco."]
    },
    "tostadas-pollo-biohacker": {
        "ingredients": ["Tostadas de maíz horneadas", "Pollo", "Guacamole", "Germinados"],
        "steps": ["1. Unta guacamole en la tostada.", "2. Pon el pollo bien sazonado.", "3. Corona con germinados frescos.", "4. Sirve con salsa picante al gusto."]
    },
    "tostadas-salpicon": {
        "ingredients": ["Carne de res deshebrada", "Cebolla morada", "Tomate", "Vinagre", "Orégano"],
        "steps": ["1. Mezcla todos los ingredientes en frío.", "2. Deja marinar 1 hora.", "3. Sirve sobre tostadas horneadas.", "4. Agrega aguacate."]
    },
    "tuna_melt": {
        "ingredients": ["Atún", "Apio", "Queso cheddar ligero", "Pan integral o de semillas"],
        "steps": ["1. Mezcla atún con apio picado.", "2. Pon sobre el pan.", "3. Cubre con queso y gratina.", "4. Sirve abierto y caliente."]
    },
    "wings-healthy": {
        "ingredients": ["Alitas de pollo", "Salsa búfalo casera", "Ajo en polvo", "Sal y pimienta"],
        "steps": ["1. Sazona las alitas y hornea o usa Air Fryer.", "2. Cocina hasta que estén extra crujientes.", "3. Baña con la salsa búfalo.", "4. Sirve con palitos de apio."]
    },
    "wrap-atun-col": {
        "ingredients": ["Hojas de col como tortilla", "Ensalada de atún", "Zanahoria rallada", "Aguacate"],
        "steps": ["1. Usa la hoja de col blanqueada.", "2. Rellena con atún y vegetales.", "3. Enrolla apretado.", "4. Corta a la mitad y sirve."]
    },
    "zoodles-pesto-auyama": {
        "ingredients": ["Calabacín en espiral", "Pesto de semillas de calabaza (auyama)", "Queso feta", "Tomates deshidratados"],
        "steps": ["1. Haz el pesto licuando semillas de calabaza, aceite y ajo.", "2. Saltea los zoodles ligeramente.", "3. Mezcla con el pesto y añade el queso feta.", "4. Decora con tomates deshidratados."]
    },
    "bagels-linaza": {
        "ingredients": ["Harina de linaza molida", "Claras de huevo", "Polvo de hornear", "Semillas de sésamo"],
        "steps": ["1. Mezcla linaza, polvo de hornear y claras.", "2. Forma círculos con un hueco central en una charola.", "3. Esparce sésamo encima.", "4. Hornea 20 min a 180°C."]
    },
    "bowl-chia-maestro": {
        "ingredients": ["Semillas de chia", "Leche de coco", "Extracto de vainilla", "Arándanos frescos"],
        "steps": ["1. Mezcla chia, leche y vainilla en un frasco.", "2. Deja reposar en el refrigerador toda la noche.", "3. Revuelve bien para romper los grumos.", "4. Sirve con arándanos por encima."]
    },
    "bowl-yogur-coco-hemp": {
        "ingredients": ["Yogur de coco sin azúcar", "Semillas de cáñamo (hemp)", "Nueces picadas", "Canela"],
        "steps": ["1. Coloca el yogur en un bowl.", "2. Esparce las semillas de hemp y nueces.", "3. Espolvorea canela al gusto.", "4. Disfruta de un desayuno rico en grasas saludables."]
    },
    "frittata-verduras": {
        "ingredients": ["Huevos orgánicos", "Brócoli", "Pimiento", "Queso de cabra", "Cebollín"],
        "steps": ["1. Bate los huevos con sal y cebollín.", "2. Saltea vegetales en una sartén apta para horno.", "3. Vierte los huevos sobre los vegetales.", "4. Hornea hasta que dore ligeramente."]
    },
    "huevos-benedictine-portobello": {
        "ingredients": ["2 Hongos Portobello grandes", "2 Huevos pochados", "Salsa holandesa fit", "Espinacas"],
        "steps": ["1. Rostiza los portobellos para usarlos como base.", "2. Coloca espinacas salteadas encima.", "3. Pon el huevo pochado en el centro.", "4. Baña con salsa holandesa ligera."]
    },
    "huevos-cocotte-esparragos": {
        "ingredients": ["2 Huevos", "Crema ligera", "Espárragos picados", "Parmesano"],
        "steps": ["1. En un ramekín, pon crema y espárragos.", "2. Casca los huevos encima.", "3. Esparce parmesano.", "4. Hornea a baño María hasta que la clara cuaje."]
    },
    "huevos-revueltos-trufa": {
        "ingredients": ["3 Huevos", "Aceite de trufa", "Cebollín fresco", "Sal del Himalaya"],
        "steps": ["1. Bate los huevos suavemente.", "2. Cocina a fuego muy bajo para una textura cremosa.", "3. Justo antes de terminar, añade gotas de aceite de trufa.", "4. Esparce cebollín y sirve de inmediato."]
    },
    "muffins-huevo-elite": {
        "ingredients": ["Huevos", "Tocino de pavo", "Espinacas", "Champiñones"],
        "steps": ["1. Engrasa un molde para muffins.", "2. Pon vegetales picados y tocino en cada espacio.", "3. Vierte huevo batido hasta llenar 3/4 partes.", "4. Hornea 15 min a 180°C."]
    },
    "omelette-biobalance": {
        "ingredients": ["2 Huevos + 1 clara", "Aguacate", "Hojas de arúgula", "Semillas de girasol"],
        "steps": ["1. Haz el omelette tradicional delgado.", "2. Rellena con rebanadas de aguacate.", "3. Agrega las semillas para el toque crujiente.", "4. Sirve con ensalada de arúgula lateral."]
    },
    "overnight-oats-nuez": {
        "ingredients": ["Avena integral", "Leche de almendra", "Nueces pecanas", "Semillas de linaza"],
        "steps": ["1. Mezcla todos los ingredientes en un tarro.", "2. Agita bien.", "3. Deja hidratar toda la noche en el frío.", "4. Mezcla antes de comer."]
    },
    "pancakes-almendra": {
        "ingredients": ["Harina de almendra", "Huevo", "Leche de coco", "Polvo de hornear"],
        "steps": ["1. Mezcla los ingredientes hasta tener una masa homogénea.", "2. Vierte en sartén caliente formando círculos.", "3. Voltea cuando veas burbujas.", "4. Sirve con mantequilla ghee."]
    },
    "pancakes-proteina-frambuesa": {
        "ingredients": ["Proteína en polvo vainilla", "Claras de huevo", "Frambuesas maceradas", "Avena molida"],
        "steps": ["1. Bate proteína, claras y avena.", "2. Cocina los pancakes.", "3. Tritura las frambuesas para hacer un jarabe natural.", "4. Baña los pancakes con el jarabe."]
    },
    "porridge-chia-canela": {
        "ingredients": ["Leche de almendra", "Chia", "Canela en rama", "Eritritol (opcional)"],
        "steps": ["1. Calienta la leche con la canela.", "2. Agrega la chia y cocina sin dejar de mover.", "3. Cuando espese, retira del fuego.", "4. Sirve tibio con canela en polvo."]
    },
    "shakshuka-mar-pulpo": {
        "ingredients": ["Pulpo cocido", "Salsa de tomate especiada", "Huevos", "Pimentón de la Vera"],
        "steps": ["1. Calienta la salsa de tomate en una sartén ancha.", "2. Agrega trozos de pulpo.", "3. Casca los huevos encima de la salsa.", "4. Tapa hasta que los huevos estén listos."]
    },
    "shakshuka-verde": {
        "ingredients": ["Salsa de tomatillo verde", "Huevos", "Queso feta", "Cilantro"],
        "steps": ["1. Calienta la salsa verde.", "2. Pon los huevos a cocinar sobre la salsa.", "3. Esparce queso feta y cilantro.", "4. Sirve con pan de semillas tostado."]
    },
    "tortilla-espinacas-cabra": {
        "ingredients": ["Huevos", "Espinacas", "Queso de cabra", "Nueces"],
        "steps": ["1. Saltea las espinacas.", "2. Mezcla con los huevos y haz la tortilla.", "3. Antes de doblar, pon trozos de queso de cabra.", "4. Sirve caliente."]
    },
    "tostadas-aguacate-elite": {
        "ingredients": ["Pan de masa madre o keto", "Aguacate maduro", "Huevo pochado", "Chiles secos"],
        "steps": ["1. Tuesta el pan.", "2. Machaca el aguacate con sal y limón.", "3. Pon el huevo pochado encima.", "4. Esparce chiles secos y aceite de oliva."]
    },
    "tostadas-keto-salmon": {
        "ingredients": ["Base de pan de linaza", "Salmón ahumado", "Crema agria", "Alcaparras"],
        "steps": ["1. Tuesta la base de pan.", "2. Unta crema agria.", "3. Coloca el salmón ahumado.", "4. Decora con alcaparras y eneldo."]
    },
    "waffles-calabaza": {
        "ingredients": ["Puré de calabaza", "Huevo", "Especias de calabaza (pie spice)", "Harina de coco"],
        "steps": ["1. Mezcla puré, huevo y harina.", "2. Pon en la wafflera caliente.", "3. Cocina hasta que esté firme.", "4. Sirve con yogur griego."]
    },
    "chai-latte": {
        "ingredients": ["Té negro", "Especias (clavo, cardamomo, anís)", "Leche de almendra", "Stevia"],
        "steps": ["1. Haz una infusión concentrada de té y especias.", "2. Calienta y espuma la leche.", "3. Mezcla el té con la leche espumosa.", "4. Espolvorea canela."]
    },
    "elixir-canela-vinagre": {
        "ingredients": ["Agua tibia", "Vinagre de manzana orgánico", "Canela en polvo", "Limón"],
        "steps": ["1. Mezcla agua tibia con el vinagre.", "2. Agrega el limón y la canela.", "3. Bebe en ayunas para equilibrio metabólico.", "4. Revuelve bien antes de cada trago."]
    },
    "elixir-curcuma": {
        "ingredients": ["Leche de coco", "Cúrcuma en polvo", "Pimienta negra", "Miel de agave (mínima)"],
        "steps": ["1. Calienta la leche sin hervir.", "2. Mezcla con cúrcuma y una pizca de pimienta.", "3. Endulza ligeramente si lo deseas.", "4. Bebe tibio antes de dormir."]
    },
    "infusion-jengibre-lemongrass": {
        "ingredients": ["Jengibre fresco", "Lemongrass seco", "Agua", "Limón"],
        "steps": ["1. Hierve el jengibre y lemongrass por 5 min.", "2. Deja reposar otros 5 min.", "3. Cuela y agrega jugo de limón.", "4. Disfruta caliente o con hielo."]
    },
    "jamaica-canela-metabolic": {
        "ingredients": ["Flor de jamaica", "Canela en rama", "Agua", "Stevia"],
        "steps": ["1. Hierve jamaica y canela en un litro de agua.", "2. Infusiona por 10 min.", "3. Cuela y endulza al gusto.", "4. Bebe durante el día para hidratar."]
    },
    "jugo-verde-metabolico": {
        "ingredients": ["Espincas", "Pepino", "Apio", "Limón", "Jengibre"],
        "steps": ["1. Pasa todos los vegetales por el extractor.", "2. Agrega el jugo de limón al final.", "3. Bebe de inmediato para aprovechar enzimas.", "4. No cueles para mantener la fibra."]
    },
    "limonada-lavanda": {
        "ingredients": ["Agua mineral", "Jugo de limón", "Lavanda seca grado grado alimenticio", "Stevia"],
        "steps": ["1. Haz un 'té' de lavanda concentrado y deja enfriar.", "2. Mezcla con el limón y agua mineral.", "3. Endulza al gusto.", "4. Sirve con hielo y una rama de lavanda."]
    },
    "matcha-latte-almendra": {
        "ingredients": ["Matcha ceremonial", "Agua caliente", "Leche de almendra", "Vainilla"],
        "steps": ["1. Disuelve el matcha en agua caliente batiendo bien.", "2. Calienta y espuma la leche de almendra.", "3. Vierte la leche sobre el matcha.", "4. Agrega un toque de vainilla."]
    },
    "matcha-master-focus": {
        "ingredients": ["Matcha", "Aceite MCT", "Leche de coco", "L-teanina (opcional)"],
        "steps": ["1. Bate el matcha con agua.", "2. Agrega el aceite MCT y emulsiona con batidor.", "3. Añade la leche de coco tibia.", "4. Disfruta para enfoque mental profundo."]
    },
    "te-jengibre-limon": {
        "ingredients": ["Raíz de jengibre", "Agua", "Limón amarillo", "Pizca de cayena"],
        "steps": ["1. Hierve el jengibre rebanado.", "2. Deja reposar y agrega limón.", "3. Pon la pizca de cayena para estimular el metabolismo.", "4. Bebe tibio."]
    },
    "bagels-almendra-low-carb": {
        "ingredients": ["Harina de almendra", "Queso mozzarella rallado", "Queso crema", "Huevo", "Polvo de hornear"],
        "steps": ["1. Derrite la mozzarella con el queso crema en el microondas.", "2. Mezcla con el huevo y la harina de almendra.", "3. Forma los bagels con la masa elástica.", "4. Hornea a 200°C por 15 min hasta que doren."]
    },
    "bagels-sesame": {
        "ingredients": ["Harina de avena", "Yogur griego", "Polvo de hornear", "Semillas de sésamo blanco y negro"],
        "steps": ["1. Mezcla yogur y harina hasta formar una masa.", "2. Corta en piezas y forma los bagels.", "3. Barniza con clara de huevo y cubre con sésamo.", "4. Hornea a 190°C por 20 min."]
    },
    "banana-bread": {
        "ingredients": ["Plátanos muy maduros", "Harina de almendra", "Nueces pecanas", "Bicarbonato", "Canela"],
        "steps": ["1. Machaca los plátanos hasta hacerlos puré.", "2. Incorpora los ingredientes secos lentamente.", "3. Vierte en un molde para panqué.", "4. Hornea a 175°C durante 45-50 min."]
    },
    "focaccia-romero-keto": {
        "ingredients": ["Harina de coco", "Psyllium husk", "Agua caliente", "Aceite de oliva", "Romero fresco", "Sal gruesa"],
        "steps": ["1. Mezcla los secos y agrega el agua caliente para activar el psyllium.", "2. Deja reposar la masa 10 min.", "3. Extiende en una charola y haz huecos con los dedos.", "4. Agrega aceite, romero y sal; hornea 25 min."]
    },
    "grissini-sesamo": {
        "ingredients": ["Harina de garbanzo", "Agua", "Aceite de oliva", "Semillas de sésamo"],
        "steps": ["1. Forma una masa firme con la harina y aceite.", "2. Estira en tiras muy delgadas.", "3. Enrolla sobre sésamo.", "4. Hornea a fuego bajo hasta que estén crujientes."]
    },
    "muffins-arandanos-limon": {
        "ingredients": ["Harina de avena", "Arándanos azules frescos", "Jugo de limón", "Eritritol", "Huevo"],
        "steps": ["1. Mezcla húmedos y secos por separado.", "2. Une suavemente para no romper los arándanos.", "3. Reparte en moldes de muffins.", "4. Hornea 20 min a 180°C."]
    },
    "muffins-platano-chia": {
        "ingredients": ["Plátano", "Semillas de chia", "Harina de coco", "Huevo", "Leche de almendra"],
        "steps": ["1. Hidrata la chia en la leche.", "2. Mezcla con el plátano machacado y el resto de ingredientes.", "3. Vierte en moldes.", "4. Hornea hasta que al insertar un palillo salga limpio."]
    },
    "pan-ajo-mozzarella": {
        "ingredients": ["Pan de semillas", "Ajo rostizado", "Mantequilla ghee", "Mozzarella fresca", "Perejil"],
        "steps": ["1. Haz cortes en el pan sin llegar al fondo.", "2. Rellena con la mezcla de mantequilla de ajo.", "3. Pon láminas de mozzarella en los cortes.", "4. Hornea 10 min para fundir y dorar."]
    },
    "pan-burger-sesamo": {
        "ingredients": ["Harina integral", "Yogur griego", "Huevo", "Semillas de sésamo"],
        "steps": ["1. Forma bollos redondos con la masa de yogur.", "2. Barniza con huevo.", "3. Cubre generosamente con sésamo.", "4. Hornea hasta que suenen huecos por abajo."]
    },
    "pan-caja-integral": {
        "ingredients": ["Harina de trigo integral", "Levadura seca", "Agua tibia", "Pizca de miel de abeja", "Aceite"],
        "steps": ["1. Activa la levadura con agua y miel.", "2. Amasa con la harina e hidrata bien.", "3. Deja leudar el doble de su tamaño.", "4. Hornea en molde de caja por 35 min."]
    },
    "pan-casero-aguacate": {
        "ingredients": ["Harina de almendra", "Aguacate maduro (como grasa)", "Huevos", "Linaza"],
        "steps": ["1. Procesa el aguacate con los huevos hasta que esté suave.", "2. Incorpora la harina de almendra y linaza.", "3. Vierte en molde.", "4. Hornea a fuego medio hasta que dore."]
    },
    "pan-cebolla-hierbas": {
        "ingredients": ["Masa base de harina de coco", "Cebolla caramelizada", "Tomillo", "Orégano"],
        "steps": ["1. Incorpora la cebolla caramelizada a la masa base.", "2. Agrega las hierbas secas.", "3. Forma una hogaza pequeña.", "4. Hornea hasta que la corteza esté firme."]
    },
    "pan-elote-keto": {
        "ingredients": ["Harina de almendra", "Extracto de elote (sin azúcar)", "Huevo", "Crema agria", "Estevia"],
        "steps": ["1. Bate los huevos con la crema y el extracto.", "2. Agrega la harina y estevia.", "3. Hornea en molde rectangular.", "4. Disfruta el sabor tradicional sin los carbohidratos."]
    },
    "pan-molde-almendra": {
        "ingredients": ["3 Tazas de harina de almendra", "5 Huevos", "Aceite de coco", "Sal"],
        "steps": ["1. Monta las claras a punto de nieve.", "2. Mezcla las yemas con la harina.", "3. Incorpora las claras suavemente.", "4. Hornea 40 min para un pan esponjoso."]
    },
    "pan-semillas-ancestral": {
        "ingredients": ["Pipas de girasol", "Pepitas de calabaza", "Chia", "Linaza", "Psyllium", "Agua"],
        "steps": ["1. Mezcla todas las semillas con el psyllium.", "2. Agrega agua y deja que las semillas absorban el líquido (2 h).", "3. Presiona la mezcla en un molde.", "4. Hornea 1 h a 180°C para un pan hiper-nutritivo."]
    },
    "pan-tumaca-aguacate": {
        "ingredients": ["Rebanada de pan integral", "Tomate maduro rallado", "Diente de ajo", "Aguacate", "Aceite de oliva"],
        "steps": ["1. Tuesta el pan y frota el ajo caliente.", "2. Esparce el tomate rallado.", "3. Pon láminas de aguacate encima.", "4. Termina con sal de grano y aceite de oliva."]
    },
    "waffles-protein": {
        "ingredients": ["Proteína de suero (vainilla)", "Clara de huevo", "Canela", "Polvo de hornear"],
        "steps": ["1. Mezcla hasta que no haya grumos.", "2. Pon en la wafflera bien caliente.", "3. Cocina hasta que dejen de vaporizar.", "4. Sirve con frutos rojos frescos."]
    },
    "brownies-batata": {
        "ingredients": ["Batata (camote) cocida y machacada", "Cacao en polvo puro", "Mantequilla de almendra", "Chispas de chocolate 85%"],
        "steps": ["1. Mezcla el puré de batata con el cacao y la mantequilla.", "2. Agrega las chispas de chocolate.", "3. Hornea 25 min a 180°C.", "4. Deja enfriar totalmente para que tomen consistencia."]
    },
    "brownies-healthy": {
        "ingredients": ["Calabacín rallado (secreto para humedad)", "Harina de avena", "Cacao", "Huevo", "Nueces"],
        "steps": ["1. Exprime el calabacín rallado.", "2. Mezcla con el resto de ingredientes.", "3. Vierte en molde cuadrado.", "4. Hornea hasta que huela a gloria chocolateada."]
    },
    "cookies-avena-chocolate": {
        "ingredients": ["Avena en hojuelas", "Plátano", "Chispas de chocolate sin azúcar", "Vainilla"],
        "steps": ["1. Machaca el plátano y mezcla con avena.", "2. Agrega las chispas.", "3. Forma galletas en una charola.", "4. Hornea 12-15 min."]
    },
    "cookies-choco-keto": {
        "ingredients": ["Harina de almendra", "Eritritol", "Mantequilla derretida", "Huevo", "Extracto de chocolate"],
        "steps": ["1. Une los ingredientes secos y luego los húmedos.", "2. Forma bolitas y aplana.", "3. Hornea a 180°C.", "4. Deja enfriar en la rejilla para que doren."]
    },
    "flan-coco-stevia": {
        "ingredients": ["Leche de coco de lata", "Huevos", "Vainilla", "Stevia", "Caramelo de eritritol"],
        "steps": ["1. Haz un caramelo con eritritol en el fondo del molde.", "2. Licúa el resto de ingredientes.", "3. Vierte en el molde y hornea a baño María.", "4. Refrigera 4 horas antes de desmoldar."]
    },
    "galletas-coco-limon": {
        "ingredients": ["Coco rallado", "Claras de huevo", "Ralladura de limón", "Pizca de sal"],
        "steps": ["1. Bate las claras con el coco y limón.", "2. Forma pequeños montículos.", "3. Hornea hasta que las puntas del coco doren.", "4. Deja enfriar para que endurezcan."]
    },
    "gelatina-frutos-rojos": {
        "ingredients": ["Grenetina natural", "Jugo de frutos rojos natural", "Fresas y frambuesas enteras", "Stevia"],
        "steps": ["1. Hidrata la grenetina en agua fría.", "2. Calienta el jugo y disuelve la grenetina.", "3. Coloca las frutas en el molde.", "4. Vierte la mezcla y cuaja en el frío."]
    },
    "gelatina-moka": {
        "ingredients": ["Café cargado", "Cacao en polvo", "Leche de almendra", "Grenetina", "Vainilla"],
        "steps": ["1. Mezcla café, cacao y leche calientes.", "2. Agrega la grenetina hidratada.", "3. Vierte en moldes individuales.", "4. Sirve con una nube de yogur griego."]
    },
    "helado-platano-tahini": {
        "ingredients": ["Plátanos congelados", "Tahini (pasta de sésamo)", "Vainilla", "Pizca de sal"],
        "steps": ["1. Procesa los plátanos congelados hasta que estén cremosos.", "2. Agrega el tahini y procesa un poco más.", "3. Sirve de inmediato para una textura 'soft serve'.", "4. Esparce sésamo tostado."]
    },
    "mousse-choco-aguacate": {
        "ingredients": ["Aguacate maduro", "Cacao en polvo", "Miel de agave", "Vainilla", "Leche de coco"],
        "steps": ["1. Procesa todos los ingredientes hasta que no haya rastro de verde.", "2. Logra una crema brillante y oscura.", "3. Refrigera por 1 hora.", "4. Sirve en copas decorado con fresas."]
    },
    "peras-al-vino-fit": {
        "ingredients": ["Peras peladas", "Vino tinto", "Canela", "Clavo", "Anís estrella", "Eritritol"],
        "steps": ["1. Pon a hervir el vino con las especias.", "2. Agrega las peras y cocina a fuego lento hasta que se tiñan de rojo.", "3. Retira las peras y reduce el vino hasta que sea un jarabe.", "4. Baña las peras con el jarabe de vino."]
    },
    "trufas-almendra-zen": {
        "ingredients": ["Mantequilla de almendra", "Avena molida", "Coco rallado", "Dátiles (para endulzar)"],
        "steps": ["1. Procesa dátiles y mantequilla.", "2. Agrega la avena y forma bolitas.", "3. Revuelca en coco rallado.", "4. Refrigera antes de consumir."]
    },
    "trufas-coco": {
        "ingredients": ["Coco rallado", "Aceite de coco", "Leche de coco en polvo", "Stevia"],
        "steps": ["1. Mezcla coco rallado con aceite y leche de coco.", "2. Forma bolas pequeñas compactas.", "3. Refrigera hasta que endurezcan.", "4. Opción de cubrir con chocolate amargo."]
    }
}

def restore_gourmet():
    with open('gourmet_affected_files.txt', 'r', encoding='utf-8') as f:
        affected_files = f.readlines()

    for file_path in affected_files:
        file_path = file_path.strip()
        if not os.path.exists(file_path):
            continue

        # Extraer el slug del archivo
        slug = os.path.basename(os.path.dirname(file_path))
        
        if slug in RECIPE_DATABASE:
            print(f"Restaurando {slug}...")
            recipe_data = RECIPE_DATABASE[slug]
            
            with open(file_path, 'r', encoding='utf-8') as rf:
                content = rf.read()
            
            # Reemplazar ingredientes
            ingredients_str = f'ingredients={{{str(recipe_data["ingredients"])}}}'
            content = re.sub(r'ingredients=\{.*?\}', ingredients_str, content, flags=re.DOTALL)
            
            # Reemplazar pasos
            steps_str = f'steps={{{str(recipe_data["steps"])}}}'
            content = re.sub(r'steps=\{.*?\}', steps_str, content, flags=re.DOTALL)
            
            with open(file_path, 'w', encoding='utf-8') as wf:
                wf.write(content)

if __name__ == "__main__":
    restore_gourmet()
