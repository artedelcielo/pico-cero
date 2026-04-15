"use client";

import { useState, Suspense, useEffect } from "react";
import { useSearchParams, useRouter, usePathname } from "next/navigation";
import { ChefHat, Clock, ArrowRight, X } from "lucide-react";
import Image from "next/image";
import Link from "next/link";
import { CATEGORIES, ALL_RECIPES } from "@/data/recipes";
import SmartSearch from "@/components/SmartSearch";

function RecipesContent() {
  const router = useRouter();
  const pathname = usePathname();
  const searchParams = useSearchParams();
  
  // Persistir la búsqueda en la URL para que al volver atrás se mantenga la posición
  const initialQuery = searchParams.get("q") || "";
  const [searchQuery, setSearchQuery] = useState(initialQuery);
  const activeCategory = searchParams.get("cat");

  // Sincronizar el estado local con la URL de forma suave
  useEffect(() => {
    const params = new URLSearchParams(searchParams.toString());
    if (searchQuery) {
      params.set("q", searchQuery);
    } else {
      params.delete("q");
    }
    // Usamos replace para no llenar el historial de navegación con cada letra escrita
    const query = params.toString();
    const url = `${pathname}${query ? `?${query}` : ""}`;
    window.history.replaceState({ ...window.history.state, as: url, url }, "", url);
  }, [searchQuery, pathname, searchParams]);
  
  const filteredRecipes = ALL_RECIPES.filter(r => {
    const matchesCategory = !activeCategory || r.category === activeCategory;
    const matchesSearch = !searchQuery || 
      r.title.toLowerCase().includes(searchQuery.toLowerCase());
    
    return matchesCategory && matchesSearch;
  });

  const categoryName = CATEGORIES.find(c => c.id === activeCategory)?.name;

  return (
    <div className="min-h-screen bg-background pb-32">
      {/* Search & Filter Header */}
      <section className="relative py-24 md:py-32 overflow-hidden">
        <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full bg-[radial-gradient(circle_at_50%_0%,rgba(16,185,129,0.1),transparent)] pointer-events-none" />
        
        <div className="max-w-7xl mx-auto px-4 relative z-10 text-center">
          <h1 className="text-6xl md:text-8xl font-outfit font-black italic uppercase tracking-tighter mb-8 italic">
            Nuestra <span className="text-primary italic">Biblioteca de Sabor</span>
          </h1>
          
          {activeCategory && (
            <div className="reveal-animation inline-flex items-center gap-4 px-8 py-4 rounded-3xl bg-primary/10 text-primary mb-12 animate-reveal shadow-none">
              <span className="font-black uppercase tracking-widest text-xs">Viendo: {categoryName}</span>
              <Link href="/recetas" className="w-8 h-8 rounded-full bg-primary/20 flex items-center justify-center hover:bg-primary hover:text-background transition-all">
                <X className="w-4 h-4" />
              </Link>
            </div>
          )}

          {!activeCategory && (
            <p className="text-slate-400 text-xl max-w-2xl mx-auto font-medium mb-12">
              Cientos de recetas verificadas para que nunca vuelvas a preguntar "¿qué puedo comer hoy?".
            </p>
          )}

          <div className="max-w-xl mx-auto mb-16">
            <SmartSearch onSearch={setSearchQuery} initialValue={initialQuery} />
          </div>
          
          <div className="flex xl:justify-center overflow-x-auto pb-4 -mx-4 px-4 sm:mx-0 sm:px-0 scrollbar-hide gap-4 no-scrollbar">
            <div className="flex flex-nowrap md:flex-wrap md:justify-center gap-4">
              <Link 
                href="/recetas" 
                className={`px-6 py-3 rounded-2xl transition-all text-xs font-black uppercase tracking-widest flex items-center gap-3 shrink-0 whitespace-nowrap ${!activeCategory ? 'bg-primary text-background' : 'glass-card text-slate-400 opacity-60 hover:opacity-100'}`}
              >
                Todos
              </Link>
              {CATEGORIES.map(cat => (
                <Link 
                  key={cat.id} 
                  href={`/recetas?cat=${cat.id}`}
                  className={`px-6 py-3 rounded-2xl transition-all text-xs font-black uppercase tracking-widest flex items-center gap-3 shrink-0 whitespace-nowrap ${activeCategory === cat.id ? 'bg-primary text-background' : 'glass-card text-slate-400 opacity-60 hover:opacity-100'}`}
                >
                  <cat.icon className={`w-4 h-4 ${activeCategory === cat.id ? 'text-background' : cat.color}`} /> {cat.name}
                </Link>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* Recipes Grid */}
      <section className="max-w-7xl mx-auto px-2 md:px-4 py-12 md:py-20">
        <div className="grid grid-cols-2 lg:grid-cols-3 gap-3 md:gap-10">
          {filteredRecipes.map((recipe, idx) => (
            <Link 
                href={`/recetas/${recipe.slug}`} 
                key={idx} 
                className="group glass-card rounded-2xl md:rounded-[3rem] overflow-hidden flex flex-col hover:-translate-y-2 transition-all duration-500 shadow-xl md:shadow-2xl"
            >
                <div className="aspect-video relative overflow-hidden">
                    <Image src={recipe.image} alt={recipe.title} width={600} height={400} className="object-cover w-full h-full group-hover:scale-110 transition-transform duration-700" />
                    <div className="absolute top-2 right-2 md:top-4 md:right-4 bg-slate-950/80 backdrop-blur-md px-2 md:px-3 py-0.5 md:py-1 rounded-full text-[8px] md:text-[10px] font-black uppercase tracking-tighter text-primary">
                        {recipe.time}
                    </div>
                </div>
                <div className="p-3 md:p-8">
                    <div className="flex items-center gap-1.5 md:gap-2 text-[8px] md:text-[10px] font-black uppercase tracking-widest text-slate-500 mb-2 md:mb-4">
                        <ChefHat className="w-3 md:w-3.5 h-3 md:h-3.5" /> {recipe.difficulty}
                    </div>
                    <h3 className="text-sm md:text-3xl font-outfit font-black italic uppercase leading-none mb-4 md:mb-6 group-hover:text-primary transition-colors line-clamp-2">
                        {recipe.title}
                    </h3>
                    <div className="flex items-center gap-2 md:gap-3 text-primary text-[8px] md:text-xs font-black uppercase tracking-widest">
                        <span className="hidden xs:inline">Ver receta completa</span> <span className="xs:hidden">Ver más</span> <ArrowRight className="w-3 md:w-4 h-3 md:h-4" />
                    </div>
                </div>
            </Link>
          ))}
        </div>
      </section>
    </div>
  );
}

export default function RecipesPage() {
  return (
    <Suspense fallback={<div className="min-h-screen bg-background flex items-center justify-center text-primary uppercase font-black tracking-widest animate-pulse">Cargando Recetas...</div>}>
      <RecipesContent />
    </Suspense>
  );
}


