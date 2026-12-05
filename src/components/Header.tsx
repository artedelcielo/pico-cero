'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { Menu, X, ShoppingBag } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { OFFER_CONFIG, trackEvent } from '@/config/offer';

export default function Header() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const navLinks = [
    { name: 'Qué Incluye', href: '/#que-incluye' },
    { name: 'Platillos Reales', href: '/#coleccion' },
    { name: 'Guía Gratis', href: '/#guia-gratis' },
    { name: 'Preguntas', href: '/#faq' },
  ];

  return (
    <header className="sticky top-0 z-50 w-full border-b border-[#E6DFD3] bg-[#FAF7F2]/92 backdrop-blur-md">
      <div className="max-w-7xl mx-auto px-4 md:px-6 h-16 md:h-20 flex items-center justify-between gap-4">
        <Link href="/" className="flex items-center gap-2.5 group shrink-0">
          <div className="w-9 h-9 rounded-full bg-[#0F291E] flex items-center justify-center text-[#FAF7F2] font-editorial font-bold text-lg shadow-sm group-hover:bg-[#183d2d] transition-colors">
            P
          </div>
          <div className="flex flex-col leading-none">
            <span className="font-editorial font-bold text-xl tracking-tight text-[#0F291E]">
              PicoCero<sup className="text-[10px] text-[#C89B3C] ml-0.5">™</sup>
            </span>
            <span className="text-[10px] uppercase tracking-[0.18em] text-[#78716C] font-bold">
              Cocina Sin Picos
            </span>
          </div>
        </Link>

        <nav className="hidden lg:flex items-center gap-8">
          {navLinks.map((link) => (
            <Link
              key={link.name}
              href={link.href}
              className="text-sm font-semibold text-[#44403C] hover:text-[#0F291E] transition-colors"
            >
              {link.name}
            </Link>
          ))}
        </nav>

        <div className="hidden md:flex items-center gap-3">
          <Link
            href="/#guia-gratis"
            className="text-xs font-bold uppercase tracking-wider px-4 py-2.5 rounded-full border border-[#D6CEC0] text-[#0F291E] hover:bg-[#F1EBE0] transition-colors"
          >
            Guía Gratis
          </Link>
          <a
            href="#comprar"
            onClick={() => trackEvent('header_cta_click', { location: 'header' })}
            className="px-5 py-2.5 rounded-full bg-[#0F291E] hover:bg-[#194030] text-white font-bold text-xs uppercase tracking-wider shadow-sm transition-all flex items-center gap-2"
          >
            <ShoppingBag className="w-3.5 h-3.5 text-[#C89B3C]" />
            <span>Comprar • ${OFFER_CONFIG.currentPriceUsd}</span>
          </a>
        </div>

        <button
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
          className="lg:hidden p-2 rounded-xl border border-[#E6DFD3] bg-white text-[#1C1917]"
          aria-label="Menú"
        >
          {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
        </button>
      </div>

      <AnimatePresence>
        {mobileMenuOpen && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="lg:hidden border-b border-[#E6DFD3] bg-[#FAF7F2] px-4 py-5 space-y-4 overflow-hidden"
          >
            <nav className="flex flex-col gap-3">
              {navLinks.map((link) => (
                <Link
                  key={link.name}
                  href={link.href}
                  onClick={() => setMobileMenuOpen(false)}
                  className="text-base font-bold text-[#1C1917] py-1"
                >
                  {link.name}
                </Link>
              ))}
            </nav>
            <div className="pt-3 border-t border-[#E6DFD3] flex flex-col gap-2.5">
              <a
                href="#comprar"
                onClick={() => setMobileMenuOpen(false)}
                className="w-full py-3.5 rounded-full bg-[#0F291E] text-white font-bold text-sm flex items-center justify-center gap-2"
              >
                <ShoppingBag className="w-4 h-4 text-[#C89B3C]" />
                Obtener Pack Completo • ${OFFER_CONFIG.currentPriceUsd} USD
              </a>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
