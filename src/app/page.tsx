'use client';

import React, { useState } from 'react';
import {
  ShieldCheck,
  Check,
  Lock,
  Sparkles,
  Clock,
  ChevronDown,
  ShoppingBag,
  Gift,
  BookOpen,
  CreditCard,
  Zap,
  X,
  Eye,
  Utensils,
  Award,
} from 'lucide-react';
import PantryMatcher from '@/components/PantryMatcher';
import LeadMagnetWhatsApp from '@/components/LeadMagnetWhatsApp';
import {
  OFFER_CONFIG,
  buildHotmartCheckoutUrl,
  buildMercadoPagoUrl,
  trackEvent,
} from '@/config/offer';

const GALLERY_THUMBS = [
  { src: '/images/v2/hero-bundle.jpg', label: 'Sistema Completo PicoCero™' },
  { src: '/images/v2/pan-ajo-skillet.jpg', label: 'Pan de Ajo 8 Min' },
  { src: '/images/v2/chilaquiles-verdes.jpg', label: 'Chilaquiles Verdes' },
  { src: '/images/v2/cheesecake-vasco.jpg', label: 'Cheesecake Vasco' },
];

const FEATURED_PLATES = [
  {
    title: 'Pan de Ajo y Mozzarella en Sartén',
    category: 'Panadería 5 Min',
    time: '8 min',
    img: '/images/v2/pan-ajo-skillet.jpg',
    note: 'Harina de almendra + mozzarella gratinado. Cero pico postprandial.',
  },
  {
    title: 'Chilaquiles Verdes Crujientes',
    category: 'Desayuno Mexicano',
    time: '12 min',
    img: '/images/v2/chilaquiles-verdes.jpg',
    note: 'Totopos horneados de ajonjolí + proteína primero para curva plana.',
  },
  {
    title: 'Tacos al Pastor en Hoja de Jícama',
    category: 'Comida & Airfryer',
    time: '15 min',
    img: '/images/v2/tacos-pastor.jpg',
    note: 'Tortilla crocante natural + achiote casero sin azúcar añadida.',
  },
  {
    title: 'Pizza Margarita & Pesto Base Almendra',
    category: 'Comida & Airfryer',
    time: '15 min',
    img: '/images/v2/pizza-sarten.jpg',
    note: 'Base dorada crujiente rica en fibra y grasa saludable.',
  },
  {
    title: 'Cheesecake Vasco de Limón y Arándanos',
    category: 'Postres Reales',
    time: '12 min',
    img: '/images/v2/cheesecake-vasco.jpg',
    note: 'Cremoso horneado con monk fruit y ralladura cítrica real.',
  },
  {
    title: 'Brownie Fudge de Pecanas y Cacao',
    category: 'Postres Reales',
    time: '14 min',
    img: '/images/v2/brownie-fudge.jpg',
    note: '70% cacao + nuez tostada para saciedad dulce sin rebote.',
  },
  {
    title: 'Pancakes Esponjosos de Almendra & Frutos',
    category: 'Panadería 5 Min',
    time: '8 min',
    img: '/images/v2/pancakes-almendra.jpg',
    note: 'Textura real sin harina refinada ni mieles escondidas.',
  },
  {
    title: 'Frappé Moka Proteico Sin Jarabes',
    category: 'Bebidas & Snacks',
    time: '5 min',
    img: '/images/v2/frappe-moka.jpg',
    note: 'Cold brew + crema batida limpia de proteína sin lactosa pesada.',
  },
];

