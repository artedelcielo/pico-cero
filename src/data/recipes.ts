import { Utensils, IceCream, ChefHat, Zap, Flame } from "lucide-react";

export const CATEGORIES = [
  { id: 'comidas-saladas', name: 'Almuerzos Ricos', icon: Utensils, color: 'text-emerald-400' },
  { id: 'panaderia-y-panques', name: 'Panadería y Panqués', icon: IceCream, color: 'text-amber-400' },
  { id: 'postres-sin-culpa', name: 'Postres sin Culpa', icon: ChefHat, color: 'text-pink-400' },
  { id: 'licuados-y-bebidas', name: 'Bebidas y Licuados', icon: Zap, color: 'text-cyan-400' },
  { id: 'desayunos', name: 'Desayunos Prácticos', icon: Utensils, color: 'text-amber-500' },
  { id: 'maestria-mexicana', name: 'Cocina Mexicana', icon: Flame, color: 'text-orange-500' },
];

export const ALL_RECIPES = [
  {
    title: "Albondigas Ternera Champis",
    slug: "comidas-saladas/albondigas-ternera-champis",
    image: "/images/recetas/albondigas_champi_ones_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Bacalao Costra Almendras",
    slug: "comidas-saladas/bacalao-costra-almendras",
    image: "/images/recetas/bacalao_almendras_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Bacalao Eneldo Pure",
    slug: "comidas-saladas/bacalao-eneldo-pure",
    image: "/images/recetas/bacalao_eneldo_pure_coliflor_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Brochetas Pollo",
    slug: "comidas-saladas/brochetas-pollo",
    image: "/images/recetas/brochetas_pollo_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Brochetas Pollo Limon",
    slug: "comidas-saladas/brochetas-pollo-limon",
    image: "/images/recetas/brochetas_pollo_limon_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Calabacitas Mexicana",
    slug: "comidas-saladas/calabacitas-mexicana",
    image: "/images/recetas/calabacitas_mexicana_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Caldo Pollo",
    slug: "comidas-saladas/caldo-pollo",
    image: "/images/recetas/caldo_pollo_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Cerdo Curry Verde",
    slug: "comidas-saladas/cerdo-curry-verde",
    image: "/images/recetas/cerdo_curry_verde_elite_v4.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Ceviche Glow",
    slug: "comidas-saladas/ceviche-glow",
    image: "/images/recetas/ceviche_glow_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Chilaquiles Verdes Light",
    slug: "comidas-saladas/chilaquiles-verdes-light",
    image: "/images/recetas/chilaquiles_verdes_light_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Conejo Al Ajillo",
    slug: "comidas-saladas/conejo-al-ajillo",
    image: "/images/recetas/conejo_al_ajillo_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Crema Calabacita",
    slug: "comidas-saladas/crema-calabacita",
    image: "/images/recetas/crema_calabacita_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Crema Calabaza Glow",
    slug: "comidas-saladas/crema-calabaza-glow",
    image: "/images/recetas/crema_calabaza_glow_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Crema Esparragos Silk",
    slug: "comidas-saladas/crema-esparragos-silk",
    image: "/images/recetas/crema_esparragos_silk_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Curri Garbanzos Bioenergia",
    slug: "comidas-saladas/curri-garbanzos-bioenergia",
    image: "/images/recetas/curri_garbanzos_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Enchiladas Suizas Light",
    slug: "comidas-saladas/enchiladas-suizas-light",
    image: "/images/recetas/enchiladas.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Ensalada Atun Yogur",
    slug: "comidas-saladas/ensalada-atun-yogur",
    image: "/images/recetas/ensalada_atun_yogur_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Ensalada Nopal",
    slug: "comidas-saladas/ensalada-nopal",
    image: "/images/recetas/ensalada_nopal_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Chilaquiles con Nopal",
    slug: "maestria-mexicana/chilaquiles-nopal",
    image: "/images/recetas/chilaquiles_nopal.png", 
    category: "maestria-mexicana",
    time: "15 min",
    difficulty: "Fácil"
  },
  {
    title: "Tacos de Col con Tinga",
    slug: "maestria-mexicana/tacos-col-tinga",
    image: "/images/recetas/tacos_col_tinga.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Arroz de Coliflor Rojo",
    slug: "maestria-mexicana/arroz-coliflor-rojo",
    image: "/images/recetas/arroz_coliflor_rojo.png", 
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Huevos Divorciados sobre Nopal",
    slug: "maestria-mexicana/huevos-divorciados-nopal",
    image: "/images/recetas/huevos_divorciados_nopal.png",
    category: "maestria-mexicana",
    time: "15 min",
    difficulty: "Fácil"
  },
  {
    title: "Omelette de Flor de Calabaza",
    slug: "maestria-mexicana/omelette-flor-calabaza",
    image: "/images/recetas/omelette_flor_calabaza.png",
    category: "maestria-mexicana",
    time: "15 min",
    difficulty: "Fácil"
  },
  {
    title: "Machaca con Huevo",
    slug: "maestria-mexicana/machaca-huevo",
    image: "/images/recetas/machaca_huevo.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Calabacitas con Puerco",
    slug: "maestria-mexicana/calabacitas-puerco",
    image: "/images/recetas/calabacitas_puerco.png",
    category: "maestria-mexicana",
    time: "25 min",
    difficulty: "Medio"
  },
  {
    title: "Pescado a la Veracruzana",
    slug: "maestria-mexicana/pescado-veracruzana",
    image: "/images/recetas/pescado_veracruzana.png",
    category: "maestria-mexicana",
    time: "25 min",
    difficulty: "Fácil"
  },
  {
    title: "Bistec a la Mexicana",
    slug: "maestria-mexicana/bistec-mexicana",
    image: "/images/recetas/bistec_mexicana.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Enchiladas de Lechuga",
    slug: "maestria-mexicana/enchiladas-lechuga",
    image: "/images/recetas/enchiladas_lechuga.png",
    category: "maestria-mexicana",
    time: "25 min",
    difficulty: "Fácil"
  },
  {
    title: "Pozole de Coliflor",
    slug: "maestria-mexicana/pozole-coliflor",
    image: "/images/recetas/pozole_coliflor.png",
    category: "maestria-mexicana",
    time: "35 min",
    difficulty: "Medio"
  },
  {
    title: "Rajas con Crema y Pollo",
    slug: "maestria-mexicana/rajas-crema-pollo",
    image: "/images/recetas/rajas_crema_pollo.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tacos de Lechuga al Pastor",
    slug: "maestria-mexicana/tacos-lechu-pastor",
    image: "/images/recetas/tacos_pastor_lechuga.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Salpicón de Res",
    slug: "maestria-mexicana/salpicon-res",
    image: "/images/recetas/salpicon_res.png",
    category: "maestria-mexicana",
    time: "30 min",
    difficulty: "Fácil"
  },
  {
    title: "Ceviche de Pescado",
    slug: "maestria-mexicana/ceviche-pescado",
    image: "/images/recetas/ceviche_pescado.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Nopales Navegantes",
    slug: "maestria-mexicana/nopales-navegantes",
    image: "/images/recetas/nopales_navegantes.png",
    category: "maestria-mexicana",
    time: "25 min",
    difficulty: "Fácil"
  },
  {
    title: "Alambre de Res",
    slug: "maestria-mexicana/alambre-res",
    image: "/images/recetas/alambre_res.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Albóndigas al Chipotle",
    slug: "maestria-mexicana/albondigas-chipotle",
    image: "/images/recetas/albondigas_chipotle.png",
    category: "maestria-mexicana",
    time: "30 min",
    difficulty: "Fácil"
  },
  {
    title: "Caldo Tlalpeño",
    slug: "maestria-mexicana/caldo-tlalpeno",
    image: "/images/recetas/caldo_tlalpeno.png",
    category: "maestria-mexicana",
    time: "35 min",
    difficulty: "Fácil"
  },
  {
    title: "Camarones al Mojo de Ajo",
    slug: "maestria-mexicana/camarones-ajo",
    image: "/images/recetas/camarones_ajo.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Chiles Rellenos de Queso",
    slug: "maestria-mexicana/chiles-rellenos-queso",
    image: "/images/recetas/chiles_rellenos_queso.png",
    category: "maestria-mexicana",
    time: "30 min",
    difficulty: "Medio"
  },
  {
    title: "Huarache de Nopal con Cecina",
    slug: "maestria-mexicana/huarache-nopal-cecina",
    image: "/images/recetas/huarache_nopal_cecina.png",
    category: "maestria-mexicana",
    time: "15 min",
    difficulty: "Fácil"
  },
  {
    title: "Sopa de Milpa",
    slug: "maestria-mexicana/sopa-milpa",
    image: "/images/recetas/sopa_milpa.png",
    category: "maestria-mexicana",
    time: "25 min",
    difficulty: "Fácil"
  },
  {
    title: "Mixiote de Pollo",
    slug: "maestria-mexicana/mixiote-pollo",
    image: "/images/recetas/mixiote_pollo.png",
    category: "maestria-mexicana",
    time: "45 min",
    difficulty: "Medio"
  },
  {
    title: "Ensalada de Pollo Casera",
    slug: "maestria-mexicana/ensalada-pollo-casera",
    image: "/images/recetas/ensalada_pollo_casera.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pechuga Suiza",
    slug: "maestria-mexicana/pechuga-suiza",
    image: "/images/recetas/pechuga_suiza.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Barbacoa en Lechuga",
    slug: "maestria-mexicana/barbacoa-lechuga",
    image: "/images/recetas/barbacoa_lechuga.png",
    category: "maestria-mexicana",
    time: "40 min",
    difficulty: "Medio"
  },
  {
    title: "Carne Asada con Cebollitas",
    slug: "maestria-mexicana/carne-asada-cebollitas",
    image: "/images/recetas/carne_asada_cebollitas.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Chicharrón en Salsa Verde",
    slug: "maestria-mexicana/chicharron-salsa-verde",
    image: "/images/recetas/chicharron_salsa_verde.png",
    category: "maestria-mexicana",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Agua de Jamaica con Canela",
    slug: "maestria-mexicana/agua-jamaica-canela",
    image: "/images/recetas/agua_jamaica.png",
    category: "maestria-mexicana",
    time: "10 min",
    difficulty: "Fácil"
  },
  {
    title: "Ensalada Pollo Vitality",
    slug: "comidas-saladas/ensalada-pollo-vitality",
    image: "/images/recetas/ensalada_pollo_vitality_elite_v3.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Estofado Pollo Verduras",
    slug: "comidas-saladas/estofado-pollo-verduras",
    image: "/images/recetas/estofado_pollo_verduras_elite_v3.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Estofado Res Lento",
    slug: "comidas-saladas/estofado-res-lento",
    image: "/images/recetas/estofado_res_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Fajitas Pollo",
    slug: "comidas-saladas/fajitas-pollo",
    image: "/images/recetas/fajitas_pollo_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Fajitas Portobello Poblano",
    slug: "comidas-saladas/fajitas-portobello-poblano",
    image: "/images/recetas/fajitas_portobello_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Filete Res Mantequilla",
    slug: "comidas-saladas/filete-res-mantequilla",
    image: "/images/recetas/filete_res_mantequilla_ajo_hierbas_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Fish Tacos",
    slug: "comidas-saladas/fish-tacos",
    image: "/images/recetas/fish_tacos_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Hamburguesa Pavo Nube",
    slug: "comidas-saladas/hamburguesa-pavo-nube",
    image: "/images/recetas/hamburguesa_pavo_nube_elite_v4.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Hamburguesa Portobello",
    slug: "comidas-saladas/hamburguesa-portobello",
    image: "/images/recetas/hamburguesa.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Lasana Calabacin Master",
    slug: "comidas-saladas/lasana-calabacin-master",
    image: "/images/recetas/lasana_calabacin_master_elite_v3.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Lomo Mostaza Eneldo",
    slug: "comidas-saladas/lomo-mostaza-eneldo",
    image: "/images/recetas/lomo_mostaza_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Medallones Ternera Pimienta",
    slug: "comidas-saladas/medallones-ternera-pimienta",
    image: "/images/recetas/medallones_ternera_pimienta_verde_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Mole Olla",
    slug: "comidas-saladas/mole-olla",
    image: "/images/recetas/mole_olla.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Omelette Fit",
    slug: "comidas-saladas/omelette-fit",
    image: "/images/recetas/omelette_fit.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Paella Coliflor Elite",
    slug: "comidas-saladas/paella-coliflor-elite",
    image: "/images/recetas/paella_coliflor_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pasta Pesto",
    slug: "comidas-saladas/pasta-pesto",
    image: "/images/recetas/pasta_pesto_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pavo Horno Provenza",
    slug: "comidas-saladas/pavo-horno-provenza",
    image: "/images/recetas/pavo_horno_provenza_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pechuga Espinaca",
    slug: "comidas-saladas/pechuga-espinaca",
    image: "/images/recetas/pechuga_espinaca_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pechuga Rellena Ricotta",
    slug: "comidas-saladas/pechuga-rellena-ricotta",
    image: "/images/recetas/pechuga_rellena_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pescado Limon",
    slug: "comidas-saladas/pescado-limon",
    image: "/images/recetas/pescado_papillote_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pescado Papillote",
    slug: "comidas-saladas/pescado-papillote",
    image: "/images/recetas/pescado_papillote_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pimiento Quinoa",
    slug: "comidas-saladas/pimiento-quinoa",
    image: "/images/recetas/pimiento_quinoa_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pimientos Rellenos Ternera",
    slug: "comidas-saladas/pimientos-rellenos-ternera",
    image: "/images/recetas/pimientos_rellenos_ternera_quinoa_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pollo Harissa Brocoli",
    slug: "comidas-saladas/pollo-harissa-brocoli",
    image: "/images/recetas/pollo_harissa_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pollo Limon Hierbas",
    slug: "comidas-saladas/pollo-limon-hierbas",
    image: "/images/recetas/pollo_limon_hierbas_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pollo Parmesana Fit",
    slug: "comidas-saladas/pollo-parmesana-fit",
    image: "/images/recetas/pollo_parmesana_fit_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pollo Pesto Elite",
    slug: "comidas-saladas/pollo-pesto-elite",
    image: "/images/recetas/pollo_pesto_elite_v3.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pozole Veggie",
    slug: "comidas-saladas/pozole-veggie",
    image: "/images/recetas/pozole_veggie.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Rollitos Jamon",
    slug: "comidas-saladas/rollitos-jamon",
    image: "/images/recetas/rollitos_jamon_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Salmon Emerald",
    slug: "comidas-saladas/salmon-emerald",
    image: "/images/recetas/salmon_emerald_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Salmon Esparragos Prime",
    slug: "comidas-saladas/salmon-esparragos-prime",
    image: "/images/recetas/salmon_esparragos_prime_elite_v3.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Salmon Teriyaki Bowl",
    slug: "comidas-saladas/salmon-teriyaki-bowl",
    image: "/images/recetas/salmon_teriyaki_elite_v3.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Salteado Tofu Quantum",
    slug: "comidas-saladas/salteado-tofu-quantum",
    image: "/images/recetas/salteado_tofu_quantum_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Sandwich Pepino",
    slug: "comidas-saladas/sandwich-pepino",
    image: "/images/recetas/sandwich_pepino_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Sopa Lentejas",
    slug: "comidas-saladas/sopa-lentejas",
    image: "/images/recetas/sopa_lentejas_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Sopa Letras Integral",
    slug: "comidas-saladas/sopa-letras-integral",
    image: "/images/recetas/sopa_letras_integral_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Sopa Tomate Albahaca",
    slug: "comidas-saladas/sopa-tomate-albahaca",
    image: "/images/recetas/sopa_tomate_albahaca_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tacos Dorados Pollo Horno",
    slug: "comidas-saladas/tacos-dorados-pollo-horno",
    image: "/images/recetas/tacos_dorados_pollo_horno_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tacos Lechuga",
    slug: "comidas-saladas/tacos-lechuga",
    image: "/images/recetas/tacos_lechuga.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tacos Lechuga Pavo",
    slug: "comidas-saladas/tacos-lechuga-pavo",
    image: "/images/recetas/tacos_lechuga_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Ternera Vino Tinto",
    slug: "comidas-saladas/ternera-vino-tinto",
    image: "/images/recetas/ternera_vino_tinto_elite_v3.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tilapia Costra Coco",
    slug: "comidas-saladas/tilapia-costra-coco",
    image: "/images/recetas/tilapia_costra_coco_lima_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tinga Healthy",
    slug: "comidas-saladas/tinga-healthy",
    image: "/images/recetas/tinga_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tostadas Pollo Biohacker",
    slug: "comidas-saladas/tostadas-pollo-biohacker",
    image: "/images/recetas/tostadas_pollo_biohacker_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tostadas Salpicon",
    slug: "comidas-saladas/tostadas-salpicon",
    image: "/images/recetas/tostadas_salpicon_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tuna_Melt",
    slug: "comidas-saladas/tuna_melt",
    image: "/images/recetas/tuna_melt.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Wings Healthy",
    slug: "comidas-saladas/wings-healthy",
    image: "/images/recetas/wings_healthy.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Wrap Atun Col",
    slug: "comidas-saladas/wrap-atun-col",
    image: "/images/recetas/wrap_atun_col_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Zoodles Crema Roja",
    slug: "comidas-saladas/zoodles-crema-roja",
    image: "/images/recetas/zoodles_crema_roja_nano.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Zoodles Pesto Auyama",
    slug: "comidas-saladas/zoodles-pesto-auyama",
    image: "/images/recetas/zoodles_pesto_auyama_elite.png",
    category: "comidas-saladas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Bagels Almendra Low Carb",
    slug: "panaderia-y-panques/bagels-almendra-low-carb",
    image: "/images/recetas/bagels_almendra_low_carb_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Bagels Sesame",
    slug: "panaderia-y-panques/bagels-sesame",
    image: "/images/recetas/bagels_sesame.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Banana Bread",
    slug: "panaderia-y-panques/banana-bread",
    image: "/images/recetas/banana_bread.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Focaccia Romero Keto",
    slug: "panaderia-y-panques/focaccia-romero-keto",
    image: "/images/recetas/focaccia_romero_keto_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Grissini Sesamo",
    slug: "panaderia-y-panques/grissini-sesamo",
    image: "/images/recetas/grissini_sesamo_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Muffins Arandanos Limon",
    slug: "panaderia-y-panques/muffins-arandanos-limon",
    image: "/images/recetas/muffins_arandanos_limon_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Muffins Platano Chia",
    slug: "panaderia-y-panques/muffins-platano-chia",
    image: "/images/recetas/muffins.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Ajo Mozzarella",
    slug: "panaderia-y-panques/pan-ajo-mozzarella",
    image: "/images/recetas/pan_ajo_mozzarella_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Burger Sesamo",
    slug: "panaderia-y-panques/pan-burger-sesamo",
    image: "/images/recetas/pan_burger_sesamo_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Caja Integral",
    slug: "panaderia-y-panques/pan-caja-integral",
    image: "/images/recetas/pan_caja_integral_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Casero Aguacate",
    slug: "panaderia-y-panques/pan-casero-aguacate",
    image: "/images/recetas/pan_casero_aguacate.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Cebolla Hierbas",
    slug: "panaderia-y-panques/pan-cebolla-hierbas",
    image: "/images/recetas/pan_cebolla_hierbas_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Elote Keto",
    slug: "panaderia-y-panques/pan-elote-keto",
    image: "/images/recetas/pan_elote_keto_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Molde Almendra",
    slug: "panaderia-y-panques/pan-molde-almendra",
    image: "/images/recetas/pan_molde_almendra_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Semillas Ancestral",
    slug: "panaderia-y-panques/pan-semillas-ancestral",
    image: "/images/recetas/pan_semillas_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pan Tumaca Aguacate",
    slug: "panaderia-y-panques/pan-tumaca-aguacate",
    image: "/images/recetas/pan_tumaca_aguacate_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pancakes Avena Arandanos",
    slug: "desayunos/pancakes-avena-arandanos",
    image: "/images/recetas/pancakes_avena_arandanos_elite.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Waffles Protein",
    slug: "panaderia-y-panques/waffles-protein",
    image: "/images/recetas/waffles_protein.png",
    category: "panaderia-y-panques",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Brownies Batata",
    slug: "postres-sin-culpa/brownies-batata",
    image: "/images/recetas/brownies_batata_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Brownies Healthy",
    slug: "postres-sin-culpa/brownies-healthy",
    image: "/images/recetas/brownies_healthy.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Cheesecake Arandanos",
    slug: "postres-sin-culpa/cheesecake-arandanos",
    image: "/images/recetas/cheesecake_arandanos_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Cheesecake Keto",
    slug: "postres-sin-culpa/cheesecake-keto",
    image: "/images/recetas/cheesecake_keto.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Cookies Avena Chocolate",
    slug: "postres-sin-culpa/cookies-avena-chocolate",
    image: "/images/recetas/cookies_avena_chocolate_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Cookies Choco Keto",
    slug: "postres-sin-culpa/cookies-choco-keto",
    image: "/images/recetas/cookies_choco_keto_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Flan Coco Stevia",
    slug: "postres-sin-culpa/flan-coco-stevia",
    image: "/images/recetas/flan_coco_stevia_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Galletas Coco Limon",
    slug: "postres-sin-culpa/galletas-coco-limon",
    image: "/images/recetas/galletas_coco_limon_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Gelatina Frutos Rojos",
    slug: "postres-sin-culpa/gelatina-frutos-rojos",
    image: "/images/recetas/gelatina_frutos_rojos_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Gelatina Moka",
    slug: "postres-sin-culpa/gelatina-moka",
    image: "/images/recetas/gelatina_moka.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Helado Platano Tahini",
    slug: "postres-sin-culpa/helado-platano-tahini",
    image: "/images/recetas/helado_platano_tahini_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Mousse Choco Aguacate",
    slug: "postres-sin-culpa/mousse-choco-aguacate",
    image: "/images/recetas/mousse_choco_aguacate_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Peras Al Vino Fit",
    slug: "postres-sin-culpa/peras-al-vino-fit",
    image: "/images/recetas/peras_al_vino_fit_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Trufas Almendra Zen",
    slug: "postres-sin-culpa/trufas-almendra-zen",
    image: "/images/recetas/trufas_almendra_zen_elite.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Trufas Coco",
    slug: "postres-sin-culpa/trufas-coco",
    image: "/images/recetas/trufas_coco.png",
    category: "postres-sin-culpa",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Batido Energia",
    slug: "licuados-y-bebidas/batido-energia",
    image: "/images/recetas/batido_energia.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Batido Energia Celular",
    slug: "licuados-y-bebidas/batido-energia-celular",
    image: "/images/recetas/batido_energia_celular_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Batido Frambuesa Glow",
    slug: "licuados-y-bebidas/batido-frambuesa-glow",
    image: "/images/recetas/batido_frambuesa_glow_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Batido Peanut",
    slug: "licuados-y-bebidas/batido-peanut",
    image: "/images/recetas/batido_peanut.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Batido Proteina Balance",
    slug: "licuados-y-bebidas/batido-proteina-balance",
    image: "/images/recetas/batido_proteina_balance_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Chai Latte",
    slug: "licuados-y-bebidas/chai-latte",
    image: "/images/recetas/chai_latte.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Elixir Canela Vinagre",
    slug: "licuados-y-bebidas/elixir-canela-vinagre",
    image: "/images/recetas/elixir_canela_vinagre_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Elixir Curcuma",
    slug: "licuados-y-bebidas/elixir-curcuma",
    image: "/images/recetas/elixir_curcuma_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Infusion Jengibre Lemongrass",
    slug: "licuados-y-bebidas/infusion-jengibre-lemongrass",
    image: "/images/recetas/infusion_jengibre_lemongrass_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Jamaica Canela Metabolic",
    slug: "licuados-y-bebidas/jamaica-canela-metabolic",
    image: "/images/recetas/jamaica_canela_metabolic_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Jugo Verde Metabolico",
    slug: "licuados-y-bebidas/jugo-verde-metabolico",
    image: "/images/recetas/jugo_verde_metabolico_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Licuado Verde Control",
    slug: "licuados-y-bebidas/licuado-verde-control",
    image: "/images/recetas/licuado.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Limonada Lavanda",
    slug: "licuados-y-bebidas/limonada-lavanda",
    image: "/images/recetas/limonada_lavanda_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Matcha Latte Almendra",
    slug: "licuados-y-bebidas/matcha-latte-almendra",
    image: "/images/recetas/matcha_latte_almendra_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Matcha Master Focus",
    slug: "licuados-y-bebidas/matcha-master-focus",
    image: "/images/recetas/matcha_master_focus_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Smoothie Detox",
    slug: "licuados-y-bebidas/smoothie-detox",
    image: "/images/recetas/smoothie_detox.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Smoothie Espinaca Almendra",
    slug: "licuados-y-bebidas/smoothie-espinaca-almendra",
    image: "/images/recetas/smoothie_espinaca_almendra_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Smoothie Fresa Albahaca",
    slug: "licuados-y-bebidas/smoothie-fresa-albahaca",
    image: "/images/recetas/smoothie_fresa_albahaca_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Smoothie Fresa Chia",
    slug: "licuados-y-bebidas/smoothie-fresa-chia",
    image: "/images/recetas/smoothie_fresa_chia_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Smoothie Verde Detox",
    slug: "licuados-y-bebidas/smoothie-verde-detox",
    image: "/images/recetas/smoothie_verde_detox_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Te Jengibre Limon",
    slug: "licuados-y-bebidas/te-jengibre-limon",
    image: "/images/recetas/te_jengibre_limon_elite.png",
    category: "licuados-y-bebidas",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Arepas Coco Queso",
    slug: "desayunos/arepas-coco-queso",
    image: "/images/recetas/arepas_coco_queso_fresco_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Bagels Linaza",
    slug: "desayunos/bagels-linaza",
    image: "/images/recetas/bagels_linaza_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Bowl Chia Maestro",
    slug: "desayunos/bowl-chia-maestro",
    image: "/images/recetas/bowl_chia_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Bowl Yogur Coco Hemp",
    slug: "desayunos/bowl-yogur-coco-hemp",
    image: "/images/recetas/bowl_yogur_coco_hemp_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Chilaquiles Jicama",
    slug: "desayunos/chilaquiles-jicama",
    image: "/images/recetas/chilaquiles_jicama_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Frittata Verduras",
    slug: "desayunos/frittata-verduras",
    image: "/images/recetas/frittata_verduras_huerto_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Huevos Benedictine Portobello",
    slug: "desayunos/huevos-benedictine-portobello",
    image: "/images/recetas/huevos_benedictine_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Huevos Cocotte Esparragos",
    slug: "desayunos/huevos-cocotte-esparragos",
    image: "/images/recetas/huevos_cocotte_esparragos_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Huevos Revueltos Trufa",
    slug: "desayunos/huevos-revueltos-trufa",
    image: "/images/recetas/huevos_revueltos_trufa_negra_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Muffins Huevo Elite",
    slug: "desayunos/muffins-huevo-elite",
    image: "/images/recetas/muffins_huevo_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Omelette Biobalance",
    slug: "desayunos/omelette-biobalance",
    image: "/images/recetas/omelette_biobalance_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Overnight Oats Nuez",
    slug: "desayunos/overnight-oats-nuez",
    image: "/images/recetas/overnight_oats_nuez_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pancakes Almendra",
    slug: "desayunos/pancakes-almendra",
    image: "/images/recetas/pancakes_almendra_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pancakes Calabaza Spice",
    slug: "panaderia-y-panques/pancakes-calabaza-spice",
    image: "/images/recetas/pancakes_calabaza_spice_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Pancakes Proteina Frambuesa",
    slug: "desayunos/pancakes-proteina-frambuesa",
    image: "/images/recetas/pancakes_proteina_frambuesa_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Porridge Chia Canela",
    slug: "desayunos/porridge-chia-canela",
    image: "/images/recetas/porridge_chia_canela_warmup_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Shakshuka Mar Pulpo",
    slug: "desayunos/shakshuka-mar-pulpo",
    image: "/images/recetas/shakshuka_mar_pulpo_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Shakshuka Verde",
    slug: "desayunos/shakshuka-verde",
    image: "/images/recetas/shakshuka_verde_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Smoothie Bowl Espirulina",
    slug: "desayunos/smoothie-bowl-espirulina",
    image: "/images/recetas/smoothie_bowl_espirulina_coco_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tacos Hacha",
    slug: "desayunos/tacos-hacha",
    image: "/images/recetas/tacos_hacha_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tortilla Espinacas Cabra",
    slug: "desayunos/tortilla-espinacas-cabra",
    image: "/images/recetas/tortilla_espinacas_queso_cabra_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tostadas Aguacate Elite",
    slug: "desayunos/tostadas-aguacate-elite",
    image: "/images/recetas/tostadas_aguacate_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Tostadas Keto Salmon",
    slug: "desayunos/tostadas-keto-salmon",
    image: "/images/recetas/tostadas_keto_salmon_ahumado_elite.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
  {
    title: "Waffles Calabaza",
    slug: "desayunos/waffles-calabaza",
    image: "/images/recetas/waffles_calabaza_elite_v3.png",
    category: "desayunos",
    time: "20 min",
    difficulty: "Fácil"
  },
];
