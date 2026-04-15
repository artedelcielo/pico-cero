import { Lightbulb, Heart, Zap, ShieldCheck, ArrowRight } from "lucide-react";

export default function TipsPage() {
  const tips = [
    {
      title: "Hidratación: Tu mejor aliada",
      desc: "Beber agua ayuda a tus riñones a eliminar el exceso de azúcar a través de la orina. ¡Lleva siempre una botella contigo!",
      icon: Zap,
      color: "text-cyan-400",
      bg: "bg-cyan-500/10"
    },
    {
      title: "El poder de las caminatas",
      desc: "Solo 15 minutos después de comer pueden marcar la diferencia en cómo tu cuerpo procesa la glucosa. ¡Pruébalo hoy!",
      icon: Heart,
      color: "text-emerald-400",
      bg: "bg-emerald-500/10"
    },
    {
      title: "Fibra en cada plato",
      desc: "Vegetales verdes y semillas ayudan a que el azúcar entre más lento a tu sangre. Menos picos, más energía.",
      icon: ShieldCheck,
      color: "text-amber-400",
      bg: "bg-amber-500/10"
    },
    {
      title: "Sueño reparador",
      desc: "No dormir bien afecta tus hormonas y puede subir tu azúcar. Intenta descansar 7-8 horas diarias.",
      icon: Lightbulb,
      color: "text-pink-400",
      bg: "bg-pink-500/10"
    }
  ];

  return (
    <div className="min-h-screen bg-background pb-32">
      {/* Header Humano */}
      <section className="bg-slate-950 py-24 relative overflow-hidden text-center">
        <div className="max-w-7xl mx-auto px-4 relative z-10">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/10 text-primary text-[10px] font-black uppercase tracking-[0.2em] mb-10">
            Pequeños cambios, grandes resultados
          </div>
          <h1 className="text-6xl md:text-8xl font-outfit font-black italic uppercase tracking-tighter mb-8 leading-none">
            CONSEJOS <span className="text-primary italic">PARA VIVIR MEJOR</span>
          </h1>
          <p className="text-slate-400 text-xl max-w-2xl mx-auto font-medium">
            Estrategias de precisión y humanos para que cuidar tu salud no se sienta como un trabajo, sino como un nuevo estilo de vida.
          </p>
        </div>
      </section>

      {/* Tips Grid */}
      <section className="max-w-7xl mx-auto px-4 py-24">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-10">
          {tips.map((tip, idx) => (
            <div key={idx} className="group glass-card p-12 rounded-[3.5rem] bg-white/2 border-white/5 hover:border-primary/20 transition-all flex flex-col items-start gap-8">
              <div className={`w-16 h-16 ${tip.bg} rounded-2xl flex items-center justify-center border border-white/5`}>
                <tip.icon className={`w-8 h-8 ${tip.color} group-hover:scale-110 transition-transform`} />
              </div>
              <div>
                <h3 className="text-3xl font-outfit font-black italic uppercase tracking-tight mb-4 group-hover:text-primary transition-colors">{tip.title}</h3>
                <p className="text-slate-500 text-lg leading-relaxed font-medium">
                  {tip.desc}
                </p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* CTA Final */}
      <section className="max-w-7xl mx-auto px-4">
        <div className="bg-slate-900 rounded-[4rem] p-12 md:p-24 border border-white/5 text-center relative overflow-hidden">
          <div className="absolute top-0 right-0 w-96 h-96 bg-primary/10 rounded-full blur-[140px] -mr-48 -mt-48" />
          <h2 className="text-4xl md:text-6xl font-outfit font-black italic uppercase mb-8 relative z-10 max-w-2xl mx-auto leading-none">
            ¿Quieres aprender más sobre cómo comer rico?
          </h2>
          <p className="text-slate-400 text-xl mb-12 relative z-10 max-w-xl mx-auto">
            Nuestro recetario tiene los consejos más profundos sobre alimentación consciente para diabéticos.
          </p>
          <a href="/recetas" className="inline-flex items-center gap-4 bg-primary text-background px-12 py-6 rounded-[2rem] font-black text-xl uppercase italic shadow-2xl shadow-primary/40 hover:scale-105 transition-all relative z-10">
            VER RECETAS <ArrowRight className="w-6 h-6" />
          </a>
        </div>
      </section>
    </div>
  );
}

