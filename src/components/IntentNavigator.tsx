'use client';

import React from 'react';
import { Baby, Zap, ShieldCheck } from 'lucide-react';

const intents = [
  {
    title: 'Diabetes Tipo 1',
    desc: 'Energía estable y control diario en cada comida.',
    icon: <Zap className="w-6 h-6" />,
    link: '/articulos/control-maestro-tipo-1',
    image: '/images/tipo1_hero.png',
  },
  {
    title: 'Diabetes Tipo 2',
    desc: 'Comida rica de casa que ayuda a cuidar tu glucosa.',
    icon: <ShieldCheck className="w-6 h-6" />,
    link: '/articulos/solucion-tipo-2',
    image: '/images/tipo2_hero.png',
  },
  {
    title: 'Embarazo y Gestacional',
    desc: 'Opciones nutritivas para cuidar a mamá y bebé.',
    icon: <Baby className="w-6 h-6" />,
    link: '/articulos/diabetes-gestacional-guia',
    image: '/images/gestational_hero.png',
  },
];

export default function IntentNavigator() {
  return (
    <section className="w-full max-w-7xl mx-auto px-4 py-12">
      <div className="flex flex-col mb-10 items-center text-center">
        <h2 className="text-xs font-black uppercase tracking-[0.35em] text-primary mb-3">
          Guías por Situación
        </h2>
        <h3 className="text-3xl md:text-5xl font-outfit font-black tracking-tighter uppercase italic text-white">
          ¿Qué necesitas <span className="diamond-gradient-text">cuidar hoy?</span>
        </h3>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {intents.map((intent) => (
          <a
            key={intent.title}
            href={intent.link}
            className="group relative h-[280px] md:h-[380px] rounded-[2.5rem] overflow-hidden border border-white/10 bg-slate-900/50 hover:scale-[1.02] transition-all duration-500 shadow-2xl"
          >
            <div
              className="absolute inset-0 bg-cover bg-center opacity-35 group-hover:opacity-60 transition-all duration-700 scale-105 group-hover:scale-100"
              style={{ backgroundImage: `url(${intent.image})` }}
            />
            <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-slate-950/35 to-transparent" />

            <div className="absolute inset-0 p-6 md:p-8 flex flex-col justify-end items-center text-center">
              <div className="w-14 h-14 rounded-2xl bg-white/10 backdrop-blur-md border border-white/10 flex items-center justify-center text-primary mb-4 group-hover:bg-primary group-hover:text-background transition-all">
                {intent.icon}
              </div>
              <h4 className="text-2xl font-black font-outfit uppercase italic leading-none mb-2 text-white">
                {intent.title}
              </h4>
              <p className="text-xs font-medium text-slate-300">{intent.desc}</p>
            </div>
          </a>
        ))}
      </div>
    </section>
  );
}
