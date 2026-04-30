'use client';

import React, { useState, useEffect } from 'react';
import { Clock, Users, ChefHat, Sparkles, Star, ChevronLeft, ArrowRight, ShieldCheck, Activity, HeartPulse, Zap } from 'lucide-react';
import Image from 'next/image';
import Link from 'next/link';
import { motion, AnimatePresence } from 'framer-motion';
import Script from 'next/script';
import SmartBookCTA from './SmartBookCTA';
import CheckoutLink from './CheckoutLink';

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
  children
}: RecipeLayoutProps) {
  const [showSticky, setShowSticky] = useState(false);
  const finalSteps = steps || instructions || [];

  useEffect(() => {
    const handleScroll = () => {
      // Mostrar el CTA flotante después de que el usuario haya pasado el hero (60vh)
      setShowSticky(window.scrollY > 400);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);
  const recipeUrl = `https://picocero.lat/recetas/${category}/${title.toLowerCase().replace(/ /g, '-')}`;
  
  const jsonLd = {
    "@context": "https://schema.org/",
    "@graph": [
      {
        "@type": "Recipe",
        "name": title,
        "image": [`https://picocero.lat${image}`],
        "description": description,
        "keywords": `diabetes, keto, saludable, receta, ${category}, picocero`,
        "author": {
          "@type": "Organization",
          "name": "PicoCero™"
        },
        "prepTime": "PT15M", 
        "cookTime": "PT20M",
        "totalTime": (time && time.includes('min')) ? `PT${time.replace(/[^0-9]/g, '')}M` : "PT35M",
        "recipeYield": servings,
        "recipeCategory": category,
        "recipeCuisine": "Saludable / Fit",
        "nutrition": {
          "@type": "NutritionInformation",
          "calories": (category && category.includes('postres')) ? "180 kcal" : "320 kcal"
        },
        "recipeIngredient": ingredients,
        "recipeInstructions": finalSteps.map((step, index) => ({
          "@type": "HowToStep",
          "name": `Paso ${index + 1}`,
          "text": step,
          "url": `${recipeUrl}#step${index + 1}`
        }))
      },
      {
        "@type": "BreadcrumbList",
        "itemListElement": [
          {
            "@type": "ListItem",
            "position": 1,
            "name": "Inicio",
            "item": "https://picocero.lat"
          },
          {
            "@type": "ListItem",
            "position": 2,
            "name": "Recetas",
            "item": "https://picocero.lat/recetas"
          },
          {
            "@type": "ListItem",
            "position": 3,
            "name": category,
            "item": `https://picocero.lat/recetas?cat=${category}`
          },
          {
            "@type": "ListItem",
            "position": 4,
            "name": title,
            "item": recipeUrl
          }
        ]
      }
    ]
  };

  return (
    <article className="min-h-screen bg-background pb-24">
      <Script
        id="recipe-jsonld"
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />
      {/* Hero Recipe Header */}
      <section className="relative h-[60vh] md:h-[70vh] w-full overflow-hidden">
        <Image 
          src={image} 
          alt={`Receta saludable de ${title} para personas con diabetes - PicoCero™`}
          fill
          className="object-cover scale-105 hover:scale-100 transition-transform duration-[3s] ease-out text-transparent"
          priority
        />
        <div className="absolute inset-0 bg-gradient-to-t from-background via-background/40 to-transparent" />
        
        <div className="absolute bottom-0 left-0 w-full p-4 md:p-12">
          <div className="max-w-4xl mx-auto">
            <button 
              onClick={() => window.history.back()}
              className="inline-flex items-center gap-3 group/back mb-10 px-6 py-3 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xl text-white/40 hover:text-primary hover:bg-white/10 hover:border-primary/30 transition-all duration-500 shadow-xl"
            >
              <div className="p-2 rounded-lg bg-white/5 group-hover/back:bg-primary/20 group-hover/back:text-primary transition-colors">
                <ChevronLeft className="w-5 h-5" />
              </div>
              <div className="flex flex-col items-start leading-none uppercase tracking-[0.2em] text-[10px] font-black">
                <span className="opacity-50 text-[8px] mb-1">Navegación</span>
                EXPLORAR RECETARIOS
              </div>
            </button>

            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/20 border border-primary/20 text-primary text-[10px] font-black uppercase tracking-widest mb-6 backdrop-blur-md">
              <Sparkles className="w-3 h-3 fill-primary" /> {category}
            </div>
            <h1 className="text-4xl md:text-7xl font-outfit font-black tracking-tighter mb-6 uppercase leading-[1] text-white drop-shadow-2xl">
              {title}
            </h1>
            <p className="text-slate-300 text-xl md:text-2xl leading-relaxed max-w-2xl font-medium">
              {description}
            </p>
          </div>
        </div>
      </section>

      {/* Recipe Body */}
      <div className="max-w-7xl mx-auto px-4 mt-12 grid grid-cols-1 lg:grid-cols-12 gap-16">
        
        {/* Left: Ingredients & Info */}
        <aside className="lg:col-span-4 space-y-12">
          {/* Stats Card - ELITE 4-COLUMN VERSION */}
          <div className="glass-card p-6 md:p-8 rounded-[2.5rem] bg-white/2 border-white/5 grid grid-cols-2 md:grid-cols-4 gap-4 md:gap-0 items-center">
            <div className="text-center px-2">
              <Clock className="w-5 h-5 text-primary mx-auto mb-2" />
              <span className="block text-[8px] font-black text-slate-500 uppercase tracking-widest leading-none mb-1">Tiempo</span>
              <span className="text-white font-bold text-sm">{time}</span>
            </div>
            <div className="hidden md:block w-px h-10 bg-white/10" />
            <div className="text-center px-2">
              <Users className="w-5 h-5 text-primary mx-auto mb-2" />
              <span className="block text-[8px] font-black text-slate-500 uppercase tracking-widest leading-none mb-1">Porciones</span>
              <span className="text-white font-bold text-sm">{servings}</span>
            </div>
            <div className="hidden md:block w-px h-10 bg-white/10" />
            <div className="text-center px-2">
              <ChefHat className="w-5 h-5 text-primary mx-auto mb-2" />
              <span className="block text-[8px] font-black text-slate-500 uppercase tracking-widest leading-none mb-1">Dificultad</span>
              <span className="text-white font-bold text-sm">{difficulty}</span>
            </div>
            <div className="hidden md:block w-px h-10 bg-white/10" />
            <div className="text-center px-2 relative group">
              <Activity className="w-5 h-5 text-emerald-400 mx-auto mb-2 animate-pulse" />
              <span className="block text-[8px] font-black text-slate-500 uppercase tracking-widest leading-none mb-1">Glico-Sim</span>
              <div className="flex items-center justify-center gap-1">
                <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 shadow-[0_0_10px_#10b981]" />
                <span className="text-emerald-400 font-black italic text-sm">ESTABLE</span>
              </div>
              
              {/* Tooltip Secreta */}
              <div className="absolute -top-12 left-1/2 -translate-x-1/2 bg-slate-900 border border-white/10 px-3 py-1 rounded-lg text-[8px] font-bold text-white opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap pointer-events-none z-50">
                Impacto metabólico reducido al mínimo
              </div>
            </div>
          </div>

          {/* Medical Authority Ribbon */}
          <div className="glass-card p-8 rounded-[2.5rem] border-primary/20 bg-primary/5 space-y-6 relative overflow-hidden">
            <div className="absolute top-0 right-0 w-32 h-32 bg-primary/10 rounded-full blur-3xl" />
            <h4 className="text-white font-black text-[10px] uppercase tracking-[0.3em] flex items-center gap-2 mb-4">
              <ShieldCheck className="w-4 h-4 text-primary" /> Análisis de Autoridad
            </h4>
            
            <div className="space-y-4">
              <div className="flex items-center justify-between group">
                <div className="flex items-center gap-3">
                  <Activity className="w-4 h-4 text-primary" />
                  <span className="text-xs font-black uppercase tracking-widest text-slate-400 group-hover:text-white transition-colors">Impacto Glucémico</span>
                </div>
                <span className="text-[10px] font-black uppercase tracking-widest px-3 py-1 rounded-full bg-primary/20 text-primary border border-primary/30">Muy Bajo</span>
              </div>
              
              <div className="flex items-center justify-between group">
                <div className="flex items-center gap-3">
                  <HeartPulse className="w-4 h-4 text-primary" />
                  <span className="text-xs font-black uppercase tracking-widest text-slate-400 group-hover:text-white transition-colors">Protocolo Validado</span>
                </div>
                <span className="text-[10px] font-black uppercase tracking-widest px-3 py-1 rounded-full bg-[#d4af37]/20 text-[#d4af37] border border-[#d4af37]/30">Verificado</span>
              </div>
            </div>
            
            <p className="text-[9px] font-bold text-slate-500 italic leading-relaxed pt-2 border-t border-white/5">
              * Datos basados en el estándar de oro de la nutrición para control de picos.
            </p>
          </div>

          <div>
            <h3 className="text-2xl font-outfit font-black italic uppercase tracking-tight mb-8 text-primary">Arsenal de <span className="text-white">Salud</span></h3>
            <ul className="space-y-4">
              {ingredients.map((ing, i) => (
                <li key={i} className="flex items-start gap-4 p-4 rounded-2xl bg-white/5 border border-white/5 hover:bg-white/10 transition-colors group">
                  <div className="w-6 h-6 rounded-full border-2 border-primary/30 group-hover:border-primary transition-colors flex-shrink-0 mt-0.5" />
                  <span className="text-slate-300 font-medium">{ing}</span>
                </li>
              ))}
            </ul>
          </div>

          {/* Gancho de Venta Hotmart (Elite) */}
          <div className="glass-card p-8 rounded-[2.5rem] bg-gradient-to-br from-[#d4af37]/20 to-slate-900 border border-[#d4af37]/30 relative overflow-hidden group shadow-[0_20px_40px_rgba(212,175,55,0.1)]">
            <Sparkles className="absolute -top-6 -right-6 w-32 h-32 text-[#d4af37]/10 group-hover:rotate-12 transition-all duration-700" />
            <h4 className="text-[#d4af37] font-black text-[10px] uppercase tracking-[0.4em] mb-4 flex items-center gap-2">
              <Star className="w-4 h-4 fill-[#d4af37]" /> Recomendación del Chef
            </h4>
            <p className="text-white font-black text-lg leading-tight mb-4 italic uppercase tracking-tighter">
              ¿Quieres dominar <br /> el control total?
            </p>
            <p className="text-slate-400 text-xs font-medium mb-6 leading-relaxed">
              He preparado un <span className="text-white">Recetario Maestro con 200+ platos</span> diseñados para que tu azúcar no suba ni un miligramo.
            </p>
            <CheckoutLink className="w-full bg-[#d4af37] text-background py-4 rounded-2xl font-black text-[10px] uppercase tracking-widest flex items-center justify-center gap-2 hover:scale-[1.05] transition-all shadow-xl">
              VER EL RECETARIO <ArrowRight className="w-4 h-4" />
            </CheckoutLink>
          </div>

          {proTip && (
            <div className="bg-amber-500/10 border border-amber-500/20 p-8 rounded-[2.5rem] relative overflow-hidden group">
              <Sparkles className="absolute -top-4 -right-4 w-24 h-24 text-amber-500/10 group-hover:scale-110 transition-transform" />
              <h4 className="text-amber-500 font-black text-xs uppercase tracking-widest mb-4 flex items-center gap-2">
                <Sparkles className="w-4 h-4 fill-amber-500" /> Ciencia de la Longevidad
              </h4>
              <p className="text-amber-100/80 leading-relaxed font-medium italic">
                "{proTip}"
              </p>
            </div>
          )}
        </aside>

        {/* Right: Preparation */}
        <main className="lg:col-span-8 space-y-16">
          <div>
            <h3 className="text-4xl md:text-6xl font-outfit font-black italic uppercase tracking-tight mb-12 leading-[1.1]">
              Tu Plan de Acción <br className="md:hidden" />
              <span className="text-primary tracking-normal">de Precisión</span>
            </h3>
            <div className="space-y-16">
              {finalSteps.map((step, i) => (
                <div key={i} className="flex gap-8 group">
                  <div className="flex-shrink-0 w-16 h-16 rounded-[2rem] bg-slate-900 border border-white/5 flex items-center justify-center text-3xl font-outfit font-black italic text-primary/40 group-hover:text-primary group-hover:bg-primary/10 transition-all duration-500 shadow-2xl">
                    {i + 1}
                  </div>
                  <div className="pt-2 flex-1">
                    <p className="text-slate-200 text-xl md:text-2xl leading-relaxed font-medium group-hover:text-white transition-colors">
                      {step}
                    </p>
                  </div>
                </div>
              ))}
            </div>

            {/* Chef Secrets Section - NEW ELITE BLOCK */}
            {chefSecrets && chefSecrets.length > 0 && (
              <div className="mt-20 p-10 rounded-[3rem] bg-gradient-to-br from-primary/10 via-background to-background border border-primary/20 relative overflow-hidden group">
                <ChefHat className="absolute -bottom-6 -right-6 w-32 h-32 text-primary/5 group-hover:rotate-12 transition-transform duration-700" />
                <h4 className="text-primary font-black text-xs uppercase tracking-[0.4em] mb-8 flex items-center gap-3">
                  <ChefHat className="w-5 h-5" /> Secretos de la Alta Cocina
                </h4>
                <div className="space-y-6">
                  {chefSecrets.map((secret, i) => (
                    <div key={i} className="flex gap-4 items-start">
                      <div className="w-1.5 h-1.5 rounded-full bg-primary mt-2 shadow-[0_0_8px_#d4af37]" />
                      <p className="text-slate-300 italic font-medium leading-relaxed">
                        {secret}
                      </p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Smart Alternatives - NEW ELITE BLOCK */}
            {variations && variations.length > 0 && (
              <div className="mt-12 p-10 rounded-[3rem] bg-white/2 border border-white/5 relative overflow-hidden group">
                <Zap className="absolute -bottom-6 -right-6 w-32 h-32 text-white/5 group-hover:scale-110 transition-transform duration-700" />
                <h4 className="text-white font-black text-xs uppercase tracking-[0.4em] mb-8 flex items-center gap-3">
                  <Zap className="w-5 h-5 text-emerald-400" /> Sustituciones Inteligentes
                </h4>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  {variations.map((variant, i) => (
                    <div key={i} className="flex gap-4 items-center p-4 rounded-2xl bg-white/5 border border-white/5 hover:border-emerald-400/30 transition-all">
                      <ArrowRight className="w-4 h-4 text-emerald-400" />
                      <p className="text-slate-400 text-sm font-bold">
                        {variant}
                      </p>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Sección de Autoridad y Control Metabólico (AdSense & Health Value) */}
          <section className="mt-24 p-12 rounded-[3.5rem] bg-slate-900/50 border border-white/5 relative overflow-hidden">
            <div className="absolute top-0 right-0 w-64 h-64 bg-primary/5 blur-[100px] rounded-full" />
            
            <div className="relative z-10 grid grid-cols-1 md:grid-cols-2 gap-12">
              <div className="space-y-6">
                <h4 className="text-white font-black text-xs uppercase tracking-[0.4em] flex items-center gap-3">
                  <ShieldCheck className="w-5 h-5 text-emerald-400" /> Protocolo de Control
                </h4>
                <p className="text-slate-400 text-sm leading-relaxed">
                  Esta receta de <span className="text-white font-bold">{title}</span> ha sido diseñada siguiendo el <strong>Protocolo PicoCero™</strong> de bajo impacto glucémico. Al priorizar ingredientes naturales y técnicas de cocción que preservan la integridad de los nutrientes, ayudamos a tu cuerpo a mantener niveles de azúcar estables sin sacrificar el sabor gourmet que mereces.
                </p>
                <div className="flex items-center gap-4 p-4 rounded-2xl bg-white/5">
                  <Activity className="w-8 h-8 text-primary" />
                  <div className="text-[10px] font-medium text-slate-500 italic">
                    Recuerda que cada organismo es único. Monitorea siempre tus niveles post-prandiales.
                  </div>
                </div>
              </div>

              <div className="space-y-6">
                <h4 className="text-white font-black text-xs uppercase tracking-[0.4em] flex items-center gap-3">
                  <Star className="w-5 h-5 text-amber-500" /> Compromiso de Calidad
                </h4>
                <p className="text-slate-400 text-sm leading-relaxed">
                  En <span className="text-white font-bold">PicoCero™</span>, nuestra misión es democratizar la salud metabólica. Cada plato es un paso hacia un estilo de vida donde la comida es medicina y el placer es una constante. Utilizamos sustituciones inteligentes validadas por la ciencia para reducir la carga de carbohidratos refinados.
                </p>
                <div className="flex items-center gap-3 text-xs font-black uppercase tracking-widest text-primary italic">
                  <span>Sabor sin picos, vida sin límites</span>
                </div>
              </div>
            </div>
          </section>

          {/* Call to Action Final (Elite Edition) */}
          <SmartBookCTA />

          {children}
        </main>
      </div>
      {/* Floating CTA Móvil - Elite Conversión */}
      <AnimatePresence>
        {showSticky && (
          <motion.div 
            initial={{ y: 100, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            exit={{ y: 100, opacity: 0 }}
            className="fixed bottom-6 left-0 w-full px-4 z-[60] lg:hidden pointer-events-none"
          >
            <CheckoutLink className="w-full pointer-events-auto bg-[#d4af37] text-background p-5 rounded-2xl flex items-center justify-between gap-4 font-black italic uppercase shadow-[0_20px_40px_rgba(212,175,55,0.4)] border-2 border-white/20 overflow-hidden active:scale-95 transition-all">
              <div className="flex flex-col items-start leading-none">
                <span className="text-[8px] opacity-70 mb-1">ACCESO INMEDIATO</span>
                <span className="text-sm">RECLAMAR 200 RECETAS</span>
              </div>
              <div className="flex items-center gap-2 bg-background/10 py-2 px-4 rounded-xl">
                <span className="text-xs">$16.99</span>
                <ArrowRight className="w-4 h-4" />
              </div>
              <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent -translate-x-full animate-shine" />
            </CheckoutLink>
          </motion.div>
        )}
      </AnimatePresence>
    </article>
  );
}

