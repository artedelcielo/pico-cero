'use client';

import React, { useMemo, useState } from 'react';
import { ChefHat, Clock, Sparkles, Search, Lock, ArrowRight } from 'lucide-react';
import kitData from '@/data/kit_v2_recipes.json';
import { trackEvent } from '@/config/offer';

interface KitRecipe {
  num: number;
  id: string;
  title: string;
  category: string;
  prepTime: string;
  portions: string;
  image: string;
  desc: string;
  curveNote: string;
  ingredients: string[];
}

const CATEGORIES = [
  { id: 'all', label: 'Todos los antojos', tip: 'Elige una categoría o escribe un ingrediente que tengas ahorita en casa (huevo, pollo, aguacate, chocolate, queso).' },
  { id: 'Desayunos & Panes 5 Min', label: 'Desayunos & Panes 5 Min', tip: 'Panes de almendra, waffles, chilaquiles sin fritura y huevos rápidos que te dan saciedad toda la mañana.' },
  { id: 'Comidas Rápidas & Airfryer', label: 'Comidas & Airfryer', tip: 'Alitas, tacos dorados, pastas de calabacita y salmón listos en menos de 18 minutos.' },
  { id: 'Postres Reales Sin Azúcar', label: 'Postres Sin Culpa', tip: 'Cheesecake frío, mousse en 5 min, flan y brownies sin azúcar refinada ni harina blanca.' },
  { id: 'Bebidas & Snacks Nocturnos', label: 'Aguas & Snacks', tip: 'Agua de jamaica con canela, matcha latte y botanas crujientes para la noche.' },
];

