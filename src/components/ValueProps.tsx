'use client';

import React from 'react';
import { Zap, HeartPulse, Sparkles, Users, ShieldCheck, Target } from 'lucide-react';
import { motion } from 'framer-motion';

const props = [
  {
    icon: <Sparkles className="w-6 h-6" />,
    title: 'Sabor de Casa Real',
    desc: 'Antojitos, guisos y postres adaptados para disfrutar la comida sin sentirte castigado.',
    badge: 'Sabor',
  },
  {
    icon: <HeartPulse className="w-6 h-6" />,
    title: 'Combinaciones Inteligentes',
    desc: 'Priorizamos proteína, fibra y grasas buenas para evitar subidas bruscas de azúcar.',
    badge: 'Equilibrio',
  },
  {
    icon: <Zap className="w-6 h-6" />,
    title: 'Listas en 15–25 Minutos',
    desc: 'Con ingredientes normales del mercado o del súper, sin cosas imposibles de conseguir.',
    badge: 'Práctico',
  },
  {
    icon: <Users className="w-6 h-6" />,
    title: 'Un Solo Menú en Casa',
    desc: 'Platos tan ricos que toda la familia come lo mismo sin cocinar doble.',
    badge: 'Familia',
  },
];

export default function ValueProps() {
  return (
    <section className="py-16 md:py-24 px-4 bg-slate-950/20 relative overflow-hidden">
      <div className="max-w-7xl mx-auto space-y-12 md:space-y-16">
        <div className="text-center space-y-4">
          <span className="text-primary text-[10px] md:text-xs font-black uppercase tracking-[0.35em]">
            Por qué elegir PicoCero
          </span>
          <h2 className="text-3xl md:text-6xl font-outfit font-black italic uppercase leading-tight tracking-tighter text-white">
            Cocina práctica, <span className="diamond-gradient-text">sin complicaciones</span>
          </h2>
          <p className="text-slate-400 text-sm md:text-lg font-medium max-w-2xl mx-auto">
            Menos dudas en la cocina y más tranquilidad en cada comida del día.
          </p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
          {props.map((prop, i) => (
            <motion.div
              key={prop.title}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.08 }}
              className="glass-card p-6 md:p-10 rounded-3xl border-white/10 bg-slate-900/50 flex flex-col justify-between gap-6"
            >
              <div className="space-y-5">
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/5 border border-white/10 text-[10px] font-black uppercase tracking-widest text-slate-400">
                  <Target className="w-3 h-3 text-primary" /> {prop.badge}
                </div>

                <div className="w-14 h-14 rounded-2xl bg-slate-950 border border-white/10 flex items-center justify-center text-primary">
                  {prop.icon}
                </div>

                <div className="space-y-2">
                  <h4 className="text-2xl font-outfit font-black italic uppercase tracking-tight text-white">
                    {prop.title}
                  </h4>
                  <p className="text-slate-300 font-medium leading-relaxed">{prop.desc}</p>
                </div>
              </div>

              <div className="pt-4 border-t border-white/10 flex items-center gap-2 text-[11px] font-bold text-slate-400">
                <ShieldCheck className="w-4 h-4 text-emerald-500" /> Enfocado en ingredientes accesibles
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
