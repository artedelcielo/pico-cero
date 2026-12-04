'use client';

import React, { useState } from 'react';
import { Sparkles, Menu, X } from 'lucide-react';
import Link from 'next/link';
import { OFFER_CONFIG } from '@/config/offer';

export default function Header() {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  const navItems = [
    { href: '/#que-incluye', label: 'Qué Incluye' },
    { href: '/#vista-platos', label: 'Los 50 Platos' },
    { href: '/#herramienta-cocina', label: 'Buscador Gratis' },
    { href: '/#guia-gratis', label: 'Muestra PDF' },
  ];

  return (
    <header className="sticky top-0 z-50 bg-background/90 backdrop-blur-xl border-b border-white/5">
      <div className="max-w-7xl mx-auto px-4 h-16 md:h-20 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2.5 group">
          <div className="w-9 h-9 md:w-10 md:h-10 rounded-xl bg-primary flex items-center justify-center text-background font-black text-xl md:text-2xl uppercase italic shadow-lg shadow-primary/20">
            P
          </div>
          <div className="flex flex-col">
            <span className="font-outfit font-black text-2xl md:text-3xl tracking-tighter leading-none text-white">
              PICO <span className="diamond-gradient-text uppercase">CERO</span>
            </span>
          </div>
        </Link>

        <nav className="hidden lg:flex items-center gap-8 font-black text-[12px] uppercase tracking-[0.16em] text-slate-200">
          {navItems.map((item) => (
            <Link key={item.href} href={item.href} className="hover:text-primary transition-colors">
              {item.label}
            </Link>
          ))}
        </nav>

        <div className="flex items-center gap-3">
          <div className="hidden sm:block">
            <a
              href="/#comprar"
              className="inline-flex items-center gap-2 bg-[#d4af37] text-background px-6 py-3 rounded-full font-black text-[11px] uppercase tracking-[0.14em] transition-all shadow-[0_10px_25px_rgba(212,175,55,0.28)] hover:scale-105 active:scale-95 border border-white/20"
            >
              OBTENER KIT (${OFFER_CONFIG.currentPriceUsd} USD)
            </a>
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

      {isMenuOpen && (
        <div className="lg:hidden bg-background/95 backdrop-blur-2xl border-b border-white/10">
          <nav className="flex flex-col p-5 gap-2.5 font-black text-sm uppercase tracking-wider text-white">
            {navItems.map((item) => (
              <Link
                key={item.href}
                href={item.href}
                onClick={() => setIsMenuOpen(false)}
                className="py-3.5 px-4 rounded-xl bg-white/5 hover:bg-white/10"
              >
                {item.label}
              </Link>
            ))}
            <a
              href="/#comprar"
              onClick={() => setIsMenuOpen(false)}
              className="mt-1 bg-[#d4af37] text-background py-4 px-5 rounded-xl font-black text-center flex items-center justify-center gap-2 shadow-xl"
            >
              <Sparkles className="w-4 h-4" />
              <span>OBTENER KIT (${OFFER_CONFIG.currentPriceUsd} USD)</span>
            </a>
          </nav>
        </div>
      )}
    </header>
  );
}
