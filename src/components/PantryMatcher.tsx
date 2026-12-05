'use client';

import React, { useMemo, useState } from 'react';
import { Search, Clock, ArrowRight, Sparkles } from 'lucide-react';
import kitData from '@/data/kit_v2_recipes.json';

interface KitRecipe {
  num: number;
  id: string;
  title: string;
  category: string;
  prepTime: string;
  portions: string;
  desc: string;
  curveNote: string;
  ingredients: string[];
}

const ALL_RECIPES: KitRecipe[] = kitData.recipes as KitRecipe[];

const QUICK_CRAVINGS = [
  { label: 'Pan o waffles', query: 'pan' },
  { label: 'Tacos y chilaquiles', query: 'tacos' },
  { label: 'Postre de chocolate', query: 'chocolate' },
  { label: 'Cheesecake / fresco', query: 'cheesecake' },
  { label: 'Café o bebida fría', query: 'frappe' },
  { label: 'Listo en 5 min', query: '5 min' },
];

function getStudioImageForRecipe(r: KitRecipe): string {
  const t = r.title.toLowerCase();
  if (t.includes('chilaquil')) return '/images/v2/chilaquiles-verdes.jpg';
  if (t.includes('taco') || t.includes('pastor') || t.includes('enchilada')) return '/images/v2/tacos-pastor.jpg';
  if (t.includes('pizza')) return '/images/v2/pizza-sarten.jpg';
  if (t.includes('pancake') || t.includes('waffle') || t.includes('hotcake')) return '/images/v2/pancakes-almendra.jpg';
  if (t.includes('cheesecake') || t.includes('flan') || t.includes('pay')) return '/images/v2/cheesecake-vasco.jpg';
  if (t.includes('brownie') || t.includes('mousse') || t.includes('galleta') || t.includes('trufa')) return '/images/v2/brownie-fudge.jpg';
  if (r.category.includes('Bebidas') || t.includes('frappe') || t.includes('chai') || t.includes('matcha')) return '/images/v2/frappe-moka.jpg';
  return '/images/v2/pan-ajo-skillet.jpg';
}

export default function PantryMatcher() {
  const [query, setQuery] = useState('pan');

  const matches = useMemo(() => {
    const q = query.trim().toLowerCase();
    const list = !q
      ? ALL_RECIPES.slice(0, 3)
      : ALL_RECIPES.filter((r) => {
          const hay = `${r.title} ${r.category} ${r.prepTime} ${r.desc} ${r.ingredients.join(' ')}`.toLowerCase();
          return hay.includes(q);
        });
    return list.slice(0, 3);
  }, [query]);

  return (
    <section className="max-w-6xl mx-auto px-4 md:px-6 my-16 md:my-24">
      <div className="rounded-[2rem] bg-[#0F291E] text-[#FAF7F2] p-7 md:p-12 shadow-xl space-y-8">
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-6">
          <div className="space-y-2 max-w-xl">
            <span className="text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C] flex items-center gap-1.5">
              <Sparkles className="w-3.5 h-3.5" /> Explorador del Método
            </span>
            <h2 className="font-editorial text-2xl md:text-4xl font-bold leading-tight">
              ¿De qué tienes antojo hoy? Mira cómo lo resolvemos dentro
            </h2>
          </div>

          <div className="relative w-full md:w-80">
            <Search className="w-4 h-4 text-[#78716C] absolute left-4 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Busca: pan, tacos, chocolate, café..."
              className="w-full pl-11 pr-4 py-3.5 rounded-full bg-white text-[#1C1917] placeholder:text-[#78716C] text-sm font-medium focus:outline-none focus:ring-2 focus:ring-[#C89B3C]"
            />
          </div>
        </div>

        <div className="flex flex-wrap gap-2">
          {QUICK_CRAVINGS.map((chip) => {
            const active = query.toLowerCase() === chip.query;
            return (
              <button
                key={chip.label}
                type="button"
                onClick={() => setQuery(chip.query)}
                className={`px-4 py-2 rounded-full text-xs font-bold transition-all ${
                  active
                    ? 'bg-[#C89B3C] text-[#1C1917]'
                    : 'bg-white/10 hover:bg-white/20 text-[#FAF7F2]'
                }`}
              >
                {chip.label}
              </button>
            );
          })}
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
          {matches.map((r) => (
            <div
              key={r.id}
              className="rounded-2xl bg-[#FAF7F2] text-[#1C1917] overflow-hidden flex flex-col border border-[#E6DFD3]"
            >
              <div className="aspect-[4/3] w-full overflow-hidden relative bg-[#E6DFD3]">
                <img
                  src={getStudioImageForRecipe(r)}
                  alt={r.title}
                  className="w-full h-full object-cover"
                />
                <span className="absolute top-3 left-3 px-2.5 py-1 rounded-full bg-[#0F291E]/90 text-white text-[10px] font-bold flex items-center gap-1">
                  <Clock className="w-3 h-3 text-[#C89B3C]" /> {r.prepTime}
                </span>
              </div>
              <div className="p-5 flex-1 flex flex-col justify-between space-y-3">
                <div>
                  <span className="text-[10px] font-extrabold uppercase tracking-wider text-[#0F291E]/70">
                    {r.category}
                  </span>
                  <h3 className="font-editorial text-lg font-bold text-[#0F291E] mt-1 leading-snug">
                    {r.title}
                  </h3>
                  <p className="text-xs text-[#57534E] mt-2 line-clamp-2">{r.desc}</p>
                </div>
                <div className="pt-3 border-t border-[#E6DFD3] flex items-center justify-between text-[11px] font-bold text-[#0F291E]">
                  <span>Incluido en el Kit PicoCero™</span>
                  <a href="#comprar" className="inline-flex items-center gap-1 text-[#9A7222] hover:underline">
                    Desbloquear <ArrowRight className="w-3 h-3" />
                  </a>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