const INSIDE_PREVIEWS = [
  {
    num: 'Receta #01',
    title: 'Pan de Ajo y Mozzarella al Sartén',
    category: 'Desayunos & Panes 5 Min',
    time: '8 min',
    portions: '2 porciones',
    img: '/images/v2/pan-ajo-skillet.jpg',
    curveNote:
      'La harina de almendra más la grasa natural del mozzarella frenan casi por completo el vaciamiento gástrico, evitando el pico brusco del pan blanco.',
    ingredients: [
      '4 cdas de harina de almendra',
      '1 huevo entero + 1 cda de queso crema',
      '1/2 cdita de polvo para hornear',
      '60 g de queso mozzarella rallado',
      '1 cda de mantequilla + 1 diente de ajo picado y perejil',
    ],
    steps: [
      'Mezcla la harina de almendra, huevo, queso crema y polvo para hornear en un tazón.',
      'Cocina 90 segundos en microondas o 4 minutos en sartén tapado hasta formar un pan firme; corta en rebanadas.',
      'Unta la mantequilla suavizada con ajo picado y perejil sobre cada rebanada.',
      'Cubre con mozzarella y dora 3 minutos en sartén tapado o freidora de aire a 190 °C hasta gratinar.',
    ],
    tip: 'Si agregas una pizca de orégano seco antes de gratinar, sabe idéntico al pan de pizzería artesanal.',
  },
  {
    num: 'Receta #22',
    title: 'Tacos al Pastor en Hoja de Jícama',
    category: 'Comida & Airfryer',
    time: '15 min',
    portions: '2 porciones (6 tacos)',
    img: '/images/v2/tacos-pastor.jpg',
    curveNote:
      'Mantienes intacto el sabor del adobo de achiote y piña taquera sustituyendo la tortilla refinada por fibra fresca de jícama crocante.',
    ingredients: [
      '250 g de lomo de cerdo o pollo en tiras finas',
      '1 cda de pasta de achiote + jugo de 1/2 naranja',
      '6 láminas delgadas de jícama fresca (tortillas naturales)',
      'Cilantro fresco, cebolla picada y limón al gusto',
      '2 cdas de piña fresca en cubitos mini',
    ],
    steps: [
      'Marina la carne 5 minutos con el achiote disuelto en jugo de naranja, sal y una pizca de comino.',
      'Sella en sartén bien caliente o airfryer a 200 °C por 8–10 minutos hasta que los bordes doren.',
      'Calienta ligeramente las láminas de jícama 15 segundos por lado para flexibilizarlas.',
      'Sirve la carne encima con cebolla, cilantro, piña en cubitos y abundante limón.',
    ],
    tip: 'Acompaña con aguacate machacado antes del primer bocado para mayor saciedad.',
  },
];

const FAQS = [
  {
    q: '¿Y si no sé cocinar o tengo muy poco tiempo?',
    a: 'No necesitas experiencia en cocina. Todas las recetas están diseñadas en 3 a 4 pasos claros de 5 a 15 minutos usando sartén común, microondas o freidora de aire.',
  },
  {
    q: '¿Me sirve si vivo con mi familia y no quiero cocinar doble?',
    a: 'Sí. Nadie siente que está "a dieta": pan de ajo gratinado, pizza, tacos al pastor, chilaquiles crujientes y cheesecake vasco le encantan a toda la familia.',
  },
  {
    q: '¿Necesito ingredientes caros o raros de tienda naturista?',
    a: 'No. Cada fórmula está adaptada al súper y mercado común en México y Latinoamérica: huevo, queso real, aguacate, harina de almendra o coco, cacao puro, jamaica y limón.',
  },
  {
    q: '¿Por qué este método sí funciona cuando otras dietas me daban ansiedad?',
    a: 'No quitamos el sabor ni te mandamos lechuga hervida. Cambiamos la matriz del alimento (fibra + grasa + proteína antes del toque dulce con monk fruit) para disfrutar pan, tacos y postre manteniendo estable tu glucosa.',
  },
  {
    q: '¿Cómo recibo el libro completo y cuánto tarda en llegar?',
    a: 'La entrega es 100% digital e inmediata. Pagas una sola vez con tarjeta, OXXO, PayPal o moneda local vía Hotmart (o SPEI / Mercado Pago en México) y descargas el Sistema Completo + los 2 Bonos al instante en tu celular o computadora.',
  },
  {
    q: '¿Tengo garantía si siento que no es para mí?',
    a: 'Sí. Tienes garantía incondicional de satisfacción de 7 días respaldada directamente por Hotmart: si no te convence, solicitas el reembolso del 100% con un clic.',
  },
];

