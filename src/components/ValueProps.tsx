'use client';

import React from 'react';
import { 
  Zap, 
  HeartPulse, 
  Sparkles, 
  Users, 
  ShieldCheck, 
  Ban, 
  ChefHat, 
  Target 
} from 'lucide-react';
import { motion } from 'framer-motion';

const props = [
  {
    icon: <Sparkles className="w-6 h-6" />,
    title: "Sabor Sin Fronteras",
    desc: "Platos gourmet diseñados para deleitar, no para castigar. Redescubre el placer de comer.",
    badge: "Placer"
  },
  {
    icon: <HeartPulse className="w-6 h-6" />,
    title: "Control Científico",
    desc: "Ingredientes seleccionados para mantener tu curva de glucosa plana. Comida que sana.",
    badge: "Salud"
  },
  {
    icon: <Zap className="w-6 h-6" />,
    title: "Fácil & Rápido",
    desc: "Recetas de 15 a 30 minutos. Sin ingredientes imposibles de encontrar.",
    badge: "Eficiencia"
  },
  {
    icon: <Users className="w-6 h-6" />,
    title: "Para la Familia",
    desc: "Sabor universal que encantará a todos en casa. Olvídate de cocinar doble menú.",
    badge: "Unión"
  }
];

export default function ValueProps() {
  return (
    <section className="py-16 md:py-24 px-4 bg-slate-950/20 relative overflow-hidden">
      {/* Background patterns */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-primary/5 rounded-full blur-[120px] pointer-events-none" />
      
      <div className="max-w-7xl mx-auto space-y-12 md:space-y-20">
        <div className="text-center space-y-4 md:space-y-6">
          <motion.span 
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-primary text-[10px] md:text-xs font-black uppercase tracking-[0.4em]"
          >
            La Ventaja PicoCero™
          </motion.span>
          <motion.h2 
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-4xl md:text-8xl font-outfit font-black italic uppercase leading-[1] md:leading-[0.9] tracking-tighter text-white"
          >
            ¿Por qué <span className="diamond-gradient-text italic">Nuestro</span> <br className="md:hidden" /> Recetario?
          </motion.h2>
          <motion.p 
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-slate-400 text-sm md:text-xl font-medium max-w-2xl mx-auto italic"
          >
             Elimina la incertidumbre de tu cocina y transforma cada bocado en una herramienta de bienestar.
          </motion.p>
        </div>

        <div className="grid grid-cols-2 gap-3 md:gap-8">
          {props.map((prop, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, scale: 0.9 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className="glass-card group p-4 md:p-10 rounded-2xl md:rounded-[3rem] border-white/5 bg-slate-900/40 hover:bg-slate-900/60 hover:border-primary/20 transition-all duration-500 relative overflow-hidden h-full flex flex-col justify-between"
            >
              {/* Subtle light effect on hover */}
              <div className="absolute top-0 right-0 w-32 h-32 bg-primary/5 rounded-full blur-3xl opacity-0 group-hover:opacity-100 transition-opacity" />
              
              <div className="space-y-6 relative z-10">
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/5 border border-white/5 text-[9px] font-black uppercase tracking-widest text-slate-500 group-hover:text-primary transition-colors">
                  <Target className="w-3 h-3" /> {prop.badge}
                </div>
                
                <div className="w-16 h-16 rounded-[2rem] bg-slate-900 border border-white/10 flex items-center justify-center text-primary group-hover:bg-primary group-hover:text-background transition-all duration-500">
                  {prop.icon}
                </div>

                <div className="space-y-3">
                  <h4 className="text-2xl font-outfit font-black italic uppercase tracking-tight text-white group-hover:text-primary transition-colors">
                    {prop.title}
                  </h4>
                  <p className="text-slate-400 font-medium leading-relaxed italic">
                    {prop.desc}
                  </p>
                </div>
              </div>

              <div className="mt-8 pt-8 border-t border-white/5 flex items-center gap-2 text-[10px] font-black uppercase tracking-widest text-slate-600 group-hover:text-slate-400 transition-colors">
                <ShieldCheck className="w-4 h-4 text-emerald-500" /> Verificado por Expertos
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

