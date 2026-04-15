import os
import re

# Base de datos de contenido Master Chef (Versión Final Amigable y Consolidada)
MASTER_CHEF_DATABASE = {
    "tostadas-keto-salmon": {
        "ingredients": ["2 Rebanadas de pan de linaza keto", "120g Salmón ahumado", "3 Cucharadas de crema agria", "Alcaparras y eneldo"],
        "steps": [
            "1. Tostar el pan: Pon un sartén a fuego medio y tuesta el pan unos 3 minutos por lado hasta que esté bien doradito y duro. Esto evita que se aguade al ponerle la crema.",
            "2. Preparar la crema: Mezcla la crema agria con limón y pimienta negra. Unta una capa generosa por toda la tostada.",
            "3. Acomodar el salmón: Pon el salmón haciendo onditas arriba de la crema para que se vea mejor y sepa más rico.",
            "4. Los toques finales: Reparte las alcaparras y el eneldo picado uniformemente.",
            "5. El brillo final: Ponle un chorrito de aceite de oliva arriba para que brille y sepa a restaurante."
        ],
        "chefSecrets": ["Saca el salmón del refri 5 minutos antes.", "Seca bien las alcaparras antes de ponerlas."],
        "variations": ["Ponle aguacate abajo de la crema.", "Usa trucha ahumada si no tienes salmón."]
    },
    "cerdo-curry-verde": {
        "ingredients": ["500g Lomo de cerdo", "3 Cucharadas de curry verde", "1 Lata de leche de coco", "Brócoli"],
        "steps": [
            "1. Dorar el cerdo: Sella la carne en un sartén muy caliente hasta que esté doradita por fuera.",
            "2. Calentar la pasta: Cocina el curry un minuto en el mismo sartén para que suelte su aroma.",
            "3. Hacer la salsa: Echa la leche de coco y revuelve bien hasta que se vea cremosa.",
            "4. Cocer las verduras: Echa el brócoli y deja que se cocine 5 minutos sin que se aguade.",
            "5. Finalizar: Regresa el cerdo al sartén, calienta un minuto y sirve en plato hondo."
        ],
        "chefSecrets": ["Usa leche de coco de lata, no de cartón.", "No dejes que hierva muy fuerte o se corta."],
        "variations": ["Hazlo con pollo o incluso con tofu firme.", "Usa calabacitas en lugar de brócoli."]
    },
    "ensalada-atun-yogur": {
        "ingredients": ["2 Latas de atún en agua", "3 Cucharadas de yogur griego", "Apio y cebolla picaditos", "Mostaza"],
        "steps": [
            "1. Secar muy bien el atún: Escurre toda el agua de las latas para que la ensalada no quede caldosa.",
            "2. Picar los vegetales: Corta el apio y la cebolla en cuadritos muy chiquitos para que den frescura en cada bocado.",
            "3. La crema saludable: Mezcla el yogur griego con una cucharadita de mostaza, sal y pimienta. ¡Mucho mejor que la mayonesa!",
            "4. Mezclar todo: Revuelve el atún con los vegetales y la crema hasta que esté bien integrado.",
            "5. Servir fresco: Ponlo sobre hojas de lechuga orejona o rellena un aguacate a la mitad."
        ],
        "chefSecrets": ["Ponle un pequeño chorrito de limón justo antes de servir.", "Si quieres que rinda más, agrégale un par de huevos cocidos picados."],
        "variations": ["Agrégale chícharos cocidos.", "Usa pollo deshebrado en lugar de atún."]
    },
    "chilaquiles-verdes-light": {
       "ingredients": ["Tortillas de nopal horneadas", "5 Tomatillos verdes", "1 Chile serrano", "Pechuga de pollo deshebrada", "Queso panela"],
       "steps": [
           "1. Hacer la salsa: Cuece los tomatillos y el chile en agua. Licúalos con cilantro, cebolla y un diente de ajo.",
           "2. Totopos light: Corta las tortillas en triángulos y llévalas al horno o freidora de aire hasta que estén crujientes sin usar aceite.",
           "3. Calentar: Pon la salsa a hervir en una ollita y prueba si está bien de sal.",
           "4. Bañar al momento: Pon los totopos en tu plato y echa la salsa bien caliente encima. ¡No los dejes remojar mucho tiempo!",
           "5. Servir con estilo: Decora con el pollo, el queso panela desmoronado y un toque de crema de yogur griego."
       ],
       "chefSecrets": ["Tuesta un poco los tomatillos antes de cocerlos para un sabor más profundo.", "Usa cebolla morada arriba para que se vea más colorido."],
       "variations": ["Haz salsa roja con tomates normales.", "Acompáñalos con frijoles de la olla."]
    },
    "pescado-papillote": {
        "ingredients": ["1 Filete de pescado blanco", "Calabacita y zanahoria", "Aceite de oliva", "Papel para hornear"],
        "steps": [
            "1. Verduras de base: Corta las verduras en tiritas y ponlas sobre el papel.",
            "2. Sazonar pescado: Pon sal y pimienta al filete y acomódalo sobre el colchón de vegetales.",
            "3. El paquete perfecto: Dobla el papel sobre el pescado y sella las orillas muy bien para que el vapor no se escape.",
            "4. Al horno: Cocina a 200 grados por 12 minutos. El calor cocinará el pescado en sus propios jugos.",
            "5. Abrir y disfrutar: Saca del horno y abre el papel con cuidado para oler todo el aroma que se guardó."
        ],
        "chefSecrets": ["No escatimes con el sellado del papel; es lo que hace que quede jugoso.", "Ponle una ramita de perejil adentro."],
        "variations": ["Usa salmón.", "Agrégale rodajas de jitomate adentro."]
    },
    "tilapia-costra-coco": {
        "ingredients": ["2 Filetes de tilapia", "Coco rallado sin azúcar", "1 Huevo batido", "Sal y pimienta"],
        "steps": [
            "1. Secado inicial: Pasa una servilleta por el pescado para quitarle la humedad.",
            "2. Empanizado tropical: Pasa el pescado por el huevo y luego cúbrelo bien con el coco rallado.",
            "3. Al sartén: Pon un poco de aceite de coco y dora los filetes a fuego medio.",
            "4. Cuidar el dorado: El coco se quema rápido, así que voltéalo en cuanto esté de un color café clarito.",
            "5. Servir crujiente: Acompaña con una rodaja de limón para contrastar la dulzura del coco."
        ],
        "chefSecrets": ["Presiona el coco con la mano contra el pescado para que se pegue bien.", "Usa fuego bajito."],
        "variations": ["Haz lo mismo con pechuga de pollo.", "Usa nuez picada en lugar de coco."]
    },
    "salmon-emerald": {
        "ingredients": ["1 Lomo de salmón", "Espinacas frescas", "Aceite de oliva", "Limón"],
        "steps": [
            "1. Puré de espinacas: Pasa las espinacas por agua caliente un segundo y licúalas con aceite hasta que sea una crema verde.",
            "2. Sellar la piel: Pon el salmón en un sartén con aceite caliente por el lado de la piel por 4 minutos.",
            "3. Voltear: Cocina del otro lado un par de minutos más.",
            "4. Emplatar: Pon la crema de espinaca en el plato y el salmón encima.",
            "5. Toque final: Ponle sal de grano arriba y un chorrito de limón."
        ],
        "chefSecrets": ["El agua helada después de la caliente mantiene el verde de la espinaca.", "No lo cocines demasiado o se seca."],
        "variations": ["Usa cilantro.", "Sirve con espárragos asados."]
    },
    "crema-calabacita": {
        "ingredients": ["3 Calabacitas", "Cebolla", "Caldo de verduras", "Queso panela"],
        "steps": [
            "1. Cocer vegetales: Hierve las calabacitas con la cebolla en muy poca agua.",
            "2. Licuar: Pasa todo a la licuadora con el caldo caliente hasta que esté suave.",
            "3. Hervir: Regresa a la olla y deja que hierva 5 minutos para que se mezclen los sabores.",
            "4. Sazonar: Ponle sal, pimienta y un toque de ajo en polvo.",
            "5. Servir: Decora con trocitos de queso panela y una hoja de cilantro."
        ],
        "chefSecrets": ["No la cueles para que tenga toda la fibra.", "Si la quieres más cremosa, echa un trocito de aguacate al licuar."],
        "variations": ["Usa brócoli.", "Ponle un poco de chile poblano asado."]
    },
    "hamburguesa-pavo-nube": {
        "ingredients": ["Pollo o pavo molido", "Lechuga orejona", "Tomate y cebolla", "Aguacate"],
        "steps": [
            "1. Preparar carne: Haz las hamburguesas con sal, pimienta y mostaza. Dóralas en el sartén.",
            "2. El pan de lechuga: Lava y seca muy bien las hojas de lechuga más grandes.",
            "3. Armar: Pon una hoja de lechuga abajo, la carne caliente encima y luego el tomate y el aguacate.",
            "4. Cerrar: Pon otra hoja de lechuga arriba y presiona un poco para que no se desarme.",
            "5. Disfrutar: Cómetela con las manos, es súper fresca y ligera."
        ],
        "chefSecrets": ["Ponerle un poco de cebolla picadita a la carne molida le da más sabor.", "Usa lechuga bien fría."],
        "variations": ["Úsala con champiñones.", "Agrega un toque de salsa picante."]
    },
    "licuado-verde-control": {
        "ingredients": ["Espinacas", "Pepino", "Apio", "Manzana verde", "Limón", "Agua"],
        "steps": [
            "1. Lavar todo: Limpia bien tus vegetales y corta la manzana y el pepino en trozos.",
            "2. Orden en licuadora: Pon el agua primero, luego la fruta y al final las hojas de espinaca.",
            "3. Máxima potencia: Licúa por un minuto completo para que no sientas pedacitos de hoja.",
            "4. Ajustar: Si lo quieres más líquido, ponle más agua o hielos.",
            "5. Beber frío: Tómalo en cuanto lo hagas para que no pierda sus propiedades."
        ],
        "chefSecrets": ["Si congelas la manzana, el licuado queda con textura de frappé.", "Agrégale una cucharada de chía."],
        "variations": ["Usa piña en lugar de manzana.", "Ponle jengibre."]
    },
    "brownies-batata": {
        "ingredients": ["2 Camotes (batatas) cocidos", "Cacao amargo", "Harina de almendra", "Dátiles o miel"],
        "steps": [
            "1. Puré suave: Machaca los camotes hasta que sean una crema sin grumos.",
            "2. Mezclar secos: Echa el cacao y la harina al puré y revuelve bien.",
            "3. Endulzar: Pon el endulzante que prefieras y mezcla todo de nuevo.",
            "4. Hornear: Ponlo en un molde y hornea a 180 grados por 25 minutos.",
            "5. Enfriar: Déjalos enfriar antes de cortarlos para que no se rompan."
        ],
        "chefSecrets": ["El camote naranja es el mejor para que queden dulces.", "Ponles nuez picada arriba."],
        "variations": ["Usa calabaza de castilla en lugar de camote.", "Agrégale chispas de chocolate."]
    },
    "cookies-avena-chocolate": {
        "ingredients": ["Avena", "2 Plátanos muy maduros", "Chispas de chocolate amargo"],
        "steps": [
            "1. Puré de plátano: Machaca los plátanos hasta que sean casi líquidos.",
            "2. Agregar avena: Mezcla con la avena hasta tener una masa espesa.",
            "3. Chocolate: Echa las chispas de chocolate y revuelve.",
            "4. Formar: Pon cucharadas en una charola y aplasta un poco.",
            "5. Horneado rápido: Hornea por 15 minutos a 180 grados hasta que estén firmes."
        ],
        "chefSecrets": ["Entre más negro esté el plátano, mejor sabrán las galletas.", "Deja que se enfríen en una rejilla."],
        "variations": ["Ponles pasas.", "Agrega un poco de coco rallado."]
    },
    "calabacitas-mexicana": {
        "ingredients": ["3 Calabacitas", "2 Jitomates", "Media cebolla", "Granos de elote", "Queso panela"],
        "steps": [
            "1. Picar todo en cuadritos: Corta las calabacitas, el jitomate y la cebolla en trozos pequeños del mismo tamaño.",
            "2. Sofreír cebolla y ajo: Pon la cebolla en el sartén hasta que esté transparente. Echa un poquito de ajo picado.",
            "3. Cocción de la calabacita: Echa la calabacita y el elote. Cocina a fuego medio unos 5 minutos con la tapa puesta para que suden.",
            "4. El toque del jitomate: Echa el jitomate picado y un poco de sal. Deja que todo suelte su jugo por otros 5 minutos.",
            "5. Finalizar con queso: Apaga el fuego y echa los cubitos de queso panela. Tapa un minuto para que el queso se suavice un poco."
        ],
        "chefSecrets": ["No cocines de más las calabacitas o se harán puré; deben estar firmes.", "Ponle una ramita de epazote fresco si tienes."],
        "variations": ["Agrégale tiritas de pollo.", "Usa queso oaxaca para que se derrita."]
    },
    "caldo-pollo": {
        "ingredients": ["2 Piezas de pollo", "Zanahoria, chayote y calabacita", "Cilantro", "Cebolla y ajo"],
        "steps": [
            "1. Hervir el pollo: Pon el pollo en una olla grande con agua, cebolla, ajo y sal. Limpia la espuma que sale arriba al empezar a hervir.",
            "2. Las verduras duras: A los 20 minutos, echa la zanahoria y el chayote picados en trozos grandes.",
            "3. Sustancia y aroma: Echa el cilantro amarrado con un hilo para que sea fácil sacarlo después.",
            "4. Verduras suaves: 10 minutos antes de apagar, echa la calabacita para que no se deshaga.",
            "5. Servir bien caliente: Sírvelo con arroz de coliflor, limón y un poco de aguacate."
        ],
        "chefSecrets": ["Si quieres un caldo bien transparente, hierve a fuego muy bajito.", "Usa pollo con hueso para que el caldo tenga mucho más colágeno y sabor."],
        "variations": ["Hazlo tipo tlalpeño agregando chipotle y garbanzos.", "Usa solo puras verduras para un caldo ligero."]
    },
    "conejo-al-ajillo": {
        "ingredients": ["Medio conejo en trozos", "Mucho ajo laminado", "Chile guajillo en tiritas", "Vino blanco", "Aceite de oliva"],
        "steps": [
            "1. Dorar los ajos: Pon el aceite y dora las láminas de ajo hasta que estén crujientes pero ¡cuidado que no se quemen! Pon el chile guajillo solo 30 segundos y saca todo del aceite.",
            "2. Sellar el conejo: En ese mismo aceite con sabor, dora bien los trozos de conejo por todos lados con sal y pimienta.",
            "3. Deglasar con vino: Echa el vino blanco y deja que hierva fuerte para que se evapore el alcohol.",
            "4. Cocción lenta: Baja el fuego y tapa la olla. Deja que el conejo se cocine en ese juguito unos 15 o 20 minutos.",
            "5. Regresar el sabor: Justo antes de servir, echa los ajos y el chile que doraste al principio por encima."
        ],
        "chefSecrets": ["El conejo es una carne muy magra, así que no te pases de tiempo de cocción o quedará seco.", "El ajo laminado debe estar bien doradito como un chip."],
        "variations": ["Puedes hacer exactamente lo mismo con pollo.", "Agrega un poco de romero fresco."]
    },
    "enchiladas-suizas-light": {
        "ingredients": ["Tortillas de nopal", "Pechuga de pollo deshebrada", "Salsa verde con yogur griego", "Queso bajo en grasa"],
        "steps": [
            "1. Hacer la salsa suiza: Licúa tu salsa verde con un par de cucharadas de yogur griego para que sea cremosa pero saludable.",
            "2. Preparar los tacos: Pasa las tortillas por un comal caliente. Rellénalas con el pollo deshebrado y enróllalas.",
            "3. Acomodar: Pon los tacos en un refractario que pueda ir al horno o al micro.",
            "4. Bañar y gratinar: Echa mucha salsa suiza encima y cubre con el queso.",
            "5. El toque de calor: Hornea o mete al micro unos minutos hasta que el queso burbujee. Sirve con cilantro fresco arriba."
        ],
        "chefSecrets": ["Sumerge las tortillas en la salsa caliente un segundo antes de rellenarlas para que no se rompan.", "Usa yogur griego sin azúcar, ¡es la clave del éxito!"],
        "variations": ["Rellénalas de champiñones si no quieres carne.", "Usa salsa roja para unas entomatadas suizas."]
    },
    "estofado-res-lento": {
        "ingredients": ["500g Carne de res para guisar", "Zanahorias y papas", "Cebolla y ajo", "Caldo de res", "Vino tinto (opcional)"],
        "steps": [
            "1. Sellar la carne: Corta la res en cubos y dóralos muy bien en una olla grande con un poquito de aceite. El color doradito es el que da el sabor rico al caldo.",
            "2. Acitronar: Saca la carne y ahí mismo pon la cebolla y el ajo picados. Raspa el fondo de la olla para aprovechar todo el sabor de la carne.",
            "3. Regresar todo: Echa la carne otra vez, pon las papas y zanahorias en trozos medianos y cubre con el caldo.",
            "4. Cocción lenta: Baja el fuego al mínimo, tapa la olla y deja que se cocine por lo menos 45 minutos. Entre más lento se cocine, más suave quedará la carne.",
            "5. El espesor: Si quieres que el caldo espese, machaca una de las papas ya cocidas dentro de la olla y revuelve."
        ],
        "chefSecrets": ["Ponle una ramita de tomillo o laurel mientras se cocina para un aroma increíble.", "El secreto de un buen estofado es la paciencia; no subas el fuego."],
        "variations": ["Agrégale champiñones.", "Usa trozos de calabaza en lugar de papa para que sea más ligero."]
    },
    "fajitas-portobello-poblano": {
        "ingredients": ["2 Champiñones portobello grandes", "1 Chile poblano", "Cebolla", "Queso panela", "Aceite de oliva"],
        "steps": [
            "1. Limpiar los hongos: Quítales el tallo a los portobellos y límpialos con un trapo húmedo. Córtalos en tiras gruesas.",
            "2. Preparar el chile: Pasa el chile poblano por la lumbre directo hasta que la piel se queme. Guárdalo en una bolsa 5 minutos, pélalo y cortalo en tiritas (rajas).",
            "3. Saltear: Pon la cebolla y los hongos en el sartén hasta que estén suaves y doraditos.",
            "4. Mezclar: Echa las rajas de poblano al sartén con los hongos y revuelve un minuto.",
            "5. Finalizar: Apaga el fuego y echa cuadritos de queso panela encima. Tapa un momento para que el calor del sartén suavice el queso."
        ],
        "chefSecrets": ["No mojes los hongos en el chorro del agua porque absorben mucho líquido y quedan aguados.", "Corta las cebollas en plumas delgaditas para que se caramelicen mejor."],
        "variations": ["Agrégale granos de elote.", "Usa salsa de soja para un toque diferente."]
    },
    "filete-res-mantequilla": {
        "ingredients": ["1 Medallón de filete de res", "1 Cubito de mantequilla", "Ajo", "Romero o tomillo", "Sal de grano"],
        "steps": [
            "1. Atemperar: Saca la carne del refri 15 minutos antes para que no esté fría por dentro.",
            "2. Sellar fuerte: Pon un sartén a fuego alto. Cuando esté bien caliente, pon el filete 3 minutos sin moverlo.",
            "3. Baño de mantequilla: Voltea el filete y baja un poco el fuego. Echa la mantequilla, el ajo aplastado y el romero.",
            "4. Bañar constantemente: Con una cuchara, ve bañando la carne con la mantequilla derretida mientras se termina de cocer. Esto le da un brillo y sabor espectacular.",
            "5. Reposar (Obligatorio): Saca la carne del sartén y déjala en un plato 5 minutos antes de cortarla. ¡Este es el secreto para que esté jugosa!"
        ],
        "chefSecrets": ["Usa sal de grano arriba justo al final para ese toque crujiente.", "La mantequilla no debe quemarse, si ves que sale humo negro, baja más el fuego."],
        "variations": ["Usa pimienta negra recién molida para un filete al poivre.", "Ponle un poco de queso gorgonzola arriba al final."]
    },
    "tacos-lechuga": {
        "ingredients": ["Hojas de lechuga francesa", "Carne molida de res o pavo", "Zanahoria rallada", "Cebollín", "Salsa picante light"],
        "steps": [
            "1. Preparar la lechuga: Lava las hojas con cuidado y sécalas muy bien. Ponlas en el refri unos minutos para que estén bien crujientes.",
            "2. Cocinar la carne: Saltea la carne con ajo y cebollín hasta que esté bien doradita y seca. No queremos que tenga mucho jugo para que no rompa la lechuga.",
            "3. Mezclar con verdura: Apaga el fuego y echa la zanahoria rallada a la carne caliente. Revuelve bien.",
            "4. Armar los tacos: Pon un par de cucharadas de carne en cada hoja de lechuga.",
            "5. El toque de salsa: Pon unas gotas de salsa picante o limón arriba y ¡listo para comer!"
        ],
        "chefSecrets": ["Usa lechuga francesa porque es más suave para enrollar sin romperse.", "Ponle unas gotitas de aceite de sésamo a la carne para un toque oriental."],
        "variations": ["Usa camarones en lugar de carne.", "Ponle trocitos de cacahuate arriba."]
    },
    "brochetas-pollo": {
        "ingredients": ["1 Pechuga de pollo", "Pimiento verde", "Cebolla", "Palitos para brocheta", "Aceite de oliva"],
        "steps": [
            "1. Cortar en cubos: Corta el pollo, el pimiento y la cebolla en cuadros del mismo tamaño (como de 3 cm).",
            "2. El armado: Ve ensartando en los palitos un pedazo de pollo, uno de verdura y así hasta llenar la brocheta.",
            "3. Sazonar: Ponles sal, pimienta y un poco de pimentón por todos los lados.",
            "4. A la plancha o grill: Pon las brochetas en un sartén bien caliente. Ve girándolas cada 3 minutos para que se doren parejo.",
            "5. Verificar: El pollo debe verse blanco por dentro y doradito por fuera. Sirve calientes."
        ],
        "chefSecrets": ["Remoja los palitos de madera en agua 10 minutos antes de usarlos para que no se quemen en el sartén.", "Pincela con un poco de limón mientras las cocinas."],
        "variations": ["Hazlas de res con cebollitas cambray.", "Usa champiñones enteros en la brocheta."]
    },
    "bowl-chia-maestro": {
        "ingredients": ["3 Cucharadas de chía", "1 Taza de leche de almendras", "Vainilla", "Frutos rojos", "Nueces"],
        "steps": [
            "1. La mezcla base: Pon la chía, la leche y la vainilla en un frasco o bowl. Revuelve muy bien con un tenedor.",
            "2. El reposo clave: Deja pasar 5 minutos y vuelve a revolver fuerte. Esto evita que la chía se quede pegada al fondo en un solo bloque.",
            "3. Refrigerar: Tapa el frasco y déjalo en el refri por lo menos 4 horas (o toda la noche).",
            "4. Revisar textura: Al sacarlo, debe verse como un pudín espeso. Si está muy seco, echa un chorrito más de leche.",
            "5. Decorar: Pon los frutos rojos frescos arriba y las nueces para tener algo crujiente."
        ],
        "chefSecrets": ["Usa leche de coco de lata si quieres que sea mucho más cremoso.", "Ponle una cucharadita de cacao en polvo si lo quieres de chocolate."],
        "variations": ["Usa mango picado como topping.", "Ponle un poco de coco rallado sin azúcar."]
    },
    "batido-energia": {
        "ingredients": ["1 Taza de leche vegetal", "Media taza de avena", "1 Cucharadita de café (opcional)", "Canela", "Hielo"],
        "steps": [
            "1. Hidratar la avena: Pon la avena en la leche unos 5 minutos antes de licuar para que se suavice y el licuado quede bien terso.",
            "2. Mezclar: Echa todos los ingredientes a la licuadora.",
            "3. Potencia máxima: Licúa por 1 minuto completo para que la avena desaparezca y sea una crema fina.",
            "4. Toque de frío: Si lo quieres tipo frappé, echa los hielos al final y licúa solo 10 segundos más.",
            "5. Servir: Espolvorea un poco de canela arriba para que huela delicioso."
        ],
        "chefSecrets": ["Usa un dátil si quieres un poco más de dulce natural.", "Ponle un poco de mantequilla de almendras para que te dé energía por más tiempo."],
        "variations": ["Agrégale una medida de proteína en polvo.", "Usa leche de avellanas para un sabor increíble."]
    },
    "elixir-curcuma": {
        "ingredients": ["1 Taza de leche de coco", "Media cucharadita de cúrcuma", "Pimienta negra", "Canela", "Gengibre"],
        "steps": [
            "1. Calentar la leche: Pon la leche a fuego bajo en una ollita, que no hierva fuerte.",
            "2. Integrar las especias: Echa la cúrcuma, el gengibre picadito y la canela. Revuelve con un batidor pequeño.",
            "3. El secreto de la pimienta: Ponle una pizca de pimienta negra. Esto es vital para que tu cuerpo aproveche los beneficios de la cúrcuma.",
            "4. Mezclar bien: Deja que todo se caliente unos 5 minutos mientras revuelves.",
            "5. Beber caliente: Sírvelo en una taza y tómalo antes de dormir. Es súper reconfortante."
        ],
        "chefSecrets": ["Usa cúrcuma fresca si la encuentras, pero la de polvo funciona perfecto.", "Ponle media cucharadita de aceite de coco para una textura más sedosa."],
        "variations": ["Tómalo frío con hielos.", "Úsalo como base para un smoothie."]
    },
    "brownies-healthy": {
        "ingredients": ["1 Taza de puré de calabaza o camote", "Media taza de mantequilla de maní", "Cacao en polvo", "Chispas de chocolate"],
        "steps": [
            "1. Base húmeda: Mezcla el puré de calabaza con la mantequilla de maní hasta que sea una sola crema.",
            "2. Chocolate: Echa el cacao en polvo y mezcla bien. Verás que se pone espeso y oscuro.",
            "3. Chispas: Agrega las chispas de chocolate amargo.",
            "4. Molde: Ponlo en un molde pequeño con papel para hornear.",
            "5. Hornear y Reposar: Hornea 20 minutos a 180 grados. Deja que se enfríen totalmente antes de cortarlos, ¡es el secreto para que no se peguen!"
        ],
        "chefSecrets": ["No los hornees de más, deben verse un poco húmedos cuando los saques.", "Usa mantequilla de maní natural, sin azúcar."],
        "variations": ["Agrégale trozos de nuez.", "Ponle coco rallado arriba."]
    },
    "flan-coco-stevia": {
        "ingredients": ["1 Lata de leche de coco", "3 Huevos", "Vainilla", "Stevia al gusto"],
        "steps": [
            "1. Batir huevos: Bate los huevos con la vainilla y la stevia hasta que estén bien integrados.",
            "2. Mezclar el coco: Echa la leche de coco poco a poco mientras sigues batiendo.",
            "3. Baño María: Pon la mezcla en recipientes pequeños. Coloca los recipientes en una charola con agua caliente.",
            "4. Hornear: Mételos al horno a 160 grados por unos 35-40 minutos hasta que el centro se sienta firme.",
            "5. Enfriar muy bien: Déjalos enfriar a temperatura ambiente y luego mételos al refri por lo menos 4 horas antes de desmoldar."
        ],
        "chefSecrets": ["Usa vainilla de la buena, el aroma es la clave aquí.", "No batas demasiado fuerte para que no salgan burbujas de aire."],
        "variations": ["Ponle ralladura de limón a la mezcla.", "Acompaña con unos frutos rojos."]
    },
    "bagels-linaza": {
        "ingredients": ["1 Taza de harina de linaza", "2 Huevos", "Polvo para hornear", "Queso crema (topping)", "Ajonjolí"],
        "steps": [
            "1. Mezcla espesa: Junta la linaza, los huevos y el polvo para hornear. Bate bien hasta que la masa se vea pesada pero uniforme.",
            "2. El reposo de la linaza: Deja que la masa descanse 10 minutos. Esto hace que la linaza absorba la humedad y sea más fácil de manejar.",
            "3. Formar los bagels: Con las manos húmedas, haz bolitas y luego un hoyito en el centro. Ponlos en una charola para horno.",
            "4. Decorar: Espolvorea el ajonjolí arriba presionando un poquito.",
            "5. Horno caliente: Hornea a 180 grados por 15-20 minutos hasta que se sientan firmes al tacto."
        ],
        "chefSecrets": ["Si la masa está muy pegajosa, humedece tus manos con un poquito de aceite de oliva.", "Ábrelos a la mitad y tuéstalos un poco antes de ponerles el queso crema."],
        "variations": ["Ponles granos de sal gruesa arriba.", "Usa semillas de amapola en lugar de ajonjolí."]
    },
    "pan-keto-nube": {
        "ingredients": ["3 Huevos (separar claras y yemas)", "3 Cucharadas de queso crema", "Una pizca de crema tártaro o sal"],
        "steps": [
            "1. Yemas y Queso: Mezcla las yemas con el queso crema hasta que no haya grumos y se vea una crema amarilla suave.",
            "2. Claras a punto de nieve: Bate las claras con la pizca de sal hasta que estén tan firmes que si volteas el bowl no se caigan.",
            "3. Mezcla envolvente: Este es el paso más difícil. Echa la mezcla de yemas sobre las claras y revuelve con una espátula de forma MUY suave, de abajo hacia arriba. No queremos que se baje el aire.",
            "4. Porciones: Pon montoncitos de la nube sobre papel para hornear en una charola.",
            "5. Horneado delicado: Hornea a 150 grados por 25-30 minutos. Verás que quedan inflados y doraditos como nubes."
        ],
        "chefSecrets": ["El secreto es el batido de las claras; si no están bien firmes, el pan quedará plano.", "Déjalos enfriar totalmente antes de despegarlos del papel."],
        "variations": ["Ponles un poco de romero seco arriba.", "Agréga un toque de ajo en polvo a las yemas."]
    },
    "salmon-teriyaki-light": {
        "ingredients": ["1 Lomo de salmón", "Salsa de soja baja en sodio", "Jengibre rallado", "Ajo", "Media cucharadita de miel"],
        "steps": [
            "1. La marinada: Mezcla la soja, el jengibre, el ajo picadito y la miel en un plato hondo.",
            "2. Marinar: Pon el salmón en esa mezcla por lo menos 15 minutos fuera del refri.",
            "3. Sellar: Pon el salmón en un sartén muy caliente con un hilito de aceite. Empieza por el lado de la piel.",
            "4. Glasear: Cuando voltees el salmón, echa el resto de la marinada al sartén. Deja que hierva y se espese un poco sobre el pescado.",
            "5. Servir: Acompaña con brócoli al vapor. El salmón debe verse brillante por la salsa."
        ],
        "chefSecrets": ["No dejes que la salsa hierva demasiado o se pondrá muy salada.", "El salmón está en su punto cuando se puede separar en capas fácilmente con un tenedor."],
        "variations": ["Usa atún fresco en lugar de salmón.", "Agrégale semillas de sésamo arriba."]
    },
    "pollo-limon-hierbas": {
        "ingredients": ["1 Pechuga de pollo", "Jugo de 2 limones", "Orégano o tomillo", "Ajo", "Aceite de oliva"],
        "steps": [
            "1. Preparar el pollo: Hazle unos cortes diagonales a la pechuga (sin atravesarla) para que el sabor entre hasta el fondo.",
            "2. Baño cítrico: Mezcla el limón, el aceite y las hierbas. Baña muy bien el pollo.",
            "3. Sartén caliente: Pon el pollo en el sartén. Tápalo para que el vapor también lo cocine y no se seque.",
            "4. Dorar: Quita la tapa al final para que tome un color doradito y el jugo de limón se reduzca.",
            "5. Presentar: Sirve con una rodaja de limón al lado para que se vea fresco."
        ],
        "chefSecrets": ["Ralla un poco de la cáscara de limón sobre el pollo al final; el aroma es mucho más potente que el jugo.", "Usa fuego medio para que se cueza bien por dentro sin quemarse por fuera."],
        "variations": ["Usa filete de pavo.", "Agrega unas alcaparras al sartén al final."]
    },
    "crema-esparragos-silk": {
        "ingredients": ["1 Manojo de espárragos", "Media cebolla blanca", "1 Taza de caldo de verduras", "Un chorrito de leche de almendras"],
        "steps": [
            "1. Limpiar los espárragos: Corta la parte de abajo de los espárragos (la que es dura como madera). Pica el resto en trozos medianos.",
            "2. Sofreír: Pon la cebolla y los espárragos en un sartén con un poquito de aceite de oliva hasta que brillen y estén suaves.",
            "3. Licuado Master: Echa todo a la licuadora con el caldo de verduras. Licúa por lo menos 2 minutos para que quede como seda.",
            "4. El toque cremoso: Regresa a la olla, echa el chorrito de leche de almendras y deja que hierva un par de minutos.",
            "5. Servir: Decora con la punta de un espárrago asada que hayas guardado. Se ve muy elegante."
        ],
        "chefSecrets": ["Reserva las puntas de los espárragos y saltéalas aparte para decorar al final; eso le da el look de restaurante.", "No uses crema de leche, la textura sedosa se logra con el buen licuado."],
        "variations": ["Usa brócoli en lugar de espárragos.", "Ponle un poco de ajo en polvo al licuar."]
    },
    "sopa-tomate-albahaca": {
        "ingredients": ["6 Jitomates maduros", "Muchos ajos asados", "Albahaca fresca", "Caldo de verduras"],
        "steps": [
            "1. Asar los tomates: Pon los jitomates a la mitad en una charola con mucho ajo y aceite de oliva. Hornéalos o ponlos en un comal hasta que la piel se vea quemadita.",
            "2. Pelar con cuidado: Quítales la piel a los tomates (sale solita después de asarlos).",
            "3. Licuar el sabor: Echa los tomates, los ajos asados y mucha albahaca a la licuadora con el caldo.",
            "4. Calentar: Pon la sopa en una olla y deja que suelte el hervor. Verás que tiene un color rojo intenso.",
            "5. Servir: Ponle unas hojas de albahaca fresca arriba y un trocito de queso panela si te gusta."
        ],
        "chefSecrets": ["Asar los tomates es el gran secreto; si los cueces en agua, la sopa no tendrá ese sabor ahumado tan rico.", "No le quites las semillas al jitomate, ahí está mucho del sabor."],
        "variations": ["Agrégale una cucharada de yogur griego para una versión 'Creamy Tomato'.", "Úsala fría como gazpacho en verano."]
    },
    "caldo-verduras-pro": {
        "ingredients": ["Apio, zanahoria y cebolla", "Hojas de laurel", "Pimienta gorda", "Agua filtrada"],
        "steps": [
            "1. Cortar grueso: Pica todas las verduras en trozos grandes. No importa mucho la forma.",
            "2. Sellar vegetales: En la olla más grande que tengas, dale una pasada rápida a las verduras con aceite para que suelten su esencia.",
            "3. El baño de agua: Llena la olla de agua y echa las hierbas y especias.",
            "4. Fuego bajo eterno: El secreto es dejarlo hervir a fuego muy bajito por lo menos 1 hora. Queremos que el agua absorba toda la vida de las verduras.",
            "5. Colar: Tira las verduras (ya dieron todo su sabor) y quédate solo con el líquido dorado. Úsalo para todas tus sopas."
        ],
        "chefSecrets": ["No le pongas sal al caldo base; es mejor salar cada receta donde lo uses.", "Puedes congelar este caldo en cubitos para tener raciones siempre listas."],
        "variations": ["Agrégale jengibre para un caldo anti-gripe.", "Ponle un poco de algas marinas si quieres sabor a mar."]
    },
    "huevos-shakshuka-light": {
        "ingredients": ["2 Huevos", "Salsa de tomate casera", "Pimiento morrón", "Cebolla", "Queso feta o panela"],
        "steps": [
            "1. Preparar la base roja: Saltea la cebolla y el pimiento en un sartén pequeño (que tenga tapa) hasta que estén muy suaves.",
            "2. El baño de tomate: Echa la salsa de tomate y deja que empiece a burbujear a fuego lento.",
            "3. Los nidos: Con una cuchara, haz dos pequeños huecos en la salsa y rompe un huevo dentro de cada uno.",
            "4. Cocción al vapor: Tapa el sartén y deja que los huevos se cuezan con el calor de la sala por unos 3 o 4 minutos. Queremos que la clara esté blanca pero la yema todavía aguadita.",
            "5. El toque mediterráneo: Apaga el fuego, echa el queso desmoronado arriba y mucho cilantro o perejil fresco."
        ],
        "chefSecrets": ["No dejes que el tomate se seque; si ves que se está poniendo muy espeso, echa un chorrito de agua antes de poner los huevos.", "Sírvelo directo en el sartén, se ve increíble."],
        "variations": ["Agrégale un poco de espinacas a la salsa.", "Ponle un toque de comino para un sabor más auténtico."]
    },
    "hash-camote-pavo": {
        "ingredients": ["1 Camote mediano", "100g de tocino de pavo o jamón", "Pimiento picado", "Huevo estrellado (opcional)"],
        "steps": [
            "1. Cubos dorados: Corta el camote en cuadritos muy chiquitos. Ponlos en un sartén con aceite de coco o de oliva.",
            "2. Dorar con calma: Mueve el camote hasta que esté suave por dentro y bien doradito por fuera. Esto tarda unos 10-12 minutos.",
            "3. Proteína sabrosa: Echa el pavo y el pimiento. Revuelve todo para que el camote absorba el sabor ahumado.",
            "4. Sazonar: Ponle sal, pimienta y un toque de pimentón (paprika) para un color rojizo delicioso.",
            "5. El final perfecto: Si te gusta, pon un huevo estrellado encima justo para servir."
        ],
        "chefSecrets": ["Si quieres que el camote se dore más rápido, mételo al microondas 2 minutos antes de pasarlo al sartén.", "Usa una espátula de metal para raspar los pedacitos pegados al sartén; ¡esos son los más ricos!"],
        "variations": ["Usa calabaza de castilla en lugar de camote.", "Agrégale un poco de queso parmesano."]
    },
    "smoothie-bowl-rojo": {
        "ingredients": ["1 Taza de frutos rojos congelados", "Media taza de yogur griego", "Un chorrito de leche vegetal", "Toppings (semillas, nueces)"],
        "steps": [
            "1. Fruta fría: Asegúrate de que los frutos rojos estén bien congelados; eso es lo que le da textura de helado.",
            "2. Licuado espeso: Echa la fruta, el yogur y SOLO un chorrito de leche. Queremos que quede muy espeso para que se pueda comer con cuchara.",
            "3. Pulso a pulso: Licúa poco a poco. Tal vez necesites apagar la licuadora y mover con una cuchara para ayudarle.",
            "4. Emplatar: Vierte la mezcla en un bowl hondo. Verás que queda muy firme.",
            "5. Decorar con arte: Coloca los toppings en líneas rectas sobre el bowl. Se verá como de revista."
        ],
        "chefSecrets": ["Usa plátano congelado si quieres que sea todavía más cremoso.", "No le pongas mucha leche o se hará un licuado normal y no un bowl."],
        "variations": ["Usa mango y coco para una versión tropical.", "Agrégale una cucharadita de cacao."]
    },
    "nuggets-pollo-healthy": {
        "ingredients": ["1 Pechuga de pollo picada", "1 Huevo", "Harina de almendra", "Especias (ajo, cebolla, sal)"],
        "steps": [
            "1. Picar el pollo: Pide la pechuga muy finamente picada o hazlo tú mismo con un cuchillo filoso. Debe quedar casi como una pasta.",
            "2. Sazonar: Mezcla el pollo picado con las especias. Dale sabor desde adentro.",
            "3. Formar: Con las manos húmedas, haz bolitas de pollo y aplástalas un poco para darle forma de nugget.",
            "4. Empanizado healthy: Pasa cada nugget por el huevo batido y luego por la harina de almendra. Presiona bien para que se pegue.",
            "5. Cocción: Ponlos en la freidora de aire o al horno a 200 grados por 12-15 minutos. Deben estar bien doraditos y crujientes."
        ],
        "chefSecrets": ["Ponle un poco de queso parmesano rallado a la harina de almendra para un sabor más potente.", "No amontones los nuggets en la freidora, deja espacio para que el aire circule."],
        "variations": ["Hazlos de pavo en lugar de pollo.", "Agrégale un toque de chile en polvo al empanizado."]
    },
    "chips-calabacin-aire": {
        "ingredients": ["2 Calabacines medianos", "Sal marina", "Pimienta negra", "Aceite de oliva en spray"],
        "steps": [
            "1. Corte extra fino: Usa una mandolina o un cuchillo muy filoso para cortar el calabacín en rodajas casi transparentes.",
            "2. Quitar humedad: Extiende las rodajas sobre papel absorbente y ponles una pizca de sal. Déjalas 10 minutos para que suelten el agua y luego sécalas una por una. Este es el secreto para que queden crujientes.",
            "3. Sazonar: Pon las rodajas en un bowl, échales un disparo de aceite y revuelve con pimienta.",
            "4. Cocción lenta: Ponlas en la freidora de aire a 150 grados (temperatura baja) por unos 15-20 minutos. Ve checando cada 5 minutos.",
            "5. Enfriar: Saca las chips y déjalas enfriar en un plato. Verás que al enfriarse se ponen todavía más duritas y ricas."
        ],
        "chefSecrets": ["No les pongas demasiada sal al principio o se pondrán aguadas.", "El secreto es la temperatura baja; si las dejas muy fuerte, se quemarán antes de ponerse crujientes."],
        "variations": ["Haz lo mismo con rodajas de pepino (pero esas se comen frescas).", "Úsalas con un dip de yogur griego."]
    },
    "cookies-almendra-limon": {
        "ingredients": ["1 Taza de harina de almendra", "Ralladura de 1 limón", "2 Cucharadas de miel de agave", "1 Clara de huevo"],
        "steps": [
            "1. Mezclar secos: Junta la harina de almendra con la ralladura de limón. El olor será delicioso.",
            "2. Integrar líquidos: Echa la clara de huevo y la miel. Revuelve hasta tener una masa suave que puedas manejar con las manos.",
            "3. Formar: Haz bolitas del tamaño de una nuez y aplástalas para que queden como monedas gruesas.",
            "4. Hornear: Ponlas a 180 grados por solo 10-12 minutos. Verás que las orillas se ven apenas doradas.",
            "5. Reposar: Es vital dejarlas enfriar por completo antes de moverlas de la charola, ¡se rompen muy fácil cuando están calientes!"
        ],
        "chefSecrets": ["Usa ralladura de limón amarillo (Eureka) para un sabor menos amargo y más aromático.", "Puedes hundir tu dedo en medio antes de hornear y poner una mora azul arriba."],
        "variations": ["Usa ralladura de naranja en lugar de limón.", "Ponles un poco de esencia de almendra."]
    },
    "salpicon-pollo-maestro": {
        "ingredients": ["1 Pechuga de pollo cocida y deshebrada", "Lechuga picada", "Jitomate y cebolla", "Vinagre de manzana", "Orégano seco"],
        "steps": [
            "1. Preparar la base: Pica la lechuga muy finita, como para tacos. Haz lo mismo con el jitomate y la cebolla.",
            "2. El Pollo: Asegúrate de que el pollo esté bien deshebrado y frío. No lo mezcles caliente o la lechuga se pondrá aguada.",
            "3. El aliño: En un frasco, mezcla el vinagre, un poco de aceite de oliva, orégano, sal y pimienta. Agita muy fuerte para que se una todo.",
            "4. Mezclar: En un tazón grande, junta el pollo con los vegetales y echa el aliño. Revuelve con dos cucharas para que todo se bañe parejo.",
            "5. Reposo rápido: Deja que descanse 10 minutos en el refri antes de servir para que los sabores se casen muy bien."
        ],
        "chefSecrets": ["Ponle un poco de chile jalapeño en vinagre picadito para un toque picante y ácido.", "Puedes usar restos de pollo rostizado para un sabor más ahumado."],
        "variations": ["Hazlo con carne de res deshebrada.", "Agrégale trozos de rábano para un toque extra crujiente."]
    },
    "ensalada-quinoa-power": {
        "ingredients": ["1 Taza de quinoa cocida", "Pepino picado", "Pimiento rojo y amarillo", "Cilantro fresco", "Jugo de limón"],
        "steps": [
            "1. Cocer la quinoa: Lávala muy bien antes de cocerla. Usa dos tazas de agua por una de quinoa. Tápala y deja que absorba toda el agua a fuego lento.",
            "2. Enfriar: Extiende la quinoa en un plato grande para que se enfríe rápido y no se siga cociendo.",
            "3. Picar arcoíris: Corta todos los vegetales en cubitos muy chiquitos y parejos.",
            "4. Armar: En un bowl, junta la quinoa fría con los vegetales coloridos y mucho cilantro picado.",
            "5. Aderezar: Echa mucho jugo de limón, sal y un hilito de aceite de oliva. Revuelve bien y disfruta de esta bomba de energía."
        ],
        "chefSecrets": ["Tuesta la quinoa cruda un minuto en el sartén antes de ponerle el agua; esto le da un sabor a nuez increíble.", "La quinoa está lista cuando se ve como un pequeño espiral transparente."],
        "variations": ["Agrégale garbanzos cocidos.", "Ponle cuadritos de manzana ácida."]
    },
    "tacos-jicama-atun-fresco": {
        "ingredients": ["Jícama pelada y rebanada", "Atún en cubos o lata", "Mango picado", "Cilantro y serrano"],
        "steps": [
            "1. Las tortillas de jícama: Pide que te rebanen la jícama muy delgadita o hazlo con una mandolina. Debe ser flexible como una tortilla fresca.",
            "2. El relleno: Mezcla el atún con el mango, el cilantro y un poco de chile serrano finamente picado.",
            "3. Sazonar: Ponle limón y una pizca de sal. No necesita mayonesa, el mango le da toda la frescura.",
            "4. Armar: Pon un poco de la mezcla en el centro de la rodaja de jícama y dobla como un taco.",
            "5. Servir: Acompaña con un poco de salsa de soja baja en sodio. Son el snack o cena perfecta para el calor."
        ],
        "chefSecrets": ["Pon las rodajas de jícama en agua con hielo 10 minutos antes de usar para que estén súper firmes y frías.", "Usa un mango que no esté tan suave para que no se deshaga."],
        "variations": ["Usa camarón cocido en lugar de atún.", "Ponle trocitos de pepino al relleno."]
    },
    "pavo-horno-provenza": {
        "ingredients": ["1 Pechuga de pavo entera", "Hierbas de provenza (romero, tomillo)", "Ajo y aceite de oliva", "Una pizca de vino blanco"],
        "steps": [
            "1. Preparar la piel: Seca muy bien la pechuga de pavo con papel absorbente. Haz una pasta con el aceite, las hierbas y el ajo picado.",
            "2. El masaje: Unta esta pasta por todo el pavo, incluso debajo de la piel si puedes, para que el sabor se quede en la carne.",
            "3. En la charola: Pon el pavo en una charola para horno y echa un chorrito de vino blanco en el fondo (para que el vapor lo mantenga jugoso).",
            "4. Horno lento: Hornea a 180 grados. Calcula unos 20 minutos por cada medio kilo de carne. No lo apresures.",
            "5. El Baño: Cada 15 minutos, saca la charola y baña el pavo con los jugos que va soltando el vino del fondo."
        ],
        "chefSecrets": ["Usa un termómetro si puedes; el pavo está perfecto cuando llega a 74 grados en el centro.", "Déjalo reposar tapado con aluminio 10 minutos antes de cortarlo para que no se le salgan todos los jugos."],
        "variations": ["Úsalo con pollo entero si no tienes pavo.", "Ponle rodajas de naranja en el fondo de la charola."]
    },
    "alitas-healthy-crispy": {
        "ingredients": ["12 Alitas de pollo", "Polvo para hornear (secreto)", "Pimentón, ajo y sal", "Salsa picante light"],
        "steps": [
            "1. Secado radical: Este es el paso más importante. Seca las alitas perfectamente con una servilleta. Si están húmedas, no quedarán crujientes.",
            "2. El truco del polvo: Mezcla el polvo para hornear con las especias y cubre las alitas con esta mezcla. El polvo para hornear ayuda a que la piel se ponga 'crunchy' sin necesidad de freírlas.",
            "3. Horno o Freidora: Mételas a 200 grados. En la freidora de aire tardan unos 20 minutos, voltéalas a la mitad.",
            "4. El color: Deben verse color café dorado y sentirse duritas al tocarlas.",
            "5. Baño de salsa: En un bowl, echa la salsa picante y las alitas calientes. Agita bien para que todas se cubran."
        ],
        "chefSecrets": ["No amontones las alitas; si el aire no circula entre ellas, se pondrán aguadas.", "Usa polvo para hornear SIN aluminio para que no amargue."],
        "variations": ["Hazlas con salsa de mostaza y miel (agave).", "Déjalas naturales solo con sal y pimienta."]
    },
    "pescado-blanco-limon": {
        "ingredients": ["1 Filete de pescado blanco", "Jugo de 1 limón grande", "Ajo picado", "Perejil fresco", "Aceite de oliva"],
        "steps": [
            "1. Sazonar: Ponle sal y pimienta al pescado por los dos lados.",
            "2. El sartén perfecto: Pon un sartén a fuego medio con un poco de aceite. Cuando esté caliente, pon el filete.",
            "3. No lo muevas: Deja que el pescado se dore unos 3 o 4 minutos de un solo lado hasta que veas que las orillas empiezan a verse blancas por arriba.",
            "4. Volteo final: Voltea el pescado, echa el jugo de limón y el ajo al sartén. El jugo va a hervir y se va a convertir en una salsita.",
            "5. Finalizar: Apaga el fuego y echa el perejil picado encima justo antes de servir."
        ],
        "chefSecrets": ["No cocines de más el pescado; en cuanto se empiece a separar en hojaldres con un tenedor, está listo.", "Usa ajo fresco picado al momento, el de frasco no tiene el mismo aroma."],
        "variations": ["Usa filete de tilapia o de lenguado.", "Ponle unas alcaparras al final para más sabor."]
    },
    "salteado-tofu-quantum": {
        "ingredients": ["1 Bloque de tofu firme", "Brócoli y zanahoria", "Salsa de soja baja en sodio", "Jengibre y ajo", "Semillas de sésamo"],
        "steps": [
            "1. El secreto del Tofu: Saca el tofu del paquete y prénsalo entre dos platos con un peso encima por 15 minutos. Esto saca el agua y permite que el tofu absorba el sabor.",
            "2. Cubos dorados: Corta el tofu en cubos y dóralos en un sartén con un poco de aceite hasta que estén muy crujientes por fuera.",
            "3. Vegetales al dente: Saca el tofu y echa los vegetales. Saltea por solo 3 o 4 minutos para que mantengan su color vibrante.",
            "4. La salsa: Regresa el tofu, echa la soja, el jengibre rallado y el ajo. Revuelve bien para que todo se glasee.",
            "5. Servir: Espolvorea las semillas de sésamo arriba. ¡El tofu quedará firme y lleno de sabor!"
        ],
        "chefSecrets": ["Si quieres que el tofu quede todavía más crujiente, pásalo por un poco de harina de almendras o coco antes de dorarlo.", "Usa soja con limón para un toque más cítrico."],
        "variations": ["Hazlo con tempeh.", "Agrégale cubitos de piña para un estilo agridulce."]
    },
    "curry-garbanzos-zen": {
        "ingredients": ["2 Tazas de garbanzos cocidos", "1 Lata de leche de coco", "Curry en polvo", "Espinacas", "Cebolla y ajo"],
        "steps": [
            "1. Sofreír aromas: Pone la cebolla y el ajo en una ollita con aceite de coco hasta que se vean transparentes.",
            "2. Despertar el curry: Echa el curry en polvo y revuelve un minuto para que suelte sus aceites esenciales.",
            "3. Integrar: Echa los garbanzos y la leche de coco. Revuelve bien y baja el fuego.",
            "4. Cocción lenta: Deja que hierva suavecito por 10 minutos para que el caldo se espese y los garbanzos se llenen de sabor.",
            "5. El final verde: Apaga el fuego y añade un puñado de espinacas frescas. Revuelve suavemente hasta que se marchiten con el calor residual."
        ],
        "chefSecrets": ["Machaca un poco los garbanzos con un tenedor mientras se cocinan para que el curry sea mucho más cremoso.", "Sírvelo con una rodaja de limón al lado."],
        "variations": ["Agrégale cubos de calabaza.", "Usa lentejas en lugar de garbanzos."]
    },
    "albondigas-lentejas-pro": {
        "ingredients": ["2 Tazas de lentejas cocidas y escurridas", "Harina de avena", "Huevo", "Ajo y cebollín", "Salsa de tomate casera"],
        "steps": [
            "1. Procesar: Licúa o procesa las lentejas (sin líquido) hasta que sean una pasta pero que todavía tenga algo de textura.",
            "2. Armar la masa: Mezcla la pasta de lentejas con el huevo, el cebollín picado y suficiente harina de avena para que puedas formar bolitas con las manos.",
            "3. Dorar: Pasa las albóndigas por un sartén caliente con aceite solo para que se sellen por fuera.",
            "4. Cubrir de salsa: Echa la salsa de tomate sobre las albóndigas y tapa el sartén.",
            "5. Finalizar: Deja que se cocinen a fuego lento por 10 minutos. Se pondrán firmes y absorberán el sabor del tomate."
        ],
        "chefSecrets": ["Deja reposar la masa de lentejas 20 minutos en el refri antes de formar las bolitas; será mucho más fácil.", "Báñalas con un poco de parmesano al servir."],
        "variations": ["Hazlas de frijol negro.", "Sírvelas sobre zoodles de calabacita."]
    },
    "banana-bread-special": {
        "ingredients": ["3 Plátanos muy maduros", "2 Huevos", "1 Taza de harina de almendras", "Canela y vainilla", "Nueces picadas"],
        "steps": [
            "1. Puré Maestro: Machaca los plátanos hasta que no quede ni un solo grumo grande. Entre más maduros (negritos) estén, mejor sabor tendrá el pan.",
            "2. Mezclar lo húmedo: Añade los huevos, la vainilla y un chorrito de aceite de coco. Bate bien.",
            "3. Los secos: Incorpora la harina de almendra y la canela. No batas de más, solo hasta que desaparezca el color blanco de la harina.",
            "4. Decorar: Vierte en un molde y ponle las nueces arriba. También puedes poner un plátano cortado a la mitad a lo largo para que se vea de revista.",
            "5. El horneado: Hornea a 175 grados por 45 minutos. Estará listo cuando un palillo salga limpio y la cocina huela a gloria."
        ],
        "chefSecrets": ["Si los plátanos no están muy maduros, mételos al horno 5 minutos con todo y cáscara antes de usarlos.", "Déjalo enfriar totalmente antes de cortarlo o se va a desmoronar."],
        "variations": ["Agrégale chispas de chocolate amargo.", "Usa harina de avena si prefieres."]
    },
    "muffins-arandanos-healthy": {
        "ingredients": ["1 Taza de harina de coco", "3 Huevos", "1 Taza de arándanos frescos", "Yogur griego", "Miel de agave"],
        "steps": [
            "1. Batir fuerte: Mezcla los huevos con el yogur y la miel hasta que esté muy espumoso.",
            "2. Harina de coco: Añade la harina de coco poco a poco. Esta harina absorbe mucho líquido, así que dale un par de minutos para que espese.",
            "3. Los frutos: Envuelve los arándanos en la mezcla con cuidado para que no se rompan y pinten toda la masa de morado.",
            "4. A moldes: Llena los capacillos casi hasta arriba (esta masa no sube tanto como la normal).",
            "5. Calor ideal: Hornea a 180 grados por 20-25 minutos. Deben verse doraditos de arriba."
        ],
        "chefSecrets": ["Pasa los arándanos por un poco de harina antes de echarlos a la mezcla; eso evita que todos se vayan al fondo del muffin.", "Usa arándanos frescos si puedes, los congelados sueltan mucha agua."],
        "variations": ["Hazlos de frambuesa.", "Ponle ralladura de limón a la masa."]
    },
    "galletas-coco-crunch": {
        "ingredients": ["2 Tazas de coco rallado sin azúcar", "2 Claras de huevo", "Esencia de vainilla", "Stevia al gusto"],
        "steps": [
            "1. Batir claras: Bate las claras con la vainilla hasta que hagan burbujas blancas pero que no lleguen a ser nieve.",
            "2. Integrar coco: Echa el coco rallado y la stevia. Mezcla hasta que todo el coco esté húmedo.",
            "3. Formar bolitas: Haz pequeñas montañas con la mano y ponlas en una charola con papel encerado.",
            "4. Hornear: Necesitan poco tiempo, unos 12 o 15 minutos a 170 grados. Vigílalas bien porque se queman de un segundo a otro.",
            "5. Enfriar para dureza: Saca las galletas cuando las orillas estén doradas. Al enfriarse se pondrán muy crujientes."
        ],
        "chefSecrets": ["Ponles un poco de ralladura de naranja para que huelan increíble.", "Derrite un cuadrito de chocolate amargo y echa hilos sobre las galletas ya frías."],
        "variations": ["Agrégale trocitos de almendra.", "Hazlas de tamaño mini para snacks rápidos."]
    },
    "shot-jengibre-pro": {
        "ingredients": ["Raíz de jengibre fresca", "Jugo de 2 limones", "Miel de agave (pizca)", "Cúrcuma en polvo"],
        "steps": [
            "1. Preparar el jengibre: Pela la raíz de jengibre (usa una cuchara para raspar la piel, ¡es más fácil!). Licúalo con el jugo de limón y un par de cucharadas de agua pura.",
            "2. Colar: Pasa la mezcla por un colador muy fino para que solo nos quede el líquido potente sin las fibras duras.",
            "3. La mezcla dorada: Añade la cúrcuma y la miel de agave. Revuelve muy bien.",
            "4. Porciones: Reparte en vasitos pequeños (shots).",
            "5. Conservación: Puedes guardarlos en el refri hasta por 3 días. Tómatelo de un solo trago cada mañana."
        ],
        "chefSecrets": ["Ponle una pizca de pimienta negra; esto ayuda a que tu cuerpo absorba mucho mejor la cúrcuma.", "Si te parece muy fuerte el sabor, agrégale un poco de jugo de naranja."],
        "variations": ["Agrégale una pizca de chile de árbol si quieres un efecto térmico mayor.", "Úsalo como base para un aderezo de ensalada."]
    },
    "matcha-ceremonial-light": {
        "ingredients": ["1 Cucharadita de té matcha en polvo", "Agua caliente (no hirviendo)", "Leche de coco o almendra", "Stevia"],
        "steps": [
            "1. Tamizar: Pasa el polvo de matcha por un colador pequeño sobre tu taza. El matcha suele tener grumos muy duros.",
            "2. El agua ideal: Calienta agua hasta que empiece a sacar burbujas pero que no llegue a hervir. El agua hirviendo quema el matcha y lo pone amargo.",
            "3. Batir con ganas: Echa solo un poco de agua y bate con un tenedor o batidor de bambú en forma de 'W' hasta que salga mucha espuma verde.",
            "4. Espumar la leche: Calienta tu leche vegetal y bátela fuerte hasta que tenga espuma. Échala suavemente sobre el matcha.",
            "5. Endulzar: Ponle stevia al gusto y disfruta lentamente."
        ],
        "chefSecrets": ["El secreto de un buen matcha es la espuma; entre más burbujas pequeñas logres, más suave será el sabor.", "Usa una taza ancha para que sea más fácil batirlo."],
        "variations": ["Hazlo helado con muchos hielos (Iced Matcha).", "Agrégale un poco de canela arriba."]
    },
    "kefir-frutas-bosque": {
        "ingredients": ["1 Taza de kéfir de agua o yogur", "Mix de frutos rojos", "Hojas de menta", "Semillas de chía"],
        "steps": [
            "1. Preparar la fruta: Machaca un poco los frutos rojos en el fondo de un vaso grande.",
            "2. Mezclar: Vierte el kéfir sobre la fruta y revuelve suavemente.",
            "3. Chía: Echa la cucharadita de chía y deja que repose 5 minutos para que se hidrate.",
            "4. Refrescar: Pon un par de hojas de menta fresca.",
            "5. Servir: Es un snack perfecto para media tarde que ayuda muchísimo a tu digestión."
        ],
        "chefSecrets": ["Si usas kéfir de agua, déjalo fermentar con la fruta cerrada por 12 horas más afuera del refri para que burbujee delicioso.", "Usa kéfir natural, sin sabores añadidos."],
        "variations": ["Usa trozos de piña y jengibre.", "Hazlo tipo smoothie licuando todo con hielo."]
    },
    "camarones-mojo-ajo-pro": {
        "ingredients": ["500g de camarones limpios", "Mucho ajo picado", "1 Chile guajillo en tiritas", "Aceite de oliva y mantequilla", "Limón"],
        "steps": [
            "1. Limpieza total: Asegúrate de que los camarones estén bien limpios y secos. La humedad evitará que se doren.",
            "2. Sabor al aceite: Calienta el aceite con un poco de mantequilla. Echa el ajo y el chile guajillo. Cocina a fuego muy bajo para que el aceite se pinte de color y el ajo huela delicioso sin quemarse.",
            "3. Fuego fuerte: Sube el fuego a lo máximo y echa los camarones. No los muevas mucho al principio.",
            "4. Punto rosa: En cuanto el camarón cambie de color a un rosa vibrante (unos 3 minutos), es momento de apagar el fuego.",
            "5. El brillo final: Echa el jugo de limón y revuelve bien. Verás que el jugo se une con el aceite y crea una salsa brillante."
        ],
        "chefSecrets": ["No dejes el ajo mucho tiempo solo o se pondrá amargo. El secreto es el fuego bajo al principio.", "El camarón está listo cuando tiene forma de 'C'; si parece una 'O' cerrada, ya se pasó de cocción."],
        "variations": ["Hazlo con trozos de filete de pescado.", "Agrégale un poco de tequila antes del limón para un toque especial."]
    },
    "atun-costra-sesamo-zen": {
        "ingredients": ["1 Medallón de atún fresco", "Semillas de sésamo blancas y negras", "Salsa de soja", "Wasabi (pizca)"],
        "steps": [
            "1. Barnizar: Pincela el atún con un poco de salsa de soja por todos sus lados.",
            "2. El empanizado: Cubre totalmente el atún con las semillas de sésamo. Presiona bien para que se claven en el pescado.",
            "3. Sartén humeante: El sartén debe estar MUY caliente. Pon el atún solo 1 minuto por cada lado.",
            "4. El centro rojo: El secreto de este plato es que el sésamo esté tostado pero el centro del atún siga estando fresco y rojo.",
            "5. Reposar y cortar: Déjalo reposar 2 minutos y corta en rebanadas gruesas con un cuchillo bien afilado."
        ],
        "chefSecrets": ["Usa atún de buena calidad (grado sushi si es posible).", "Sirve con un dip de soja y una pizca de jengibre rallado."],
        "variations": ["Haz lo mismo con salmón.", "Usa pimienta negra triturada en lugar de sésamo para un atún 'au poivre'."]
    },
    "pescado-papillote-hierbas": {
        "ingredients": ["1 Filete de pescado", "Verduras en tiritas (calabacita, zanahoria)", "Rodaja de limón", "Papel encerado o aluminio"],
        "steps": [
            "1. Cama de vegetales: En un pedazo grande de papel, pon una base de verduras picaditas. Ponles sal y pimienta.",
            "2. El protagonista: Coloca el pescado sobre las verduras. Agrégale una gota de aceite de oliva y la rodaja de limón arriba.",
            "3. Cerrar el sobre: Dobla el papel de forma que quede un sobre bien sellado pero con aire adentro. No debe escaparse nada de vapor.",
            "4. Horno: Mételo al horno a 200 grados por unos 12-15 minutos. El sobre se va a inflar como un globo.",
            "5. Magia en la mesa: Sirve el sobre cerrado en el plato y ábrelo justo antes de comer. Todo el aroma saldrá de golpe."
        ],
        "chefSecrets": ["No satures el sobre con vegetales, solo lo suficiente para acompañar al pescado.", "Puedes poner un chorrito de vino blanco dentro del sobre antes de cerrarlo."],
        "variations": ["Usa pechuga de pollo cortada muy fina.", "Agrégale unos champiñones."]
    },
    "picadillo-healthy-pro": {
        "ingredients": ["500g Carne molida de res magra", "Zanahoria y papa picadas", "Salsa de tomate casera", "Comino y laurel"],
        "steps": [
            "1. Sellar la carne: Pon la carne en un sartén grande sin aceite extra. El secreto es dejar que se dore con su propia grasa hasta que esté bien cafecita y suelta.",
            "2. El sofrito: Echa la cebolla y el ajo picados. Raspa el fondo del sartén con una cuchara de madera.",
            "3. Verduras al vapor: Agrega la zanahoria y papas en cubitos. Añade la salsa de tomate y el laurel.",
            "4. Cocción tapada: Tapa el sartén y baja el fuego. Deja que hierva unos 15 minutos. El vapor cocerá las verduras y la carne se mantendrá jugosa.",
            "5. El toque de comino: Ponle una pizca de comino al final para que el aroma sea de picadillo auténtico."
        ],
        "chefSecrets": ["Corta las verduras del mismo tamaño que la carne molida para que todo quepa en una sola cucharada.", "Si quieres que sea más saludable, usa chayote en lugar de papa."],
        "variations": ["Hazlo con pavo molido.", "Agrégale aceitunas picaditas."]
    },
    "albondigas-pollo-mama": {
        "ingredients": ["500g Pollo molido", "1 Huevo", "Arroz cocido (pizca)", "Hierbabuena fresca", "Caldo de pollo"],
        "steps": [
            "1. Aroma fresco: Pica la hierbabuena muy fina. Mézclala con el pollo molido, el huevo y un poco de sal.",
            "2. Formar las esferas: Haz bolitas del tamaño de una pelota de golf. Un truco es mojar tus manos para que no se pegue el pollo.",
            "3. Caldo caliente: Pon a hervir el caldo de pollo con un pedazo de cebolla.",
            "4. Cocción suave: Echa las albóndigas una por una al caldo hirviendo. No las muevas al principio para que no se deshagan.",
            "5. Servir: Estarán listas cuando floten (unos 10-12 minutos). Sirve con el caldito bien caliente."
        ],
        "chefSecrets": ["La hierbabuena es el secreto para que las albóndigas de pollo huelan a hogar.", "No uses pan molido; el arroz cocido las mantiene mucho más suaves."],
        "variations": ["Sírvelas en salsa de tomate seca.", "Hazlas rellenas de un trocito de huevo cocido."]
    },
    "guiso-res-casero": {
        "ingredients": ["500g Carne de res para deshebrar", "Calabacitas y elotes", "Chile ancho (opcional)", "Cebolla blanca"],
        "steps": [
            "1. Cocer la carne: Pon la carne en agua con sal y ajo en una olla express por 40 minutos hasta que se deshaga sola.",
            "2. Deshebrar con calma: Saca la carne y deshébrala a mano. Guarda el caldo, ¡es oro líquido!",
            "3. El guisado: Sofríe cebolla y echa la carne deshebrada al sartén para que se dore un poco.",
            "4. El toque verde: Agrega calabacitas picadas y granos de elote. Echa una taza del caldo de la carne.",
            "5. Finalizar: Tapa y deja 5 minutos. Las calabacitas deben quedar firmes pero suaves por dentro."
        ],
        "chefSecrets": ["Usa carne tipo falda o suadero para que la hebra sea larga y bonita.", "Dorar la carne ya deshebrada antes de echar el caldo le da un sabor mucho más intenso."],
        "variations": ["Hazlo tipo tinga con un poco de chipotle.", "Usa flor de calabaza si es temporada."]
    },
    "ensalada-cobb-healthy": {
        "ingredients": ["Pechuga de pollo a la plancha", "Huevo cocido", "Aguacate", "Tocino de pavo crujiente", "Queso azul o panela"],
        "steps": [
            "1. El Pollo ideal: Cocina la pechuga y córtala en cubitos pequeños. Deja que se enfríe.",
            "2. Tocino sin grasa: Pon el tocino de pavo en un sartén frío hasta que esté muy crujiente. Sécalo bien con papel.",
            "3. Picar con orden: Corta el aguacate, el huevo y el queso en cuadritos parejos.",
            "4. Armar por líneas: En un plato grande, pon una base de lechuga. Encima, coloca los ingredientes en filas de colores: una de pollo, una de huevo, una de aguacate, etc.",
            "5. El aderezo: Mezcla yogur griego con un poco de vinagre y pimienta. Báñalo justo antes de comer."
        ],
        "chefSecrets": ["El secreto visual es el orden; no revuelvas la ensalada hasta que la vayas a probar.", "Usa huevo que haya hervido exactamente 9 minutos para que la yema esté perfecta."],
        "variations": ["Usa camarones en lugar de pollo.", "Agrégale granos de granada para un toque dulce."]
    },
    "bowl-salmon-mango-fresco": {
        "ingredients": ["Salmón en cubos", "Mango maduro", "Pepino", "Arroz de coliflor", "Salsa de soja"],
        "steps": [
            "1. Base ligera: Saltea el arroz de coliflor solo 2 minutos para que esté tibio y crujiente.",
            "2. El Salmón: Cubre los cubos de salmón con soja y limón. Déjalos marinar 5 minutos.",
            "3. Fruta y Verdura: Corta el mango y el pepino en cubos medianos.",
            "4. Montaje: Pon el arroz de coliflor al fondo. Reparte el salmón, el mango y el pepino por secciones.",
            "5. Toque final: Echa semillas de sésamo y un poco de cilantro picado arriba."
        ],
        "chefSecrets": ["Usa mango ataulfo, es el más dulce y suave para este bowl.", "Si quieres un toque picante, ponle unas rodajas de chile serrano."],
        "variations": ["Usa atún fresco en lugar de salmón.", "Acompaña con rodajas de rábano."]
    },
    "ensalada-cesar-pro": {
        "ingredients": ["Lechuga orejona", "Pechuga de pollo", "Queso parmesano real", "Yogur griego (para el aderezo)", "Anchoas (opcional)"],
        "steps": [
            "1. Lechuga crujiente: Lava y seca muy bien la lechuga. Rómpela con las manos, no con cuchillo, para que no se oxide.",
            "2. El aderezo Master: Licúa yogur griego, un chorrito de limón, un diente de ajo pequeño y un poco de pimienta. Es mil veces más sano que el de bote.",
            "3. El Pollo: Haz tiras delgadas de pechuga y dóralas bien.",
            "4. Mezclado: En un tazón grande, baña la lechuga con el aderezo y revuelve bien para que cada hoja se pinte de blanco.",
            "5. Decorar: Pon el pollo arriba y muchas lascas de queso parmesano."
        ],
        "chefSecrets": ["Usa queso parmesano de bloque y rállalo tú mismo; el sabor es mucho más potente.", "Ponle unos garbanzos tostados en lugar de crotones de pan."],
        "variations": ["Hazla con tiras de salmón ahumado.", "Agrégale corazones de alcachofa."]
    },
    "pollo-thai-curry-verde": {
        "ingredients": ["1 Pechuga de pollo en cubos", "Pasta de curry verde", "Leche de coco de lata", "Calabacín y ejotes", "Albahaca tailandesa"],
        "steps": [
            "1. Despertar la pasta: Pon una cucharada de la pasta de curry en un sartén caliente con la parte sólida de la leche de coco. Revuelve hasta que huela increíble.",
            "2. Sellar pollo: Echa el pollo y revuelve para que se pinte de verde. No lo cuezas todo, solo séllalo.",
            "3. El caldo cremoso: Echa el resto de la leche de coco y un chorrito de agua. Deja que hierva suavemente.",
            "4. Vegetales verdes: Agrega el calabacín y los ejotes. Cocina solo 5 minutos para que sigan crujientes.",
            "5. Toque fresco: Apaga el fuego y echa mucha albahaca fresca. El aroma es lo que define este plato."
        ],
        "chefSecrets": ["Usa leche de coco de lata, no de caja; la de lata es mucho más cremosa para currys.", "Si no tienes albahaca tailandesa, usa albahaca normal con un toque de ralladura de limón."],
        "variations": ["Hazlo con camarones.", "Úsalo con tofu en lugar de pollo."]
    },
    "paella-coliflor-elite": {
        "ingredients": ["1 Coliflor grande rallada", "Mezcla de mariscos (camarón, calamar)", "Pimiento rojo picado", "Azafrán o pimentón", "Caldo de pescado"],
        "steps": [
            "1. El falso arroz: Ralla la coliflor hasta que parezcan granos de arroz. Sécalos muy bien con un paño.",
            "2. El sofrito: Saltea los mariscos con ajo y pimiento rojo. Retira los mariscos y reserva.",
            "3. Tostar la coliflor: En el mismo sartén, echa la coliflor rallada y el azafrán. Revuelve hasta que huela a tostado.",
            "4. Hidratar: Echa un poco de caldo de pescado. Solo lo suficiente para que la coliflor se ablande, no queremos que se deshaga.",
            "5. Decorar: Regresa los mariscos arriba, ponle rodajas de limón y deja que repose 2 minutos fuera del fuego."
        ],
        "chefSecrets": ["No tapes el sartén mientras cocinas la coliflor o soltará mucha agua y no parecerá arroz.", "El azafrán es lo que le da ese color amarillo rey tan elegante."],
        "variations": ["Hazla valenciana con pollo y ejotes.", "Usa champiñones para una versión vegetariana."]
    },
    "atun-teriyaki-master": {
        "ingredients": ["2 Filetes de atún", "Salsa de soja baja en sodio", "Jengibre y ajo", "Stevia (pizca)", "Semillas de sésamo"],
        "steps": [
            "1. Marinada exprés: Mezcla la soja, jengibre rallado, ajo picadito y la stevia. Baña el atún.",
            "2. Fuego infernal: Calienta un sartén hasta que casi salga humo. Pon el atún sin nada de la marinada.",
            "3. El sellado: Solo 1 minuto por lado. Queremos que el centro esté crudo y rojo para que esté suave.",
            "4. Glaseado: Baja el fuego al mínimo y echa la marinada que sobró al sartén. Deja que se espese 30 segundos sobre el pescado.",
            "5. Servir: Corta en láminas y baña con el glaseado que quedó en el sartén. Espolvorea sésamo arriba."
        ],
        "chefSecrets": ["Séca el atún con papel antes de ponerle la marinada para que el sabor entre mejor.", "Usa un cuchillo muy afilado para que las láminas queden perfectas al cortar."],
        "variations": ["Usa salmón si prefieres pescado más graso.", "Sírvelo sobre una cama de pepinos."]
    },
    "pollo-romero-maestro": {
        "ingredients": ["1 Pechuga de pollo", "Romero fresco", "Ajo", "Aceite de oliva", "Limón"],
        "steps": [
            "1. Perforar sabor: Haz unos cortes profundos en la pechuga para que el romero y el ajo entren hasta el centro.",
            "2. El marinado: Mezcla las ramitas de romero picadas con el aceite y el ajo. Frota bien el pollo.",
            "3. Sellado inicial: Ponlo en el sartén muy caliente para que se dore la parte de afuera.",
            "4. Cocción tapada: Baja el fuego y tapa el sartén. El vapor del jugo de las hierbas cocinará el pollo por dentro manteniéndolo muy suave.",
            "5. Finalizar: Un chorrito de limón al final y ¡listo!"
        ],
        "chefSecrets": ["Usa romero fresco si puedes, el seco es un poco más amargo.", "Si el pollo está muy grueso, ábrelo tipo mariposa para que se cocine rápido."],
        "variations": ["Usa tomillo en lugar de romero.", "Acompaña con calabacitas asadas."]
    },
    "medallones-pavo-hierbas": {
        "ingredients": ["4 Medallones de pechuga de pavo", "Hierbas de olor (laurel, tomillo)", "Vino blanco (pizca)", "Pebre o pimienta"],
        "steps": [
            "1. Preparar carne: Salpimenta los medallones por ambos lados.",
            "2. Sellar: Ponlos en un sartén con una gota de aceite hasta que estén doraditos por fuera.",
            "3. Desglasar: Echa un chorrito de vino blanco al sartén caliente. Revuelve para que se suelte el sabor pegado de la carne.",
            "4. Infusionar: Agrega las hierbas y un poco de agua. Tapa y deja que reduzca el líquido a fuego muy lento.",
            "5. Servir: El pavo debe verse brillante y oler a campo. ¡Una cena ligera perfecta!"
        ],
        "chefSecrets": ["El pavo se seca más rápido que el pollo, así que no le quites el ojo del sartén.", "Déjalo reposar un minuto antes de servir para que se asienten los jugos."],
        "variations": ["Hazlo con trozos de filete de cerdo magro.", "Agrégale unos champiñones al caldo."]
    },
    "fajitas-pollo-healthy": {
        "ingredients": ["Pechuga en tiritas", "Cebolla", "Pimiento verde y rojo", "Sazonador para fajitas (sin azúcar)"],
        "steps": [
            "1. Saltear vegetales: Pon la cebolla y los pimientos en un sartén hasta que estén apenas suaves y dorados de las orillas.",
            "2. El Pollo: Echa las tiritas de pollo y el sazonador. Revuelve fuerte a fuego alto.",
            "3. Integrar: Mezcla todo bien. Queremos que el pollo se dore un poco pero que los vegetales no se deshagan.",
            "4. Color: Verás que los pimientos se ponen brillantes y el pollo toma un color café rico.",
            "5. Presentar: Sirve caliente en un plato, puedes ponerle unas gotas de salsa verde arriba."
        ],
        "chefSecrets": ["Corta las tiras de pollo y verduras del mismo ancho para que se vea muy profesional.", "Usa un sartén de hierro si tienes, le da un sabor ahumado increíble."],
        "variations": ["Ponles un poco de queso panela rallado al final.", "Usa hojas de lechuga en lugar de tortillas."]
    },
    "trucha-almendras-pro": {
        "ingredients": ["1 Filete de trucha fresa", "Láminas de almendra", "Diente de ajo", "Mantequilla o aceite de coco", "Limón"],
        "steps": [
            "1. Tostar almendras: Pon las láminas de almendra en un sartén seco (sin aceite). Cuídalas mucho, en cuanto se vean color canela saca las del sartén porque se siguen cociendo con el calor residual.",
            "2. Sellar trucha: Pon la trucha en el mismo sartén con un poco de aceite. Empieza por el lado de la piel.",
            "3. Baño de ajo: Echa el ajo picadito y deja que se dore apenas. El olor es lo mejor de este paso.",
            "4. Unir sabores: Regresa las almendras tostadas al sartén sobre la trucha.",
            "5. Finalizar: Apaga y echa un chorrito de limón. El toque cítrico corta la grasa de la almendra perfectamente."
        ],
        "chefSecrets": ["La trucha es más delicada que el salmón; no la cocines más de 3 minutos por lado.", "Si puedes, deja que las almendras se doren con un poquito de mantequilla para un sabor 'meunière' clásico."],
        "variations": ["Hazlo con cualquier pescado blanco.", "Usa nuez pecana picada en lugar de almendras."]
    },
    "pulpo-grill-zen": {
        "ingredients": ["Tentáculos de pulpo cocidos", "Paprika (pimentón)", "Aceite de oliva virgen", "Sal de grano", "Ajo"],
        "steps": [
            "1. Secar el pulpo: Es vital que el pulpo esté bien seco antes de ir al fuego para que se dore y no se vaporice.",
            "2. El adobo rápido: Mezcla aceite, ajo picado y mucha paprika. Baña los tentáculos.",
            "3. Fuego máximo: Pon el pulpo en un sartén o grill muy caliente. Déjalo que se marquen las rejillas del grill, unos 2 minutos por cada lado.",
            "4. Textura: Debe sentirse firme por fuera y muy suave por dentro.",
            "5. Presentación: Sirve con un hilo de aceite fresco y pimentón extra arriba. Se verá como de restaurante de lujo."
        ],
        "chefSecrets": ["Usa pulpo que ya haya sido congelado; esto rompe las fibras y asegura que esté siempre suave.", "Si lo haces en sartén, no lo muevas hasta que se forme la costra dorada."],
        "variations": ["Sírvelo sobre una cama de puré de coliflor.", "Ponle unas gotitas de vinagre balsámico."]
    },
    "brochetas-camaron-piña": {
        "ingredients": ["Camarones grandes limpios", "Cubos de piña fresca", "Pimiento rojo-cebolla morada", "Palitos para brocheta"],
        "steps": [
            "1. El intercalado: Ensarta un camarón, luego piña, luego pimiento y así hasta llenar el palito.",
            "2. Sazonar: Ponles sal, pimienta y un toque de jengibre en polvo.",
            "3. La plancha: Pon las brochetas en el sartén bien caliente. La piña se va a caramelizar con su propia azúcar.",
            "4. Cocción rápida: Los camarones están listos en solo 2 o 3 minutos.",
            "5. Brillo: Pincela con un poco de soja baja en sodio al final para que brillen."
        ],
        "chefSecrets": ["No uses piña de lata, la piña fresca es ácida y aguanta mucho mejor el calor.", "Si usas palitos de madera, remójalos un poco en agua para que no se quemen."],
        "variations": ["Hazlas con trozos de pollo.", "Usa durazno en lugar de piña."]
    },
    "pollo-curry-especial": {
        "ingredients": ["1 Pechuga de pollo en cubos", "Curry en polvo", "Yogur griego (secreto)", "Cebolla y ajo", "Manzana picada"],
        "steps": [
            "1. Base aromática: Saltea la cebolla y el ajo hasta que estén doraditos. Echa el pollo y sella por todos lados.",
            "2. El toque dulce: Agrega la manzana picadita. El azúcar natural de la manzana balancea el picante del curry perfectamente.",
            "3. Las especias: Echa el curry y revuelve bien para que el pollo se pinte de amarillo. Deja que huela fuerte en el sartén un minuto.",
            "4. Cremoso saludable: Apaga el fuego y echa un par de cucharadas de yogur griego. Revuelve hasta que se forme una salsa espesa y suave.",
            "5. Servir: Acompaña con un poco de arroz de coliflor o quinoa."
        ],
        "chefSecrets": ["No eches el yogur con el fuego prendido muy alto o se puede cortar. El calor residual es suficiente.", "Usa un curry de buena calidad para un aroma profundo."],
        "variations": ["Agrégale unos chícharos al final.", "Usa leche de coco en lugar de yogur para una versión vegana."]
    },
    "pollo-champiñones-silk": {
        "ingredients": ["1 Pechuga de pollo", "Champiñones fileteados", "Caldo de pollo", "Ajo", "Hierbabuena"],
        "steps": [
            "1. Dorar pollo: Sella la pechuga entera en el sartén hasta que tenga un color café bonito. Saca y reserva.",
            "2. El sofrito de hongos: En el mismo sartén, echa los champiñones con el ajo. Deja que suelten su agua y se doren un poco.",
            "3. La reducción: Regresa el pollo, echa el caldo y deja que hierva suavemente hasta que el caldo se reduzca a la mitad.",
            "4. Aroma fresco: Pica la hierbabuena y échala al final. El aroma es increíble.",
            "5. Servir: El pollo debe estar muy jugoso después de bañarse en el jugo de los champiñones."
        ],
        "chefSecrets": ["No laves los champiñones con agua, límpialos con un trapo húmedo para que no absorban líquido de más.", "Usa fuego medio-alto para que los champiñones se doren y no se cuezan en su jugo."],
        "variations": ["Usa setas o portobello.", "Ponle un chorrito de vino blanco al caldo."]
    },
    "pollo-hierbas-pro": {
        "ingredients": ["1 Filete de pechuga", "Mix de hierbas secas (orégano, tomillo, albahaca)", "Aceite de oliva", "Limón"],
        "steps": [
            "1. Costra de sabor: Mezcla todas las hierbas con sal y pimienta. Cubre el pollo totalmente con esta mezcla como si fuera un empanizado de puras hierbas.",
            "2. El sartén: Pon un poco de aceite y coloca el pollo. Deja que las hierbas se tuesten un poco, eso activa su aroma.",
            "3. Cocción uniforme: Tapa el sartén por 3 minutos de cada lado.",
            "4. Jugosidad: Verás que el pollo se infla un poquito al retener sus jugos dentro de la costra de hierbas.",
            "5. Final: Un toque de limón arriba justo antes de sacar del fuego."
        ],
        "chefSecrets": ["Usa hierbas de buena calidad; si el orégano ya no huele, mejor tíralo y compra nuevo.", "Presiona las hierbas contra la carne con la mano para que no se caigan en el sartén."],
        "variations": ["Hazlo con filete de pavo.", "Acompáñalo con una ensalada fresca."]
    },
    "roast-beef-ligero": {
        "ingredients": ["1 Trozo de carne de res (sirloin o lomo)", "Ajo en polvo y pimienta", "Hierbas secas", "Mostaza de Dijon (opcional)"],
        "steps": [
            "1. Atemperar: Saca la carne del refri una hora antes de cocinarla. Si está fría por dentro, no se cocerá parejo.",
            "2. El sello térmico: Unta la carne con mostaza y especias. Ponla en un sartén MUY caliente para sellar todos los lados hasta que se vea oscura.",
            "3. Horno suave: Mete la carne al horno a 160 grados. Queremos una cocción lenta para que quede rosada por dentro.",
            "4. El punto: Saca la carne cuando llegue a 55 grados internos (término medio). Se seguirá cociendo sola afuera.",
            "5. Reposo sagrado: Tapa con aluminio y deja reposar 20 minutos antes de cortarla. Esto hace que sea extra jugosa."
        ],
        "chefSecrets": ["Usa un hilo de cocina para amarrar la carne y que mantenga una forma bonita al hornear.", "Corta rebanadas lo más delgadas posible para que se deshagan en la boca."],
        "variations": ["Sírvelo frío en sándwiches de pan keto.", "Acompaña con una salsa de rábano picante."]
    },
    "carne-en-su-jugo-pro": {
        "ingredients": ["Bistec de res en trocitos", "Tocino de pavo picado", "Cebollitas cambray", "Frijoles de la olla", "Salsa verde"],
        "steps": [
            "1. El tocino: Dora el tocino de pavo en una olla grande hasta que esté crujiente. Reserva la grasita que soltó.",
            "2. Sellar carne: En esa misma olla, echa la carne y las cebollitas enteras. Deja que se doren muy bien.",
            "3. El baño verde: Echa la salsa verde y suficiente caldo de frijol para cubrir todo.",
            "4. Cocción lenta: Deja que hierva unos 15 minutos para que la carne se ponga súper suave y el caldo espese.",
            "5. Final: Regresa el tocino y sirve con frijoles enteros arriba. ¡Es un sabor increíble!"
        ],
        "chefSecrets": ["Usa tomatillos verdes frescos para la salsa; el sabor ácido es lo que hace especial este plato.", "No le pongas sal hasta el final, el tocino y la salsa ya tienen mucha."],
        "variations": ["Agrégale cuadritos de aguacate al servir.", "Usa bistec de pollo para una versión más ligera."]
    },
    "goulash-saludable-zen": {
        "ingredients": ["Carne de res en cubos", "Pimentón dulce y picante", "Cebolla mucha", "Pimiento rojo", "Caldo de res"],
        "steps": [
            "1. La base de cebolla: Pica mucha cebolla y sofríela a fuego muy bajo hasta que esté casi transparente.",
            "2. Sellar carne: Sube el fuego y echa la carne. Queremos que se dore con la cebolla.",
            "3. El pimentón: Echa mucho pimentón (paprika) y revuelve rápido. No dejes que se queme o se pondrá amargo.",
            "4. Caldo y tiempo: Cubre con el caldo y el pimiento rojo picado. Tapa la olla y deja que se cocine por 45 minutos.",
            "5. Textura: La carne debe estar tan suave que se rompa con la cuchara. El caldo debe estar rojo y espeso."
        ],
        "chefSecrets": ["Usa pimentón húngaro si lo encuentras, hace toda la diferencia en el color y sabor.", "Agrégale una cucharada de vinagre de manzana al caldo para resaltar los sabores."],
        "variations": ["Sírvelo sobre puré de coliflor.", "Ponle una cucharada de yogur griego arriba."]
    },
    "ceviche-blanco-acapulco": {
        "ingredients": ["Filete de pescado blanco en cubos", "Limón a manos llenas", "Cebolla morada", "Cilantro y chile serrano", "Un toque de refresco de lima (opcional/light)"],
        "steps": [
            "1. Curado en frío: Pon los cubos de pescado en un bowl de vidrio (nunca de metal) y báñalos en jugo de limón. Déjalos en el refri 20 minutos hasta que se vean blancos.",
            "2. El crujiente: Pica la cebolla, el serrano y el cilantro muy finito.",
            "3. La mezcla: Escurre un poco del exceso de limón del pescado y echa las verduras.",
            "4. El secreto de Acapulco: Añade un chorrito de jugo de naranja o refresco de lima light. Ese toque dulce balancea la acidez del limón.",
            "5. Servir helado: Acompaña con tostadas de nopal horneadas y unas rebanadas de aguacate."
        ],
        "chefSecrets": ["Ponle un poco de aceitunas picadas para un sabor más costeño auténtico.", "El secreto es que el pescado esté súper fresco, casi que huela a mar."],
        "variations": ["Hazlo con champiñones para una versión vegana.", "Usa camarón cocido."]
    },
    "pescado-veracruzana-pro": {
        "ingredients": ["Filete de pescado rojo o blanco", "Salsa de tomate casera", "Aceitunas y alcaparras", "Chiles largos (güeros)"],
        "steps": [
            "1. Sellar pescado: Pasa el filete por el sartén caliente solo para darle color. Reserva.",
            "2. El guisado: Sofríe cebolla y ajo. Agrega la salsa de tomate, las aceitunas y las alcaparras.",
            "3. Aroma de puerto: Echa los chiles largos y un poco de orégano. Deja que hierva suavemente.",
            "4. Integrar: Regresa el pescado a la salsa y baña con cuidado.",
            "5. Finalizar: Tapa el sartén y deja 3 minutos. El pescado terminará de cocerse en el vapor de la salsa."
        ],
        "chefSecrets": ["Usa chiles güeros en vinagre; ese caldito del vinagre del chile es el alma de la Veracruzana.", "No le pongas mucha sal, las aceitunas y alcaparras ya son muy saladas."],
        "variations": ["Sírvelo con arroz de coliflor.", "Usa pechuga de pollo cortada delgada."]
    },
    "tacos-ensenada-healthy": {
        "ingredients": ["Tiras de pescado", "Harina de almendra (para el rebozado)", "Col picada", "Aderezo de chipotle-yogur"],
        "steps": [
            "1. Rebozado ligero: Pasa las tiras de pescado por huevo batido y luego por harina de almendra con un poco de polvo para hornear.",
            "2. Aire o Horno: Mételos a la freidora de aire a 200 grados por 10 minutos. Quedarán crujientes sin la grasa del aceite.",
            "3. El aderezo: Mezcla yogur griego con chipotle molido. Es la gloria.",
            "4. La ensalada: Pica col blanca y morada y mézclalas con un poco de limón.",
            "5. Armado: Pon el pescado crujiente en una tortilla de nopal caliente, echa mucha col y corona con el aderezo de chipotle."
        ],
        "chefSecrets": ["Ponle una pizca de orégano a la harina de almendra para un sabor más auténtico de Ensenada.", "Sirve con muchos limones al lado."],
        "variations": ["Hazlo con camarones.", "Usa coliflor en lugar de pescado para tacos de 'coliflor capeada'."]
    },
    "hummus-pimiento-asado": {
        "ingredients": ["2 Tazas de garbanzos cocidos", "1 Pimiento rojo asado", "Tahini (crema de sésamo)", "Jugo de limón", "Ajo"],
        "steps": [
            "1. Asar el pimiento: Pon el pimiento directo al fuego hasta que la piel esté negra. Mételo en una bolsa de plástico 5 minutos, pélalo y quítale las semillas.",
            "2. El procesado: Echa los garbanzos, el pimiento asado, el tahini y el ajo en la licuadora.",
            "3. La emulsión: Licúa y echa un chorrito de aceite de oliva poco a poco hasta que se vea como una crema muy suave.",
            "4. Sabor final: Agrega el limón y la sal. Dale una última licuada rápida.",
            "5. Servir: Ponlo en un plato con un hueco en medio, echa más aceite de oliva y un poco de pimentón arriba."
            "3. El Tomate: Agrega el tomate picado al último para que no suelte tanta agua.",
            "4. Acidez: Echa el jugo de limón y revuelve suavemente.",
            "5. Presentar: Sírvelo con rábanos pelados o chips de jícama para dipear."
        ],
        "chefSecrets": ["Deja el hueso del aguacate dentro del guacamole para que tarde más en ponerse negro.", "Usa sal de grano; los cristalitos de sal que explotan en la boca son la clave."],
        "variations": ["Agrégale cubitos de mango para un toque tropical.", "Ponle un poco de queso panela desmoronado arriba."]
    },
    "chips-camote-horno": {
        "ingredients": ["2 Camotes medianos", "Aceite de coco o oliva", "Sal marina", "Canela o pimentón"],
        "steps": [
            "1. Corte de papel: Corta el camote en rodajas MUY delgadas. Si tienes una mandolina, úsala.",
            "2. El secado: Seca cada rodaja con papel de cocina. Si tienen humedad, nunca se pondrán crujientes en el horno.",
            "3. Barnizar: Pon las rodajas en una charola y barniza con un poco de aceite.",
            "4. Horno bajo: Cocina a 150 grados por unos 30-40 minutos. Voltéalas a la mitad del tiempo.",
            "5. Enfriar: Saca las charolas y deja que se enfríen totalmente. Recién salidas del horno estarán suaves, pero al enfriarse se pondrán como chips de bolsa."
        ],
        "chefSecrets": ["No amontones las rodajas en la charola, dales su espacio para que el aire circule.", "Espolvorea la sal justo al salir del horno para que se pegue bien."],
        "variations": ["Hazlas de calabacita.", "Úsalas para acompañar tu hummus."]
    },
    "pescado-vapor-zen": {
        "ingredients": ["1 Filete de pescado blanco", "Jengibre en tiras", "Cebollín", "Salsa de soja baja en sodio", "Gotas de aceite de sésamo"],
        "steps": [
            "1. Preparar la cama: Coloca el pescado sobre un plato que quepa en tu vaporera. Ponle las tiras de jengibre encima.",
            "2. El vapor: Cocina al vapor solo por 8-10 minutos. El jengibre va a perfumar toda la carne.",
            "3. El baño final: Mientras está caliente, echa un chorrito de soja y el aceite de sésamo.",
            "4. El toque verde: Ponle mucho cebollín picado arriba.",
            "5. Servir: Es la cena más ligera y pura que puedes comer, llena de proteínas y cero grasa."
        ],
        "chefSecrets": ["Si no tienes vaporera, usa una olla con un poco de agua y un colador de metal arriba (que el agua no toque el colador).", "Usa un pescado como el lenguado o la tilapia para que sea muy suave."],
        "variations": ["Agrégale unas ramas de cilantro.", "Hazlo con pechuga de pollo cortada muy fina."]
    },
    "pechuga-mostaza-saludable": {
        "ingredients": ["1 Milanesa de pechuga de pollo", "Mostaza de Dijon o normal", "Curcuma", "Ajo", "Yogur griego (pizca)"],
        "steps": [
            "1. La mezcla: Revuelve la mostaza con el ajo picado, la cúrcuma y una cucharada de yogur griego.",
            "2. Barnizar: Cubre el pollo con esta mezcla por ambos lados. No necesitas sal extra, la mostaza ya tiene sabor potente.",
            "3. El sartén: Pon el pollo en un sartén tibio. No pongas el fuego muy alto para que la mostaza no se queme antes de que el pollo se cueza.",
            "4. Cocción lenta: Deja que se forme una costrita de mostaza dorada.",
            "5. Finalizar: Sirve con una ensalada de espinacas. El sabor es fuerte, rico y muy amigable con tu azúcar."
        ],
        "chefSecrets": ["Usa mostaza de grano (Old Style) para una textura más gourmet.", "Deja marinar el pollo en la mostaza 10 minutos antes de cocinar si tienes tiempo."],
        "variations": ["Hazlo con deditos de pavo.", "Úsalo para rellenar wraps de lechuga."]
    },
    "salpicon-pollo-master": {
        "ingredients": ["Pechuga de pollo deshebrada", "Cebolla morada en tiritas", "Rábano picado", "Lechuga", "Vinagre de manzana y orégano"],
        "steps": [
            "1. Mezcla madre: En un bowl grande, mezcla la cebolla morada con el vinagre de manzana, sal y orégano. Deja que la cebolla se ponga rosada (se curta).",
            "2. Integrar pollo: Echa el pollo deshebrada frío y revuelve bien para que chupe el vinagre.",
            "3. Los crujientes: Agrega el rábano picadito y la lechuga en tiras.",
            "4. Aguacate: Ponle cubitos de aguacate al final para darle cremosidad.",
            "5. Servir fresco: Es una cena fría deliciosa que puedes dejar preparada desde la mañana."
        ],
        "chefSecrets": ["El secreto del salpicón es el orégano; usa uno que huela mucho.", "Usa un poco del caldo donde cociste el pollo para que no esté muy seco."],
        "variations": ["Hazlo de res deshebrada.", "Sírvelo sobre tostadas de nopal."]
    },
    "sopa-lentejas-pro": {
        "ingredients": ["2 Tazas de lentejassecas", "Tocino de pavo", "Plátano macho (secreto)", "Zanahoria y apio", "Salsa de tomate"],
        "steps": [
            "1. Remojar: Deja las lentejas en agua toda la noche. Esto hace que se cuezan rápido y no te inflen la panza.",
            "2. El sofrito: Dora el tocino de pavo y las verduras. Echa la salsa de tomate.",
            "3. Cocción total: Agrega las lentejas y suficiente agua. Deja que hierva hasta que estén muy suaves.",
            "4. El toque gourmet: Echa cubitos de plátano macho fritos (con poco aceite). El dulce con lo salado de la lenteja es otro nivel.",
            "5. Finalizar: Sirve bien caliente con un poco de perejil picado arriba."
        ],
        "chefSecrets": ["Licúa una taza de las lentejas ya cocidas y regrésala a la olla; esto hará que el caldo sea espesito y muy rico.", "Ponle una rama de cilantro mientras hierve para un aroma increíble."],
        "variations": ["Hazla vegetariana omitiendo el tocino.", "Agrégale cubitos de queso panela."]
    },
    "crema-brocoli-silk": {
        "ingredients": ["1 Brócoli grande", "Leche de almendra o coco (sin azúcar)", "Queso crema light o yogur griego", "Cebolla y ajo"],
        "steps": [
            "1. Vapor: Cuece el brócoli solo al vapor por unos 5 minutos. No queremos que pierda su color verde brillante.",
            "2. Sofrito base: Saltea la cebolla y el ajo con una gota de aceite.",
            "3. Licuado Master: Echa el brócoli, el sofrito, la leche vegetal y el queso crema a la licuadora. Dale con todo hasta que esté súper sedosa.",
            "4. Temperar: Regresa a la olla y calienta a fuego muy bajo. No dejes que hierva fuerte o perderá el color.",
            "5. Servir: Ponle unas ramitas de brócoli crudo muy chiquitas arriba para decorar."
        ],
        "chefSecrets": ["Si le pones una pizca de nuez moscada, el sabor se vuelve mucho más elegante y fino.", "Usa solo las flores del brócoli para una crema más suave; el tallo puedes usarlo para caldos."],
        "variations": ["Hazla de calabacita o espinacas.", "Ponle unas almendras tostadas arriba."]
    },
    "caldo-tlalpeño-healthy": {
        "ingredients": ["Pechuga de pollo cocida", "Garbanzos", "Chile chipotle en adobo", "Zanahoria y ejotes", "Aguacate"],
        "steps": [
            "1. El fondo: Usa caldo de pollo natural (no de cubito). Ponlo a hervir con zanahoria y ejotes picados.",
            "2. Sabor chipotle: Echa un chile chipotle entero. Si quieres que pique mucho, ábrelo; si no, déjalo entero solo para el aroma.",
            "3. Proteína: Agrega el pollo deshebrado y los garbanzos cocidos.",
            "4. El cierre mágico: Justo antes de servir, echa ramitas de epazote o cilantro.",
            "5. Servir: Acompaña con cubos de aguacate fresco y unas gotas de limón."
        ],
        "chefSecrets": ["El secreto del Tlalpeño es el epazote; búscalo fresco para un sabor auténtico de fonda mexicana.", "Ponle unas gotitas de aceite de oliva arriba al servir para un brillo precioso."],
        "variations": ["Usa pavo en lugar de pollo.", "Agrégale un poco de queso panela en cubitos."]
    },
    "tacos-bistec-saludables": {
        "ingredients": ["300g de bistec de res picado", "Tortillas de nopal", "Cebolla y cilantro", "Salsa roja asada"],
        "steps": [
            "1. El picado: Corta el bistec en trozos muy chiquitos. El secreto de un buen taco es que la carne se cocine rápido.",
            "2. El sartén caliente: Pon el bistec en el sartén con una pizca de sal. No le pongas aceite, deja que se dore en su jugo.",
            "3. Cebolla asada: Echa media cebolla picada al mismo sartén para que se caramelice con la carne.",
            "4. Tortillas: Calienta las tortillas de nopal hasta que estén bien suaves y un poco infladas.",
            "5. Armado: Pon mucha carne, cebolla y cilantro frescos. ¡Es el sabor de la calle pero en casa y sano!"
        ],
        "chefSecrets": ["Ponle unas gotas de jugo de naranja a la carne mientras se dora para que esté extra suave.", "Usa un sartén bien caliente para que la carne se selle y no se suelte su jugo."],
        "variations": ["Hazlo con carne de cerdo magra.", "Sírvelos en hojas de lechuga."]
    },
    "hamburguesa-pan-nube": {
        "ingredients": ["150g Carne para hamburguesa magra", "Pan de nube (hecho de huevo y queso crema)", "Queso panela", "Lechuga y tomate"],
        "steps": [
            "1. La carne: Forma el círculo de la carne y sazona solo con sal y pimienta. Haz un pequeño hueco en el centro para que no se infle.",
            "2. Cocción: Pásala por el sartén hasta que esté bien dorada por fuera y jugosa por dentro.",
            "3. Queso que estira: Pon la rebanada de queso panela arriba para que se suavice con el calor de la carne.",
            "4. El Pan: Usa tu pan de nube ya preparado. Ponle un poco de mostaza blanca.",
            "5. Montaje: Pon la lechuga, el tomate y la carne. ¡Una hamburguesa de lujo con casi cero carbohidratos!"
        ],
        "chefSecrets": ["El pan de nube es muy delicado; tuéstalo apenas 10 segundos en el sartén antes de armar tu burger.", "Mézclale un poco de perejil picado a la carne antes de formarla para un sabor más fresco."],
        "variations": ["Usa pechuga de pollo a la plancha.", "Agrégale champiñones salteados."]
    },
    "fajitas-res-fiesta": {
        "ingredients": ["Bistec de res en tiras", "Pimientos de todos los colores", "Cebolla morada", "Pizca de comino"],
        "steps": [
            "1. Vegetales brillantes: Saltea la cebolla y los pimientos a fuego muy fuerte hasta que las orillas estén negras pero el centro crujiente.",
            "2. La Carne: Echa las tiras de res y el comino. Revuelve rápido para que todo se integre.",
            "3. Aroma de fiesta: Echa un chorrito de agua o caldo para que el vapor termine de ablandar los pimientos.",
            "4. Color: Verás que los jugos de la carne pintan todos los vegetales de un dorado precioso.",
            "5. Servir: Ponlo al centro de la mesa en un plato caliente. ¡Huele increíble!"
        ],
        "chefSecrets": ["Usa pimientos de tres colores diferentes para que el plato se vea muy llamativo.", "No muevas la carne al principio para que se dore bien en lugar de hervirse."],
        "variations": ["Hazlas con tiras de pavo.", "Acompaña con un poco de guacamole casero."]
    },
    "cerdo-salsa-chile-zen": {
        "ingredients": ["Trocitos de lomo de cerdo magro", "Chile ancho y guajillo", "Ajo y cebolla", "Vinagre de manzana"],
        "steps": [
            "1. Sellar la carne: Pon el cerdo en el sartén muy caliente hasta que todos los cubitos estén bien dorados por fuera. Reserva.",
            "2. La Salsa Pro: Tuesta los chiles en el sartén un minuto y luego licúalos con ajo, cebolla y un chorrito de vinagre.",
            "3. Guisado: Echa la salsa sobre la carne en el sartén. Baja el fuego al mínimo.",
            "4. Infusión: Deja que hierva 10 minutos. Verás que la salsa se pone roja oscura y espesa.",
            "5. Finalizar: Sirve con una cama de nopales asados. El sabor es fuerte pero limpio, perfecto para la cena."
        ],
        "chefSecrets": ["El vinagre de manzana ayuda a ablandar las fibras del cerdo; úsalo siempre en tus salsas rojas.", "Quítale todas las venas a los chiles antes de licuar para que el sabor sea profundo pero no pique demasiado."],
        "variations": ["Hazlo con trozos de res.", "Agrégale unos cubitos de nopales al guiso."]
    },
    "pollo-limon-gourmet": {
        "ingredients": ["1 Filete de pechuga", "Ralladura y jugo de limón", "Ajo", "Aceite de oliva", "Fécula de maíz (pizca)"],
        "steps": [
            "1. Marinado cítrico: Baña el pollo en el jugo de limón y la ralladura por 5 minutos.",
            "2. El dorado: Pasa el pollo al sartén caliente. Queremos que el limón se caramelice un poco con la carne.",
            "3. La salsita: Echa el resto del jugo de limón al sartén con una pizca de fécula de maíz disuelta en agua fría.",
            "4. Espesar: Mueve en círculos hasta que se forme una salsa brillante que se pegue al pollo.",
            "5. Servir: Decora con rodajas de limón frescas. Es un plato que se ve y sabe a restaurante caro."
        ],
        "chefSecrets": ["Solo ralla la parte amarilla del limón; la parte blanca es muy amarga.", "Usa un sartén de acero inoxidable para que la salsa se pegue un poquito y cree un sabor más intenso."],
        "variations": ["Hazlo con pescado blanco.", "Agrégale unas alcaparras."]
    },
    "lomo-hierbas-pro": {
        "ingredients": ["2 Medallones de lomo de cerdo", "Hierbas de la provenza", "Caldo de pollo", "Ajo machacado"],
        "steps": [
            "1. Sazonar: Cubre los medallones con el mix de hierbas presionando fuerte.",
            "2. Sellar: Déjalos 4 minutos de cada lado en el sartén hasta que estén bien sellados.",
            "3. Reducción: Añade el caldo de pollo y el ajo. Tapa y espera a que el líquido casi desaparezca.",
            "4. Aroma: El olor de las hierbas tostadas bañadas en caldo es la clave de este plato.",
            "5. Finalizar: Déjalo reposar un minuto antes de servir para que el cerdo esté súper jugoso."
        ],
        "chefSecrets": ["El lomo de cerdo es muy magro, así que ten cuidado de no sobrecocerlo o se pondrá duro.", "Usa ajo machacado con todo y piel si quieres un aroma más rústico."],
        "variations": ["Ponle un poco de mostaza al final.", "Usa medallones de res."]
    },
    "arroz-leche-coco-zen": {
        "ingredients": ["1 Taza de arroz de coliflor", "1 Lata de leche de coco", "Canela en vara", "Stevia", "Ralladura de limón"],
        "steps": [
            "1. Infusión Master: Calienta la leche de coco con la canela y la ralladura de limón a fuego muy bajo. Queremos que la leche sepa a postre antes de echar el 'arroz'.",
            "2. El Arroz: Echa el arroz de coliflor rallado. Revuelve bien.",
            "3. Cocción suave: Deja que hierva suavecito por 10 minutos. La coliflor absorberá la leche y se pondrá muy suave.",
            "4. Endulzar: Agrega la stevia al gusto al final.",
            "5. Servir: Espolvorea canela en polvo arriba. ¡Frío sabe exactamente igual al arroz con leche tradicional!"
        ],
        "chefSecrets": ["Lava muy bien el arroz de coliflor antes de cocinarlo para quitarle cualquier sabor fuerte a verdura.", "Si quieres que sea más cremoso, licúa una cucharada de la mezcla ya cocida y regrésala a la olla."],
        "variations": ["Agrégale una pizca de vainilla.", "Ponle unas nueces picadas arriba."]
    },
    "peras-horno-canela": {
        "ingredients": ["2 Peras medianas", "Canela en polvo", "Nueces picadas", "Yogur griego (para acompañar)"],
        "steps": [
            "1. Preparar fruta: Corta las peras a la mitad y quítales el centro con una cuchara. No les quites la cáscara.",
            "2. El relleno: Pon una pizca de canela y un poco de nueces en el hueco que dejaste.",
            "3. Horno: Hornéalas a 180 grados por 20 minutos. El azúcar natural de la pera se va a caramelizar con la canela.",
            "4. Textura: Estarán listas cuando al picarlas con un tenedor se sientan como mantequilla.",
            "5. El toque de frío: Sirve tibio con una cucharada de yogur griego frío a un lado."
        ],
        "chefSecrets": ["Usa peras que no estén muy maduras para que no se deshagan totalmente en el horno.", "Ponle un chorrito de agua al fondo del molde para que las peras no se peguen."],
        "variations": ["Haz lo mismo con manzanas.", "Agrégale una pizca de clavo de olor."]
    },
    "bocaditos-queso-arandanos": {
        "ingredients": ["Queso de cabra o crema light", "Arándanos secos picaditos", "Nuez picada", "Pizca de miel de abeja"],
        "steps": [
            "1. Bolitas de nieve: Forma pequeñas bolitas de queso con las manos. Puedes usar un poco de agua para que no se te pegue el queso.",
            "2. El mix: Mezcla los arándanos y las nueces en un plato plano.",
            "3. Rodado: Pasa cada bolita de queso por el mix hasta que queden bien cubiertas.",
            "4. El toque dulce: Ponle una gota minúscula de miel arriba de cada bolita.",
            "5. Presentación: Sírvelas en una tabla de madera. Son el snack más elegante y sano que existe."
        ],
        "chefSecrets": ["Usa queso muy frío para que sea más fácil formar las bolitas.", "Tuesta las nueces un poco antes de picarlas para resaltar su sabor."],
        "variations": ["Usa pistachos en lugar de nueces.", "Hazlas de queso panela y espinacas."]
    },
    "rollitos-pepino-salmon": {
        "ingredients": ["1 Pepino largo", "Salmón ahumado", "Queso crema light", "Eneldo fresco"],
        "steps": [
            "1. Láminas de pepino: Usa un pelapapas para sacar láminas largas y delgadas de pepino. Sécalas muy bien.",
            "2. Untar: Pon una capa muy delgada de queso crema sobre la lámina de pepino.",
            "3. El Salmón: Coloca una tira de salmón ahumado encima del queso.",
            "4. Rodar: Enrolla con cuidado y asegura con un palillo.",
            "5. Frescura: Ponle una ramita de eneldo fresco arriba justo antes de servir."
        ],
        "chefSecrets": ["Solo usa la parte firme del pepino; las semillas tienen mucha agua y romperán el rollito.", "Usa un salmón de buena calidad que se vea brillante."],
        "variations": ["Hazlo con jamón de pavo.", "Sírvelos con una gota de limón arriba."]
    },
    "garbanzos-crujientes-chili": {
        "ingredients": ["1 Taza de garbanzos cocidos", "Chili en polvo", "Sal y limón", "Aceite de oliva"],
        "steps": [
            "1. Secado profundo: Este es el paso más importante. Seca los garbanzos con un trapo hasta que estén totalmente secos.",
            "2. El sazonado: Mezcla los garbanzos con el aceite, el chili y la sal en un bowl.",
            "3. Horno o Airfryer: Cocina a 200 grados por 20 minutos. Muévelos a la mitad del tiempo.",
            "4. El crujir: Verás que se ponen duros y doraditos como si fueran nueces fritas.",
            "5. Final: Al sacarlos, dales un toque de jugo de limón. ¡Son adictivos!"
        ],
        "chefSecrets": ["Si usas garbanzos de lata, enjuágalos muy bien antes de secarlos.", "Déjalos enfriar dentro del horno apagado con la puerta abierta para que se pongan todavía más crujientes."],
        "variations": ["Hazlos con azúcar de coco y canela para una versión dulce.", "Ponles un poco de ajo en polvo."]
    },
    "huevos-shakshuka-zen": {
        "ingredients": ["2 Huevos", "Salsa de tomate especiada", "Pimiento rojo-cebolla", "Queso feta o panela", "Cilantro"],
        "steps": [
            "1. La base roja: Saltea la cebolla y el pimiento hasta que estén suaves. Echa la salsa de tomate y deja que hierva un poco.",
            "2. El nido: Haz dos huecos en la salsa con una cuchara y echa los huevos ahí con mucho cuidado para que no se rompa la yema.",
            "3. Cocción lenta: Tapa el sartén y baja el fuego. Los huevos se cocerán con el vapor de la salsa.",
            "4. El punto exacto: Apaga el fuego en cuanto la clara se vea blanca pero la yema todavía se mueva un poco al tocarla.",
            "5. Toque final: Desmorona el queso arriba y echa mucho cilantro. Desayuno de reyes."
        ],
        "chefSecrets": ["Ponle un poco de comino a la salsa para ese sabor de medio oriente auténtico.", "Sirve directo en el sartén para que se mantenga caliente hasta el último bocado."],
        "variations": ["Agrégale trozos de berenjena asada.", "Usa claras de huevo en lugar de huevos enteros."]
    },
    "avocado-toast-elite": {
        "ingredients": ["1 Rebanada de pan integral o keto", "1 Aguacate mediano", "Chile quebrado", "Huevo pochado", "Semillas de cáñamo (hemp)"],
        "steps": [
            "1. Toque crujiente: Tuesta tu pan hasta que esté bien duro de afuera pero suave de adentro.",
            "2. Crema verde: Machaca el aguacate en un tazón con sal, limón y la mitad del chile quebrado.",
            "3. El Huevo: Haz un huevo pochado (en agua hirviendo con vinagre) para que la yema esté líquida.",
            "4. Montaje: Unta el aguacate generosamente en el pan, coloca el huevo arriba.",
            "5. Decorar con textura: Echa las semillas de cáñamo y el resto del chile quebrado. Al abrir el huevo, la yema bañará todo el pan."
        ],
        "chefSecrets": ["Frota un diente de ajo crudo sobre el pan recién tostado antes de poner el aguacate; el sabor cambia por completo.", "Usa aguacate Hass, es el más cremoso para untar."],
        "variations": ["Ponle láminas de rábano arriba.", "Hazlo con trozos de salmón ahumado."]
    },
    "panqueques-avena-platano": {
        "ingredients": ["1 Plátano maduro", "1/2 Taza de avena en hojuelas", "1 Huevo", "Canela y vainilla"],
        "steps": [
            "1. Licuado Master: Echa el plátano, la avena, el huevo, la canela y la vainilla a la licuadora. Dale hasta que sea una mezcla espesa.",
            "2. Sartén antiadherente: Pon un poco de aceite de coco y echa círculos pequeños de la mezcla.",
            "3. Las burbujas: Espera a que salgan burbujas pequeñas en la orilla del panqueque antes de voltearlo.",
            "4. El dorado: Voltea y cocina solo un minuto más por el otro lado.",
            "5. Servir: Ponles unas fresas arriba o un chorrito de miel de agave. ¡Son súper esponjosos!"
        ],
        "chefSecrets": ["Deja reposar la mezcla 5 minutos antes de cocinar; la avena se hidratará y los panqueques serán más gorditos.", "Si quieres que sean más nutritivos, agrégale una cucharadita de semillas de lino (linaza)."],
        "variations": ["Agrégale arándanos a la masa mientras se cocinan.", "Hazlos de chocolate echando una cucharada de cacao en polvo a la licuadora."]
    },
    "pozole-veggie-elite": {
        "ingredients": ["Maíz pozolero precocido", "Champiñones y setas", "Chile guajillo y ancho", "Rábanos, lechuga y limón", "Orégano"],
        "steps": [
            "1. La base roja: Licúa los chiles hidratados con ajo y cebolla. Cuélalos y échalos a una olla grande con agua.",
            "2. El maíz: Echa el maíz y deja que hierva hasta que los granos 'florezcan' (se abran como palomitas).",
            "3. Proteína vegetal: Agrega los champiñones y setas en trozos grandes. Se van a impregnar de todo el sabor del caldo.",
            "4. Aroma de hogar: Ponle una rama de epazote y sal. Deja que todo hierva 20 minutos más.",
            "5. El ritual: Sirve con mucha lechuga, rábano picado, orégano y mucho limón. ¡Sabe igualito al de puerco!"
        ],
        "chefSecrets": ["Usa caldo de vegetales en lugar de agua para que el sabor sea mucho más profundo.", "Si quieres que el caldo espese, licúa un poco de los granos de maíz y regrésalos a la olla."],
        "variations": ["Hazlo verde usando tomatillo y chile poblano.", "Agrégale pollo deshebrado si no quieres que sea totalmente vegetariano."]
    },
    "helado-platano-tahini-bio": {
        "ingredients": ["2 Plátanos muy maduros congelados", "1 Cucharada de Tahini (pasta de sésamo)", "Pizca de sal marina", "Nueces picadas"],
        "steps": [
            "1. El secreto frío: Corta los plátanos en rodajas y congélalos toda la noche. Deben estar como piedras.",
            "2. Procesado veloz: Echa los plátanos congelados y el tahini a la licuadora. Dale pulsos rápidos.",
            "3. La magia cremosa: Verás que de repente los trozos de hielo se vuelven una crema sedosa, igualita al helado de máquina.",
            "4. Toque gourmet: Echa la pizca de sal marina. El contraste con el plátano es glorioso.",
            "5. Servir al momento: Ponle nueces arriba y come de inmediato antes de que se derrita."
        ],
        "chefSecrets": ["Si tu licuadora sufre mucho, agrégale una cucharada de leche de almendras para ayudar.", "Usa plátanos que tengan muchas manchas negras; son los más dulces y mejores para helado."],
        "variations": ["Agrégale una cucharada de chocolate en polvo.", "Mézclale trozos de fresas congeladas."]
    },
    "pan-elote-keto-master": {
        "ingredients": ["Harina de almendra", "Huevo", "Esencia de elote (sin azúcar)", "Queso crema light", "Stevia"],
        "steps": [
            "1. Mezcla madre: Bate el queso crema con la stevia y el huevo hasta que esté muy suave.",
            "2. Secos: Agrega la harina de almendra y la esencia de elote. Revuelve con una espátula de forma envolvente.",
            "3. Molde: Pon la mezcla en un molde pequeño engrasado.",
            "4. Horno: Hornea a 180 grados por 25 minutos. El olor a elote recién horneado inundará tu casa.",
            "5. Prueba del palillo: Pica el centro; si sale seco, ya está listo. ¡Esponjoso y delicioso!"
        ],
        "chefSecrets": ["La esencia de elote es la clave para tener el sabor sin los carbohidratos del maíz.", "Ponle un poco de canela arriba antes de hornear para una costrita deliciosa."],
        "variations": ["Agrégale granos de elote reales si tu dieta te lo permite.", "Rellénalo con un poco más de queso crema."]
    },
    "elixir-canela-vinagre-metabolic": {
        "ingredients": ["1 Vaso de agua tibia", "1 Cucharada de vinagre de manzana (con la madre)", "1 Vara de canela", "Gotas de limón"],
        "steps": [
            "1. Infusión templada: Calienta el agua sin que hierva. Pon la vara de canela y deja que suelte su color.",
            "2. El Vinagre: Echa la cucharada de vinagre de manzana. Asegúrate de que tenga ese sedimento turbio abajo (la madre).",
            "3. Vitalidad: Agrega el jugo de limón.",
            "4. El momento ideal: Tómalo 15 minutos antes de tu comida más fuerte.",
            "5. Efecto Zen: Ayuda a que tu azúcar no suba de golpe después de comer. ¡Tu cuerpo te lo agradecerá!"
        ],
        "chefSecrets": ["Usa siempre un popote (pajilla) para cuidar el esmalte de tus dientes del ácido del vinagre.", "Si el sabor es muy fuerte, agrégale un poco más de agua tibia."],
        "variations": ["Ponle una pizca de pimienta cayena para acelerar el metabolismo.", "Usa jengibre fresco rallado en lugar de canela."]
    },
    "trufas-almendra-zen": {
        "ingredients": ["1 Taza de harina de almendras", "2 Cucharadas de mantequilla de almendra", "Cacao en polvo", "Stevia"],
        "steps": [
            "1. Masa base: Mezcla la harina, la mantequilla de almendra y la stevia hasta que parezca plastilina.",
            "2. Formar joyas: Haz pequeñas bolitas del tamaño de una uva grande.",
            "3. El baño: Pasa las bolitas por un plato con cacao en polvo hasta que estén bien negras.",
            "4. Frío: Mételas al refri 30 minutos para que se pongan firmes.",
            "5. Disfrutar: Son el snack perfecto cuando tienes un antojo dulce pero quieres seguir en modo salud."
        ],
        "chefSecrets": ["Ponle una pizca de sal marina dentro de la masa para resaltar el sabor de la almendra.", "Si la masa está muy seca, agrega media cucharadita de agua de coco."],
        "variations": ["Cúbrelas con coco rallado.", "Ponles un pedacito de nuez en el centro."]
    },
    "bacalao-eneldo-pure": {
        "ingredients": ["Lomo de bacalao desalado", "Eneldo fresco", "Coliflor (para el puré)", "Ajo y Aceite de oliva"],
        "steps": [
            "1. El Puré de seda: Hierve la coliflor hasta que esté muy suave. Licúala con un poco de aceite de oliva y sal hasta que parezca puré de papa.",
            "2. Infusión de Eneldo: Pica el eneldo muy fino y mézclalo con aceite de oliva.",
            "3. Cocción del Bacalao: Pon el bacalao en el sartén con la piel hacia abajo. No lo muevas por 4 minutos.",
            "4. Terminado: Voltea y añade el aceite de eneldo. Cocina solo 2 minutos más.",
            "5. Montaje: Sirve el lomo sobre una cama generosa de puré de coliflor. El contraste de colores es bellísimo."
        ],
        "chefSecrets": ["Seca muy bien el bacalao con papel antes de cocinarlo para que la piel quede súper crujiente.", "Usa eneldo fresco; el seco pierde mucho aroma en este plato."],
        "variations": ["Haz el puré de brócoli para un color verde vibrante.", "Usa salmón en lugar de bacalao."]
    },
    "brochetas-pollo-limon": {
        "ingredients": ["Pechuga de pollo en cubos", "Limón amarillo (rodajas y jugo)", "Orégano", "Pimientos de colores"],
        "steps": [
            "1. Marinado Express: Deja el pollo en jugo de limón, orégano y sal por 15 minutos.",
            "2. El Armado: Intercala en el palillo un cubo de pollo, un trozo de pimiento y una media luna de limón.",
            "3. Parrilla o Sartén: Cocina las brochetas a fuego medio-alto. Cuida que el pollo se dore parejo.",
            "4. Caramelización: El limón en rodajas se va a dorar y soltar un aroma increíble que bañará al pollo.",
            "5. Finalizar: Sirve con una ensalada fresca. Es el almuerzo más ligero y sabroso posible."
        ],
        "chefSecrets": ["Si usas palillos de madera, remójalos 20 minutos en agua antes para que no se quemen en el sartén.", "No aprietes mucho los ingredientes en la brocheta para que el calor circule bien."],
        "variations": ["Usa cubos de queso panela entre el pollo.", "Agrégale trozos de cebolla morada."]
    },
    "ceviche-glow": {
        "ingredients": ["Filete de pescado blanco", "Limón, cebolla morada y cilantro", "Pepino y rábano", "Chile serrano"],
        "steps": [
            "1. Corte Perfecto: Corta el pescado en cubos pequeños y uniformes. Ponlos en un bowl de vidrio (no metal).",
            "2. El Curtido: Baña con jugo de limón fresco y echa la cebolla morada fileteada. Deja reposar 10 minutos.",
            "3. Texturas: Agrega el pepino picado y el rábano en láminas casi transparentes.",
            "4. El toque 'Glow': Echa mucho cilantro fresco picado y el chile serrano al gusto.",
            "5. Presentación: Sirve en copas o platos hondos. El brillo del pescado fresco es la señal de éxito."
        ],
        "chefSecrets": ["Usa limones recién cortados; si el jugo lleva mucho tiempo fuera, se pone amargo.", "Agrega un par de cubos de hielo al bowl mientras se curte para mantener el pescado súper firme y frío."],
        "variations": ["Ponle unos trozos de mango para un toque tropical.", "Hazlo de champiñones para una versión vegana."]
    },
    "crema-calabaza-glow": {
        "ingredients": ["Calabaza de castilla o buttenut", "Caldo de verduras", "Leche de coco", "Jengibre rallado"],
        "steps": [
            "1. Rostizado: Hornea la calabaza hasta que esté muy suave. Esto concentra el azúcar natural y el sabor.",
            "2. La Base: Saltea un poco de cebolla y el jengibre rallado en una olla.",
            "3. Licuado Maestro: Echa la calabaza asada, la base y el caldo de verduras a la licuadora. Dale hasta que sea pura seda.",
            "4. Cremosidad: Regresa a la olla y añade la leche de coco. Mezcla bien a fuego bajo.",
            "5. Toque Final: Sirve con unas semillas de calabaza tostadas arriba. El color naranja brillante es pura energía."
        ],
        "chefSecrets": ["El jengibre fresco le da un toque picante sutil que eleva la calabaza a otro nivel.", "Usa leche de coco de lata para una textura mucho más espesa y reconfortante."],
        "variations": ["Ponle una pizca de curry en polvo.", "Agrégale trocitos de manzana verde."]
    },
    "curri-garbanzos-bioenergia": {
        "ingredients": ["Garbanzos cocidos", "Leche de coco", "Curry en polvo y Cúrcuma", "Espinacas frescas", "Cebolla y Ajo"],
        "steps": [
            "1. Soffrito Master: Saltea cebolla y ajo hasta que brillen. Agrega el curry y la cúrcuma para que se 'tuesten' un poco.",
            "2. El Cuerpo: Echa los garbanzos y revuelve bien. Luego baña todo con la leche de coco.",
            "3. Chup-chup: Deja que hierva suavecito por 15 minutos. El caldo se pondrá espeso y amarillo brillante.",
            "4. El toque verde: Al final, apaga el fuego y echa las espinacas frescas. Se marchitarán solo con el calor residual.",
            "5. Servir: Acompaña con un poco de coliflor rallada al vapor. Es un plato que llena de energía."
        ],
        "chefSecrets": ["Si quieres que el curry sea más cremoso, aplasta unos cuantos garbanzos con la cuchara mientras se cocina.", "Añade un chorrito de jugo de limón al servir para 'despertar' todos los sabores de las especias."],
        "variations": ["Agrégale cubos de calabaza.", "Usa lentejas en lugar de garbanzos."]
    },
    "hamburguesa-portobello": {
        "ingredients": ["2 Champiñones Portobello grandes", "Queso panela o cabra", "Espinacas baby", "Pimiento asado", "Mostaza dijon"],
        "steps": [
            "1. Limpieza: Limpia los portobellos con un trapo húmedo. Quítales el tallo.",
            "2. El Marinado: Pincela con aceite de oliva, ajo en polvo y sal. Déjalos 10 minutos.",
            "3. Al Sartén: Cocina los portobellos a fuego medio por 5 minutos de cada lado. Se pondrán suaves y jugosos.",
            "4. El Queso: Pon el queso sobre la parte interna del hongo en el último minuto para que se derrita.",
            "5. Montaje: Usa los portobellos como si fueran el 'pan' de tu hamburguesa, rellenando con espinacas y pimiento asado. ¡Sin culpa!"
        ],
        "chefSecrets": ["No los laves bajo el grifo, absorben mucha agua y quedarán chiclosos.", "Presiónalos un poco con la espátula mientras se cocinan para que suelten su jugo natural."],
        "variations": ["Úsalos como guarnición de una carne.", "Agrégale una rebanada de aguacate al centro."]
    },
    "lasana-calabacin-master": {
        "ingredients": ["Calabacines largos (Zucchini)", "Carne molida de pavo o res", "Salsa de tomate casera", "Queso ricotta o requesón"],
        "steps": [
            "1. Láminas de Oro: Corta el calabacín en láminas largas y delgadas. Pásalas 1 minuto por el sartén para quitarles el exceso de agua.",
            "2. El Relleno: Cocina la carne con la salsa de tomate hasta que esté bien espesa.",
            "3. Arquitectura: En un refractario, pon una capa de calabacín, luego carne, luego un poco de queso ricotta.",
            "4. Repetición: Haz 3 capas iguales hasta llenar el molde.",
            "5. Gratinado: Hornea 20 minutos a 200 grados. El calabacín absorberá el sabor de la salsa y quedará espectacular."
        ],
        "chefSecrets": ["Ponle un poco de sal a las láminas de calabacín crudas y déjalas reposar 10 minutos antes de cocinar; esto saca el agua y evita que la lasaña quede 'caldoza'.", "Añade albahaca fresca entre capa y capa."],
        "variations": ["Hazla vegetariana usando espinacas y champiñones.", "Usa láminas de berenjena."]
    },
    "tinga-healthy": {
        "ingredients": ["Pechuga de pollo deshebrada", "Mucho cebolla fileteada", "Tomate y chile chipotle", "Caldo de pollo"],
        "steps": [
            "1. La Base Dulce: Acitrona la cebolla a fuego lento hasta que se vea transparente. No escatimes en cebolla; es el alma de la tinga.",
            "2. Salsa Maestra: Licúa el tomate con el chipotle y un chorrito de caldo.",
            "3. Integración: Echa la salsa sobre la cebolla y luego agrega el pollo deshebrado.",
            "4. Reducción: Deja que todo hierva hasta que el líquido casi desaparezca y todo se vea rojo y concentrado.",
            "5. Final: Sirve sobre hojas de lechuga o tostadas horneadas. El picante es adictivo pero sano."
        ],
        "chefSecrets": ["Deshebra el pollo cuando todavía esté tibio; es mucho más fácil y las hebras quedan más finas.", "Si quieres un sabor más ahumado, asa los tomates antes de licuarlos."],
        "variations": ["Hazla de setas deshebradas para una opción veggie.", "Usa carne de res deshebrada."]
    },
    "tuna_melt": {
        "ingredients": ["Atún en agua", "Queso cheddar o mozzarella light", "Pan integral o keto", "Apio y Cebolla picaditos", "Mostaza dijon"],
        "steps": [
            "1. El Mix: Mezcla el atún con el apio, cebolla y mostaza. El apio le da ese 'crunch' secreto que lo hace gourmet.",
            "2. Montaje: Pon la mezcla de atún sobre el pan tostado.",
            "3. La Capa Maestra: Cubre con una rebanada generosa de queso.",
            "4. Gratinado: Mételo al hornito o tapa el sartén hasta que el queso burbujee y se derrita por completo.",
            "5. Toque Final: Sirve abierto (tipo tostada). Es el almuerzo rápido más reconfortante del mundo."
        ],
        "chefSecrets": ["Ponle una pizca de eneldo seco a la mezcla de atún para un sabor más sofisticado.", "Dora el pan por ambos lados antes de poner el atún para que aguante bien el peso."],
        "variations": ["Hazlo sobre rodajas de tomate en lugar de pan.", "Usa queso pepper jack para un toque picante."]
    },
    "wings-healthy": {
        "ingredients": ["Alitas de pollo", "Ajo en polvo y Paprika", "Salsa picante tipo búfalo (sin azúcar)", "Cebollín fresco"],
        "steps": [
            "1. El Truco del Aire: Seca las alitas perfectamente con papel. Si están húmedas, no quedarán crujientes.",
            "2. Sazonado: Cúbrelas con ajo, paprika y sal.",
            "3. Horneado Master: Hornéalas a 200 grados (o Airfryer) por 25 minutos. El calor fuerte sacará su grasa natural y las dejará como fritas.",
            "4. Baño de Sabor: Saca las alitas y mézclalas con la salsa picante en un bowl grande.",
            "5. Crujiente Final: Regrésalas 5 minutos más al calor para que la salsa se 'pegue' a la piel. Sirve con apio frío."
        ],
        "chefSecrets": ["Agrégale una cucharadita de polvo para hornear (royal) al sazonador seco; esto crea micro-burbujas en la piel que la hacen extra crujiente.", "Déjalas reposar fuera del refri 10 minutos antes de hornear."],
        "variations": ["Hazlas con salsa de mostaza y miel de agave.", "Úsalas con limón y pimienta negra."]
    },
    "wrap-atun-col": {
        "ingredients": ["Atún en agua", "Hojas de col morada o verde grandes", "Cebolla, tomate y cilantro", "Aguacate"],
        "steps": [
            "1. Preparar el Wrap: Elige las hojas de col más grandes y bonitas. Lávalas y sécalas con cuidado.",
            "2. El Relleno: Prepara el atún con tomate, cebolla y cilantro (tipo pico de gallo).",
            "3. Montaje: Pon una base de aguacate machacado sobre la hoja de col y luego el atún.",
            "4. Enrollado: Dobla los lados hacia adentro y enrolla como si fuera un burrito.",
            "5. Firmeza: Puedes asegurar con un palillo. Es un almuerzo frío, crujiente y cero carbohidratos."
        ],
        "chefSecrets": ["Pasa la hoja de col unos segundos por agua hirviendo si quieres que sea más flexible para enrollar.", "Usa col morada para un color vibrante y más antioxidantes."],
        "variations": ["Hazlo con ensalada de pollo.", "Usa hojas de lechuga romana."]
    },
    "zoodles-crema-roja": {
        "ingredients": ["Calabacines largos (Zucchini)", "Tomates maduros", "Crema de coco o crema light", "Albahaca fresca"],
        "steps": [
            "1. Crear la Pasta: Usa un espiralizador para hacer los fideos de calabacín. Si no tienes, usa un pelapapas para hacer cintas largas.",
            "2. Salsa de Autor: Licúa tomates asados con un poco de crema. Cocina en un sartén hasta que espese.",
            "3. Cocción Flash: Echa los zoodles a la salsa. Solo déjalos 3 minutos; no queremos que se deshagan.",
            "4. Integración: Revuelve bien para que cada fideo se bañe en la crema roja.",
            "5. Aroma: Sirve con mucha albahaca fresca arriba. Sabe a pasta italiana pero es pura verdura rica."
        ],
        "chefSecrets": ["No les pongas sal a los zoodles hasta el puro final; la sal hace que suelten agua de inmediato.", "Sírvelos con una pinza de pasta para que se vean súper elegantes en el plato."],
        "variations": ["Agrégale camarones al ajillo.", "Ponle queso parmesano rallado."]
    },
    "arepas-coco-queso": {
        "ingredients": ["Harina de coco", "Huevo", "Queso mozzarella rallado", "Pizca de sal"],
        "steps": [
            "1. Masa Keto: Mezcla la harina de coco con el huevo y el queso hasta formar una masa maleable.",
            "2. Formado: Haz bolitas y aplástalas con la mano hasta que tengan forma de arepa redonda.",
            "3. El Dorado: Cocina en un sartén con aceite de coco a fuego medio-bajo.",
            "4. Paciencia: Deja que se cree una costrita dorada antes de voltear, o se pueden romper.",
            "5. Relleno: Ábrelas por la mitad y ponles más queso o un poco de aguacate. Son el desayuno caribeño más sano."
        ],
        "chefSecrets": ["La harina de coco absorbe mucha humedad; si la masa está muy seca, agrega una cucharadita de agua.", "Usa un queso que funda bien para que la textura interna sea elástica."],
        "variations": ["Hazlas dulces con stevia y canela.", "Rellénalas con carne mechada (tinga)."]
    },
    "bowl-yogur-coco-hemp": {
        "ingredients": ["Yogur de coco sin azúcar", "Semillas de cáñamo (hemp)", "Arándanos frescos", "Nueces de la india"],
        "steps": [
            "1. La Base: Pon el yogur de coco frío en un bowl bonito.",
            "2. Proteína: Espolvorea las semillas de cáñamo. Son pequeñas joyas de proteína limpia.",
            "3. Color: Agrega los arándanos acomodados a un lado.",
            "4. Textura: Pon las nueces de la india (pueden ser troceadas).",
            "5. Toque Final: Mezcla un poco antes de cada bocado. Es un desayuno que te mantiene satisfecho por horas."
        ],
        "chefSecrets": ["Si el yogur es muy ácido, agrega unas gotas de vainilla líquida.", "Tuesta las semillas de cáñamo un minuto en el sartén para que sepan a nuez tostada."],
        "variations": ["Usa fresas en lugar de arándanos.", "Agrégale una cucharadita de semillas de chía."]
    },
    "matcha-latte-almendra": {
        "ingredients": ["1 Cucharadita de té matcha ceremonial", "1 Taza de leche de almendras sin azúcar", "Agua caliente (no hirviendo)", "Stevia al gusto"],
        "steps": [
            "1. Tamizado: Pasa el matcha por un colador fino para quitar los grumos. Es vital para una textura sedosa.",
            "2. El Batido: Añade un poco de agua caliente y bate en forma de 'W' con un batidor de bambú o eléctrico hasta que salga espuma.",
            "3. Calentar Leche: Calienta la leche de almendras y espúmala si tienes un batidor de mano.",
            "4. Unión: Vierte la leche espumosa sobre el matcha concentrado poco a poco.",
            "5. Zen: Disfruta caliente o con hielos. Es el sustituto perfecto del café para un enfoque mental total."
        ],
        "chefSecrets": ["Nunca uses agua hirviendo; quema el té y lo pone muy amargo. La temperatura ideal son 80 grados.", "Usa matcha color verde brillante (ceremonial); el verde olivo es para repostería y sabe más a pasto."],
        "variations": ["Hazlo con leche de coco.", "Agrégale una pizca de canela arriba."]
    },
    "bagels-almendra-low-carb": {
        "ingredients": ["1.5 Tazas de harina de almendra", "1 Huevo", "Queso mozzarella rallado", "Semillas de sésamo y amapola"],
        "steps": [
            "1. Masa Fathead: Derrite el queso mozzarella y mézclalo con la harina de almendra y el huevo hasta tener una masa elástica.",
            "2. Formado: Divide en 4 partes, haz tiras largas y une las puntas para formar el círculo de bagel.",
            "3. Sazón: Pincela con un poquito de huevo y echa muchas semillas arriba.",
            "4. Horno: Hornea a 190 grados por 15 minutos hasta que se vean dorados y huelan a panadería real.",
            "5. Reposo: Déjalos enfriar antes de cortarlos. Son la base perfecta para un sándwich sano."
        ],
        "chefSecrets": ["Usa un tapete de silicón para que no se peguen; esta masa tiene mucho queso y puede ser traicionera.", "Si la masa se te pega a las manos, úntate un poquito de aceite de oliva."],
        "variations": ["Ponles granos de sal gruesa.", "Agrégales cebolla en polvo a la masa."]
    },
    "cheesecake-arandanos": {
        "ingredients": ["Queso crema light", "Yogur griego", "Arándanos frescos", "Galletas de avena sin azúcar (para la base)", "Stevia"],
        "steps": [
            "1. La Base: Muele las galletas y mézclalas con un poco de aceite de coco. Presiona en el fondo de un molde.",
            "2. Crema Master: Bate el queso crema con el yogur, la stevia y un huevo hasta que no haya grumos.",
            "3. El Fruto: Echa los arándanos a la mezcla (algunos enteros y otros un poco aplastados).",
            "4. Horneado Lento: Hornea a 160 grados por 40 minutos. La clave es que el centro todavía se mueva un poco al sacarlo.",
            "5. Frío Crítico: Deja enfriar y mételo al refri por 4 horas mínimo. La textura final debe ser como mantequilla fría."
        ],
        "chefSecrets": ["Pon un recipiente con agua en el fondo del horno mientras se hornea; el vapor evita que el cheesecake se agriete arriba.", "Usa ingredientes a temperatura ambiente para que la mezcla sea súper suave."],
        "variations": ["Usa fresas o frambuesas.", "Hazlo sin base de galleta para menos carbohidratos."]
    },
    "helado-platano-tahini": {
        "ingredients": ["2 Plátanos muy maduros congelados", "1 Cucharada de Tahini (pasta de sésamo)", "Pizca de sal marina", "Nueces picadas"],
        "steps": [
            "1. El secreto frío: Corta los plátanos en rodajas y congélalos toda la noche. Deben estar como piedras.",
            "2. Procesado veloz: Echa los plátanos congelados y el tahini a la licuadora. Dale pulsos rápidos.",
            "3. La magia cremosa: Verás que de repente los trozos de hielo se vuelven una crema sedosa, igualita al helado de máquina.",
            "4. Toque gourmet: Echa la pizca de sal marina. El contraste con el plátano es glorioso.",
            "5. Servir al momento: Ponle nueces arriba y come de inmediato antes de que se derrita."
        ],
        "chefSecrets": ["Si tu licuadora sufre mucho, agrégale una cucharada de leche de almendras para ayudar.", "Usa plátanos que tengan muchas manchas negras; son los más dulces y mejores para helado."],
        "variations": ["Agrégale una cucharada de chocolate en polvo.", "Mézclale trozos de fresas congeladas."]
    },
    "trufas-coco": {
        "ingredients": ["Coco rallado sin azúcar", "Leche de coco (parte sólida de la lata)", "Stevia", "Esencia de vainilla"],
        "steps": [
            "1. Mezcla madre: Une el coco rallado con la crema de coco espesa y la stevia.",
            "2. Firmeza: Mete la mezcla 20 minutos al refri para que sea fácil de moldear.",
            "3. Formar: Haz bolitas del tamaño de una nuez con las manos.",
            "4. Rebozado: Pásalas por más coco rallado seco hasta que parezcan bolas de nieve.",
            "5. Conservación: Guárdalas en el refri. Son el postre más fresco y tropical de PicoCero™."
        ],
        "chefSecrets": ["Usa coco rallado fino; el grueso dificulta que la trufa mantenga la forma.", "Ponle una almendra entera en el centro de cada bolita para una sorpresa crujiente."],
        "variations": ["Hazlas de chocolate cubriéndolas con cacao.", "Agrégales ralladura de limón."]
    },
    "ensalada-nopal": {
        "ingredients": ["Nopales tiernos", "Tomate, cebolla y cilantro", "Queso panela o cabra", "Orégano y Vinagre de manzana"],
        "steps": [
            "1. Limpieza: Hierve los nopales con sal y una cáscara de tomate (para quitar la baba) por 10 minutos.",
            "2. Enjuague: Escurre bien y enjuaga con agua fría para que queden crujientes.",
            "3. El Pico de Gallo: Mezcla tomate, cebolla y cilantro picaditos.",
            "4. Vinagreta: Une los nopales con la verdura, el queso panela en cubos y un toque de orégano y vinagre.",
            "5. Servir: Es el acompañante perfecto para cualquier carne o como cena ligera. ¡Pura salud ancestral!"
        ],
        "chefSecrets": ["El secreto para que no tengan baba es hervirlos con una cáscara de tomate o un pedazo de cáscara de cebolla.", "Usa nopales pequeños; son mucho más suaves y menos fibrosos."],
        "variations": ["Agrégale cubos de aguacate.", "Ponle un poco de chile serrano si te gusta el picante."]
    },
    "estofado-pollo-verduras": {
        "ingredients": ["Piezas de pollo", "Zanahoria, calabacitas y chayote", "Tomate y Ajo", "Hoja de laurel"],
        "steps": [
            "1. Dorado: Sella el pollo con sal y pimienta en una olla con poco aceite hasta que la piel esté dorada.",
            "2. Salsa base: Licúa tomate con ajo y un chorrito de agua. Échalo sobre el pollo.",
            "3. Chup-chup: Agrega el laurel y las verduras en trozos grandes. Tapa y deja hervir a fuego bajo por 25 minutos.",
            "4. Aroma: El pollo soltará su jugo y las verduras se pondrán suaves, impregnadas del sabor de la salsa.",
            "5. Final: Sirve en plato hondo con mucho caldito. Es como un abrazo de mamá en cada cucharada."
        ],
        "chefSecrets": ["No le pongas mucha agua; el pollo y las verduras soltarán su jugo natural y el sabor será mucho más concentrado.", "Agrega una pizca de comino para un sabor más rústico."],
        "variations": ["Usa carne de res en lugar de pollo.", "Agrégale judías verdes (ejotes)."]
    },
    "fish-tacos": {
        "ingredients": ["Filete de pescado blanco", "Col rallada", "Hojas de lechuga (como tortilla)", "Crema light con limón y chile chipotle"],
        "steps": [
            "1. Pescado Pro: Sazona el pescado con ajo y pimienta. Asínalo al sartén hasta que esté bien cocido.",
            "2. El Aderezo: Mezcla un poco de crema o yogur griego con chipotle y limón. Este es el alma del taco.",
            "3. Las tortillas: Prepara hojas de lechuga orejona muy limpias y secas.",
            "4. Armado: Pon el pescado sobre la lechuga, agrega una montaña de col rallada y baña con el aderezo.",
            "5. Disfrutar: Come de inmediato para sentir el contraste entre el pescado caliente y la lechuga fría. ¡Espectacular!"
        ],
        "chefSecrets": ["Usa un pescado firme como la tilapia o el huachinango para que no se deshaga en el sartén.", "Seca bien la lechuga para que no se te resbale el taco de las manos."],
        "variations": ["Hazlos de camarones salteados.", "Ponles un poco de mango picado arriba."]
    },
    "mole-olla": {
        "ingredients": ["Chamorro o costilla de res", "Chile guajillo y ancho", "Xoconostle (opcional) o Tuna ácida", "Elote, zanahoria y calabacita"],
        "steps": [
            "1. Caldo base: Cocina la carne en una olla grande con agua, ajo y cebolla hasta que esté muy suave.",
            "2. El Adobo: Hidrata los chiles, licúalos con un poco del caldo y cuélalos directamente sobre la olla.",
            "3. Cosecha: Agrega las verduras empezando por el elote (que tarda más) hasta las calabacitas al final.",
            "4. Acidez perfecta: Pica el xoconostle y agrégalo. Le dará ese toque agrio tradicional increíble.",
            "5. El Banquete: Sirve caliente con mucho limón, cebolla picada y cilantro. Es el rey de los caldos mexicanos."
        ],
        "chefSecrets": ["Usa carne con hueso; el tuétano es lo que le da ese sabor profundo y medicinal al caldo.", "Tuesta los chiles un poco antes de hidratarlos para un aroma más ahumado."],
        "variations": ["Puedes hacerlo solo de verduras para una versión más ligera.", "Usa pollo si prefieres algo menos pesado."]
    },
    "huevos-benedictine-portobello": {
        "ingredients": ["2 Champiñones Portobello grandes", "2 Huevos", "Espina baby", "Yogur griego y Limón (para la salsa holandesa healthy)"],
        "steps": [
            "1. La Base: Asa los portobellos con un poco de aceite de oliva hasta que estén suaves pero firmes.",
            "2. El Chupetón: Saltea las espinacas solo unos segundos con ajo.",
            "3. Huevo Poché: Pon agua a hervir con vinagre. Haz un remolino y echa el huevo con cuidado. Cocina por 3 minutos.",
            "4. La Salsa: Mezcla yogur griego, unas gotas de limón y una pizca de cúrcuma (para el color amarillo). Calienta solo un poco.",
            "5. Montaje: Pon el portobello, la espinaca, el huevo encima y baña con la salsa 'holandesa' fit. ¡Gourmet puro!"
        ],
        "chefSecrets": ["El secreto del huevo poché perfecto es que el agua esté apenas hirviendo (con burbujas pequeñas) para que no rompa la clara.", "Usa huevos muy frescos; la clara se mantiene más unida alrededor de la yema."],
        "variations": ["Usa salmón ahumado entre el hongo y el huevo.", "Ponle una rebanada de aguacate abajo."]
    },
    "shakshuka-verde": {
        "ingredients": ["Tomatillos (tomate verde)", "Chiles poblanos", "Espinacas y Cilantro", "3 Huevos"],
        "steps": [
            "1. Salsa Esmeralda: Tuesta los tomatillos y los chiles. Licúalos con cilantro y un poco de agua.",
            "2. El Sartén: Echa la salsa al sartén y deja que hierva un poco. Agrega las espinacas frescas.",
            "3. Los Huevos: Haz 3 huevitos con una cuchara y echa los huevos directamente ahí.",
            "4. Cobertura: Tapa el sartén y deja cocinar a fuego bajo hasta que las claras estén blancas pero las yemas tiernas.",
            "5. Final: Espolvorea un poco de queso feta o panela arriba y sirve directo del sartén. ¡El color es impresionante!"
        ],
        "chefSecrets": ["No dejes que la salsa se seque demasiado antes de echar los huevos; necesita líquido para que no se quemen por debajo.", "Añade un poco de comino a la salsa para darle ese toque de medio oriente."],
        "variations": ["Usa pimientos verdes en lugar de poblanos si no quieres picante.", "Agrégale cubitos de calabacín a la salsa."]
    },
    "waffles-calabaza": {
        "ingredients": ["Puré de calabaza", "Harina de almendra o avena", "Huevo", "Canela y Especias Pumpkin Spice"],
        "steps": [
            "1. Mezcla de Otoño: Revuelve el puré de calabaza con el huevo y las especias hasta que huela a gloria.",
            "2. Secos: Agrega la harina poco a poco hasta tener una masa espesa de waffles.",
            "3. Wafflera: Pon un poco de aceite de coco e echa la mezcla. Cocina hasta que la luz indique que está listo.",
            "4. Vapor: Al sacarlos, déjalos en una rejilla un minuto para que el vapor escape y queden crujientes por fuera.",
            "5. Servir: Ponles unas nueces pecanas arriba y disfruta el sabor más cálido del año. ¡Ideales para dieta!"
        ],
        "chefSecrets": ["Agrega una pizca de jengibre en polvo para resaltar el dulzor natural de la calabaza.", "Si quieres que sean más esponjosos, separa la clara de huevo, bátela a punto de turrón y mézclala al final de forma envolvente."],
        "variations": ["Hazlos de zanahoria rallada tipo 'carrot cake'.", "Sírvelos con yogur griego arriba."]
    },
    "lomo-mostaza-eneldo": {
        "ingredients": ["Lomo de cerdo en medallones", "Mostaza Dijon", "Eneldo fresco", "Ajo y Aceite de oliva"],
        "steps": [
            "1. El Sello: Dora los medallones de lomo en un sartén muy caliente con poco aceite. Queremos una costra dorada por fuera.",
            "2. Salsa Rápida: En el mismo sartén, baja el fuego y agrega la mostaza dijon con un chorrito de agua o caldo.",
            "3. Aroma Zen: Agrega mucho eneldo fresco picado a la salsa. El olor es embriagador.",
            "4. Baño de Sabor: Regresa el lomo al sartén y báñalo con la salsa durante 2 minutos más.",
            "5. Reposo: Deja reposar la carne 3 minutos antes de servir para que los jugos se redistribuyan. ¡Súper tierno!"
        ],
        "chefSecrets": ["No cocines de más el cerdo; debe quedar apenas rosado en el centro para que esté jugoso.", "Usa mostaza con granos (antigua) si quieres una textura más rústica."],
        "variations": ["Hazlo con pechuga de pollo.", "Agrégale una cucharada de crema light a la salsa."]
    },
    "medallones-ternera-pimienta": {
        "ingredients": ["Medallones de filete de ternera", "Pimienta negra entera (machacada)", "Ajo y Romero", "Aceite de aguacate"],
        "steps": [
            "1. El Rebozado: Presiona los medallones contra la pimienta negra machacada para que se pegue bien a la carne.",
            "2. Fuego Alto: Sella en un sartén de hierro muy caliente. No los muevas hasta que se forme la costra de pimienta.",
            "3. Aromáticos: Echa un diente de ajo machacado y una rama de romero al aceite caliente al lado de la carne.",
            "4. El Termino: Cocina 4 minutos por lado para un término medio perfecto.",
            "5. Final: Deja reposar sobre una tabla caliente. El sabor intenso de la pimienta es el protagonista."
        ],
        "chefSecrets": ["Machaca la pimienta al momento en un mortero; la pimienta ya molida pierde toda la potencia necesaria para este plato.", "Usa aceite de aguacate porque aguanta temperaturas más altas sin quemarse."],
        "variations": ["Hazlo con lomo de atún fresco.", "Sírvelo con una cama de espinacas salteadas."]
    },
    "pechuga-rellena-ricotta": {
        "ingredients": ["Pechuga de pollo abierta en mariposa", "Queso ricotta o requesón", "Espinacas picadas", "Nuez moscada"],
        "steps": [
            "1. El Relleno: Mezcla el queso ricotta con las espinacas frescas y una pizca de nuez moscada.",
            "2. Forma de Tesoro: Pon el relleno en el centro de la pechuga y enrolla con cuidado. Asegura con palillos.",
            "3. Al Horno: Sella primero en el sartén para dorar la piel y luego termina 15 minutos en el horno.",
            "4. Jugosidad: El queso mantendrá el pollo húmedo por dentro mientras se cocina.",
            "5. Presentación: Corta en rodajas gruesas para mostrar el espiral de espinaca y queso. Se ve de restaurante de lujo."
        ],
        "chefSecrets": ["No satures la pechuga de relleno o se saldrá todo en el horno.", "Espolvorea un poco de pimentón dulce afuera para un color dorado más intenso."],
        "variations": ["Usa queso de cabra en lugar de ricotta.", "Agrega jitomate deshidratado al relleno."]
    },
    "pimiento-quinoa": {
        "ingredients": ["Pimientos morrones grandes", "Quinoa cocida", "Cebolla, zanahoria y calabacín picaditos", "Queso feta"],
        "steps": [
            "1. Preparar el Barco: Corta los pimientos por la mitad y quítales las semillas.",
            "2. El Relleno: Saltea las verduras y mézclalas con la quinoa cocida. Sazona con comino y sal.",
            "3. Rellenado: Llena los pimientos con la mezcla, apretando un poco con la cuchara.",
            "4. Gratinado: Pon un poco de queso feta arriba y hornea 20 minutos a 180 grados hasta que el pimiento esté suave.",
            "5. Servir: Es un plato completo, nutritivo y visualmente hermoso por los colores de los pimientos."
        ],
        "chefSecrets": ["Pon un chorrito de agua en el fondo de la bandeja de horno; esto crea vapor y hace que el pimiento se cocine más parejo.", "Lava muy bien la quinoa antes de cocerla para quitarle el sabor amargo."],
        "variations": ["Agrégale frijoles negros al relleno.", "Usa arroz integral en lugar de quinoa."]
    },
    "elixir-canela-vinagre": {
        "ingredients": ["1 Vaso de agua tibia", "1 Cucharada de vinagre de manzana (con la madre)", "1 Vara de canela", "Gotas de limón"],
        "steps": [
            "1. Infusión templada: Calienta el agua sin que hierva. Pon la vara de canela y deja que suelte su color.",
            "2. El Vinagre: Echa la cucharada de vinagre de manzana. Asegúrate de que tenga ese sedimento turbio abajo (la madre).",
            "3. Vitalidad: Agrega el jugo de limón.",
            "4. El momento ideal: Tómalo 15 minutos antes de tu comida más fuerte.",
            "5. Efecto Zen: Ayuda a que tu azúcar no suba de golpe después de comer. ¡Tu cuerpo te lo agradecerá!"
        ],
        "chefSecrets": ["Usa siempre un popote (pajilla) para cuid el esmalte de tus dientes del ácido del vinagre.", "Si el sabor es muy fuerte, agrégale un poco más de agua tibia."],
        "variations": ["Ponle una pizca de pimienta cayena para acelerar el metabolismo.", "Usa jengibre fresco rallado en lugar de canela."]
    },
    "jugo-verde-metabolico": {
        "ingredients": ["Nopal", "Pepino", "Apio", "Perejil", "Limón y Jengibre"],
        "steps": [
            "1. El Picado: Corta todo en trozos que tu licuadora pueda manejar fácilmente.",
            "2. El Orden: Echa primero lo más acuoso (pepino y limón) para que sea el líquido base.",
            "3. Potencia: Agrega el nopal, apio y jengibre. Licúa a máxima potencia hasta que no haya pedazos grandes.",
            "4. Sin Colar: El secreto de este jugo es la fibra. Tómatelo tal cual sale de la licuadora.",
            "5. Ritual: Bébelo en ayunas para despertar tu sistema digestivo con una bomba de minerales."
        ],
        "chefSecrets": ["Agrega un chorrito de vinagre de manzana si quieres potenciar el efecto quema-grasa.", "Si te sabe muy fuerte, echa media manzana verde para suavizarlo sin subir mucho el azúcar."],
        "variations": ["Agrégale espinacas.", "Ponle una cucharadita de semillas de chia."]
    },
    "pan-elote-keto": {
        "ingredients": ["Harina de almendra", "Huevo", "Esencia de elote (sin azúcar)", "Queso crema light", "Stevia"],
        "steps": [
            "1. Mezcla madre: Bate el queso crema con la stevia y el huevo hasta que esté muy suave.",
            "2. Secos: Agrega la harina de almendra y la esencia de elote. Revuelve con una espátula de forma envolvente.",
            "3. Molde: Pon la mezcla en un molde pequeño engrasado.",
            "4. Horno: Hornea a 180 grados por 25 minutos. El olor a elote recién horneado inundará tu casa.",
            "5. Prueba del palillo: Pica el centro; si sale seco, ya está listo. ¡Esponjoso y delicioso!"
        ],
        "chefSecrets": ["La esencia de elote es la clave para tener el sabor sin los carbohidratos del maíz.", "Ponle un poco de canela arriba antes de hornear para una costrita deliciosa."],
        "variations": ["Agrégale granos de elote reales si tu dieta te lo permite.", "Rellénalo con un poco más de queso crema."]
    },
    "cheesecake-keto": {
        "ingredients": ["Queso crema", "Huevo", "Harina de almendras (para la base)", "Stevia", "Vainilla"],
        "steps": [
            "1. La Base: Mezcla la harina de almendras con un poco de mantequilla derretida. Presiona en el fondo del molde.",
            "2. El Relleno: Bate el queso crema con la stevia y el huevo hasta que parezca una nube sedosa.",
            "3. El Horno: Cocina a fuego bajo (150 grados) por 45 minutos. La superficie debe quedar blanca y firme.",
            "4. Paciencia: Deja enfriar a temperatura ambiente y luego mételo al refri por 6 horas mínimo.",
            "5. Final: Desmolda con cuidado. Es el postre más elegante y permitido de tu dieta."
        ],
        "chefSecrets": ["No batas demasiado el huevo para que no entre aire y no se infle como un pan; queremos una textura compacta y cremosa.", "Usa el queso crema a temperatura ambiente para evitar grumos."],
        "variations": ["Ponle una salsa de fresas sin azúcar arriba.", "Mézclale ralladura de limón a la crema."]
    },
    "mousse-choco-aguacate": {
        "ingredients": ["1 Aguacate grande maduro", "1/4 Taza de cacao en polvo puro", "Stevia al gusto", "Esencia de vainilla"],
        "steps": [
            "1. La Magia: Saca la pulpa del aguacate y échala a la licuadora o procesador.",
            "2. Sabor Intenso: Agrega el cacao, la stevia y la vainilla.",
            "3. Procesado: Dale hasta que sea una crema oscura y brillante. Te juro que no sabrá a aguacate.",
            "4. Textura: Si quieres que sea más ligera, agrega un chorrito de leche de almendras.",
            "5. Servir: Sirve en copas pequeñas y mete al refri 10 minutos antes de comer. ¡Es puro chocolate saludable!"
        ],
        "chefSecrets": ["El aguacate debe estar muy maduro (pero no negro) para que la textura sea perfecta.", "Decora con unas fresas arriba para darle el toque gourmet final."],
        "variations": ["Ponle una pizca de sal marina para resaltar el chocolate.", "Agrégale un poco de coco rallado."]
    },
    "banana-bread": {
        "ingredients": ["3 Plátanos muy maduros", "2 Tazas de harina de avena o almendra", "2 Huevos", "Canela y Chorrito de miel de agave"],
        "steps": [
            "1. El Puré: Machaca los plátanos con un tenedor hasta que no haya trozos grandes.",
            "2. Húmedos: Agrega los huevos y la miel. Mezcla bien.",
            "3. Secos: Incorpora la harina y la canela. No mezcles de más para que el pan no quede duro.",
            "4. Horno: Vierte en un molde de pan y hornea a 180 grados por 45 minutos.",
            "5. Reposo: Es vital dejarlo enfriar antes de rebanar. El sabor se asienta y la textura se vuelve perfecta."
        ],
        "chefSecrets": ["Usa plátanos con cáscara casi negra; son los que tienen más azúcar natural y mejor aroma.", "Agrega unas chispas de chocolate amargo arriba antes de hornear."],
        "variations": ["Ponle nueces picadas.", "Usa arándanos deshidratados."]
    },
    "focaccia-romero-keto": {
        "ingredients": ["Harina de almendra", "Huevo", "Queso mozzarella", "Romero fresco", "Sal gruesa"],
        "steps": [
            "1. Masa Elástica: Derrite el queso y mézclalo con la harina y el huevo.",
            "2. Extendido: Pon la masa en una charola y aplástala con los dedos haciendo 'pocitos'.",
            "3. Aroma: Pon las ramas de romero fresco y la sal gruesa en los huecos que hiciste.",
            "4. Horneado: Hornea a 200 grados hasta que los bordes estén muy dorados y crujientes.",
            "5. Servir: Acompaña con aceite de oliva extra virgen. Es el pan ideal para cualquier comida italiana."
        ],
        "chefSecrets": ["Pica la masa con un tenedor en varios puntos antes de hornear para que no se infle demasiado.", "Usa romero fresco; el seco es muy duro para esta textura."],
        "variations": ["Agrégale tomates cherry a la mitad.", "Ponle aceitunas negras."]
    },
    "grissini-sesamo": {
        "ingredients": ["Harina de almendra", "Huevo", "Semillas de sésamo", "Ajo en polvo"],
        "steps": [
            "1. Tiras de Oro: Haz tiras muy delgaditas con la masa (tipo palitos).",
            "2. Rebozado: Rueda los palitos sobre las semillas de sésamo para que se peguen bien.",
            "3. Crujiente: Hornea a fuego bajo por 30 minutos. Queremos que se deshidraten y queden súper 'crunchy'.",
            "4. Enfriado: Déjalos en el horno apagado unos minutos más.",
            "5. Dip: Sírvelos con hummus o guacamole. Son el snack perfecto para reuniones."
        ],
        "chefSecrets": ["El secreto es que sean todos del mismo grosor para que se horneen parejo.", "Ponles una pizca de pimentón picante si quieres un toque atrevido."],
        "variations": ["Hazlos de orégano y parmesano.", "Usa semillas de amapola."]
    },
    "pan-ajo-mozzarella": {
        "ingredients": ["Pan keto o integral", "Mantequilla", "Ajo picado", "Queso mozzarella", "Perejil"],
        "steps": [
            "1. Mantequilla de Ajo: Mezcla la mantequilla pomada con el ajo y el perejil.",
            "2. Untado: Pon una capa generosa sobre las rebanadas de pan.",
            "3. El Queso: Cubre con el queso mozzarella rallado.",
            "4. Gratinado: Mete al horno a fuego alto (broil) solo 5 minutos hasta que el queso burbujee.",
            "5. Servir: Come caliente. El aroma a ajo y queso derretido es irresistible."
        ],
        "chefSecrets": ["Usa ajo fresco picado finamente, evita el ajo en polvo si quieres sabor real.", "Agrega una pizca de orégano al queso antes de gratinar."],
        "variations": ["Agrégale tiras de jamón serrano después de hornear.", "Hazlo picante con hojuelas de chile."]
    },
    "peras-al-vino-fit": {
        "ingredients": ["Peras maduras pero firmes", "Vino tinto joven", "Canela en rama", "Anís estrella", "Stevia"],
        "steps": [
            "1. Pelado Master: Pela las peras dejando el tallo para que se vean elegantes.",
            "2. El Caldo: Pon a hervir el vino con la canela, el anís y la stevia.",
            "3. Cocción: Introduce las peras y cocina a fuego lento 20 minutos. Deben absorber el color rojo oscuro.",
            "4. Reducción: Saca las peras y deja que el vino hierva hasta que se vuelva un almíbar espeso.",
            "5. Montaje: Sirve la pera bañada en su propia reducción de vino. Es un postre digno de un banquete."
        ],
        "chefSecrets": ["Corta un pedazo pequeño de la base de la pera para que se queden paradas en el plato.", "No las cocines de más; deben estar suaves pero mantener su forma perfectamente."],
        "variations": ["Sírvelas con una bola de yogur griego helado.", "Ponles un poco de ralladura de naranja arriba."]
    }
}

