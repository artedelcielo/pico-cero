'use client';

import React from 'react';
import { ArrowRight, Sparkles, BookOpen, ShieldCheck, Gift, CheckCircle2, Star, Zap } from 'lucide-react';
import CheckoutLink from './CheckoutLink';
import { motion } from 'framer-motion';

interface SmartBookCTAProps {
  className?: string;
}

export default function SmartBookCTA({ className = "" }: SmartBookCTAProps) {
  return (
    <div className={`relative p-6 md:p-20 rounded-[2.5rem] md:rounded-[5rem] border border-white/10 bg-slate-950 flex flex-col items-center text-center gap-8 md:gap-10 overflow-hidden shadow-[0_50px_100px_-20px_rgba(0,0,0,0.5)] ${className}`}>
      {/* Editorial Watermark */}
      <div className="absolute top-10 left-10 opacity-[0.03] pointer-events-none select-none hidden md:block">
        <h4 className="text-[120px] font-outfit font-black italic uppercase leading-none tracking-tighter">PICO<br/>CERO</h4>
      </div>

      {/* Dynamic Ambient Glows */}
      <div className="absolute -top-24 -right-24 w-[500px] h-[500px] bg-primary/20 rounded-full blur-[120px] animate-pulse-soft pointer-events-none" />
      <div className="absolute -bottom-24 -left-24 w-[400px] h-[400px] bg-blue-500/10 rounded-full blur-[120px] pointer-events-none" />
      
      {/* Premium Offer Floating Badge */}
      <motion.div 
        initial={{ y: 0 }}
        animate={{ y: [-10, 0, -10] }}
        transition={{ duration: 4, repeat: Infinity, ease: "easeInOut" }}
        className="relative z-10 inline-flex items-center gap-3 px-6 py-2.5 rounded-full bg-red-600/10 border border-red-600/20 text-red-500 text-[10px] font-black uppercase tracking-[0.3em] mb-4 backdrop-blur-sm"
      >
        <Sparkles className="w-3 h-3 fill-red-500" /> ¡OFERTA POR TIEMPO LIMITADO!
      </motion.div>

      <div className="relative z-10 space-y-4 md:space-y-6 max-w-4xl">
        <h3 className="text-3xl md:text-8xl font-outfit font-black italic uppercase italic leading-[1] md:leading-[0.9] tracking-tighter text-white">
          Transforma tu Vida <br className="hidden md:block" />
          <span className="diamond-gradient-text italic">Desde la Cocina</span>
        </h3>
        <p className="text-slate-400 text-sm md:text-2xl max-w-2xl mx-auto font-medium leading-relaxed italic">
          No es solo un recetario, es tu <span className="text-white">pasaporte a la libertad metabólica</span>.
        </p>
      </div>

      {/* Pricing Section - Ultra Modern */}
      <div className="relative z-10 flex flex-col items-center py-6">
        <div className="flex items-center gap-4 mb-2">
          <div className="h-px w-8 bg-slate-800" />
          <span className="text-slate-500 text-xl md:text-2xl font-bold line-through tracking-tighter">
            U$D 29.99
          </span>
          <div className="h-px w-8 bg-slate-800" />
        </div>
        
        <div className="relative group">
          <div className="absolute -inset-4 bg-primary/20 blur-2xl rounded-full opacity-0 group-hover:opacity-100 transition-opacity" />
          <div className="relative flex flex-col items-center leading-none">
            <span className="text-primary text-[10px] font-black uppercase tracking-widest mb-2 flex items-center gap-2">
              <Zap className="w-3 h-3 fill-primary" /> ACCESO ESPECIAL HOY
            </span>
            <span className="text-6xl md:text-9xl font-black font-outfit text-white tracking-tighter flex items-start gap-1">
              <span className="text-2xl md:text-4xl mt-2 md:mt-5 opacity-50">$</span>16<span className="text-primary">.99</span>
            </span>
          </div>
        </div>
      </div>

      {/* Benefits / Bonuses - Grid Elite */}
      <div className="relative z-10 grid grid-cols-1 md:grid-cols-3 gap-6 w-full max-w-5xl">
        {[
          { title: "Jugoterapia Élite", desc: "Elíxires que resetean tu metabolismo." },
          { title: "Panes y Postres", desc: "Disfruta sin picos de glucosa." },
          { title: "Plan 21 Días", desc: "Guía paso a paso para el éxito." }
        ].map((item, i) => (
          <div key={i} className="flex flex-col items-center gap-4 p-6 rounded-[2.5rem] bg-white/2 border border-white/5 hover:border-primary/20 transition-all group">
            <div className="w-12 h-12 rounded-2xl bg-primary/10 flex items-center justify-center group-hover:bg-primary group-hover:text-background transition-all">
              <Gift className="w-6 h-6" />
            </div>
            <div className="text-center">
              <h5 className="text-[10px] font-black uppercase tracking-[0.2em] text-white mb-1">Bono #{i+1}</h5>
              <p className="text-[11px] font-bold text-slate-500 group-hover:text-slate-300 transition-colors">{item.desc}</p>
            </div>
          </div>
        ))}
      </div>

      {/* Key Promises List */}
      <div className="relative z-10 flex flex-wrap justify-center gap-x-12 gap-y-4 max-w-4xl py-4 border-y border-white/5">
        {[
          "Control Total de Glucosa",
          "Sin Efecto Rebote",
          "Ingredientes Naturales",
          "Sabor Especializado"
        ].map((item, i) => (
          <div key={i} className="flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 text-primary" />
            <span className="text-[10px] font-black uppercase tracking-widest text-slate-300">{item}</span>
          </div>
        ))}
      </div>

      <div className="relative z-10 mt-6 w-full max-w-md flex flex-col gap-6">
        <CheckoutLink 
          className="group relative bg-[#d4af37] text-background px-12 py-8 rounded-[2.5rem] font-black text-xl md:text-2xl uppercase italic shadow-[0_20px_50px_rgba(212,175,55,0.4)] hover:scale-[1.05] active:scale-95 transition-all flex flex-col items-center gap-1 overflow-hidden"
        >
          <span className="relative z-20 flex items-center gap-4 pointer-events-none">
            LO QUIERO AHORA <ArrowRight className="w-6 h-6 group-hover:translate-x-2 transition-transform" />
          </span>
          <span className="relative z-20 text-[8px] opacity-70 font-bold tracking-[0.2em] pointer-events-none">ÚLTIMAS COPIAS CON DESCUENTO</span>
          
          {/* Elite Animating Background */}
          <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/40 to-transparent -translate-x-full group-hover:animate-shine" />
        </CheckoutLink>

        {/* Confidence Ribbon */}
        <div className="flex flex-col sm:flex-row justify-center items-center gap-8">
          <div className="flex items-center gap-2">
            <ShieldCheck className="w-5 h-5 text-emerald-500" />
            <span className="text-[9px] font-black text-slate-500 uppercase tracking-widest">Garantía Total 7 Días</span>
          </div>
          <div className="hidden sm:block w-1.5 h-1.5 rounded-full bg-slate-800" />
          <div className="flex items-center gap-2">
            <CheckCircle2 className="w-5 h-5 text-blue-500" />
            <span className="text-[9px] font-black text-slate-500 uppercase tracking-widest">Acceso Inmediato PDF</span>
          </div>
        </div>
      </div>

      {/* Social Validation Mini-Scroll */}
      <div className="relative z-10 w-full flex justify-center gap-4 transition-all duration-700">
        <div className="flex gap-1 py-1 px-4 rounded-full border border-white/5 bg-white/5 shadow-[0_0_20px_rgba(251,191,36,0.1)]">
          {[...Array(5)].map((_, i) => <Star key={i} className="w-3 h-3 fill-primary text-primary" />)}
        </div>
        <span className="text-[10px] font-bold text-slate-300 italic">Respaldado por más de 5,000 personas</span>
      </div>
    </div>
  );
}

