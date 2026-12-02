import { ArrowRight, ShieldCheck, Flame, MessageCircle, CheckCircle2 } from "lucide-react";
import IntentNavigator from "@/components/IntentNavigator";
import Testimonials from "@/components/Testimonials";
import CheckoutLink from "@/components/CheckoutLink";
import Link from "next/link";
import ValueProps from "@/components/ValueProps";
import SmartBookCTA from "@/components/SmartBookCTA";
import PantryMatcher from "@/components/PantryMatcher";
import LeadMagnetWhatsApp from "@/components/LeadMagnetWhatsApp";
import { OFFER_CONFIG, buildWhatsAppUrl } from "@/config/offer";

export default function Home() {
  const categories = [
    { id: "all", name: "Muestras Gratis", img: "/images/category_all.png" },
    { id: "comidas-saladas", name: "Almuerzos Ricos", img: "/images/category_almuerzos.png" },
    { id: "maestria-mexicana", name: "Cocina Mexicana", img: "/images/recetas/chilaquiles_nopal.png" },
    { id: "postres-sin-culpa", name: "Postres Sin Culpa", img: "/images/category_postres.png" },
    { id: "desayunos", name: "Desayunos Prácticos", img: "/images/recetas/omelette_biobalance_elite.png" },
  ];

  const heroWaUrl = buildWhatsAppUrl(
    "Hola PicoCero, quiero recibir gratis la Guía de 7 Desayunos y Cenas sin Picos."
  );

  return (
    <div className="flex flex-col gap-20 md:gap-24 pb-28 w-full bg-background text-foreground">
      {/* Hero Section Enfocado a Conversión y Diferenciación */}
      <section className="relative pt-10 pb-10 md:pt-24 md:pb-16 overflow-hidden">
        <div className="max-w-6xl mx-auto px-4 text-center relative z-10">
          <div className="inline-flex items-center gap-2 px-5 py-2 rounded-full bg-orange-500/10 border border-orange-500/20 text-orange-400 text-xs font-black uppercase tracking-widest mb-6">
            <Flame className="w-4 h-4" /> Cocina Mexicana y Casera • Bajo Impacto Glucémico
          </div>

          <h1 className="text-4xl sm:text-6xl md:text-8xl font-outfit font-black tracking-tighter mb-6 italic leading-[1.02] text-white">
            COME RICO EN CASA <br />
            <span className="diamond-gradient-text uppercase">SIN PICOS DE AZÚCAR</span>
          </h1>

          <p className="max-w-2xl mx-auto text-slate-300 text-base md:text-xl leading-relaxed mb-10 font-medium">
            Chilaquiles, tacos, guisos y postres preparados con ingredientes reales de mercado — para disfrutar en familia sin vivir a base de comida aburrida.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 max-w-2xl mx-auto mb-10">
            <CheckoutLink
              source="hero_primary"
              className="w-full sm:w-auto bg-[#d4af37] text-background px-8 py-5 rounded-2xl font-black text-sm md:text-base uppercase italic shadow-[0_15px_40px_rgba(212,175,55,0.3)] hover:scale-[1.03] active:scale-95 transition-all flex items-center justify-center gap-3"
            >
              <span>OBTENER 200 RECETAS + 5 BONOS (${OFFER_CONFIG.currentPriceUsd} USD)</span>
              <ArrowRight className="w-5 h-5 shrink-0" />
            </CheckoutLink>

            <a
              href={heroWaUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full sm:w-auto px-7 py-5 rounded-2xl bg-[#25D366]/15 border border-[#25D366]/40 text-emerald-300 font-black text-sm uppercase tracking-wider hover:bg-[#25D366]/25 transition-all flex items-center justify-center gap-2.5"
            >
              <MessageCircle className="w-5 h-5 text-[#25D366]" />
              Probar 7 Días Gratis
            </a>
          </div>

          <div className="flex flex-wrap justify-center gap-x-8 gap-y-2 text-xs text-slate-400 font-semibold">
            <span className="flex items-center gap-1.5">
              <CheckCircle2 className="w-4 h-4 text-primary" /> Pago único seguro vía Hotmart
            </span>
            <span className="flex items-center gap-1.5">
              <CheckCircle2 className="w-4 h-4 text-primary" /> Acceso inmediato en PDF y celular
            </span>
            <span className="flex items-center gap-1.5">
              <CheckCircle2 className="w-4 h-4 text-primary" /> Garantía de 7 días
            </span>
          </div>
        </div>
      </section>

      {/* Diferenciador Interactivo: Buscador por lo que tienes en la cocina */}
      <PantryMatcher />

      {/* Spotlight Cocina Mexicana */}
      <section className="max-w-7xl mx-auto px-4 w-full">
        <Link
          href="/recetas?cat=maestria-mexicana"
          className="group relative flex flex-col md:flex-row items-center bg-slate-900 rounded-[2.5rem] md:rounded-[3.5rem] overflow-hidden border border-white/10 hover:border-orange-500/30 transition-all duration-500 shadow-2xl"
        >
          <div className="w-full md:w-1/2 h-64 md:h-[380px] relative overflow-hidden">
            <img
              src="/images/recetas/chilaquiles_nopal.png"
              className="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-700"
              alt="Chilaquiles de nopal para cuidar la glucosa"
            />
            <div className="absolute inset-0 bg-gradient-to-r from-slate-900 via-transparent to-transparent hidden md:block" />
            <div className="absolute inset-0 bg-gradient-to-t from-slate-900 via-transparent to-transparent md:hidden" />
          </div>

          <div className="w-full md:w-1/2 p-8 md:p-14 flex flex-col justify-center relative z-10">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-1 bg-orange-500 rounded-full" />
              <span className="text-[10px] font-black uppercase tracking-[0.3em] text-orange-400">
                Colección Destacada
              </span>
            </div>

            <h2 className="text-3xl md:text-5xl font-outfit font-black text-white italic tracking-tighter uppercase mb-4 leading-none">
              Sabor Mexicano <br /> <span className="text-orange-400">Sin Subidas Bruscas</span>
            </h2>

            <p className="text-slate-300 text-base md:text-lg font-medium mb-8 max-w-md">
              El sabor de siempre adaptado con ingredientes fáciles que ya tienes en tu cocina o en el mercado.
            </p>

            <div className="flex items-center gap-3 text-orange-400 font-black text-xs md:text-sm uppercase tracking-widest group-hover:translate-x-2 transition-transform">
              VER RECETAS DE MUESTRA <ArrowRight className="w-5 h-5" />
            </div>
          </div>
        </Link>
      </section>

      {/* Captura de Lead Gratis por WhatsApp */}
      <LeadMagnetWhatsApp />

      {/* Categorías */}
      <section className="max-w-7xl mx-auto px-4 w-full">
        <div className="text-center mb-10">
          <h2 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white">
            Explora por <span className="diamond-gradient-text">Momento del Día</span>
          </h2>
        </div>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-4 md:gap-8">
          {categories.map((cat) => (
            <Link
              key={cat.id}
              href={cat.id === "all" ? "/recetas" : `/recetas?cat=${cat.id}`}
              className="group relative h-[210px] md:h-[360px] rounded-3xl overflow-hidden shadow-xl hover:scale-[1.02] transition-all duration-500 border border-white/10"
            >
              <img
                src={cat.img}
                className="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-700 opacity-65 group-hover:opacity-85"
                alt={cat.name}
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black via-black/40 to-transparent" />

              <div className="absolute inset-0 p-5 md:p-8 flex flex-col justify-end">
                <h3 className="font-outfit font-black text-xl md:text-3xl mb-3 italic uppercase tracking-tighter text-white group-hover:text-primary transition-colors">
                  {cat.name}
                </h3>
                <div className="flex items-center gap-2 bg-white/10 backdrop-blur-md w-fit px-4 py-2 rounded-xl text-white font-black text-[10px] md:text-xs uppercase tracking-widest group-hover:bg-primary group-hover:text-background transition-all">
                  EXPLORAR <ArrowRight className="w-3.5 h-3.5" />
                </div>
              </div>
            </Link>
          ))}
        </div>
      </section>

      {/* Guías por tipo */}
      <IntentNavigator />

      {/* Oferta Principal */}
      <section id="recetario" className="max-w-7xl mx-auto px-4 w-full">
        <div className="bg-slate-900 rounded-[2.5rem] md:rounded-[4rem] p-6 md:p-16 text-white relative overflow-hidden border border-white/10">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-10 md:gap-16 items-center">
            <div className="space-y-6">
              <h2 className="font-outfit text-4xl md:text-6xl font-black leading-none italic uppercase">
                El Pack de las <br /> <span className="diamond-gradient-text">200 Recetas + 5 Bonos</span>
              </h2>
              <p className="text-slate-300 text-base md:text-lg leading-relaxed">
                Un recetario completo y práctico para que cada comida sea rica, rápida y amigable con tu azúcar, sin tener que improvisar ni gastar de más.
              </p>

              <div className="grid grid-cols-3 gap-3 md:gap-6 py-4 border-y border-white/10">
                {["200 RECETAS", "5 BONOS INCLUIDOS", "ACCESO DE POR VIDA"].map((item) => (
                  <div key={item} className="flex flex-col items-center gap-2 text-center">
                    <div className="w-10 h-10 rounded-xl bg-primary/20 flex items-center justify-center">
                      <ShieldCheck className="w-5 h-5 text-primary" />
                    </div>
                    <span className="text-[10px] font-black uppercase tracking-wider text-slate-200 leading-tight">
                      {item}
                    </span>
                  </div>
                ))}
              </div>

              <CheckoutLink
                source="home_book_showcase"
                className="w-full !bg-primary text-slate-950 px-6 py-5 rounded-2xl font-black text-base md:text-xl uppercase italic shadow-[0_15px_40px_rgba(16,185,129,0.3)] hover:scale-[1.02] active:scale-95 transition-all flex items-center justify-center gap-3"
              >
                <span>ACCEDER AL PACK POR ${OFFER_CONFIG.currentPriceUsd} USD</span>
                <ArrowRight className="w-5 h-5" />
              </CheckoutLink>
            </div>

            <div className="relative flex items-center justify-center order-first lg:order-last">
              <img
                src="/images/book_mockup_premium.png"
                alt="Pack 200 Recetas PicoCero"
                className="relative z-10 w-full max-w-[280px] md:max-w-md drop-shadow-[0_35px_55px_rgba(0,0,0,0.85)]"
              />
            </div>
          </div>
        </div>
      </section>

      <Testimonials />
      <ValueProps />

      <section className="max-w-7xl mx-auto px-4 w-full">
        <SmartBookCTA source="home_bottom_cta" />
      </section>
    </div>
  );
}