export default function HomePage() {
  const [selectedThumb, setSelectedThumb] = useState(0);
  const [selectedPreview, setSelectedPreview] = useState(0);
  const [openFaq, setOpenFaq] = useState<number | null>(0);

  const checkoutUrl = buildHotmartCheckoutUrl('store_hero_hotmart');
  const mpUrl = buildMercadoPagoUrl('store_hero_mp');
  const preview = INSIDE_PREVIEWS[selectedPreview];

  return (
    <div className="bg-doodle-navidad text-[#1C1917] pb-20 md:pb-0">
      {/* CINTILLO EDICIÓN LIMITADA DICIEMBRE */}
      <div className="bg-gradient-to-r from-[#0F291E] via-[#133325] to-[#0F291E] text-[#FAF7F2] border-b border-[#C89B3C]/35 px-4 py-2.5 text-center text-xs md:text-[13px] font-medium">
        <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-[#9F1239] text-[#FFFDF7] font-extrabold text-[10px] uppercase tracking-wider mr-2 align-middle border border-[#C89B3C]/40">
          <span className="text-[#FDE047]">✦</span> Edición Limitada Diciembre
        </span>
        Incluye <strong>GRATIS el Bono #3: Especial Posadas &amp; Cena Navideña Sin Picos</strong> (hasta el 31 de dic).
      </div>

      {/* 1. HERO SHOPIFY SPLIT PRODUCT SHOWCASE */}
      <section id="comprar" className="max-w-7xl mx-auto px-4 md:px-6 pt-8 pb-16 md:py-16 scroll-mt-24">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-14 items-start">
          {/* Left: Product Visual Gallery */}
          <div className="lg:col-span-7 space-y-4">
            <div className="aspect-[4/3] w-full rounded-3xl overflow-hidden bg-white border border-[#E6DFD3] shadow-[0_24px_60px_-24px_rgba(15,41,30,0.18)] relative">
              <img
                src={GALLERY_THUMBS[selectedThumb].src}
                alt={GALLERY_THUMBS[selectedThumb].label}
                className="w-full h-full object-cover transition-all duration-300"
              />
              <span className="absolute bottom-4 left-4 px-4 py-1.5 rounded-full bg-[#0F291E]/90 text-white text-xs font-bold backdrop-blur-sm">
                {GALLERY_THUMBS[selectedThumb].label}
              </span>
            </div>

            <div className="grid grid-cols-4 gap-3">
              {GALLERY_THUMBS.map((item, idx) => (
                <button
                  key={item.label}
                  type="button"
                  onClick={() => setSelectedThumb(idx)}
                  className={`aspect-[4/3] rounded-2xl overflow-hidden border-2 transition-all ${
                    selectedThumb === idx
                      ? 'border-[#0F291E] ring-2 ring-[#C89B3C]/50 shadow-md'
                      : 'border-[#E6DFD3] opacity-75 hover:opacity-100'
                  }`}
                >
                  <img src={item.src} alt={item.label} className="w-full h-full object-cover" />
                </button>
              ))}
            </div>
          </div>

          {/* Right: Shopify High-Converting Buy Box */}
          <div className="lg:col-span-5 bg-white rounded-3xl border border-[#E6DFD3] p-7 md:p-9 shadow-[0_20px_50px_-24px_rgba(15,41,30,0.12)] space-y-6 relative overflow-hidden">
            {/* Adorno botánico navideño sutil en esquina superior derecha */}
            <svg
              aria-hidden="true"
              viewBox="0 0 120 90"
              className="pointer-events-none absolute -top-2 -right-2 w-24 h-20 opacity-85"
            >
              <path
                d="M118 4 C92 14, 70 22, 46 18 M104 12 C94 28, 86 38, 72 44 M90 16 C82 8, 72 6, 62 10 M112 24 C102 38, 98 50, 92 60"
                fill="none"
                stroke="#0F291E"
                strokeWidth="2.2"
                strokeLinecap="round"
                opacity="0.35"
              />
              <circle cx="88" cy="20" r="3.6" fill="#9F1239" />
              <circle cx="96" cy="24" r="3.2" fill="#9F1239" />
              <circle cx="91" cy="28" r="2.8" fill="#C89B3C" />
              <path
                d="M42 12 L44 17 L49 18 L45 21 L46 26 L42 23 L38 26 L39 21 L35 18 L40 17 Z"
                fill="#C89B3C"
                opacity="0.65"
              />
            </svg>
            <div className="flex items-center justify-between gap-2 flex-wrap relative">
              <div className="flex items-center gap-1.5">
                <Award className="w-4 h-4 text-[#C89B3C]" />
                <span className="text-xs font-bold text-[#0F291E]">Edición Diciembre</span>
                <span className="text-xs text-[#78716C]">• Criterio Nutricional</span>
              </div>
              <span className="px-3 py-1 rounded-full bg-[#FDF3D7] text-[#8C6513] text-[11px] font-extrabold uppercase tracking-wider">
                + Bono Navidad Gratis
              </span>
            </div>

            <div className="space-y-3">
              <h1 className="font-editorial text-3xl md:text-4xl font-bold text-[#0F291E] leading-[1.08] tracking-tight">
                Disfruta cenas de Navidad, pan caliente y postre sin disparar tu glucosa
              </h1>
              <p className="text-sm md:text-base text-[#57534E] leading-relaxed">
                No cenes lechuga en diciembre ni esperes hasta enero: <strong>50 recetas en 5–15 min</strong> con criterio glucémico claro + <strong>3 Bonos exclusivos</strong> (incluye Especial Posadas).
              </p>
            </div>

            {/* Price Anchor */}
            <div className="flex items-baseline gap-2.5 flex-wrap pt-1">
              <span className="font-editorial text-3xl xl:text-4xl font-bold text-[#0F291E] whitespace-nowrap">
                ${OFFER_CONFIG.currentPriceUsd} USD
              </span>
              <span className="text-sm xl:text-base text-[#78716C] line-through font-semibold whitespace-nowrap">
                ${OFFER_CONFIG.originalPriceUsd} USD
              </span>
              <span className="ml-auto px-2.5 py-1 rounded-md bg-[#FDF3D7] text-[#8C6513] text-[11px] font-extrabold whitespace-nowrap">
                AHORRAS 57%
              </span>
            </div>

            {/* Single Dominant Primary CTA (Hotmart) */}
            <div className="space-y-2.5">
              <a
                href={checkoutUrl}
                target="_blank"
                rel="noopener noreferrer"
                onClick={() =>
                  trackEvent('begin_checkout', {
                    method: 'hotmart',
                    value: OFFER_CONFIG.currentPriceUsd,
                  })
                }
                className="w-full py-4 px-6 rounded-full bg-[#059669] hover:bg-[#047857] text-white font-extrabold text-base flex items-center justify-center gap-2.5 shadow-[0_14px_30px_-8px_rgba(5,150,105,0.5)] hover:shadow-[0_16px_34px_-8px_rgba(4,120,87,0.6)] transition-all"
              >
                <ShoppingBag className="w-4 h-4 text-[#FEF08A]" />
                <span>Comprar Ahora — Acceso Inmediato</span>
              </a>
              <p className="text-center text-[11px] text-[#57534E] leading-relaxed">
                Pago seguro vía <strong>Hotmart</strong> (Tarjeta, OXXO, PayPal y moneda local). Recibes el PDF en tu correo al instante (OXXO al acreditarse).{' '}
                <a
                  href={mpUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  onClick={() =>
                    trackEvent('begin_checkout', {
                      method: 'mercadopago',
                      value: OFFER_CONFIG.currentPriceMxn,
                    })
                  }
                  className="underline font-semibold text-[#0F291E] hover:text-[#C89B3C] transition-colors"
                >
                  ¿En México? Prefieres SPEI / Mercado Pago (${OFFER_CONFIG.currentPriceMxn} MXN)
                </a>
              </p>
            </div>

            {/* Micro-bullets */}
            <div className="space-y-2 pt-2 border-t border-[#E6DFD3] text-xs text-[#44403C] font-medium">
              <div className="flex items-center gap-2">
                <Check className="w-4 h-4 text-[#0F291E] shrink-0" />
                <span>Libro Digital PRO (50 recetas organizadas en 4 bloques)</span>
              </div>
              <div className="flex items-center gap-2">
                <Check className="w-4 h-4 text-[#0F291E] shrink-0" />
                <span><strong>Bono #1 Gratis:</strong> Guía para Comer Fuera de Casa (Restaurantes, Cafeterías y Reuniones)</span>
              </div>
              <div className="flex items-center gap-2">
                <Check className="w-4 h-4 text-[#0F291E] shrink-0" />
                <span><strong>Bono #2 Gratis:</strong> Menú 14 Días + Lista de Súper</span>
              </div>
              <div className="flex items-center gap-2 bg-[#FDF3D7]/60 -mx-2 px-2 py-1.5 rounded-lg border border-[#C89B3C]/30">
                <Check className="w-4 h-4 text-[#8C6513] shrink-0" />
                <span><strong>Bono #3 (Solo Diciembre):</strong> Especial Posadas &amp; Cena Navideña (Buñuelos, Ponche, Chocolate y Protocolo)</span>
              </div>
            </div>

            <div className="flex items-center justify-between text-[11px] text-[#78716C] pt-1 font-semibold">
              <span className="flex items-center gap-1">
                <Lock className="w-3.5 h-3.5 text-[#0F291E]" /> Compra cifrada
              </span>
              <span className="flex items-center gap-1">
                <ShieldCheck className="w-3.5 h-3.5 text-[#0F291E]" /> Garantía 7 días
              </span>
              <span className="flex items-center gap-1">
                <Zap className="w-3.5 h-3.5 text-[#C89B3C]" /> Envío inmediato
              </span>
            </div>
          </div>
        </div>
      </section>

      {/* 2. QUÉ INCLUYE / EL MÉTODO (3 PILARES CLAROS) */}
      <section id="que-incluye" className="border-y border-[#E6DFD3] bg-white py-16 md:py-20 scroll-mt-24">
        <div className="max-w-7xl mx-auto px-4 md:px-6 space-y-12">
          <div className="text-center max-w-2xl mx-auto space-y-3">
            <span className="text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C]">
              Criterio Nutricional Aplicado
            </span>
            <h2 className="font-editorial text-3xl md:text-5xl font-bold text-[#0F291E]">
              Diseñado para que no abandones a la semana
            </h2>
            <p className="text-sm md:text-base text-[#57534E]">
              Cada receta está calibrada para quitarte el antojo real manteniendo la saciedad y evitando la montaña rusa glucémica.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {[
              {
                icon: BookOpen,
                num: '01',
                title: 'Orden de Ingesta & Matriz Real',
                desc: 'Combinamos fibra vegetal, grasa saludable y proteína antes del toque dulce para aplanar la absorción en cada comida.',
              },
              {
                icon: Clock,
                num: '02',
                title: 'Recetas de 5 a 15 Minutos',
                desc: 'Nada de pasar 2 horas cocinando. Panes en sartén, platillos en airfryer y postres fríos listos antes de que llegue el antojo.',
              },
              {
                icon: Gift,
                num: '03',
                title: 'Incluye Vida Real Fuera de Casa',
                desc: '¿Restaurantes, taquerías, cafeterías o reuniones familiares? El Bono #1 te dice exactamente qué pedir y en qué orden comerlo.',
              },
            ].map((p) => (
              <div
                key={p.num}
                className="p-8 rounded-3xl bg-[#FAF7F2] border border-[#E6DFD3] space-y-4"
              >
                <div className="flex items-center justify-between">
                  <div className="w-11 h-11 rounded-2xl bg-[#0F291E] text-[#FAF7F2] flex items-center justify-center">
                    <p.icon className="w-5 h-5 text-[#C89B3C]" />
                  </div>
                  <span className="font-editorial text-2xl font-bold text-[#D6CEC0]">{p.num}</span>
                </div>
                <h3 className="font-editorial text-xl font-bold text-[#0F291E]">{p.title}</h3>
                <p className="text-sm text-[#57534E] leading-relaxed">{p.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* 3. COLECCIÓN VISUAL CON FOTOS EDITORIALES NUEVAS */}
      <section id="coleccion" className="max-w-7xl mx-auto px-4 md:px-6 py-16 md:py-24 space-y-12 scroll-mt-24">
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div className="space-y-2 max-w-2xl">
            <span className="text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C]">
              Vista previa dentro del Sistema
            </span>
            <h2 className="font-editorial text-3xl md:text-5xl font-bold text-[#0F291E]">
              Antojos reales que sí vas a preparar esta semana
            </h2>
          </div>
          <a
            href="#comprar"
            className="text-sm font-bold text-[#0F291E] underline underline-offset-4 hover:text-[#C89B3C] transition-colors shrink-0"
          >
            Ver las 50 recetas completas →
          </a>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {FEATURED_PLATES.map((plate) => (
            <div
              key={plate.title}
              className="group rounded-3xl bg-white border border-[#E6DFD3] overflow-hidden shadow-sm hover:shadow-xl transition-all flex flex-col"
            >
              <div className="aspect-[4/3] overflow-hidden relative bg-[#F1EBE0]">
                <img
                  src={plate.img}
                  alt={plate.title}
                  className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                />
                <span className="absolute top-3 left-3 px-2.5 py-1 rounded-full bg-white/95 text-[#0F291E] text-[10px] font-extrabold shadow-sm">
                  {plate.time}
                </span>
              </div>
              <div className="p-5 space-y-2 flex-1 flex flex-col justify-between">
                <div>
                  <span className="text-[10px] font-extrabold uppercase tracking-wider text-[#C89B3C]">
                    {plate.category}
                  </span>
                  <h3 className="font-editorial text-lg font-bold text-[#0F291E] mt-1 leading-snug">
                    {plate.title}
                  </h3>
                </div>
                <p className="text-xs text-[#57534E] leading-relaxed pt-1">{plate.note}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* 3B. MIRA POR DENTRO DEL LIBRO (PRUEBA EDITORIAL REAL) */}
      <section className="max-w-6xl mx-auto px-4 md:px-6 pb-16 md:pb-24">
        <div className="rounded-[2rem] bg-white border border-[#E6DFD3] p-6 md:p-10 shadow-[0_20px_50px_-24px_rgba(15,41,30,0.12)] space-y-8">
          <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 border-b border-[#F1EBE0] pb-6">
            <div className="space-y-2">
              <span className="inline-flex items-center gap-1.5 text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C]">
                <Eye className="w-3.5 h-3.5" /> Mira por Dentro del Manual
              </span>
              <h2 className="font-editorial text-2xl md:text-4xl font-bold text-[#0F291E]">
                Así viene explicada cada una de las 50 recetas
              </h2>
              <p className="text-sm text-[#57534E] max-w-xl">
                Sin paja ni texto plano aburrido: ingredientes exactos de súper común, Nota de Curva Glucémica y pasos claros en 5–15 minutos.
              </p>
            </div>
            <div className="flex gap-2 shrink-0">
              {INSIDE_PREVIEWS.map((item, idx) => (
                <button
                  key={item.num}
                  type="button"
                  onClick={() => setSelectedPreview(idx)}
                  className={`px-4 py-2.5 rounded-full text-xs font-extrabold transition-all ${
                    selectedPreview === idx
                      ? 'bg-[#0F291E] text-white shadow-sm'
                      : 'bg-[#FAF7F2] text-[#57534E] border border-[#E6DFD3] hover:text-[#0F291E]'
                  }`}
                >
                  {item.num}
                </button>
              ))}
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
            <div className="lg:col-span-5 space-y-4">
              <div className="aspect-[4/3] rounded-2xl overflow-hidden border border-[#E6DFD3] relative bg-[#FAF7F2]">
                <img src={preview.img} alt={preview.title} className="w-full h-full object-cover" />
                <span className="absolute top-3 left-3 px-3 py-1 rounded-full bg-[#0F291E] text-white text-[10px] font-extrabold uppercase tracking-wider">
                  {preview.category}
                </span>
                <span className="absolute bottom-3 right-3 px-3 py-1 rounded-full bg-white/95 text-[#0F291E] text-[11px] font-extrabold shadow-sm">
                  {preview.time} • {preview.portions}
                </span>
              </div>
              <div className="p-4 rounded-2xl bg-[#E9F2EC]/70 border border-[#C5DDD0] space-y-1">
                <span className="text-[10px] font-extrabold uppercase tracking-widest text-[#0F291E]">
                  Criterio Glucémico PicoCero
                </span>
                <p className="text-xs text-[#1C1917] leading-relaxed font-medium">{preview.curveNote}</p>
              </div>
            </div>

            <div className="lg:col-span-7 space-y-6">
              <div>
                <span className="text-xs font-extrabold text-[#C89B3C] uppercase tracking-wider">{preview.num}</span>
                <h3 className="font-editorial text-2xl md:text-3xl font-bold text-[#0F291E] mt-1">{preview.title}</h3>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
                <div className="space-y-2.5">
                  <h4 className="text-xs font-extrabold uppercase tracking-wider text-[#0F291E] flex items-center gap-1.5">
                    <Utensils className="w-3.5 h-3.5 text-[#C89B3C]" /> Ingredientes Exactos
                  </h4>
                  <ul className="space-y-2 text-xs md:text-sm text-[#44403C]">
                    {preview.ingredients.map((ing) => (
                      <li key={ing} className="flex items-start gap-2">
                        <Check className="w-3.5 h-3.5 text-[#0F291E] shrink-0 mt-1" />
                        <span>{ing}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="space-y-2.5">
                  <h4 className="text-xs font-extrabold uppercase tracking-wider text-[#0F291E] flex items-center gap-1.5">
                    <Clock className="w-3.5 h-3.5 text-[#C89B3C]" /> Paso a Paso Real
                  </h4>
                  <ol className="space-y-2 text-xs md:text-sm text-[#44403C] list-decimal list-inside">
                    {preview.steps.map((st) => (
                      <li key={st} className="leading-relaxed">{st}</li>
                    ))}
                  </ol>
                </div>
              </div>

              <div className="p-4 rounded-2xl bg-[#FAF7F2] border border-[#E6DFD3] text-xs text-[#57534E]">
                <strong className="text-[#0F291E]">Tip de cocina:</strong> {preview.tip}
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* 4. EXPLORADOR INTERACTIVO DE ANTOJOS */}
      <PantryMatcher />

      {/* 5. COMPARATIVA HONESTA: RECETARIO GENÉRICO VS PICOCERO */}
      <section className="max-w-5xl mx-auto px-4 md:px-6 my-16 md:my-24">
        <div className="text-center space-y-2 mb-10">
          <span className="text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C]">
            Por qué no son 200 recetas genéricas
          </span>
          <h2 className="font-editorial text-3xl md:text-4xl font-bold text-[#0F291E]">
            Calidad curada sobre relleno repetitivo
          </h2>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="p-8 rounded-3xl bg-[#F1EBE0]/60 border border-[#E6DFD3] space-y-4">
            <h3 className="font-editorial text-xl font-bold text-[#57534E]">
              Recetarios genéricos de internet
            </h3>
            <ul className="space-y-3 text-sm text-[#57534E]">
              {[
                '200 títulos de relleno repetitivos sin criterio clínico',
                'Ingredientes europeos o mieles que sí disparan picos',
                'Te dejan solo cuando sales a comer o vas de viaje',
                'Sin orden práctico ni menú real semanal',
              ].map((txt) => (
                <li key={txt} className="flex items-start gap-2.5">
                  <X className="w-4 h-4 text-rose-600 shrink-0 mt-0.5" />
                  <span>{txt}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="p-8 rounded-3xl bg-white border-2 border-[#0F291E] shadow-lg space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="font-editorial text-xl font-bold text-[#0F291E]">
                Sistema PicoCero™
              </h3>
              <span className="px-2.5 py-1 rounded-full bg-[#0F291E] text-[#C89B3C] text-[10px] font-extrabold uppercase">
                Curado
              </span>
            </div>
            <ul className="space-y-3 text-sm text-[#1C1917] font-medium">
              {[
                '50 fórmulas probadas de pan, tacos, postres y bebidas',
                'Nota práctica "Criterio Glucémico" y sustituciones mexicanas',
                'Incluye Guía para Comer Fuera de Casa (Restaurantes y Reuniones)',
                'Plan Táctico de 14 Días + Lista de Súper en 3 columnas',
              ].map((txt) => (
                <li key={txt} className="flex items-start gap-2.5">
                  <Check className="w-4 h-4 text-[#0F291E] shrink-0 mt-0.5" />
                  <span>{txt}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      {/* 6. LEAD MAGNET GRATIS EDITORIAL */}
      <LeadMagnetWhatsApp />

      {/* 6B. SELLO DE CONFIANZA Y GARANTÍA HOTMART 7 DÍAS */}
      <section className="max-w-5xl mx-auto px-4 md:px-6 my-12 md:my-16">
        <div className="rounded-3xl bg-white border border-[#E6DFD3] p-6 md:p-8 flex flex-col md:flex-row items-center gap-6 shadow-sm">
          <div className="w-16 h-16 rounded-2xl bg-[#E9F2EC] text-[#0F291E] flex items-center justify-center shrink-0">
            <ShieldCheck className="w-9 h-9 text-[#0F291E]" />
          </div>
          <div className="space-y-1.5 text-center md:text-left">
            <span className="text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C]">
              Compra Protegida • Riesgo Cero
            </span>
            <h3 className="font-editorial text-xl md:text-2xl font-bold text-[#0F291E]">
              Garantía Incondicional de 7 Días respaldada por Hotmart
            </h3>
            <p className="text-sm text-[#57534E] leading-relaxed">
              Descarga el manual completo y las guías hoy mismo. Si en los próximos 7 días sientes que las recetas no son prácticas para tu cocina, solicitas el reembolso del 100% directamente en la plataforma sin preguntas incómodas.
            </p>
          </div>
        </div>
      </section>

      {/* 7. FAQ ACORDEÓN */}
      <section id="faq" className="max-w-3xl mx-auto px-4 md:px-6 my-16 md:my-24 scroll-mt-24">
        <div className="text-center mb-10 space-y-2">
          <span className="text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C]">
            Preguntas Frecuentes
          </span>
          <h2 className="font-editorial text-3xl md:text-4xl font-bold text-[#0F291E]">
            Resuelve tus dudas en 30 segundos
          </h2>
        </div>

        <div className="space-y-3">
          {FAQS.map((item, idx) => {
            const open = openFaq === idx;
            return (
              <div
                key={item.q}
                className="rounded-2xl bg-white border border-[#E6DFD3] overflow-hidden"
              >
                <button
                  type="button"
                  onClick={() => setOpenFaq(open ? null : idx)}
                  className="w-full px-6 py-5 text-left flex items-center justify-between gap-4 font-bold text-[#0F291E] text-sm md:text-base"
                >
                  <span>{item.q}</span>
                  <ChevronDown
                    className={`w-4 h-4 text-[#C89B3C] shrink-0 transition-transform ${
                      open ? 'rotate-180' : ''
                    }`}
                  />
                </button>
                {open && (
                  <div className="px-6 pb-5 text-sm text-[#57534E] leading-relaxed border-t border-[#F1EBE0] pt-3">
                    {item.a}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </section>

      {/* 8. CTA FINAL LIMPIO */}
      <section className="max-w-5xl mx-auto px-4 md:px-6 pb-20">
        <div className="rounded-[2rem] bg-[#0F291E] text-white p-8 md:p-14 text-center space-y-6 shadow-xl">
          <Sparkles className="w-7 h-7 text-[#C89B3C] mx-auto" />
          <h2 className="font-editorial text-3xl md:text-5xl font-bold max-w-2xl mx-auto leading-tight">
            Empieza hoy con el Sistema completo en tu celular
          </h2>
          <p className="text-white/80 text-sm md:text-base max-w-xl mx-auto">
            Pago único sin suscripciones: llévate los 50 Antojos Reales + Guía para Comer Fuera + Plan 14 Días + <strong>Bono #3 Especial Navidad &amp; Posadas</strong> (solo diciembre) con garantía de 7 días.
          </p>
          <div className="space-y-3 pt-2">
            <a
              href={buildHotmartCheckoutUrl('store_bottom_hotmart')}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full sm:w-auto inline-flex px-8 py-4 rounded-full bg-[#C89B3C] hover:bg-[#b58a2e] text-[#1C1917] font-extrabold text-sm items-center justify-center gap-2 transition-all"
            >
              <CreditCard className="w-4 h-4" />
              Comprar Ahora — Acceso Inmediato • ${OFFER_CONFIG.currentPriceUsd} USD
            </a>
            <div className="text-xs text-white/70">
              <a
                href={buildMercadoPagoUrl('store_bottom_mp')}
                target="_blank"
                rel="noopener noreferrer"
                className="underline hover:text-white transition-colors"
              >
                ¿En México? Prefieres transferencia SPEI / Mercado Pago (${OFFER_CONFIG.currentPriceMxn} MXN)
              </a>
            </div>
          </div>
        </div>
      </section>

      {/* Sticky Bottom Checkout Bar on Mobile */}
      <div className="fixed bottom-0 inset-x-0 z-50 md:hidden bg-white/95 backdrop-blur-md border-t border-[#E6DFD3] px-4 py-3 flex items-center justify-between gap-3">
        <div className="leading-tight">
          <div className="text-[10px] font-extrabold uppercase tracking-wider text-[#78716C]">
            Sistema Completo + Bonos
          </div>
          <div className="font-editorial font-bold text-lg text-[#0F291E]">
            ${OFFER_CONFIG.currentPriceUsd} USD
          </div>
        </div>
        <a
          href="#comprar"
          className="px-5 py-3 rounded-full bg-[#059669] hover:bg-[#047857] text-white font-extrabold text-xs uppercase tracking-wider shrink-0 shadow-md"
        >
          Obtener Ahora
        </a>
      </div>
    </div>
  );
}
