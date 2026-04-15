'use client';

import React from 'react';
import Link from 'next/link';
import Image from 'next/image';
import { ChefHat, ArrowRight, Sparkles } from 'lucide-react';
import { ALL_RECIPES } from '@/data/recipes';

interface RelatedRecipesProps {
  slugs: string[];
  title?: string;
  subtitle?: string;
}

export default function RecommendedRecipes({ 
  slugs, 
  title = "Arsenal en la Cocina", 
  subtitle = "Recetas seleccionadas para potenciar tu protocolo actual." 
}: RelatedRecipesProps) {
  // Filtrar las recetas basadas en los slugs proporcionados
  const recommended = ALL_RECIPES.filter(r => slugs.includes(r.slug));

  if (recommended.length === 0) return null;

  return (
    <section className="my-24">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-12">
        <div>
          <h3 className="text-4xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white mb-4">
            {title}
          </h3>
          <p className="text-slate-400 text-lg font-medium italic border-l-4 border-primary pl-6">
            {subtitle}
          </p>
        </div>
        <Link 
          href="/recetas" 
          className="group flex items-center gap-3 text-primary text-xs font-black uppercase tracking-[0.2em] hover:text-white transition-colors"
        >
          Explorar catálogo completo <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {recommended.map((recipe, idx) => (
          <Link 
            key={idx}
            href={`/recetas/${recipe.slug}`}
            className="group relative glass-card rounded-[2.5rem] overflow-hidden flex flex-col hover:-translate-y-2 transition-all duration-500"
          >
            <div className="aspect-[4/3] relative overflow-hidden">
              <Image 
                src={recipe.image} 
                alt={recipe.title} 
                fill 
                className="object-cover group-hover:scale-110 transition-transform duration-700 text-transparent" 
              />
              <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-transparent to-transparent opacity-60" />
              
              <div className="absolute top-4 right-4">
                <div className="bg-primary/20 backdrop-blur-md border border-primary/20 p-2 rounded-full">
                  <Sparkles className="w-4 h-4 text-primary fill-primary" />
                </div>
              </div>
            </div>

            <div className="p-8">
              <div className="flex items-center gap-2 text-[10px] font-black uppercase tracking-widest text-slate-500 mb-4">
                <ChefHat className="w-4 h-4" /> {recipe.difficulty} • {recipe.time}
              </div>
              <h4 className="text-2xl font-outfit font-black italic uppercase leading-tight text-white group-hover:text-primary transition-colors line-clamp-2 mb-6">
                {recipe.title}
              </h4>
              <div className="flex items-center gap-2 text-primary text-[10px] font-black uppercase tracking-tighter">
                Ver Protocolo <ArrowRight className="w-3 h-3" />
              </div>
            </div>
          </Link>
        ))}
      </div>
    </section>
  );
}

