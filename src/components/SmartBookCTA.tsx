'use client';

import React from 'react';
import { ArrowRight, Sparkles, ShieldCheck, Gift, CheckCircle2, Zap } from 'lucide-react';
import CheckoutLink from './CheckoutLink';
import { OFFER_CONFIG } from '@/config/offer';

interface SmartBookCTAProps {
  className?: string;
  source?: string;
}

export default function SmartBookCTA({ className = '', source = 'smart_book_cta' }: SmartBookCTAProps) {
  return (
    <div
      className={`relative p-6 md:p-16 rounded-[2.5rem] md:rounded-[4rem] border border-white/10 bg-slate-950 flex flex-col items-center text-center gap-8 overflow-hidden shadow-[0_50px_100px_-20px_rgba(0,0,0,0.5)] ${className}`}
    >
      <div className="absolute -top-24 -right-24 w-[420px] h-[420px] bg-primary/15 rounded-full blur-[120px] pointer-events-none" />
      <div className="absolute -bottom-24 -left-24 w-[360px] h-[360px] bg-emerald-500/10 rounded-full blur-[120px] pointer-events-none" />

      <div className="relative z-10 inline-flex items-center gap-2.5 px-5 py-2 rounded-full bg-primary/15 border border-primary/25 text-primary text-[10px] font-black uppercase tracking-[0.25em]">
        <Sparkles className="w-3.5 h-3.5 fill-primary" /> Sistema PicoCero 2.0 • Edici&oacute;n 50 Antojos + 2 Bonos
      </div>

      <div className="relative z-10 space-y-4 max-w-3xl">
        <h3 className="text-3xl md:text-6xl font-outfit font-black italic uppercase leading-[1] tracking-tighter text-white">
          Disfruta antojos reales <br className="hidden md:block" />
          <span className="diamond-gradient-text">sin picos de glucosa</span>
        </h3>
        <p className="text-slate-300 text-sm md:text-xl max-w-2xl mx-auto font-medium leading-relaxed">
          Ll&eacute;vate las <strong className="text-white">50 recetas modernas curadas</strong> (panes 5 min, airfryer, postres reales y bebidas nocturnas) + 2 bonos t&aacute;cticos con criterio gluc&eacute;mico real.
        </p>
      </div>

      {/* Precio unificado PicoCero 2.0 ($16.99 USD / $299 MXN) */}
      <div className="relative z-10 flex flex-col items-center py-2">
        <div className="flex items-center gap-4 mb-1">
          <div className="h-px w-8 bg-slate-800" />
          <span className="text-slate-500 text-lg md:text-xl font-bold line-through tracking-tight">
            USD ${OFFER_CONFIG.originalPriceUsd}
          </span>
          <div className="h-px w-8 bg-slate-800" />
        </div>

        <div className="flex flex-col items-center leading-none">
          <span className="text-primary text-[10px] font-black uppercase tracking-widest mb-2 flex items-center gap-1.5">
            <Zap className="w-3 h-3 fill-primary" /> PAGO ÚNICO • ACCESO DE POR VIDA
          </span>
          <span className="text-6xl md:text-8xl font-black font-outfit text-white tracking-tighter flex items-start gap-1">
            <span className="text-2xl md:text-3xl mt-2 md:mt-4 opacity-60">$</span>
            {OFFER_CONFIG.currentPriceUsd.split('.')[0]}
            <span className="text-primary">.{OFFER_CONFIG.currentPriceUsd.split('.')[1]}</span>
            <span className="text-base md:text-xl mt-3 md:mt-5 ml-1 text-slate-400 font-bold">USD</span>
          </span>
        </div>
      </div>

      {/* Bonos reales del producto PicoCero */}
      <div className="relative z-10 grid grid-cols-1 md:grid-cols-3 gap-5 w-full max-w-4xl">
        {[
          {
            title: 'Criterio Glucémico Real',
            desc: 'Cada plato con orden de ingesta y notas prácticas de fibra, grasa y proteína.',
          },
          {
            title: 'Bono #1: Comer Fuera de Casa',
            desc: 'Guía práctica para pedir en restaurantes, taquerías, cafeterías y eventos sin arruinar tu curva.',
          },
          {
            title: 'Bono #2: Plan 14 Días + Súper',
            desc: 'Menú listo para ejecutar y lista de compras en 3 columnas para el súper mexicano.',
          },
        ].map((item, i) => (
          <div
            key={item.title}
            className="flex flex-col items-center gap-3 p-6 rounded-3xl bg-white/[0.03] border border-white/10"
          >
            <div className="w-11 h-11 rounded-2xl bg-primary/15 text-primary flex items-center justify-center">
              <Gift className="w-5 h-5" />
            </div>
            <div className="text-center">
              <h5 className="text-xs font-black uppercase tracking-wider text-white mb-1">
                Bono #{i + 1}: {item.title}
              </h5>
              <p className="text-xs text-slate-400">{item.desc}</p>
            </div>
          </div>
        ))}
      </div>

      {/* Puntos clave */}
      <div className="relative z-10 flex flex-wrap justify-center gap-x-8 gap-y-3 max-w-3xl py-4 border-y border-white/10">
        {[
          'Acceso inmediato a tu correo',
          'Ingredientes fáciles de conseguir',
          'Pago seguro procesado por Hotmart',
          'Garantía de reembolso de 7 días',
        ].map((item) => (
          <div key={item} className="flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 text-primary shrink-0" />
            <span className="text-xs font-bold text-slate-300">{item}</span>
          </div>
        ))}
      </div>

      <div className="relative z-10 mt-2 w-full max-w-md flex flex-col gap-4">
        <CheckoutLink
          source={source}
          className="group relative bg-[#d4af37] text-background px-8 py-6 rounded-2xl md:rounded-3xl font-black text-lg md:text-xl uppercase italic shadow-[0_20px_50px_rgba(212,175,55,0.35)] hover:scale-[1.03] active:scale-95 transition-all flex flex-col items-center gap-1 overflow-hidden"
        >
          <span className="relative z-20 flex items-center gap-3 pointer-events-none">
            QUIERO EL PACK COMPLETO <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
          </span>
          <span className="relative z-20 text-[10px] opacity-80 font-bold tracking-widest pointer-events-none">
            DESCARGA INMEDIATA • GARANTÍA 7 DÍAS
          </span>
        </CheckoutLink>

        <div className="flex items-center justify-center gap-2 text-xs text-slate-400">
          <ShieldCheck className="w-4 h-4 text-emerald-500 shrink-0" />
          <span>Si en 7 días no te convence, Hotmart te devuelve el 100%</span>
        </div>
      </div>
    </div>
  );
}
