'use client';

import React, { useState } from 'react';
import { Heart, ShieldCheck, Sparkles, Menu, X } from "lucide-react"; 
import CheckoutLink from "./CheckoutLink";
import { motion, AnimatePresence } from "framer-motion";
import Link from 'next/link';

export default function Header() {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 bg-background/90 backdrop-blur-xl">
      <div className="max-w-7xl mx-auto px-4 h-16 md:h-20 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2 md:gap-3 group">
          <div className="w-8 h-8 md:w-10 md:h-10 rounded-xl bg-primary flex items-center justify-center text-background font-black text-xl md:text-2xl uppercase italic shadow-lg shadow-primary/20 group-hover:scale-110 transition-transform animate-pulse-soft">
            P
          </div>
          <div className="flex flex-col">
            <span className="font-outfit font-black text-2xl md:text-3xl tracking-tighter leading-none text-white">
              PICO <span className="diamond-gradient-text uppercase">CERO</span>
            </span>
          </div>
        </Link>
        
        <nav className="hidden lg:flex items-center gap-10 font-black text-[12px] uppercase tracking-[0.2em] text-white">
          <Link href="/" className="hover:text-primary transition-all">Inicio</Link>
          <Link href="/recetas" className="flex items-center gap-2 group hover:text-primary transition-all">
            <div className="w-1.5 h-1.5 rounded-full bg-primary group-hover:scale-150 transition-all" />
            Recetas Gratis
          </Link>
          <Link href="/consejos" className="hover:text-primary transition-all">Consejos</Link>
        </nav>

        <div className="flex items-center gap-4">
          <div className="hidden sm:block">
            <CheckoutLink className="relative group bg-[#d4af37] text-background px-8 py-3.5 rounded-full font-black text-[11px] uppercase tracking-[0.2em] transition-all shadow-[0_10px_30px_rgba(212,175,55,0.3)] hover:scale-105 active:scale-95 overflow-hidden border-2 border-white/20">
              <span className="relative z-10">COMPRAR EL LIBRO</span>
              <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/40 to-transparent -translate-x-full group-hover:animate-shine shadow-inner" />
            </CheckoutLink>
          </div>

          <button 
            onClick={() => setIsMenuOpen(!isMenuOpen)}
            className="lg:hidden p-3 rounded-xl bg-white/5 border border-white/10 text-white hover:bg-white/10 transition-all active:scale-90"
          >
            {isMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
        </div>
      </div>

      <AnimatePresence>
        {isMenuOpen && (
          <motion.div 
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="lg:hidden bg-background/95 backdrop-blur-2xl overflow-hidden"
          >
            <nav className="flex flex-col p-6 gap-4 font-black text-[14px] uppercase tracking-widest text-white">
              <Link 
                href="/" 
                onClick={() => setIsMenuOpen(false)} 
                className="py-5 px-6 rounded-2xl bg-white/5 border border-white/5 hover:bg-white/10 transition-all flex items-center gap-3"
              >
                <div className="w-2 h-2 rounded-full bg-slate-400" />
                Inicio
              </Link>
              
              <Link 
                href="/recetas" 
                onClick={() => setIsMenuOpen(false)} 
                className="py-6 px-6 rounded-2xl bg-primary text-background flex items-center justify-between group shadow-lg shadow-primary/20"
              >
                <span className="flex items-center gap-3">Recetas Gratis</span>
                <Sparkles className="w-5 h-5 fill-background lg:group-hover:animate-spin" />
              </Link>

              <Link 
                href="/consejos" 
                onClick={() => setIsMenuOpen(false)} 
                className="py-5 px-6 rounded-2xl bg-white/5 border border-white/5 hover:bg-white/10 transition-all flex items-center gap-3"
              >
                <div className="w-2 h-2 rounded-full bg-primary" />
                Consejos de Salud
              </Link>
              
              <div className="mt-4 sm:hidden">
                <CheckoutLink className="relative active:scale-95 transition-all overflow-hidden w-full bg-[#d4af37] text-background py-5 rounded-2xl font-black text-center flex items-center justify-center gap-3 border-2 border-white/10 shadow-xl">
                  <span className="relative z-10 font-outfit font-black italic">COMPRAR EL LIBRO</span>
                  <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent -translate-x-full animate-shine" />
                </CheckoutLink>
              </div>
            </nav>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
