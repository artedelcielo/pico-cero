'use client';

import React, { useState } from 'react';
import { Sparkles, Menu, X } from 'lucide-react';
import CheckoutLink from './CheckoutLink';
import { motion, AnimatePresence } from 'framer-motion';
import Link from 'next/link';

export default function Header() {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 bg-background/90 backdrop-blur-xl border-b border-white/5">
      <div className="max-w-7xl mx-auto px-4 h-16 md:h-20 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2 md:gap-3 group">
          <div className="w-8 h-8 md:w-10 md:h-10 rounded-xl bg-primary flex items-center justify-center text-background font-black text-xl md:text-2xl uppercase italic shadow-lg shadow-primary/20">
            P
          </div>
          <div className="flex flex-col">
            <span className="font-outfit font-black text-2xl md:text-3xl tracking-tighter leading-none text-white">
              PICO <span className="diamond-gradient-text uppercase">CERO</span>
            </span>
          </div>
        </Link>

        <nav className="hidden lg:flex items-center gap-8 font-black text-[12px] uppercase tracking-[0.18em] text-white">
          <Link href="/" className="hover:text-primary transition-all">
            Inicio
          </Link>
          <Link href="/#herramienta-cocina" className="hover:text-primary transition-all">
            ¿Qué cocino hoy?
          </Link>
          <Link href="/recetas" className="flex items-center gap-2 group hover:text-primary transition-all">
            <div className="w-1.5 h-1.5 rounded-full bg-primary" />
            Recetas Muestra
          </Link>
          <Link href="/consejos" className="hover:text-primary transition-all">
            Consejos
          </Link>
        </nav>

        <div className="flex items-center gap-4">
          <div className="hidden sm:block">
            <CheckoutLink
              source="header_desktop"
              className="relative group bg-[#d4af37] text-background px-7 py-3 rounded-full font-black text-[11px] uppercase tracking-[0.18em] transition-all shadow-[0_10px_25px_rgba(212,175,55,0.25)] hover:scale-105 active:scale-95 overflow-hidden border border-white/20"
            >
              <span className="relative z-10">OBTENER PACK ($12.99)</span>
            </CheckoutLink>
          </div>

          <button
            onClick={() => setIsMenuOpen(!isMenuOpen)}
            className="lg:hidden p-3 rounded-xl bg-white/5 border border-white/10 text-white hover:bg-white/10 transition-all"
            aria-label="Abrir menú"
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
            className="lg:hidden bg-background/95 backdrop-blur-2xl overflow-hidden border-b border-white/10"
          >
            <nav className="flex flex-col p-6 gap-3 font-black text-sm uppercase tracking-wider text-white">
              <Link
                href="/"
                onClick={() => setIsMenuOpen(false)}
                className="py-4 px-5 rounded-2xl bg-white/5 hover:bg-white/10"
              >
                Inicio
              </Link>
              <Link
                href="/#herramienta-cocina"
                onClick={() => setIsMenuOpen(false)}
                className="py-4 px-5 rounded-2xl bg-white/5 hover:bg-white/10"
              >
                ¿Qué cocino hoy?
              </Link>
              <Link
                href="/recetas"
                onClick={() => setIsMenuOpen(false)}
                className="py-4 px-5 rounded-2xl bg-primary text-background flex items-center justify-between"
              >
                <span>Recetas Muestra</span>
                <Sparkles className="w-5 h-5 fill-background" />
              </Link>
              <Link
                href="/consejos"
                onClick={() => setIsMenuOpen(false)}
                className="py-4 px-5 rounded-2xl bg-white/5 hover:bg-white/10"
              >
                Consejos Prácticos
              </Link>

              <div className="mt-2 sm:hidden">
                <CheckoutLink
                  source="header_mobile"
                  className="w-full bg-[#d4af37] text-background py-4 rounded-2xl font-black text-center flex items-center justify-center gap-2 shadow-xl"
                >
                  <span>OBTENER PACK ($12.99 USD)</span>
                </CheckoutLink>
              </div>
            </nav>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
