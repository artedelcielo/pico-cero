'use client';

import React, { useState } from 'react';
import {
  Star,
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
  { src: '/images/v2/hero-bundle-3d.jpg', label: 'Edición 2.0 Completa' },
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

const FAQS = [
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
    a: 'La entrega es 100% digital e inmediata. Pagas una sola vez con tarjeta, OXXO, PayPal o SPEI vía Hotmart / Mercado Pago y descargas el Sistema Completo + los 2 Bonos al instante en tu celular o computadora.',
  },
  {
    q: '¿Tengo garantía si siento que no es para mí?',
    a: 'Sí. Tienes garantía total de satisfacción de 7 días respaldada directamente por la plataforma de pago y soporte personalizado por WhatsApp.',
  },
];

export default function HomePage() {
  const [selectedThumb, setSelectedThumb] = useState(0);
  const [payMethod, setPayMethod] = useState<'hotmart' | 'mercadopago'>('hotmart');
  const [openFaq, setOpenFaq] = useState<number | null>(0);

  const checkoutUrl =
    payMethod === 'hotmart'
      ? buildHotmartCheckoutUrl('store_hero_hotmart')
      : buildMercadoPagoUrl('store_hero_mp');

  return (
    <div className="bg-[#FAF7F2] text-[#1C1917] pb-20 md:pb-0">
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
          <div className="lg:col-span-5 bg-white rounded-3xl border border-[#E6DFD3] p-7 md:p-9 shadow-[0_20px_50px_-24px_rgba(15,41,30,0.12)] space-y-6">
            <div className="flex items-center justify-between gap-2 flex-wrap">
              <div className="flex items-center gap-1.5">
                {[...Array(5)].map((_, i) => (
                  <Star key={i} className="w-4 h-4 fill-[#C89B3C] text-[#C89B3C]" />
                ))}
                <span className="text-xs font-bold text-[#1C1917] ml-1">4.9/5</span>
                <span className="text-xs text-[#78716C]">• Edición 2026</span>
              </div>
              <span className="px-3 py-1 rounded-full bg-[#E9F2EC] text-[#0F291E] text-[11px] font-extrabold uppercase tracking-wider">
                Acceso Inmediato
              </span>
            </div>

            <div className="space-y-3">
              <h1 className="font-editorial text-3xl md:text-4xl font-bold text-[#0F291E] leading-[1.08] tracking-tight">
                Sistema Antojos Reales Sin Picos de Glucosa
              </h1>
              <p className="text-sm md:text-base text-[#57534E] leading-relaxed">
                Edición digital completa: <strong>50 recetas modernas en 5–15 min</strong> (panes de sartén, comida mexicana real, postres cremosos y bebidas) con criterio glucémico + <strong>2 Bonos incluidos</strong>.
              </p>
            </div>

            {/* Price Anchor */}
            <div className="flex items-baseline gap-2.5 flex-wrap pt-1">
              <span className="font-editorial text-3xl xl:text-4xl font-bold text-[#0F291E] whitespace-nowrap">
                {payMethod === 'hotmart' ? `$${OFFER_CONFIG.currentPriceUsd} USD` : `$${OFFER_CONFIG.currentPriceMxn} MXN`}
              </span>
              <span className="text-sm xl:text-base text-[#78716C] line-through font-semibold whitespace-nowrap">
                {payMethod === 'hotmart' ? `$${OFFER_CONFIG.originalPriceUsd} USD` : `$${OFFER_CONFIG.originalPriceMxn} MXN`}
              </span>
              <span className="ml-auto px-2.5 py-1 rounded-md bg-[#FDF3D7] text-[#8C6513] text-[11px] font-extrabold whitespace-nowrap">
                AHORRAS 57%
              </span>
            </div>

            {/* Variant / Payment Method Selector */}
            <div className="space-y-2.5">
              <span className="text-[11px] font-extrabold uppercase tracking-[0.16em] text-[#78716C]">
                Elige tu pasarela segura
              </span>
              <div className="grid grid-cols-2 gap-2.5">
                <button
                  type="button"
                  onClick={() => setPayMethod('hotmart')}
                  className={`p-3.5 rounded-2xl border text-left transition-all ${
                    payMethod === 'hotmart'
                      ? 'border-[#0F291E] bg-[#0F291E]/5 ring-1 ring-[#0F291E]'
                      : 'border-[#E6DFD3] bg-[#FAF7F2] hover:bg-white'
                  }`}
                >
                  <div className="text-xs font-extrabold text-[#0F291E]">Hotmart Global</div>
                  <div className="text-[11px] text-[#57534E] mt-0.5">Tarjeta / OXXO / PayPal</div>
                </button>
                <button
                  type="button"
                  onClick={() => setPayMethod('mercadopago')}
                  className={`p-3.5 rounded-2xl border text-left transition-all ${
                    payMethod === 'mercadopago'
                      ? 'border-[#0F291E] bg-[#0F291E]/5 ring-1 ring-[#0F291E]'
                      : 'border-[#E6DFD3] bg-[#FAF7F2] hover:bg-white'
                  }`}
                >
                  <div className="text-xs font-extrabold text-[#0F291E]">Mercado Pago MX</div>
                  <div className="text-[11px] text-[#57534E] mt-0.5">SPEI / Débito / Efectivo</div>
                </button>
              </div>
            </div>

            {/* Primary Action Button */}
            <a
              href={checkoutUrl}
              target="_blank"
              rel="noopener noreferrer"
              onClick={() =>
                trackEvent('begin_checkout', {
                  method: payMethod,
                  value: payMethod === 'hotmart' ? OFFER_CONFIG.currentPriceUsd : OFFER_CONFIG.currentPriceMxn,
                })
              }
              className="w-full py-4 px-6 rounded-full bg-[#0F291E] hover:bg-[#194030] text-white font-bold text-base flex items-center justify-center gap-2.5 shadow-[0_12px_28px_-8px_rgba(15,41,30,0.45)] transition-all"
            >
              <ShoppingBag className="w-4 h-4 text-[#C89B3C]" />
              <span>
                Descargar Pack Completo •{' '}
                {payMethod === 'hotmart' ? `$${OFFER_CONFIG.currentPriceUsd} USD` : `$${OFFER_CONFIG.currentPriceMxn} MXN`}
              </span>
            </a>

            {/* Micro-bullets */}
            <div className="space-y-2 pt-2 border-t border-[#E6DFD3] text-xs text-[#44403C] font-medium">
              <div className="flex items-center gap-2">
                <Check className="w-4 h-4 text-[#0F291E] shrink-0" />
                <span>Libro Digital PRO (50 recetas organizadas en 4 bloques)</span>
              </div>
              <div className="flex items-center gap-2">
                <Check className="w-4 h-4 text-[#0F291E] shrink-0" />
                <span><strong>Bono #1 Gratis:</strong> Guía OXXO, Taquerías y Restaurantes</span>
              </div>
              <div className="flex items-center gap-2">
                <Check className="w-4 h-4 text-[#0F291E] shrink-0" />
                <span><strong>Bono #2 Gratis:</strong> Menú 14 Días + Lista de Súper</span>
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
                desc: '¿Tacos con tu familia o parada rápida en OXXO? El Bono #1 te dice exactamente qué pedir y en qué orden comerlo.',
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

      {/* 4. EXPLORADOR INTERACTIVO DE ANTOJOS */}
      <PantryMatcher />

      {/* 5. COMPARATIVA HONESTA: RECETARIO GENÉRICO VS PICOCERO 2.0 */}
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
                'Te dejan solo cuando sales a comer o vas al OXXO',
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
                Sistema PicoCero™ 2.0
              </h3>
              <span className="px-2.5 py-1 rounded-full bg-[#0F291E] text-[#C89B3C] text-[10px] font-extrabold uppercase">
                Curado
              </span>
            </div>
            <ul className="space-y-3 text-sm text-[#1C1917] font-medium">
              {[
                '50 fórmulas probadas de pan, tacos, postres y bebidas',
                'Nota práctica "Criterio Glucémico" y sustituciones mexicanas',
                'Incluye Guía de Supervivencia en OXXO y Taquerías',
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
            Pago único sin suscripciones: llévate los 50 Antojos Reales + Guía OXXO &amp; Taquerías + Plan de 14 Días con garantía de 7 días.
          </p>
          <div className="flex flex-col sm:flex-row items-center justify-center gap-3 pt-2">
            <a
              href={buildHotmartCheckoutUrl('store_bottom_hotmart')}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full sm:w-auto px-8 py-4 rounded-full bg-[#C89B3C] hover:bg-[#b58a2e] text-[#1C1917] font-extrabold text-sm flex items-center justify-center gap-2 transition-all"
            >
              <CreditCard className="w-4 h-4" />
              Comprar en Hotmart • ${OFFER_CONFIG.currentPriceUsd} USD
            </a>
            <a
              href={buildMercadoPagoUrl('store_bottom_mp')}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full sm:w-auto px-8 py-4 rounded-full bg-white text-[#0F291E] hover:bg-[#FAF7F2] font-extrabold text-sm flex items-center justify-center gap-2 transition-all"
            >
              Pagar en México • ${OFFER_CONFIG.currentPriceMxn} MXN
            </a>
          </div>
        </div>
      </section>

      {/* Sticky Bottom Checkout Bar on Mobile */}
      <div className="fixed bottom-0 inset-x-0 z-50 md:hidden bg-white/95 backdrop-blur-md border-t border-[#E6DFD3] px-4 py-3 flex items-center justify-between gap-3">
        <div className="leading-tight">
          <div className="text-[10px] font-extrabold uppercase tracking-wider text-[#78716C]">
            Sistema 2.0 + 2 Bonos
          </div>
          <div className="font-editorial font-bold text-lg text-[#0F291E]">
            ${OFFER_CONFIG.currentPriceUsd} USD <span className="text-xs font-sans text-[#78716C]">/ $299 MXN</span>
          </div>
        </div>
        <a
          href="#comprar"
          className="px-5 py-3 rounded-full bg-[#0F291E] text-white font-bold text-xs uppercase tracking-wider shrink-0"
        >
          Obtener Ahora
        </a>
      </div>
    </div>
  );
}
