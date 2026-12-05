'use client';

import React, { useState, useEffect } from 'react';
import {
  Clock,
  Users,
  ChefHat,
  Sparkles,
  ChevronLeft,
  ArrowRight,
  ShieldCheck,
  Activity,
  HeartPulse,
  Zap,
  MessageCircle,
} from 'lucide-react';
import Image from 'next/image';
import { usePathname } from 'next/navigation';
import { motion, AnimatePresence } from 'framer-motion';
import Script from 'next/script';
import SmartBookCTA from './SmartBookCTA';
import CheckoutLink from './CheckoutLink';
import { OFFER_CONFIG, buildWhatsAppUrl, trackEvent } from '@/config/offer';

interface RecipeLayoutProps {
  title: string;
  description: string;
  image: string;
  time: string;
  servings: string;
  difficulty: string;
  category: string;
  ingredients: string[];
  steps?: string[];
  instructions?: string[];
  proTip?: string;
  chefSecrets?: string[];
  variations?: string[];
  children?: React.ReactNode;
}

export default function RecipeLayout({
  title,
  description,
  image,
  time,
  servings,
  difficulty,
  category,
  ingredients,
  steps,
  instructions,
  proTip,
  chefSecrets,
  variations,
  children,
}: RecipeLayoutProps) {
  const [showSticky, setShowSticky] = useState(false);
  const pathname = usePathname();
  const finalSteps = steps || instructions || [];

  useEffect(() => {
    const handleScroll = () => {
      setShowSticky(window.scrollY > 400);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const recipeUrl = `${OFFER_CONFIG.siteUrl}${pathname || `/recetas/${category}`}`;
  const waUrl = buildWhatsAppUrl(
    `Hola PicoCero, acabo de ver la receta "${title}" y quiero recibir gratis la Guía de 7 Desayunos y Cenas sin Picos.`
  );

  const jsonLd = {
    '@context': 'https://schema.org/',
    '@graph': [
      {
        '@type': 'Recipe',
        name: title,
        image: [`${OFFER_CONFIG.siteUrl}${image}`],
        description,
        keywords: `diabetes, bajo indice glucemico, saludable, receta, ${category}, picocero`,
        author: {
          '@type': 'Organization',
          name: 'PicoCero',
        },
        totalTime: time && time.includes('min') ? `PT${time.replace(/[^0-9]/g, '')}M` : 'PT25M',
        recipeYield: servings,
        recipeCategory: category,
        recipeCuisine: 'Casera / Saludable',
        recipeIngredient: ingredients,
        recipeInstructions: finalSteps.map((step, index) => ({
          '@type': 'HowToStep',
          name: `Paso ${index + 1}`,
          text: step,
          url: `${recipeUrl}#step${index + 1}`,
        })),
      },
      {
        '@type': 'BreadcrumbList',
        itemListElement: [
          {
            '@type': 'ListItem',
            position: 1,
            name: 'Inicio',
            item: OFFER_CONFIG.siteUrl,
          },
          {
            '@type': 'ListItem',
            position: 2,
            name: 'Recetas',
            item: `${OFFER_CONFIG.siteUrl}/recetas`,
          },
          {
            '@type': 'ListItem',
            position: 3,
            name: category,
            item: `${OFFER_CONFIG.siteUrl}/recetas?cat=${category}`,
          },
          {
            '@type': 'ListItem',
            position: 4,
            name: title,
            item: recipeUrl,
          },
        ],
      },
    ],
  };

  return (
    <article className="min-h-screen bg-background pb-24">
      <Script
        id="recipe-jsonld"
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />

      {/* Hero Recipe Header */}
      <section className="relative h-[56vh] md:h-[65vh] w-full overflow-hidden">
        <Image
          src={image}
          alt={`Receta saludable de ${title} - PicoCero`}
          fill
          className="object-cover"
          priority
        />
        <div className="absolute inset-0 bg-gradient-to-t from-background via-background/50 to-transparent" />

        <div className="absolute bottom-0 left-0 w-full p-4 md:p-12">
          <div className="max-w-4xl mx-auto">
            <button
              onClick={() => window.history.back()}
              className="inline-flex items-center gap-3 group/back mb-8 px-5 py-2.5 rounded-2xl bg-white/10 border border-white/15 backdrop-blur-xl text-white/80 hover:text-primary transition-all cursor-pointer"
            >
              <ChevronLeft className="w-4 h-4" />
              <span className="uppercase tracking-widest text-[10px] font-black">Volver al Recetario</span>
            </button>

            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/20 border border-primary/30 text-primary text-[10px] font-black uppercase tracking-widest mb-4 backdrop-blur-md">
              <Sparkles className="w-3 h-3 fill-primary" /> {category}
            </div>
            <h1 className="text-3xl md:text-6xl font-outfit font-black tracking-tighter mb-4 uppercase leading-[1.05] text-white">
              {title}
            </h1>
            <p className="text-slate-200 text-lg md:text-xl leading-relaxed max-w-2xl font-medium">
              {description}
            </p>
          </div>
        </div>
      </section>

      {/* Recipe Body */}
      <div className="max-w-7xl mx-auto px-4 mt-12 grid grid-cols-1 lg:grid-cols-12 gap-12">
        {/* Left: Ingredients & CTA */}
        <aside className="lg:col-span-4 space-y-8">
          <div className="glass-card p-6 rounded-3xl bg-white/[0.03] border-white/10 grid grid-cols-2 md:grid-cols-4 gap-4 items-center">
            <div className="text-center">
              <Clock className="w-5 h-5 text-primary mx-auto mb-1" />
              <span className="block text-[9px] font-black text-slate-400 uppercase">Tiempo</span>
              <span className="text-white font-bold text-sm">{time}</span>
            </div>
            <div className="text-center">
              <Users className="w-5 h-5 text-primary mx-auto mb-1" />
              <span className="block text-[9px] font-black text-slate-400 uppercase">Porciones</span>
              <span className="text-white font-bold text-sm">{servings}</span>
            </div>
            <div className="text-center">
              <ChefHat className="w-5 h-5 text-primary mx-auto mb-1" />
              <span className="block text-[9px] font-black text-slate-400 uppercase">Nivel</span>
              <span className="text-white font-bold text-sm">{difficulty}</span>
            </div>
            <div className="text-center">
              <Activity className="w-5 h-5 text-emerald-400 mx-auto mb-1" />
              <span className="block text-[9px] font-black text-slate-400 uppercase">Impacto</span>
              <span className="text-emerald-400 font-black text-xs uppercase">Bajo</span>
            </div>
          </div>

          <div className="glass-card p-6 rounded-3xl border-primary/20 bg-primary/5 space-y-4">
            <h4 className="text-white font-black text-xs uppercase tracking-widest flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-primary" /> Enfoque de la Receta
            </h4>
            <div className="flex items-center justify-between text-xs">
              <span className="text-slate-300 font-semibold flex items-center gap-2">
                <HeartPulse className="w-4 h-4 text-primary" /> Carga Glucémica
              </span>
              <span className="px-3 py-1 rounded-full bg-primary/20 text-primary font-black uppercase text-[10px]">
                Baja
              </span>
            </div>
            <p className="text-[11px] text-slate-400 leading-relaxed">
              Combina proteína y fibra para evitar picos bruscos. Si tienes tratamiento médico, sigue siempre las porciones indicadas por tu especialista.
            </p>
          </div>

          <div>
            <h3 className="text-2xl font-outfit font-black italic uppercase tracking-tight mb-5 text-primary">
              Ingredientes <span className="text-white">(puedes copiarlos)</span>
            </h3>
            <ul className="space-y-3 select-text">
              {ingredients.map((ing, i) => (
                <li
                  key={i}
                  className="flex items-start gap-3 p-3.5 rounded-2xl bg-white/[0.04] border border-white/10"
                >
                  <div className="w-2 h-2 rounded-full bg-primary mt-2 shrink-0" />
                  <span className="text-slate-200 font-medium text-sm">{ing}</span>
                </li>
              ))}
            </ul>
          </div>

          {/* CTA de Conversión Lateral */}
          <div className="glass-card p-6 rounded-3xl bg-gradient-to-br from-[#d4af37]/20 to-slate-900 border border-[#d4af37]/30 space-y-4">
            <h4 className="text-[#d4af37] font-black text-xs uppercase tracking-widest">
              Sistema PicoCero™ (${OFFER_CONFIG.currentPriceUsd} USD)
            </h4>
            <p className="text-white font-black text-lg leading-tight italic uppercase">
              ¿Quieres 50 Antojos Reales + 2 Bonos en tu celular?
            </p>
            <p className="text-slate-300 text-xs leading-relaxed">
              Incluye panes de sart&eacute;n 5 min, comidas airfryer, postres reales, Gu&iacute;a para Comer Fuera de Casa y Plan 14 D&iacute;as con garant&iacute;a de 7 d&iacute;as.
            </p>
            <CheckoutLink
              source="recipe_sidebar"
              className="w-full bg-[#d4af37] text-background py-3.5 px-4 rounded-xl font-black text-xs uppercase tracking-wider flex items-center justify-center gap-2 hover:brightness-110 transition-all"
            >
              VER PACK COMPLETO <ArrowRight className="w-4 h-4" />
            </CheckoutLink>
            <a
              href={waUrl}
              target="_blank"
              rel="noopener noreferrer"
              onClick={() => trackEvent('whatsapp_lead_click', { location: 'recipe_sidebar' })}
              className="w-full py-3 px-4 rounded-xl bg-[#25D366]/15 border border-[#25D366]/35 text-emerald-300 font-bold text-xs flex items-center justify-center gap-2 hover:bg-[#25D366]/25 transition-all"
            >
              <MessageCircle className="w-4 h-4 text-[#25D366]" /> Pedir Guía Gratis por WhatsApp
            </a>
          </div>

          {proTip && (
            <div className="bg-amber-500/10 border border-amber-500/20 p-6 rounded-3xl">
              <h4 className="text-amber-400 font-black text-xs uppercase tracking-widest mb-2">
                Consejo Práctico
              </h4>
              <p className="text-amber-100/90 text-sm leading-relaxed">{proTip}</p>
            </div>
          )}
        </aside>

        {/* Right: Preparation */}
        <main className="lg:col-span-8 space-y-12">
          <div>
            <h3 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tight mb-8">
              Preparación <span className="text-primary">Paso a Paso</span>
            </h3>
            <div className="space-y-8">
              {finalSteps.map((step, i) => (
                <div key={i} className="flex gap-5 items-start">
                  <div className="flex-shrink-0 w-12 h-12 rounded-2xl bg-slate-900 border border-white/10 flex items-center justify-center text-xl font-outfit font-black italic text-primary">
                    {i + 1}
                  </div>
                  <p className="text-slate-200 text-base md:text-xl leading-relaxed pt-1.5">{step}</p>
                </div>
              ))}
            </div>

            {chefSecrets && chefSecrets.length > 0 && (
              <div className="mt-12 p-8 rounded-3xl bg-primary/10 border border-primary/20">
                <h4 className="text-primary font-black text-xs uppercase tracking-widest mb-5 flex items-center gap-2">
                  <ChefHat className="w-4 h-4" /> Claves para que quede perfecta
                </h4>
                <div className="space-y-4">
                  {chefSecrets.map((secret, i) => (
                    <div key={i} className="flex gap-3 items-start">
                      <div className="w-2 h-2 rounded-full bg-primary mt-2 shrink-0" />
                      <p className="text-slate-200 text-sm leading-relaxed">{secret}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {variations && variations.length > 0 && (
              <div className="mt-8 p-8 rounded-3xl bg-white/[0.03] border border-white/10">
                <h4 className="text-white font-black text-xs uppercase tracking-widest mb-5 flex items-center gap-2">
                  <Zap className="w-4 h-4 text-emerald-400" /> Sustituciones Fáciles
                </h4>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {variations.map((variant, i) => (
                    <div
                      key={i}
                      className="flex gap-3 items-center p-4 rounded-2xl bg-white/5 border border-white/5"
                    >
                      <ArrowRight className="w-4 h-4 text-emerald-400 shrink-0" />
                      <p className="text-slate-300 text-sm font-medium">{variant}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>

          <SmartBookCTA source="recipe_bottom" />

          {children}
        </main>
      </div>

      {/* Floating CTA Móvil */}
      <AnimatePresence>
        {showSticky && (
          <motion.div
            initial={{ y: 100, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            exit={{ y: 100, opacity: 0 }}
            className="fixed bottom-5 left-0 w-full px-4 z-[60] lg:hidden pointer-events-none"
          >
            <CheckoutLink
              source="recipe_sticky_mobile"
              className="w-full pointer-events-auto bg-[#d4af37] text-background p-4 rounded-2xl flex items-center justify-between gap-4 font-black italic uppercase shadow-[0_15px_35px_rgba(212,175,55,0.4)] border border-white/20"
            >
              <div className="flex flex-col items-start leading-none">
                <span className="text-[9px] opacity-80 mb-1">50 ANTOJOS + 2 BONOS</span>
                <span className="text-sm">ACCESO INMEDIATO</span>
              </div>
              <div className="flex items-center gap-2 bg-background/15 py-2 px-3.5 rounded-xl">
                <span className="text-xs">${OFFER_CONFIG.currentPriceUsd}</span>
                <ArrowRight className="w-4 h-4" />
              </div>
            </CheckoutLink>
          </motion.div>
        )}
      </AnimatePresence>
    </article>
  );
}
