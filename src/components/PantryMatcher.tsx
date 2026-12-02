'use client';

import React, { useMemo, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';
import { ChefHat, Clock, ArrowRight, Sparkles, MessageCircle, Search } from 'lucide-react';
import { ALL_RECIPES } from '@/data/recipes';
import { buildWhatsAppUrl, trackEvent } from '@/config/offer';

interface QuickFilter {
  id: string;
  label: string;
  keywords: string[];
  tip: string;
}

const QUICK_FILTERS: QuickFilter[] = [
  {
    id: 'desayuno',
    label: 'Desayuno rápido',
    keywords: ['omelette', 'huevo', 'chilaquiles', 'avena', 'waffles', 'pancakes', 'desayunos'],
    tip: 'Empieza con proteína y fibra antes de cualquier carbohidrato para mantener estable la glucosa de toda la mañana.',
  },
  {
    id: 'mexicana',
    label: 'Antojo mexicano',
    keywords: ['tacos', 'nopal', 'chilaquiles', 'enchiladas', 'fajitas', 'mole', 'calabacitas', 'maestria-mexicana'],
    tip: 'Sustituir tortilla de harina o totopos fritos por nopal, lechuga o coliflor mantiene el sabor sin disparar el azúcar.',
  },
  {
    id: 'pollo',
    label: 'Pollo / Pavo',
    keywords: ['pollo', 'pavo', 'brochetas', 'fajitas', 'estofado', 'ensalada-pollo'],
    tip: 'Combina pechuga o muslo con verduras verdes salteadas y aguacate para saciedad de 4 a 5 horas.',
  },
  {
    id: 'atun-pescado',
    label: 'Atún o Pescado',
    keywords: ['atun', 'bacalao', 'fish', 'ceviche', 'salmon'],
    tip: 'El pescado y el atún tienen cero carbohidratos y grasa saludable que frena la absorción de azúcar.',
  },
  {
    id: 'postre',
    label: 'Antojo dulce sin culpa',
    keywords: ['brownies', 'cheesecake', 'cookies', 'galletas', 'flan', 'gelatina', 'mousse', 'trufas', 'helado'],
    tip: 'Un postre con almendra, cacao puro o coco después de comer proteína casi no mueve tu curva glucémica.',
  },
  {
    id: 'pan',
    label: 'Pan / Panqués',
    keywords: ['pan', 'bagels', 'muffins', 'focaccia', 'banana-bread'],
    tip: 'Las harinas de almendra, semillas o coco reemplazan al trigo refinado sin perder textura esponjosa.',
  },
];

export default function PantryMatcher() {
  const [selectedId, setSelectedId] = useState<string>('mexicana');
  const [customQuery, setCustomQuery] = useState<string>('');

  const activeFilter = QUICK_FILTERS.find((f) => f.id === selectedId) || QUICK_FILTERS[0];

  const matchedRecipes = useMemo(() => {
    const q = customQuery.trim().toLowerCase();
    if (q.length >= 2) {
      return ALL_RECIPES.filter(
        (r) =>
          r.title.toLowerCase().includes(q) ||
          r.slug.toLowerCase().includes(q) ||
          r.category.toLowerCase().includes(q)
      ).slice(0, 6);
    }

    return ALL_RECIPES.filter((r) => {
      const haystack = `${r.title} ${r.slug} ${r.category}`.toLowerCase();
      return activeFilter.keywords.some((kw) => haystack.includes(kw));
    }).slice(0, 6);
  }, [activeFilter, customQuery]);

  const waGuideUrl = buildWhatsAppUrl(
    `Hola PicoCero, probé el buscador de cocina (${customQuery || activeFilter.label}) y quiero la Guía Gratis de 7 Desayunos y Cenas sin Picos.`
  );

  return (
    <section id="herramienta-cocina" className="max-w-7xl mx-auto px-4 w-full">
      <div className="glass-card rounded-[2.5rem] md:rounded-[3.5rem] p-6 md:p-14 border border-white/10 bg-slate-900/60 relative overflow-hidden">
        <div className="absolute -top-24 -right-24 w-80 h-80 bg-primary/10 rounded-full blur-[100px] pointer-events-none" />

        <div className="relative z-10 text-center max-w-3xl mx-auto mb-10">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/15 border border-primary/25 text-primary text-[10px] font-black uppercase tracking-[0.25em] mb-4">
            <Sparkles className="w-3.5 h-3.5" /> Herramienta Gratuita PicoCero
          </div>
          <h2 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white mb-4">
            ¿Qué tienes en tu <span className="diamond-gradient-text">cocina hoy?</span>
          </h2>
          <p className="text-slate-300 text-sm md:text-lg font-medium">
            Elige un ingrediente o antojo (o escríbelo abajo) y te mostramos al instante opciones reales que cuidan tu azúcar.
          </p>
        </div>

        {/* Buscador rápido */}
        <div className="relative z-10 max-w-xl mx-auto mb-8">
          <div className="flex items-center gap-3 px-5 py-3.5 rounded-2xl bg-slate-950/80 border border-white/10 focus-within:border-primary/50 transition-colors">
            <Search className="w-5 h-5 text-slate-400 shrink-0" />
            <input
              type="text"
              value={customQuery}
              onChange={(e) => setCustomQuery(e.target.value)}
              placeholder="Ej: nopal, pollo, atún, pan, tacos, cheesecake..."
              className="bg-transparent outline-none w-full text-white text-sm md:text-base placeholder:text-slate-500"
            />
          </div>
        </div>

        {/* Botones de filtro rápido */}
        <div className="relative z-10 flex flex-wrap justify-center gap-2.5 md:gap-3 mb-8">
          {QUICK_FILTERS.map((filter) => {
            const isActive = !customQuery.trim() && filter.id === selectedId;
            return (
              <button
                key={filter.id}
                type="button"
                onClick={() => {
                  setCustomQuery('');
                  setSelectedId(filter.id);
                  trackEvent('pantry_filter_click', { filter: filter.id });
                }}
                className={`px-4 py-2.5 rounded-xl text-xs font-black uppercase tracking-wider transition-all cursor-pointer ${
                  isActive
                    ? 'bg-primary text-background shadow-lg shadow-primary/20'
                    : 'bg-white/5 text-slate-300 hover:bg-white/10 border border-white/10'
                }`}
              >
                {filter.label}
              </button>
            );
          })}
        </div>

        {/* Tip práctico anti-picos */}
        {!customQuery.trim() && (
          <div className="relative z-10 max-w-3xl mx-auto mb-10 px-5 py-4 rounded-2xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-200 text-xs md:text-sm text-center font-medium">
            <strong className="text-primary uppercase tracking-wider mr-2">Tip anti-picos:</strong>
            {activeFilter.tip}
          </div>
        )}

        {/* Resultados */}
        <div className="relative z-10 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5 mb-10">
          {matchedRecipes.length > 0 ? (
            matchedRecipes.map((recipe) => (
              <Link
                key={recipe.slug}
                href={`/recetas/${recipe.slug}`}
                className="group rounded-2xl bg-slate-950/70 border border-white/10 hover:border-primary/40 overflow-hidden flex flex-col transition-all hover:-translate-y-1"
              >
                <div className="aspect-video relative overflow-hidden">
                  <Image
                    src={recipe.image}
                    alt={recipe.title}
                    fill
                    className="object-cover group-hover:scale-105 transition-transform duration-500"
                  />
                  <div className="absolute top-3 right-3 px-2.5 py-1 rounded-full bg-slate-950/80 text-primary text-[10px] font-black uppercase flex items-center gap-1">
                    <Clock className="w-3 h-3" /> {recipe.time}
                  </div>
                </div>
                <div className="p-5 flex-1 flex flex-col justify-between gap-3">
                  <div>
                    <div className="flex items-center gap-1.5 text-[10px] font-bold uppercase tracking-widest text-slate-400 mb-1.5">
                      <ChefHat className="w-3.5 h-3.5 text-primary" /> {recipe.difficulty}
                    </div>
                    <h3 className="font-outfit font-black text-lg text-white group-hover:text-primary transition-colors">
                      {recipe.title}
                    </h3>
                  </div>
                  <span className="inline-flex items-center gap-1.5 text-xs font-black uppercase tracking-wider text-primary">
                    Ver receta <ArrowRight className="w-3.5 h-3.5" />
                  </span>
                </div>
              </Link>
            ))
          ) : (
            <div className="col-span-full text-center py-8 text-slate-400 text-sm">
              No encontramos esa palabra exacta. Prueba con &ldquo;pollo&rdquo;, &ldquo;tacos&rdquo;, &ldquo;pan&rdquo; o elige un botón de arriba.
            </div>
          )}
        </div>

        {/* Puente a WhatsApp + Catálogo */}
        <div className="relative z-10 flex flex-col sm:flex-row items-center justify-center gap-4 pt-6 border-t border-white/10">
          <a
            href={waGuideUrl}
            target="_blank"
            rel="noopener noreferrer"
            onClick={() => trackEvent('whatsapp_lead_click', { location: 'pantry_matcher' })}
            className="w-full sm:w-auto inline-flex items-center justify-center gap-2.5 px-6 py-4 rounded-2xl bg-[#25D366] text-slate-950 font-black text-xs md:text-sm uppercase tracking-wider hover:brightness-110 transition-all shadow-lg"
          >
            <MessageCircle className="w-4 h-4" /> Recibir Guía 7 Días Gratis por WhatsApp
          </a>
          <Link
            href="/recetas"
            className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-4 rounded-2xl bg-white/5 border border-white/10 text-white font-black text-xs md:text-sm uppercase tracking-wider hover:bg-white/10 transition-all"
          >
            Explorar todas las recetas <ArrowRight className="w-4 h-4" />
          </Link>
        </div>
      </div>
    </section>
  );
}
