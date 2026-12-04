import {
  ArrowRight,
  CheckCircle2,
  Clock,
  Flame,
  MessageCircle,
  ShieldCheck,
  Sparkles,
  BookOpen,
  ShoppingBag,
  Utensils,
} from "lucide-react";
import PantryMatcher from "@/components/PantryMatcher";
import LeadMagnetWhatsApp from "@/components/LeadMagnetWhatsApp";
import CheckoutLink from "@/components/CheckoutLink";
import kitData from "@/data/kit_v2_recipes.json";
import { OFFER_CONFIG, buildMercadoPagoUrl, buildWhatsAppUrl } from "@/config/offer";

export default function Home() {
  const showcaseIds = new Set([1, 3, 6, 16, 17, 21, 31, 41]);
  const showcaseDishes = kitData.recipes.filter((r) => showcaseIds.has(r.num));

  const mercadoPagoHref = buildMercadoPagoUrl("landing_offer_box");
  const dudasWaHref = buildWhatsAppUrl(
    "Hola PicoCero, tengo una duda antes de comprar el Sistema Completo de 50 Antojos + 3 Bonos ($16.99 USD / $299 MXN)."
  );

  const pillars = [
    {
      badge: "01 · CERO DIETA ABURRIDA",
      title: "Antojos reales que sí disfrutas",
      desc: "Pan de ajo gratinado, waffles de canela, tacos dorados, alitas búfalo, lasaña y mousse de cacao oscuro en lugar de pechuga hervida.",
    },
    {
      badge: "02 · CRITERIO DE NUTRIÓLOGO",
      title: "Cada plato explica tu curva",
      desc: "No es un PDF copiado: cada receta trae tiempo exacto, medidas mexicanas y el porqué biológico de cada ingrediente para cuidar tu glucosa.",
    },
    {
      badge: "03 · VIDA MODERNA (5–15 MIN)",
      title: "Incluye guía de OXXO y taquerías",
      desc: "Diseñado para gente que trabaja y come fuera: qué pedir exactamente en taquerías, restaurantes o tienditas sin disparar tu azúcar.",
    },
  ];

  const blocks = [
    { num: "15", label: "Desayunos & Panes 5 Min", sub: "Pan de ajo, bagels, waffles, chilaquiles y shakshuka." },
    { num: "15", label: "Comidas & Airfryer", sub: "Tacos al pastor, alitas, hamburguesa pan nube y salmón." },
    { num: "10", label: "Postres Sin Azúcar", sub: "Cheesecake frío, flan casero, mousse, brownies y trufas." },
    { num: "10", label: "Bebidas & Snacks", sub: "Jamaica con canela, matcha latte y botanas para la noche." },
  ];

  const faqs = [
    {
      q: "¿Sirve si tengo diabetes tipo 2, prediabetes o resistencia a la insulina?",
      a: "Sí. Todo el recetario sustituye harinas blancas, azúcares y frituras por fibra, proteína y grasas saludables para evitar picos bruscos. Es una guía práctica de alimentación casera (no sustituye indicaciones ni medicamentos de tu médico).",
    },
    {
      q: "¿Necesito comprar ingredientes caros o raros?",
      a: "Para nada. Nopales, huevo, pollo, aguacate, calabacita, queso panela, cacao, jamaica y harina de almendra/coco (opcional en panes) se consiguen en cualquier mercado o súper de México.",
    },
    {
      q: "¿Cómo lo recibo después de pagar y cómo puedo pagar?",
      a: "Al instante por descarga digital en formato PDF optimizado para leer en celular, tablet o imprimir. Puedes pagar con tarjeta/OXXO/PayPal vía Hotmart (todo el mundo) o directo por Mercado Pago / transferencia SPEI en México vía WhatsApp.",
    },
    {
      q: "¿Qué pasa si no me gusta o no lo uso?",
      a: "Tienes 7 días completos de garantía total: si sientes que el material no es para ti, te devolvemos el 100% de tu dinero sin preguntas.",
    },
  ];

  return (
    <div className="flex flex-col gap-20 md:gap-24 pb-28 w-full bg-background text-foreground">
      {/* HERO LANDING DE CONVERSIÓN DIRECTA */}
      <section className="relative pt-8 pb-6 md:pt-16 md:pb-10 overflow-hidden">
        <div className="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-12 items-center">
          <div className="lg:col-span-7 space-y-6 text-center lg:text-left">
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/15 border border-primary/30 text-primary text-[11px] font-black uppercase tracking-[0.2em]">
              <Flame className="w-3.5 h-3.5" /> PicoCero™ 2.0 • Sistema Completo Propio
            </div>

            <h1 className="text-4xl sm:text-5xl md:text-7xl font-outfit font-black tracking-tighter italic leading-[1.02] text-white">
              DISFRUTA PAN, TACOS Y POSTRES{" "}
              <span className="diamond-gradient-text uppercase">SIN PICOS DE AZÚCAR</span>
            </h1>

            <p className="text-slate-300 text-base md:text-xl leading-relaxed max-w-2xl mx-auto lg:mx-0 font-medium">
              Olvídate de las dietas aburridas de hospital. Llévate{" "}
              <strong className="text-white">50 antojos reales listos en 5 a 15 minutos</strong>, con criterio nutricional en cada plato, Guía de OXXO &amp; Taquerías y Plan de 14 días.
            </p>

            <div className="flex flex-col sm:flex-row items-center justify-center lg:justify-start gap-4 pt-2">
              <a
                href="#comprar"
                className="w-full sm:w-auto bg-[#d4af37] text-background px-8 py-5 rounded-2xl font-black text-sm md:text-base uppercase italic shadow-[0_15px_40px_rgba(212,175,55,0.35)] hover:scale-[1.03] active:scale-95 transition-all flex items-center justify-center gap-3"
              >
                <span>QUIERO EL KIT (${OFFER_CONFIG.currentPriceUsd} USD / ${OFFER_CONFIG.currentPriceMxn} MXN)</span>
                <ArrowRight className="w-5 h-5 shrink-0" />
              </a>

              <a
                href="#guia-gratis"
                className="w-full sm:w-auto px-6 py-5 rounded-2xl bg-white/5 border border-white/15 text-emerald-300 font-black text-xs md:text-sm uppercase tracking-wider hover:bg-white/10 transition-all flex items-center justify-center gap-2"
              >
                <BookOpen className="w-4 h-4 text-primary" />
                Bajar 5 Antojos Gratis
              </a>
            </div>

            <div className="flex flex-wrap justify-center lg:justify-start gap-x-6 gap-y-2 text-xs text-slate-400 font-semibold pt-1">
              <span className="flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4 text-primary" /> Descarga inmediata en PDF
              </span>
              <span className="flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4 text-primary" /> Tarjeta, OXXO o Mercado Pago
              </span>
              <span className="flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4 text-primary" /> Garantía total 7 días
              </span>
            </div>
          </div>

          {/* Showcase Visual del Kit (Fotos reales del recetario) */}
          <div className="lg:col-span-5">
            <div className="rounded-[2rem] bg-gradient-to-br from-emerald-950/90 via-slate-900 to-slate-950 border border-amber-400/35 p-5 shadow-2xl">
              <div className="flex items-center justify-between mb-3.5 px-1">
                <span className="text-[10px] font-black uppercase tracking-[0.2em] text-amber-300">
                  EDICIÓN DIGITAL • 57 PÁGINAS
                </span>
                <span className="px-2.5 py-1 rounded-full bg-primary/20 text-primary text-[10px] font-black">
                  50 RECETAS + 3 BONOS
                </span>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div className="col-span-2 relative h-52 rounded-2xl overflow-hidden border border-white/10">
                  <img
                    src="/images/recetas/pan_ajo_mozzarella_elite.png"
                    alt="Pan de ajo y mozzarella sin harina"
                    className="w-full h-full object-cover"
                  />
                  <div className="absolute left-3 bottom-3 px-3 py-1 rounded-full bg-slate-950/85 border border-amber-400/40 text-xs font-bold text-white">
                    Pan de Ajo &amp; Mozzarella • 8 min
                  </div>
                </div>
                <div className="relative h-36 rounded-2xl overflow-hidden border border-white/10">
                  <img
                    src="/images/recetas/tacos_dorados_pollo_horno_elite.png"
                    alt="Tacos dorados crujientes en airfryer"
                    className="w-full h-full object-cover"
                  />
                  <div className="absolute left-2.5 bottom-2.5 px-2.5 py-0.5 rounded-full bg-slate-950/85 text-[11px] font-bold text-white">
                    Tacos Airfryer
                  </div>
                </div>
                <div className="relative h-36 rounded-2xl overflow-hidden border border-white/10">
                  <img
                    src="/images/recetas/cheesecake_arandanos_elite.png"
                    alt="Mousse de cacao oscuro sin azúcar"
                    className="w-full h-full object-cover"
                  />
                  <div className="absolute left-2.5 bottom-2.5 px-2.5 py-0.5 rounded-full bg-slate-950/85 text-[11px] font-bold text-white">
                    Mousse 5 Min
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* QUE INCLUYE — 3 PILARES + 4 BLOQUES */}
      <section id="que-incluye" className="max-w-7xl mx-auto px-4 w-full space-y-10">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {pillars.map((p) => (
            <div
              key={p.badge}
              className="rounded-3xl bg-slate-900/75 border border-white/10 p-7 space-y-3"
            >
              <span className="inline-block text-[10px] font-black uppercase tracking-[0.2em] text-amber-300">
                {p.badge}
              </span>
              <h2 className="font-outfit font-black text-xl text-white leading-tight">{p.title}</h2>
              <p className="text-sm text-slate-300 leading-relaxed">{p.desc}</p>
            </div>
          ))}
        </div>

        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          {blocks.map((b) => (
            <div
              key={b.label}
              className="rounded-2xl bg-emerald-950/35 border border-emerald-500/20 p-5 space-y-1.5"
            >
              <div className="font-outfit font-black text-3xl md:text-4xl text-primary italic">
                {b.num}
              </div>
              <div className="font-bold text-sm md:text-base text-white">{b.label}</div>
              <p className="text-xs text-slate-400 leading-relaxed">{b.sub}</p>
            </div>
          ))}
        </div>
      </section>

      {/* MUESTRA VISUAL CURADA DE PLATILLOS */}
      <section id="vista-platos" className="max-w-7xl mx-auto px-4 w-full">
        <div className="text-center max-w-2xl mx-auto mb-10 space-y-3">
          <div className="inline-flex items-center gap-2 px-4 py-1 rounded-full bg-amber-500/15 border border-amber-500/30 text-amber-300 text-[10px] font-black uppercase tracking-[0.2em]">
            <Utensils className="w-3.5 h-3.5" /> Lo que sí provoca cocinar hoy
          </div>
          <h2 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white">
            Un vistazo a tus <span className="text-primary">50 nuevos platillos</span>
          </h2>
          <p className="text-sm md:text-base text-slate-400">
            Nada de comidas grises ni menús repetitivos de clínica. Todo ilustrado con porciones claras y tiempo real de cocina.
          </p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          {showcaseDishes.map((dish) => (
            <div
              key={dish.id}
              className="rounded-2xl overflow-hidden bg-slate-900/80 border border-white/10 flex flex-col"
            >
              <div className="aspect-[4/3] relative overflow-hidden">
                <img
                  src={dish.image}
                  alt={dish.title}
                  className="w-full h-full object-cover"
                />
                <span className="absolute top-3 right-3 px-2.5 py-1 rounded-full bg-slate-950/85 text-[10px] font-black text-amber-300 inline-flex items-center gap-1">
                  <Clock className="w-3 h-3" /> {dish.prepTime}
                </span>
              </div>
              <div className="p-4 space-y-1.5 flex-1">
                <div className="text-[10px] font-black uppercase tracking-wider text-primary">
                  {dish.category}
                </div>
                <h3 className="font-outfit font-bold text-base text-white leading-snug">
                  {dish.title}
                </h3>
                <p className="text-xs text-slate-400 leading-relaxed">{dish.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* CAJA DE OFERTA & CHECKOUT PROPIO (#comprar) */}
      <section id="comprar" className="max-w-5xl mx-auto px-4 w-full">
        <div className="rounded-[2.5rem] bg-gradient-to-br from-emerald-950/90 via-slate-900 to-slate-950 border-2 border-[#d4af37] p-7 md:p-14 shadow-[0_25px_70px_rgba(0,0,0,0.65)] relative overflow-hidden">
          <div className="flex flex-col lg:flex-row gap-10 items-start lg:items-center justify-between">
            <div className="space-y-5 flex-1">
              <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-[#d4af37] text-background text-[11px] font-black uppercase tracking-[0.18em]">
                <Sparkles className="w-3.5 h-3.5" /> Acceso Inmediato · Pago Único
              </div>

              <h2 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white leading-[1.03]">
                Llévate el Sistema Completo <span className="text-[#d4af37]">PicoCero™ 2.0</span>
              </h2>

              <ul className="space-y-3 text-sm md:text-base text-slate-200 font-medium">
                {[
                  "Manual Editorial de 57 págs: 50 Recetas Modernas (5–15 min)",
                  "Nota glucémica de nutriólogo y tip práctico en cada plato",
                  "Bono #1: Guía de Supervivencia en OXXO, Súper y Taquerías",
                  "Bono #2: Plan Armado de 14 Días + Lista de Súper Semanal",
                  "Bono #3: Acceso al Buscador Interactivo de Despensa",
                ].map((line) => (
                  <li key={line} className="flex items-start gap-2.5">
                    <CheckCircle2 className="w-5 h-5 text-primary shrink-0 mt-0.5" />
                    <span>{line}</span>
                  </li>
                ))}
              </ul>
            </div>

            <div className="w-full lg:w-[390px] rounded-3xl bg-slate-950/90 border border-white/15 p-6 md:p-8 space-y-5 shrink-0">
              <div className="text-center border-b border-white/10 pb-5">
                <div className="text-xs font-bold text-slate-400 line-through">
                  Precio regular: ${OFFER_CONFIG.originalPriceUsd} USD (${OFFER_CONFIG.originalPriceMxn} MXN)
                </div>
                <div className="text-4xl md:text-5xl font-outfit font-black text-white mt-1">
                  ${OFFER_CONFIG.currentPriceUsd}{" "}
                  <span className="text-lg font-bold text-[#d4af37]">USD</span>
                </div>
                <div className="text-xs font-black text-emerald-400 uppercase tracking-widest mt-1">
                  O ${OFFER_CONFIG.currentPriceMxn} MXN en México · Pago único
                </div>
              </div>

              <CheckoutLink
                source="pricing_card_hotmart"
                className="w-full py-4 px-6 rounded-2xl bg-[#d4af37] text-background font-black text-sm uppercase tracking-wider flex items-center justify-center gap-2.5 hover:brightness-110 active:scale-[0.98] transition-all shadow-xl shadow-amber-500/20"
              >
                <ShoppingBag className="w-5 h-5" />
                <span>Comprar Ahora (${OFFER_CONFIG.currentPriceUsd} USD)</span>
              </CheckoutLink>

              <a
                href={mercadoPagoHref}
                target="_blank"
                rel="noopener noreferrer"
                className="w-full py-3.5 px-5 rounded-2xl bg-[#25D366]/15 border border-[#25D366]/45 text-emerald-300 font-black text-xs uppercase tracking-wider flex items-center justify-center gap-2 hover:bg-[#25D366]/25 transition-all"
              >
                <MessageCircle className="w-4 h-4 text-[#25D366]" />
                Pagar por Mercado Pago / SPEI (${OFFER_CONFIG.currentPriceMxn} MXN)
              </a>

              <div className="flex items-center justify-center gap-2 text-[11px] text-slate-400 font-semibold pt-1 text-center">
                <ShieldCheck className="w-4 h-4 text-primary shrink-0" />
                <span>7 días de garantía total o te devolvemos tu dinero.</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* BUSCADOR DE DESPENSA (BONO #3) */}
      <PantryMatcher />

      {/* MUESTRA GRATIS PDF / WHATSAPP */}
      <LeadMagnetWhatsApp />

      {/* PREGUNTAS FRECUENTES */}
      <section className="max-w-4xl mx-auto px-4 w-full space-y-6">
        <h2 className="text-2xl md:text-4xl font-outfit font-black italic uppercase tracking-tighter text-white text-center">
          Preguntas <span className="text-primary">Frecuentes</span>
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {faqs.map((f) => (
            <div
              key={f.q}
              className="rounded-2xl bg-slate-900/75 border border-white/10 p-6 space-y-2"
            >
              <h3 className="font-bold text-sm md:text-base text-white">{f.q}</h3>
              <p className="text-xs md:text-sm text-slate-300 leading-relaxed">{f.a}</p>
            </div>
          ))}
        </div>
        <div className="text-center pt-2">
          <a
            href={dudasWaHref}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 text-xs font-black uppercase tracking-widest text-emerald-400 hover:underline"
          >
            <MessageCircle className="w-4 h-4" /> ¿Tienes otra pregunta? Escríbenos directo por WhatsApp
          </a>
        </div>
      </section>
    </div>
  );
}
