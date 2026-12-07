'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { Menu, X, ShoppingBag } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { OFFER_CONFIG, buildHotmartCheckoutUrl, trackEvent } from '@/config/offer';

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
        {/* Logo Oficial PicoCero */}
        <Link href="/" className="flex items-center gap-2.5 group shrink-0">
          <div className="w-9 h-9 md:w-10 md:h-10 rounded-xl bg-[#059669] flex items-center justify-center text-white font-black text-xl italic shadow-sm group-hover:bg-[#047857] transition-colors">
            P
          </div>
          <div className="flex items-baseline gap-1 leading-none">
            <span className="font-sans font-black text-xl md:text-2xl tracking-tight text-[#0F291E]">
              PICO
            </span>
            <span className="font-sans font-black text-xl md:text-2xl tracking-tight text-[#059669]">
              CERO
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
            href={buildHotmartCheckoutUrl('navbar_hotmart')}
            target="_blank"
            rel="noopener noreferrer"
            onClick={() => trackEvent('header_cta_click', { location: 'header' })}
            className="px-5 py-2.5 rounded-full bg-[#059669] hover:bg-[#047857] text-white font-bold text-xs uppercase tracking-wider shadow-sm transition-all flex items-center gap-2"
          >
            <ShoppingBag className="w-3.5 h-3.5 text-[#FEF08A]" />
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
                href={buildHotmartCheckoutUrl('navbar_mobile_hotmart')}
                target="_blank"
                rel="noopener noreferrer"
                onClick={() => setMobileMenuOpen(false)}
                className="w-full py-3.5 rounded-full bg-[#059669] text-white font-bold text-sm flex items-center justify-center gap-2"
              >
                <ShoppingBag className="w-4 h-4 text-[#FEF08A]" />
                Obtener Pack Completo • ${OFFER_CONFIG.currentPriceUsd} USD
              </a>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
