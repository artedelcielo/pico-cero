import { ArrowLeft, Sparkles, ShieldCheck, ChevronRight, Utensils } from "lucide-react";

export default async function HubPage({ params }: { params: Promise<{ type: string }> }) {
  const { type } = await params;
  const typeMap: Record<string, any> = {
    'tipo-2': { 
      title: 'Diabetes Tipo 2', 
      color: 'teal', 
      accent: 'tu libertad metabólica',
      guideTitle: 'Vencer la Resistencia: Guía Maestra para Tipo 2',
      guideDesc: 'Descubre los protocolos esenciales de alimentación, el orden de los nutrientes y cómo reprogramar tu cuerpo para recuperar tu energía.',
      featuredRecipe: {
        title: 'Hamburguesa de Portobello',
        desc: 'Una explosión de sabor rica en fibra para mantener tu glucosa plana.',
        link: '/recetas/comidas-saladas/hamburguesa-portobello'
      }
    },
    'tipo-1': { 
      title: 'Diabetes Tipo 1', 
      color: 'cyan', 
      accent: 'una vida sin límites',
      guideTitle: 'Control Maestro: Domina tu Insulina',
      guideDesc: 'Aprende a combinar tecnología, conteo de carbohidratos y maestría metabólica para llevar una vida activa y llena de poder.',
      featuredRecipe: {
        title: 'Smoothie de Fresa y Albahaca',
        desc: 'Energía pura y refrescante con un impacto glucémico mínimo.',
        link: '/recetas/licuados-y-bebidas/smoothie-fresa-albahaca'
      }
    },
    'gestacional': { 
      title: 'Diabetes Gestacional', 
      color: 'rose', 
      accent: 'el bienestar de tu bebé',
      guideTitle: 'Nutrición con Amor: Guía Gestacional',
      guideDesc: 'Tranquilidad total para tu embarazo. Recetas seguras, manejo de antojos y el mejor comienzo para tu pequeño.',
      featuredRecipe: {
        title: 'Ensalada de Nopal',
        desc: 'Nutrición ancestral para un embarazo seguro y niveles estables.',
        link: '/recetas/comidas-saladas/ensalada-nopal'
      }
    },
  };

  const hub = typeMap[type] || typeMap['tipo-2'];

  return (
    <div className="flex flex-col pb-24 bg-background">
      {/* Hub Hero Humano */}
      <section className="bg-slate-950 py-24 text-white relative overflow-hidden">
        <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-primary/10 rounded-full blur-[120px] -translate-y-1/2 translate-x-1/2" />
        
        <div className="max-w-7xl mx-auto px-4 relative z-10">
          <a href="/" className="inline-flex items-center gap-2 text-white/40 hover:text-primary transition-colors mb-12 text-[10px] font-black uppercase tracking-[0.3em]">
            <ArrowLeft className="w-4 h-4" /> Volver al Inicio
          </a>
          <div className="max-w-3xl">
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white/5 border border-white/10 text-primary text-[10px] font-black uppercase tracking-widest mb-8">
              <Sparkles className="w-3 h-3 fill-primary" /> Especialidad PicoCero™
            </div>
            <h1 className="text-6xl md:text-9xl font-outfit font-black tracking-tighter mb-8 italic uppercase leading-[0.9]">
              {hub.title}
            </h1>
            <p className="text-slate-400 text-xl md:text-2xl leading-relaxed mb-10 font-medium">
              Todo lo que necesitas para disfrutar de la comida y cuidar de <span className="text-white italic">{hub.accent}</span> con ciencia y sabor.
            </p>
          </div>
        </div>
      </section>

      {/* Featured Content Personalizado */}
      <section className="max-w-7xl mx-auto px-4 py-24 w-full">
        <h2 className="text-4xl md:text-5xl font-outfit font-black mb-16 italic tracking-tight uppercase">Tu Plan de <span className="text-primary tracking-normal">Acción Élite</span></h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-10">
          {/* Tarjeta de Guía */}
          <a 
            href={
              type === 'tipo-1' ? '/articulos/control-maestro-tipo-1' :
              type === 'tipo-2' ? '/articulos/solucion-tipo-2' :
              '/articulos/diabetes-gestacional-guia'
            }
            className="glass-card p-12 rounded-[3.5rem] border-white/5 bg-white/2 flex flex-col gap-8 group cursor-pointer hover:border-primary/30 transition-all relative overflow-hidden elite-glint"
          >
             <div className="absolute top-0 right-0 w-32 h-32 bg-primary/5 rounded-full -translate-y-16 translate-x-16 blur-3xl group-hover:bg-primary/20 transition-all duration-700" />
             
             <div className="inline-flex items-center gap-2 text-[10px] font-black text-primary uppercase tracking-[0.2em]">
                <ShieldCheck className="w-4 h-4" /> RECOMENDACIÓN MÉDICA
             </div>
             <h3 className="text-4xl md:text-5xl font-outfit font-black leading-none italic uppercase group-hover:text-primary transition-colors">
                {hub.guideTitle}
             </h3>
             <p className="text-slate-500 text-xl leading-relaxed font-medium">
                {hub.guideDesc}
             </p>
             <div className="flex items-center gap-3 font-black text-xs text-primary uppercase tracking-widest mt-4">
                Comenzar lectura <ChevronRight className="w-5 h-5 group-hover:translate-x-2 transition-transform" />
             </div>
          </a>

          {/* Tarjeta de Receta Destacada */}
          <a href={hub.featuredRecipe.link} className="glass-card p-12 rounded-[3.5rem] border-white/5 bg-slate-900/50 flex flex-col justify-center gap-8 relative overflow-hidden group hover:border-[#d4af37]/30 transition-all">
             <div className="absolute inset-0 bg-gradient-to-br from-[#d4af37]/5 to-transparent opacity-50" />
             <div className="inline-flex items-center gap-2 text-[10px] font-black text-[#d4af37] uppercase tracking-[0.2em]">
                <Utensils className="w-4 h-4" /> Receta Estrella del Mes
             </div>
             <h3 className="text-4xl font-outfit font-black italic text-white uppercase tracking-tight group-hover:text-[#d4af37] transition-colors leading-none">
                {hub.featuredRecipe.title}
             </h3>
             <p className="text-slate-500 text-xl font-medium leading-relaxed">
                {hub.featuredRecipe.desc}
             </p>
             <div className="flex items-center gap-3 font-black text-xs text-[#d4af37] uppercase tracking-widest mt-4">
                Ver receta premium <ChevronRight className="w-5 h-5 group-hover:translate-x-2 transition-transform" />
             </div>
          </a>
        </div>
      </section>
    </div>
  );
}