def master_chef_restore():
    base_path = 'src/app/recetas'
    if not os.path.exists(base_path):
        print(f"Error: No se encontró la ruta {base_path}")
        return

    for root, dirs, files in os.walk(base_path):
        for file in files:
            if file == 'page.mdx':
                file_path = os.path.join(root, file)
                slug = os.path.basename(root)
                
                if slug in MASTER_CHEF_DATABASE:
                    print(f"Mejorando a Contenido Amigable: {slug}...")
                    recipe = MASTER_CHEF_DATABASE[slug]
                    
                    with open(file_path, 'r', encoding='utf-8') as rf:
                        content = rf.read()
                    
                    # Reemplazo de ingredientes
                    ingredients_str = f'ingredients={{{str(recipe["ingredients"])}}}'
                    content = re.sub(r'ingredients=\{.*?\}', ingredients_str, content, flags=re.DOTALL)
                    
                    # Reemplazo de pasos
                    steps_str = f'steps={{{str(recipe["steps"])}}}'
                    content = re.sub(r'steps=\{.*?\}', steps_str, content, flags=re.DOTALL)
                    
                    # Inyección de Chef Secrets
                    secrets_str = f'\n  chefSecrets={{{str(recipe["chefSecrets"])}}}'
                    if 'chefSecrets=' in content:
                        content = re.sub(r'chefSecrets=\{.*?\}', secrets_str, content, flags=re.DOTALL)
                    else:
                        content = content.replace('>', f'{secrets_str}\n>', 1)

                    # Inyección de Variations
                    variations_str = f'\n  variations={{{str(recipe["variations"])}}}'
                    if 'variations=' in content:
                        content = re.sub(r'variations=\{.*?\}', variations_str, content, flags=re.DOTALL)
                    else:
                        content = content.replace('>', f'{variations_str}\n>', 1)

                    with open(file_path, 'w', encoding='utf-8') as wf:
                        wf.write(content)

if __name__ == "__main__":
    master_chef_restore()
