'use client';

import React, { useEffect, useState } from 'react';
import { ChevronLeft, ShieldCheck, Clock, Calendar, MessageCircle } from 'lucide-react';
import Image from 'next/image';
import SmartBookCTA from './SmartBookCTA';
import CheckoutLink from './CheckoutLink';
import { OFFER_CONFIG, buildWhatsAppUrl, trackEvent } from '@/config/offer';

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
  readTime = '5 min',
  date = 'Actualizado 2026',
  image = '/images/category_tips.png',
  children,
}: ArticleLayoutProps) {
  const [scrollProgress, setScrollProgress] = useState(0);

  useEffect(() => {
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

  const waUrl = buildWhatsAppUrl(
    `Hola PicoCero, leí el artículo "${title}" y quiero recibir gratis la Guía de 7 Desayunos sin Picos.`
  );

  return (
    <article className="min-h-screen bg-background pb-28 relative">
      <div className="fixed top-0 left-0 w-full h-1 z-50 bg-white/5">
        <div
          className="h-full bg-gradient-to-r from-primary to-emerald-400 transition-all duration-150"
          style={{ width: `${scrollProgress}%` }}
        />
      </div>

      {/* Article Header Hero */}
      <section className="relative h-[55vh] min-h-[420px] w-full overflow-hidden flex items-end pb-14">
        <Image src={image} alt={title} fill className="object-cover opacity-55" priority />
        <div className="absolute inset-0 bg-gradient-to-t from-background via-background/50 to-transparent" />

        <div className="max-w-5xl mx-auto px-6 relative z-10 w-full">
          <button
            onClick={() => window.history.back()}
            className="group inline-flex items-center gap-2 text-white/70 hover:text-primary transition-all mb-8 text-[11px] font-black uppercase tracking-[0.25em] cursor-pointer"
          >
            <ChevronLeft className="w-4 h-4" /> Volver
          </button>

          <div className="flex flex-wrap items-center gap-4 mb-5">
            <span className="px-4 py-1.5 rounded-xl bg-primary/20 border border-primary/30 text-primary text-[10px] font-black uppercase tracking-widest">
              {category}
            </span>
            <div className="flex items-center gap-2 text-slate-300 text-xs font-bold">
              <Clock className="w-4 h-4 text-primary" /> {readTime} de lectura
            </div>
            <div className="flex items-center gap-2 text-slate-300 text-xs font-bold">
              <Calendar className="w-4 h-4 text-primary" /> {date}
            </div>
          </div>

          <h1 className="text-3xl md:text-6xl font-outfit font-black tracking-tighter uppercase leading-[1.05] text-white mb-4 max-w-4xl">
            {title}
          </h1>

          {description && (
            <p className="text-slate-300 text-lg md:text-xl leading-relaxed max-w-2xl font-medium border-l-4 border-primary pl-5">
              {description}
            </p>
          )}
        </div>
      </section>

      <div className="max-w-5xl mx-auto px-6 mt-12 relative">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12">
          <div className="lg:col-span-8">
            <div className="glass-card mb-12 p-6 rounded-3xl border-primary/25 bg-primary/5 flex items-center gap-4">
              <div className="w-12 h-12 rounded-2xl bg-primary/20 flex items-center justify-center shrink-0">
                <ShieldCheck className="w-6 h-6 text-primary" />
              </div>
              <p className="text-xs md:text-sm text-slate-300 leading-relaxed">
                Contenido informativo sobre alimentación práctica. Consulta siempre a tu médico o nutriólogo antes de hacer cambios importantes en tu plan.
              </p>
            </div>

            <div className="relative">{children}</div>

            <div className="mt-16">
              <SmartBookCTA source="article_bottom" />
            </div>
          </div>

          <aside className="lg:col-span-4 hidden lg:block">
            <div className="sticky top-24 space-y-6">
              <div className="p-6 rounded-3xl bg-slate-900 border border-white/10 space-y-4">
                <h5 className="text-primary font-black text-xs uppercase tracking-widest">
                  Sistema PicoCero™ (${OFFER_CONFIG.currentPriceUsd} USD)
                </h5>
                <p className="text-slate-300 text-sm leading-relaxed">
                  Accede a las 50 recetas modernas en 5-18 min + Gu&iacute;a para Comer Fuera de Casa y Plan de 14 D&iacute;as para cocinar sin picos.
                </p>
                <CheckoutLink
                  source="article_sidebar"
                  className="w-full py-3.5 px-4 bg-[#d4af37] text-background text-xs font-black uppercase rounded-xl flex items-center justify-center hover:brightness-110 transition-all"
                >
                  VER PACK COMPLETO
                </CheckoutLink>
                <a
                  href={waUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  onClick={() => trackEvent('whatsapp_lead_click', { location: 'article_sidebar' })}
                  className="w-full py-3 px-4 rounded-xl bg-[#25D366]/15 border border-[#25D366]/35 text-emerald-300 font-bold text-xs flex items-center justify-center gap-2 hover:bg-[#25D366]/25 transition-all"
                >
                  <MessageCircle className="w-4 h-4 text-[#25D366]" /> Guía Gratis por WhatsApp
                </a>
              </div>
            </div>
          </aside>
        </div>
      </div>
    </article>
  );
}
