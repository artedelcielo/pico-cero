'use client';

import React from 'react';
import { Baby, Zap, ShieldCheck } from 'lucide-react';

const intents = [
  { 
    title: "Diabetes Tipo 1", 
    desc: "Energía estable y control absoluto.",
    icon: <Zap className="w-6 h-6" />,
    link: "/articulos/control-maestro-tipo-1", 
    image: "/images/tipo1_hero.png",
    color: 'border-transparent'
  },
  { 
    title: "Diabetes Tipo 2", 
    desc: "Tu camino a la libertad metabólica.",
    icon: <ShieldCheck className="w-6 h-6" />,
    link: "/articulos/solucion-tipo-2", 
    image: "/images/tipo2_hero.png",
    color: 'border-transparent'
  },
  { 
    title: "Maternidad Élite", 
    desc: "Nutrición inteligente para tu bebé.",
    icon: <Baby className="w-6 h-6" />,
    link: "/articulos/diabetes-gestacional-guia", 
    image: "/images/gestational_hero.png",
    color: 'border-transparent'
  }
];

export default function IntentNavigator() {
  return (
    <section className="w-full max-w-7xl mx-auto px-4 py-16">
      <div className="flex flex-col mb-12 items-center text-center">
        <h2 className="text-xs font-black uppercase tracking-[0.5em] text-primary/40 mb-4 italic">
          Personalización por Intención
        </h2>
        <h3 className="text-4xl md:text-6xl font-outfit font-black tracking-tighter uppercase italic">
          ¿Qué vamos a <span className="diamond-gradient-text">Cuidar Hoy?</span>
        </h3>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {intents.map((intent, idx) => (
          <a 
            key={idx}
            href={intent.link}
            className={`group relative h-[320px] md:h-[450px] rounded-[3rem] md:rounded-[3.5rem] overflow-hidden border ${intent.color} bg-slate-900/40 hover:scale-[1.02] transition-all duration-500 shadow-2xl elite-glint`}
          >
            {/* Background Image with Overlay */}
            <div 
              className="absolute inset-0 bg-cover bg-center grayscale group-hover:grayscale-0 transition-all duration-700 opacity-30 group-hover:opacity-60 scale-110 group-hover:scale-100"
              style={{ backgroundImage: `url(${intent.image})` }}
            />
            <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-slate-950/20 to-transparent" />
            
            {/* Content */}
            <div className="absolute inset-0 p-6 md:p-10 flex flex-col justify-end items-center text-center">
              <div className="w-16 h-16 rounded-[2rem] bg-white/5 backdrop-blur-md border border-white/10 flex items-center justify-center text-primary mb-6 group-hover:scale-110 group-hover:bg-primary group-hover:text-background transition-all shadow-xl">
                {intent.icon}
              </div>
              <h4 className="text-3xl font-black font-outfit uppercase italic leading-none mb-4 text-white">
                {intent.title}
              </h4>
              <p className="text-[10px] font-black text-slate-400 uppercase tracking-[0.2em] group-hover:text-white transition-colors">
                {intent.desc}
              </p>
            </div>

            {/* Subtle Inner Shadow on Hover (No lines) */}
            <div className="absolute inset-0 group-hover:bg-primary/5 transition-all pointer-events-none rounded-[3.5rem]" />
          </a>
        ))}
      </div>
    </section>
  );
}

