"use client";

import { useState, useEffect } from "react";
import { Search, X } from "lucide-react";
import Link from "next/link";
import { ALL_RECIPES } from "@/data/recipes";

interface SmartSearchProps {
  onSearch?: (query: string) => void;
  className?: string;
  initialValue?: string;
}

export default function SmartSearch({ onSearch, className = "", initialValue = "" }: SmartSearchProps) {
  const [query, setQuery] = useState(initialValue);

  // Sincronizar query local si el valor inicial cambia (ej: al limpiar filtros)
  useEffect(() => {
    setQuery(initialValue);
  }, [initialValue]);

  useEffect(() => {
    if (onSearch) {
      onSearch(query);
    }
  }, [query, onSearch]);

  const filtered = ALL_RECIPES.filter(recipe => {
    const q = query.toLowerCase();
    return recipe.title.toLowerCase().includes(q) || 
           (recipe.ingredients && recipe.ingredients.some(ing => ing.toLowerCase().includes(q)));
  });

  return (
    <div className={`w-full max-w-2xl mx-auto flex flex-col gap-4 relative ${className}`}>
      <div className="glass-card p-3 md:p-2 rounded-full flex items-center gap-3 shadow-3xl shadow-primary/5 border-white/5 bg-slate-900/60 group focus-within:border-primary/30 transition-all">
        <div className="flex-1 flex items-center gap-4 px-4 md:px-6 w-full">
          <Search className="w-5 h-5 text-slate-500 group-focus-within:text-primary transition-colors" />
          <input 
            type="text" 
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="¿Qué receta buscas hoy?" 
            className="bg-transparent border-none outline-none w-full h-12 text-slate-100 font-bold text-lg placeholder:text-slate-600"
          />
          {query.length > 0 && (
            <button onClick={() => setQuery("")} className="text-slate-500 hover:text-white transition-colors">
              <X className="w-4 h-4" />
            </button>
          )}
        </div>
      </div>

      {/* Solo mostrar resultados flotantes si NO estamos en modo onSearch (Home Page) */}
      {!onSearch && query.length > 0 && (
        <div className="absolute top-full left-0 right-0 mt-6 z-[100] glass-card p-6 rounded-[2.5rem] shadow-3xl animate-reveal border-white/10 bg-slate-900/95 overflow-hidden">
          <div className="absolute top-0 right-0 w-32 h-32 bg-primary/5 rounded-full blur-3xl pointer-events-none" />
          <h4 className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500 mb-6 px-4">Lo que encontramos para ti</h4>
          <div className="flex flex-col gap-3">
            {filtered.length > 0 ? filtered.slice(0, 5).map(art => (
              <Link 
                key={art.slug} 
                href={`/recetas/${art.slug}`}
                className="flex items-center justify-between p-6 rounded-[1.5rem] bg-white/2 hover:bg-primary/10 border border-transparent hover:border-primary/20 transition-all group"
              >
                <div>
                  <h5 className="font-outfit font-black text-xl text-white group-hover:text-[#10b981] transition-colors italic uppercase tracking-tight">{art.title}</h5>
                  <span className="text-[10px] font-black uppercase tracking-widest text-[#d4af37] group-hover:text-primary transition-colors">{art.category}</span>
                </div>
                <div className="w-10 h-10 rounded-full bg-black/40 flex items-center justify-center group-hover:bg-[#10b981] transition-colors">
                  <Search className="w-4 h-4 text-[#10b981] group-hover:text-[#12141a]" />
                </div>
              </Link>
            )) : <p className="text-sm font-bold text-slate-500 p-6 text-center italic">No encontramos esa receta...</p>}
          </div>
        </div>
      )}
    </div>
  );
}


