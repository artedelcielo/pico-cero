import { Star } from "lucide-react";

const TESTIMONIALS = [
  {
    name: "Carmen R.",
    location: "CDMX, México",
    text: "Pensé que nunca volvería a comer postres ricos. Las recetas son fáciles y mi esposo está feliz porque ya no siente que vive a dieta aburrida.",
    rating: 5,
    tag: "Cocina Familiar",
  },
  {
    name: "Juan Carlos P.",
    location: "Monterrey, México",
    text: "Me gustó que son ingredientes normales que encuentras en cualquier mercado. Ya no batallo cada mañana pensando qué desayunar.",
    rating: 5,
    tag: "Desayunos Prácticos",
  },
  {
    name: "María Elena S.",
    location: "Bogotá, Colombia",
    text: "Durante mi embarazo tuve que cuidar mucho el azúcar y tener ideas rápidas y ricas me quitó un enorme peso de encima.",
    rating: 5,
    tag: "Embarazo Saludable",
  },
  {
    name: "Roberto L.",
    location: "Guadalajara, México",
    text: "Los chilaquiles adaptados y los panes sin trigo fueron mi salvación. Se cocina rápido y toda la familia come lo mismo.",
    rating: 5,
    tag: "Comida Mexicana",
  },
];

export default function Testimonials() {
  return (
    <section className="py-16 md:py-24 relative overflow-hidden">
      <div className="max-w-7xl mx-auto px-4">
        <div className="text-center mb-14">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-amber-500/10 text-amber-400 text-[10px] font-black uppercase tracking-[0.25em] mb-5 border border-amber-500/20">
            <Star className="w-3 h-3 fill-amber-400" /> Opiniones de Familias
          </div>
          <h2 className="text-3xl md:text-6xl font-outfit font-black italic uppercase tracking-tighter text-white mb-4">
            Lo que dicen en <span className="diamond-gradient-text">casa</span>
          </h2>
          <p className="text-slate-400 text-base md:text-lg max-w-2xl mx-auto">
            Recetas pensadas para gente real que quiere disfrutar la mesa sin descuidar su bienestar.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {TESTIMONIALS.map((item) => (
            <div
              key={item.name}
              className="glass-card p-6 md:p-8 rounded-3xl bg-white/[0.02] border border-white/10 flex flex-col justify-between gap-6"
            >
              <div>
                <div className="flex items-center gap-1 mb-4">
                  {[...Array(item.rating)].map((_, i) => (
                    <Star key={i} className="w-3.5 h-3.5 text-amber-400 fill-amber-400" />
                  ))}
                </div>
                <p className="text-slate-300 text-sm leading-relaxed">
                  &ldquo;{item.text}&rdquo;
                </p>
              </div>
              <div className="border-t border-white/10 pt-4">
                <h4 className="font-outfit font-black text-base text-white">{item.name}</h4>
                <p className="text-[11px] font-bold text-slate-400">{item.location}</p>
                <span className="inline-block mt-1 text-[10px] font-black uppercase tracking-wider text-primary">
                  {item.tag}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
