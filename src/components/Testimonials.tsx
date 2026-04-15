import { Star, CheckCircle2 } from "lucide-react";

const TESTIMONIALS = [
  {
    name: "Carmen R.",
    location: "CDMX, México",
    text: "Pensé que nunca volvería a comer postres ricos. Las recetas son fáciles y mi esposo (que tiene Tipo 2) está feliz y sus niveles están mejores que nunca.",
    rating: 5,
    tag: "Diabetes Tipo 2"
  },
  {
    name: "Juan Carlos P.",
    location: "Miami, EEUU",
    text: "El libro vale cada centavo. La guía de qué comer antes de salir a caminar me cambió la vida. Ya no tengo esos picos de azúcar que me daban tanto miedo.",
    rating: 4,
    tag: "Diabetes Tipo 1"
  },
  {
    name: "María Elena S.",
    location: "Bogotá, Colombia",
    text: "Durante mi embarazo me diagnosticaron diabetes gestacional y estaba aterrada. Gracias a PicoCero aprendí a cuidarme y mi bebé nació perfecto.",
    rating: 5,
    tag: "Gestacional"
  },
  {
    name: "Roberto L.",
    location: "Buenos Aires, Argentina",
    text: "Soy muy exigente con la comida y estas recetas son de nivel gourmet. No se siente que sea 'dieta', se siente que estás optimizando mi nutrición a nivel superior.",
    rating: 4,
    tag: "Salud Total"
  }
];

export default function Testimonials() {
  return (
    <section className="py-24 relative overflow-hidden">
      <div className="max-w-7xl mx-auto px-4">
        <div className="text-center mb-20">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-amber-500/10 text-amber-500 text-[10px] font-black uppercase tracking-[0.3em] mb-6 border border-amber-500/20">
            <Star className="w-3 h-3 fill-amber-500" /> Confianza de la Comunidad
          </div>
          <h2 className="text-5xl md:text-7xl font-outfit font-black mb-6 italic tracking-tighter">
            Resultados de <span className="text-primary italic">Optimización Real</span>
          </h2>
          <div className="flex items-center justify-center gap-2 mb-4">
             <div className="flex gap-1">
                {[...Array(4)].map((_, i) => (
                   <Star key={i} className="w-6 h-6 text-amber-500 fill-amber-500" />
                ))}
                <div className="relative">
                   <Star className="w-6 h-6 text-amber-500/20" />
                   <div className="absolute inset-0 overflow-hidden w-[50%]">
                      <Star className="w-6 h-6 text-amber-500 fill-amber-500" />
                   </div>
                </div>
             </div>
             <span className="font-outfit font-black text-2xl ml-4">4.5 / 5.0</span>
          </div>
          <p className="text-slate-500 text-lg font-medium max-w-xl mx-auto">
            Más de 5,000 personas en toda Latinoamérica han vuelto a disfrutar de la mesa sin miedo.
          </p>
        </div>

        <div className="grid grid-cols-2 gap-3 md:gap-8">
          {TESTIMONIALS.map((t, idx) => (
            <div key={idx} className="glass-card p-4 md:p-10 rounded-2xl md:rounded-[2.5rem] bg-white/2 border border-white/5 hover:border-primary/30 transition-all group relative overflow-hidden">
               <div className="absolute top-0 right-0 w-32 h-32 bg-primary/5 rounded-full -translate-y-16 translate-x-16 blur-3xl pointer-events-none group-hover:bg-primary/10 transition-all" />
               
               <div className="flex items-center gap-1 mb-6">
                {[...Array(5)].map((_, i) => (
                  <Star key={i} className={`w-3.5 h-3.5 ${i < t.rating ? 'text-amber-500 fill-amber-500' : 'text-slate-700'}`} />
                ))}
               </div>

               <p className="text-slate-300 text-base leading-relaxed mb-8 font-medium italic">
                "{t.text}"
               </p>

               <div className="mt-auto border-t border-white/5 pt-8">
                  <div className="flex items-center justify-between mb-2">
                    <h4 className="font-outfit font-black text-lg text-white group-hover:text-primary transition-colors">{t.name}</h4>
                    <CheckCircle2 className="w-4 h-4 text-emerald-500" />
                  </div>
                  <div className="flex flex-col gap-1">
                    <span className="text-[10px] font-black uppercase tracking-widest text-slate-500">{t.location}</span>
                    <span className="text-[9px] font-black uppercase tracking-widest text-primary/60">{t.tag}</span>
                  </div>
               </div>
            </div>
          ))}
        </div>

        <div className="mt-20 text-center">
            <div className="inline-block glass-card px-8 py-4 rounded-2xl border-white/5 bg-slate-900/40">
                <p className="text-xs font-black uppercase tracking-widest text-slate-500">
                    Sello de Calidad Hotmart <span className="text-emerald-500 ml-2">✓ Verificado</span>
                </p>
            </div>
        </div>
      </div>
    </section>
  );
}

