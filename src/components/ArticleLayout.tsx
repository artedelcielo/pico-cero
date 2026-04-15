'use client';

import React, { useEffect, useState } from 'react';
import { ChevronLeft, ShieldCheck, Clock, Calendar, Sparkles, Share2 } from 'lucide-react';
import Image from 'next/image';
import SmartBookCTA from './SmartBookCTA';
import CheckoutLink from './CheckoutLink';

interface ArticleLayoutProps {
  title: string;
  category: string;
  description?: string;
  readTime?: string;
  date?: string;
  image?: string;
  children: React.ReactNode;
}

export default function ArticleLayout({
  title,
  category,
  description,
  readTime = "5 min",
  date = "Abril 2026",
  image = "/images/category_tips.png", 
  children
}: ArticleLayoutProps) {
  const [scrollProgress, setScrollProgress] = useState(0);

  useEffect(() => {
    // Optimización: Solo añadir listener si el documento está listo
    const handleScroll = () => {
      const scrollHeight = document.documentElement.scrollHeight;
      const clientHeight = document.documentElement.clientHeight;
      const totalScroll = scrollHeight - clientHeight;
      const currentScroll = window.scrollY;
      
      if (totalScroll > 0) {
        setScrollProgress((currentScroll / totalScroll) * 100);
      }
    };
    window.addEventListener('scroll', handleScroll, { passive: true });
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <article className="min-h-screen bg-background pb-32 relative selection:bg-primary/30">
      {/* Hyper-Elite Mesh Gradients for Depth */}
      <div className="fixed inset-0 pointer-events-none overflow-hidden">
        <div className="absolute -top-[10%] -left-[10%] w-[40%] h-[40%] bg-primary/5 rounded-full blur-[120px] animate-pulse" />
        <div className="absolute top-[40%] -right-[10%] w-[30%] h-[50%] bg-emerald-500/5 rounded-full blur-[120px]" />
      </div>

      {/* Reading Progress Bar */}
      <div className="fixed top-0 left-0 w-full h-1 z-50 bg-white/5">
        <div 
          className="h-full bg-gradient-to-r from-primary to-emerald-400 transition-all duration-150 shadow-[0_0_10px_rgba(16,185,129,0.5)]"
          style={{ width: `${scrollProgress}%` }}
        />
      </div>

      {/* Article Header Hero */}
      <section className="relative h-[60vh] min-h-[500px] w-full overflow-hidden flex items-end pb-20">
        <Image 
          src={image} 
          alt={title}
          fill
          className="object-cover opacity-60 scale-105 hover:scale-100 transition-transform duration-[10s] ease-out text-transparent"
          priority
        />
        <div className="absolute inset-0 bg-gradient-to-t from-background via-background/40 to-transparent" />
        <div className="absolute inset-0 bg-black/20" /> {/* Contrast Layer */}
        
        <div className="max-w-5xl mx-auto px-6 relative z-10 w-full">
          <button 
            onClick={() => window.history.back()}
            className="group inline-flex items-center gap-2 text-white/50 hover:text-primary transition-all mb-12 text-[10px] font-black uppercase tracking-[0.4em]"
          >
            <ChevronLeft className="w-4 h-4 group-hover:-translate-x-1 transition-transform" /> 
            Volver al Centro de Maestría
          </button>
          <div className="flex flex-wrap items-center gap-6 mb-8">
            <span className="px-5 py-2 rounded-xl bg-primary/20 border border-primary/30 text-primary text-[10px] font-black uppercase tracking-widest backdrop-blur-xl shadow-xl shadow-primary/10">
              {category}
            </span>
            <div className="flex items-center gap-3 text-slate-400 text-[10px] font-black uppercase tracking-widest italic">
              <Clock className="w-4 h-4 text-primary" /> {readTime} de maestría
            </div>
          </div>
          
          <h1 className="text-4xl md:text-7xl font-outfit font-black tracking-tighter uppercase leading-[1] text-white drop-shadow-2xl mb-6 max-w-4xl">
            {title}
          </h1>
          
          {description && (
            <p className="text-slate-400 text-xl md:text-2xl leading-relaxed max-w-2xl font-medium italic border-l-4 border-primary pl-6">
              {description}
            </p>
          )}
        </div>
      </section>

      {/* Article Body Container */}
      <div className="max-w-5xl mx-auto px-6 mt-16 relative">
        
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-16">
          {/* Main Content Column */}
          <div className="lg:col-span-8">
            
            {/* Global Authority Banner */}
            <div className="glass-card mb-20 p-8 rounded-[2.5rem] border-primary/30 bg-primary/5 flex flex-col md:flex-row items-center justify-between gap-8 relative overflow-hidden group">
              <div className="absolute top-0 right-0 w-48 h-48 bg-primary/10 rounded-full blur-[60px] group-hover:bg-primary/20 transition-colors" />
              
              <div className="flex items-center gap-6 relative z-10">
                <div className="w-16 h-16 rounded-2xl bg-primary/20 flex items-center justify-center border border-primary/20 shadow-inner group-hover:scale-110 transition-transform">
                  <ShieldCheck className="w-8 h-8 text-primary" />
                </div>
                <div>
                  <h4 className="text-white font-black text-sm uppercase tracking-widest mb-1">E-E-A-T Verificado</h4>
                  <p className="text-[11px] font-bold text-slate-400 italic">Protocolo de Oro PicoCero™ v4.2</p>
                </div>
              </div>

              <div className="flex items-center gap-8 relative z-10">
                <div className="hidden md:block w-px h-12 bg-white/10" />
                <div className="flex flex-col items-end">
                  <span className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-1">Última Actualización</span>
                  <div className="flex items-center gap-2 text-primary font-black text-xs italic tracking-tight">
                    <Calendar className="w-4 h-4" /> {date}
                  </div>
                </div>
                <button className="w-12 h-12 rounded-full border border-white/10 flex items-center justify-center hover:bg-white/10 transition-colors">
                  <Share2 className="w-4 h-4 text-white/40" />
                </button>
              </div>
            </div>

            {/* Renderizado de Contenido Sin Prose Redundante para evitar errores de hidratación */}
            <div className="relative">
              {children}
            </div>

            {/* Footer Editorial commitment */}
            <div className="mt-32 p-16 rounded-[4rem] bg-slate-900 border border-white/5 relative overflow-hidden group">
              <div className="absolute inset-0 bg-gradient-to-br from-primary/5 to-transparent pointer-events-none" />
              <Sparkles className="absolute -top-6 -right-6 w-32 h-32 text-primary/10 group-hover:scale-125 group-hover:rotate-12 transition-transform duration-700" />
              
              <div className="relative z-10">
                <h4 className="text-primary font-black text-xs uppercase tracking-[0.3em] mb-8 flex items-center gap-3">
                  <div className="w-8 h-px bg-primary/30" /> El Manifiesto PicoCero
                </h4>
                <p className="text-slate-200 leading-relaxed font-outfit font-black italic text-3xl md:text-4xl tracking-tighter mb-8">
                  "No estamos aquí para sobrevivir a la diabetes, estamos aquí para dominar tu biología y recuperar tu libertad."
                </p>
                <div className="flex items-center gap-4">
                  <div className="w-12 h-12 rounded-full bg-primary/20 p-0.5">
                    <div className="w-full h-full rounded-full bg-slate-800 border border-primary/30" />
                  </div>
                  <div>
                    <p className="text-white font-black text-xs uppercase tracking-widest">Consejo Técnico Editorial</p>
                    <p className="text-slate-500 text-[10px] font-bold italic">Unidad de Ciencias Metabólicas PicoCero™</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Sidebar Area (For larger screens) */}
          <aside className="lg:col-span-4 hidden lg:block">
            <div className="sticky top-24 space-y-8">
              <div className="glass-card p-8 rounded-[2rem] border-white/10 bg-white/5">
                <h5 className="text-white font-black text-xs uppercase tracking-widest mb-6 border-b border-white/5 pb-4">En esta entrega</h5>
                <nav className="space-y-4">
                  {/* Automatic TOC would go here */}
                  <div className="flex items-center gap-4 text-slate-400 text-xs font-bold hover:text-primary transition-colors cursor-pointer group">
                    <div className="w-1.5 h-1.5 rounded-full bg-primary group-hover:scale-150 transition-transform" />
                    Dominio Metabólico 101
                  </div>
                  <div className="flex items-center gap-4 text-slate-400 text-xs font-bold hover:text-primary transition-colors cursor-pointer group">
                    <div className="w-1.5 h-1.5 rounded-full bg-primary/40" />
                    Protocolo de Acción
                  </div>
                </nav>
              </div>
              
              <div className="p-1 rounded-[2rem] bg-gradient-to-br from-primary/40 to-emerald-900/40">
                <div className="bg-slate-900 rounded-[1.9rem] p-8">
                  <h5 className="text-primary font-black text-xs uppercase tracking-widest mb-4">Misión Especial</h5>
                  <p className="text-slate-400 text-sm font-medium leading-relaxed mb-6">Únete a más de 15,000 personas que han redefinido su salud metabólica este mes.</p>
                  <CheckoutLink className="relative z-20 w-full py-4 bg-primary text-background text-xs font-black uppercase italic rounded-xl flex items-center justify-center gap-2 hover:scale-105 transition-transform shadow-xl shadow-primary/20 cursor-pointer">
                    Únete a la Élite
                  </CheckoutLink>
                </div>
              </div>
            </div>
          </aside>
        </div>

        {/* Floating Mobile Purchase Button (Shared logic) */}
        <div className="lg:hidden mt-20">
          <SmartBookCTA />
        </div>
      </div>
    </article>
  );
}