export default function PantryMatcher() {
  const [selectedCat, setSelectedCat] = useState<string>('all');
  const [query, setQuery] = useState<string>('');

  const recipes = kitData.recipes as KitRecipe[];
  const activeMeta = CATEGORIES.find((c) => c.id === selectedCat) || CATEGORIES[0];

  const matches = useMemo(() => {
    const q = query.trim().toLowerCase();
    return recipes
      .filter((r) => {
        const catOk = selectedCat === 'all' || r.category === selectedCat;
        if (!catOk) return false;
        if (!q) return true;
        const haystack = `${r.title} ${r.desc} ${r.ingredients.join(' ')}`.toLowerCase();
        return q.split(/\s+/).every((word) => haystack.includes(word));
      })
      .slice(0, 6);
  }, [recipes, selectedCat, query]);

  return (
    <section id="herramienta-cocina" className="max-w-7xl mx-auto px-4 w-full">
      <div className="rounded-[2.25rem] bg-slate-900/80 border border-white/10 p-6 md:p-12 shadow-2xl relative overflow-hidden">
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-8">
          <div>
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/15 border border-primary/30 text-primary text-[10px] font-black uppercase tracking-[0.22em] mb-4">
              <ChefHat className="w-3.5 h-3.5" /> Vista Previa Interactiva • Bono #3 del Kit
            </div>
            <h2 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white leading-[1.05]">
              ¿Qué tienes ahorita en tu{' '}
              <span className="text-primary">cocina?</span>
            </h2>
            <p className="text-slate-300 text-sm md:text-base mt-3 max-w-2xl">
              Prueba cómo funciona el buscador incluido en el Kit: escribe un ingrediente (ej. <em>pollo, queso, aguacate, jamaica, cacao</em>) y mira qué puedes cocinar hoy sin disparar tu glucosa.
            </p>
          </div>

          <div className="w-full md:w-80">
            <label htmlFor="pantry-search" className="sr-only">Buscar ingrediente</label>
            <div className="relative">
              <Search className="w-4 h-4 text-slate-400 absolute left-4 top-1/2 -translate-y-1/2" />
              <input
                id="pantry-search"
                type="text"
                value={query}
                onChange={(e) => {
                  setQuery(e.target.value);
                  trackEvent('pantry_search_v2', { query: e.target.value });
                }}
                placeholder="Ej. huevo, almendra, pollo, cacao..."
                className="w-full pl-11 pr-4 py-3.5 rounded-2xl bg-slate-950/90 border border-white/15 text-sm text-white placeholder:text-slate-500 focus:outline-none focus:border-primary"
              />
            </div>
          </div>
        </div>

        <div className="flex flex-wrap gap-2.5 mb-6">
          {CATEGORIES.map((f) => {
            const active = f.id === selectedCat;
            return (
              <button
                key={f.id}
                type="button"
                onClick={() => {
                  setSelectedCat(f.id);
                  trackEvent('pantry_filter_v2', { filter: f.id });
                }}
                className={`px-4 py-2.5 rounded-full text-xs font-black uppercase tracking-wider transition-all border ${
                  active
                    ? 'bg-primary text-background border-primary shadow-lg shadow-primary/25'
                    : 'bg-white/5 text-slate-300 border-white/10 hover:bg-white/10'
                }`}
              >
                {f.label}
              </button>
            );
          })}
        </div>

        <div className="flex items-start gap-3 p-4 rounded-2xl bg-emerald-950/50 border border-emerald-500/20 mb-8">
          <Sparkles className="w-5 h-5 text-primary shrink-0 mt-0.5" />
          <p className="text-xs md:text-sm text-emerald-100 leading-relaxed font-medium">
            <strong className="text-primary">Criterio nutricional:</strong> {activeMeta.tip}
          </p>
        </div>

        {matches.length === 0 ? (
          <div className="text-center py-10 px-4 rounded-2xl bg-slate-950/50 border border-white/5">
            <p className="text-slate-300 text-sm mb-3">
              No encontramos coincidencia con &ldquo;{query}&rdquo; en ese bloque. Prueba cambiando a &ldquo;Todos los antojos&rdquo; o busca <em>pollo, huevo, cacao, aguacate</em>.
            </p>
            <button
              type="button"
              onClick={() => { setSelectedCat('all'); setQuery(''); }}
              className="text-primary text-xs font-black uppercase tracking-widest underline"
            >
              Ver todos los antojos
            </button>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5 mb-8">
            {matches.map((recipe) => (
              <div
                key={recipe.id}
                className="group rounded-2xl overflow-hidden bg-slate-950/80 border border-white/10 hover:border-primary/40 transition-all flex flex-col"
              >
                <div className="aspect-video w-full relative overflow-hidden">
                  <img
                    src={recipe.image}
                    alt={recipe.title}
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                  />
                  <span className="absolute top-3 left-3 px-2.5 py-1 rounded-full bg-slate-950/85 border border-white/15 text-[10px] font-black text-amber-300 uppercase tracking-wider">
                    #{recipe.num.toString().padStart(2, '0')} · {recipe.prepTime}
                  </span>
                </div>
                <div className="p-4 flex-1 flex flex-col justify-between gap-3">
                  <div>
                    <div className="text-[10px] font-black uppercase tracking-wider text-primary mb-1">
                      {recipe.category}
                    </div>
                    <h3 className="font-outfit font-bold text-base text-white leading-snug mb-1.5">
                      {recipe.title}
                    </h3>
                    <p className="text-xs text-slate-400 leading-relaxed line-clamp-2">
                      {recipe.curveNote}
                    </p>
                  </div>
                  <div className="flex items-center justify-between pt-2.5 border-t border-white/5 text-[11px] font-bold">
                    <span className="inline-flex items-center gap-1.5 text-slate-400">
                      <Clock className="w-3.5 h-3.5 text-primary" /> {recipe.portions}
                    </span>
                    <a
                      href="/#comprar"
                      className="inline-flex items-center gap-1 text-amber-300 hover:underline"
                    >
                      <Lock className="w-3 h-3" /> Receta en el Kit
                    </a>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}

        <div className="flex flex-col sm:flex-row items-center justify-between gap-4 pt-6 border-t border-white/10">
          <p className="text-xs md:text-sm text-slate-300 font-medium">
            Las <strong>50 recetas paso a paso completas</strong> vienen dentro del Manual Digital con cantidades exactas y lista de súper.
          </p>
          <a
            href="/#comprar"
            className="inline-flex items-center gap-2 bg-[#d4af37] text-background px-6 py-3 rounded-xl font-black text-xs uppercase tracking-wider shrink-0 hover:brightness-110 transition-all"
          >
            Desbloquear las 50 Recetas <ArrowRight className="w-4 h-4" />
          </a>
        </div>
      </div>
    </section>
  );
}
