import { Utensils, IceCream, Lightbulb, ChevronRight, Zap, ArrowRight, ShieldCheck, Star, Flame } from "lucide-react";
import IntentNavigator from "@/components/IntentNavigator";
import Testimonials from "@/components/Testimonials";
import CheckoutLink from "@/components/CheckoutLink";
import Link from "next/link";
import ValueProps from "@/components/ValueProps";
import SmartBookCTA from "@/components/SmartBookCTA";

export default function Home() {
  const categories = [
    { id: 'all', name: '100+ Recetas Gratis', img: '/images/category_all.png', color: 'text-primary' },
    { id: 'comidas-saladas', name: 'Almuerzos Ricos', img: '/images/category_almuerzos.png', color: 'text-primary' },
    { id: 'maestria-mexicana', name: 'México Plus', img: '/images/recetas/chilaquiles_nopal.png', color: 'text-orange-500' },
    { id: 'postres-sin-culpa', name: 'Postres Sin Culpa', img: '/images/category_postres.png', color: 'text-white' },
    { id: 'desayunos', name: 'Desayunos Élite', img: '/images/recetas/omelette_biobalance_elite.png', color: 'text-primary' },
  ];

  const diabetesHubs = [
    { title: "Diabetes Tipo 1", slug: "tipo-1", desc: "Energía estable y control absoluto." },
    { title: "Diabetes Tipo 2", slug: "tipo-2", desc: "Tu camino a la libertad metabólica." },
    { title: "Maternidad Élite", slug: "gestacional", desc: "Nutrición inteligente para tu bebé." },
  ];

  return (
    <div className="flex flex-col gap-24 pb-32 w-full bg-background text-foreground">
      {/* Hero Section Humano - Patrón Bio-Organic activo desde el Layout */}
      <section className="relative pt-12 pb-16 md:pt-32 md:pb-24 overflow-hidden">
        <div className="max-w-7xl mx-auto px-4 text-center relative z-10">
          <div className="reveal-animation inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white/5 border border-white/10 text-primary text-[10px] font-black uppercase tracking-[0.3em] mb-10">
            <Zap className="w-3 h-3 fill-primary" /> Recetas Hechas con Amor
          </div>

          {/* Badge de Novedad Mexicana */}
          <div className="reveal-animation flex justify-center mb-6">
            <div className="inline-flex items-center gap-2 px-6 py-2 rounded-full bg-orange-500/10 border border-orange-500/20 text-orange-500 text-xs font-black uppercase tracking-widest animate-pulse">
              <Flame className="w-4 h-4" /> ¡NUEVO: RECETAS MEXICANAS PLUS!
            </div>
          </div>
          
          <h1 className="reveal-animation text-5xl md:text-7xl lg:text-9xl font-outfit font-black tracking-tighter mb-4 italic leading-[1.1]">
            PICO <span className="diamond-gradient-text uppercase inline-block pr-6">CERO</span>
          </h1>
          
          <div className="reveal-animation mb-12">
            <h2 className="text-xl md:text-4xl font-outfit font-black text-white italic uppercase tracking-tighter">
              Recetas <span className="diamond-gradient-text">Gratis y Deliciosas</span>
            </h2>
          </div>
          
          <p className="reveal-animation max-w-2xl mx-auto text-slate-400 text-base md:text-2xl leading-relaxed mb-16 font-medium">
            Vuelve a disfrutar de la comida sin miedo. <br />
            <span className="text-slate-100">Cuidar tu azúcar nunca fue tan rico y sencillo.</span>
          </p>
          
          {/* Navegador de Intenciones Sustituyendo al Buscador */}
          <IntentNavigator />

          {/* Separador de Transición a Recetas */}
          <div className="w-full max-w-7xl mx-auto px-4 mt-8 mb-4 flex flex-col items-center">
            <div className="w-px h-12 bg-transparent mb-8" /> 
            <div className="flex flex-col items-center text-center">
              <h2 className="text-xs font-black uppercase tracking-[0.5em] text-primary mb-4 italic">Descubrimiento Gastronómico</h2>
              <h3 className="text-3xl md:text-5xl font-outfit font-black tracking-tighter uppercase italic text-white/90">
                Nuestras <span className="diamond-gradient-text">Joyas Culinarias</span>
              </h3>
            </div>
          </div>
        </div>
      </section>

      {/* Spotlight Mexicano - Lanzamiento Especial */}
      <section className="max-w-7xl mx-auto px-4 w-full -mt-8 md:-mt-12 mb-12">
        <Link 
          href="/recetas?cat=maestria-mexicana"
          className="group relative flex flex-col md:flex-row items-center bg-slate-900 rounded-[2.5rem] md:rounded-[3.5rem] overflow-hidden border border-white/5 hover:border-orange-500/30 transition-all duration-500 shadow-2xl"
        >
          {/* Imagen de Fondo / Lateral */}
          <div className="w-full md:w-1/2 h-64 md:h-[400px] relative overflow-hidden">
            <img 
              src="/images/recetas/chilaquiles_nopal.png" 
              className="absolute inset-0 w-full h-full object-cover group-hover:scale-110 transition-transform duration-1000"
              alt="Mexican Recipes Launch"
            />
            <div className="absolute inset-0 bg-gradient-to-r from-slate-900 via-transparent to-transparent hidden md:block" />
            <div className="absolute inset-0 bg-gradient-to-t from-slate-900 via-transparent to-transparent md:hidden" />
          </div>

          {/* Contenido del Anuncio */}
          <div className="w-full md:w-1/2 p-8 md:p-16 flex flex-col justify-center relative z-10">
            <div className="flex items-center gap-3 mb-6">
              <div className="w-12 h-1 bg-orange-500 rounded-full" />
              <span className="text-[10px] font-black uppercase tracking-[0.4em] text-orange-500">Colección Especial</span>
            </div>
            
            <h2 className="text-4xl md:text-6xl font-outfit font-black text-white italic tracking-tighter uppercase mb-6 leading-none">
              MAESTRÍA <br /> <span className="text-orange-500">MEXICANA</span> PLUS
            </h2>
            
            <p className="text-slate-400 text-base md:text-xl font-medium mb-10 max-w-md">
              El sabor de casa, adaptado con ciencia para que tu azúcar no se entere. <span className="text-white">Ingredientes que ya tienes en tu refri.</span>
            </p>

            <div className="flex items-center gap-4 text-orange-500 font-black text-xs md:text-base uppercase tracking-widest group-hover:translate-x-4 transition-transform duration-500">
              EXPLORAR EL SABOR <ArrowRight className="w-5 h-5" />
            </div>
          </div>

          {/* Sutil Brillo Élite */}
          <div className="absolute top-0 right-0 w-64 h-64 bg-orange-500/5 blur-[100px] rounded-full" />
        </Link>
      </section>

      {/* Categories Grid Humano */}
      <section className="max-w-7xl mx-auto px-4 w-full">
        <div className="grid grid-cols-2 md:grid-cols-3 gap-4 md:gap-8">
          {categories.map((cat) => (
            <Link 
              key={cat.id} 
              href={cat.id === 'all' ? '/recetas' : `/recetas?cat=${cat.id}`}
              className="group relative h-[220px] md:h-[450px] rounded-3xl md:rounded-[2.5rem] overflow-hidden shadow-xl md:shadow-2xl hover:scale-[1.02] transition-all duration-500"
            >
              <img 
                src={cat.img} 
                className="absolute inset-0 w-full h-full object-cover group-hover:scale-110 transition-transform duration-700 opacity-60 group-hover:opacity-80" 
                alt={cat.name} 
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black via-black/40 to-transparent" />
              
              <div className="absolute inset-0 p-5 md:p-10 flex flex-col justify-end">
                <h3 className={`font-outfit font-black text-xl md:text-4xl mb-4 md:mb-6 italic uppercase tracking-tighter text-white group-hover:text-primary transition-colors`}>
                  {cat.name}
                </h3>
                <div className="flex items-center gap-2 md:gap-3 bg-white/5 backdrop-blur-md w-fit px-4 md:px-6 py-2 md:py-3 rounded-xl md:rounded-2xl text-white font-black text-[8px] md:text-xs uppercase tracking-widest group-hover:bg-primary group-hover:text-background transition-all shadow-xl">
                  COCINAR <ArrowRight className="w-3 md:w-4 h-3 md:h-4" />
                </div>
              </div>
            </Link>
          ))}
        </div>
      </section>

      <section id="recetario" className="py-12 md:py-24 relative overflow-hidden">
        <div className="max-w-7xl mx-auto px-4 relative z-10">
          <div className="bg-slate-900 rounded-[2.5rem] md:rounded-[4rem] p-6 md:p-24 text-white relative overflow-hidden shadow-[0_0_100px_-20px_rgba(16,185,129,0.15)]">
            {/* Orbe de profundidad interno */}
            <div className="absolute top-0 right-0 w-[50%] h-[50%] bg-primary/10 blur-[120px] rounded-full -translate-y-1/2 translate-x-1/2" />
            
            <div className="relative z-10 grid grid-cols-1 lg:grid-cols-2 gap-12 md:gap-20 items-center">
              <div>
                <h2 className="font-outfit text-4xl md:text-7xl font-black mb-6 md:mb-10 leading-none italic uppercase">
                  El Libro de las <br /> <span className="diamond-gradient-text">200 Recetas</span>
                </h2>
                <p className="text-slate-400 text-base md:text-xl mb-8 md:mb-12 leading-relaxed font-medium">
                  Hemos seleccionado las mejores recetas del mundo para que tu azúcar se mantenga tranquila mientras tú disfrutas de la mesa.
                </p>
                
                <div className="bg-slate-900/40 p-6 md:p-10 rounded-[2rem] md:rounded-[3rem] mb-10 md:mb-16 shadow-inner">
                  <div className="grid grid-cols-3 gap-4 md:gap-10 mb-8 md:mb-10">
                    {['200 RECETAS', 'BAJO ÍNDICE', '100% NATURAL'].map((item) => (
                      <div key={item} className="flex flex-col items-center gap-2 md:gap-3 text-center">
                        <div className="w-10 h-10 md:w-12 md:h-12 rounded-xl md:rounded-2xl bg-primary/20 flex items-center justify-center">
                          <ShieldCheck className="w-5 h-5 md:w-6 md:h-6 text-primary" />
                        </div>
                        <span className="text-[8px] md:text-[10px] font-black uppercase tracking-widest text-slate-300 leading-tight">{item}</span>
                      </div>
                    ))}
                  </div>
                  
                  <div className="flex flex-col sm:flex-row items-center justify-center gap-4 md:gap-6 pt-8 border-t border-white/5">
                    <div className="flex gap-1">
                      {[...Array(4)].map((_, i) => (
                        <Star key={i} className="w-4 h-4 md:w-6 md:h-6 text-amber-500 fill-amber-500" />
                      ))}
                      <div className="relative">
                        <Star className="w-4 h-4 md:w-6 md:h-6 text-amber-500/20" />
                        <div className="absolute inset-0 overflow-hidden w-[50%]">
                          <Star className="w-4 h-4 md:w-6 md:h-6 text-amber-500 fill-amber-500" />
                        </div>
                      </div>
                    </div>
                    <div className="flex flex-col items-center sm:items-start leading-none text-center sm:text-left">
                      <span className="text-xl md:text-2xl font-outfit font-black text-white italic">4.5/5.0</span>
                      <span className="text-[8px] md:text-[10px] font-black uppercase tracking-widest text-slate-500">MÁS DE 5,000 VENTAS</span>
                    </div>
                  </div>
                </div>

                <div className="flex flex-col sm:flex-row gap-6 md:gap-8 w-full">
                  <CheckoutLink className="w-full !bg-primary text-slate-950 px-6 py-4 md:px-12 md:py-8 rounded-2xl md:rounded-[2.5rem] font-black text-base md:text-2xl uppercase italic shadow-[0_20px_50px_rgba(16,185,129,0.4)] hover:scale-[1.05] active:scale-95 transition-all flex items-center justify-center gap-4 elite-glint overflow-hidden">
                    <span className="relative z-10 flex items-center gap-3">
                      ¡LO QUIERO YA! <ArrowRight className="w-5 h-5 md:w-8 md:h-8" />
                    </span>
                  </CheckoutLink>
                </div>
              </div>

              {/* Columna de la Imagen del Libro - AHORA ARRIBA EN MÓVIL */}
              <div className="relative flex items-center justify-center group/book mb-8 lg:mb-0 order-first lg:order-last">
                <div className="absolute w-[120%] h-[120%] bg-primary/10 rounded-full blur-[100px] animate-pulse" />
                
                <div className="relative transition-all duration-1000 group-hover/book:scale-105">
                  <img 
                    src="/images/book_mockup_premium.png" 
                    alt="Pico Cero Digital Mockup"
                    className="relative z-10 w-full max-w-[280px] md:max-w-xl drop-shadow-[0_45px_65px_rgba(0,0,0,0.9)]"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Testimonios Humano - Prueba Social (VALIDACIÓN) */}
      <Testimonials />



      {/* Por qué elegirnos? - Propuesta de Valor */}
      <ValueProps />
    </div>
  );
}

