'use client';

import React from 'react';
import { Scale } from 'lucide-react';
import { motion } from 'framer-motion';

export default function Terminos() {
  return (
    <div className="min-h-screen pt-32 pb-24 px-4 bg-background">
      <div className="max-w-3xl mx-auto space-y-12">
        <header className="text-left border-b border-white/10 pb-10">
          <motion.div 
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-slate-500/10 border border-slate-500/20 text-slate-400 text-[10px] font-black uppercase tracking-[0.3em] mb-8"
          >
            <Scale className="w-3 h-3 fill-slate-400" /> Marco Normativo
          </motion.div>
          <h1 className="text-4xl md:text-6xl font-outfit font-black italic tracking-tighter uppercase text-white mb-4">
            TÉRMINOS Y <br /> <span className="diamond-gradient-text uppercase">CONDICIONES</span>
          </h1>
          <p className="text-slate-500 text-sm font-bold uppercase tracking-widest">Válidos para el Territorio Mexicano e Internacional</p>
        </header>

        <section className="prose prose-invert prose-slate max-w-none text-slate-400 font-medium leading-relaxed space-y-10">
          <div className="p-8 rounded-3xl bg-amber-500/5 border border-amber-500/20">
            <h2 className="text-amber-500 text-lg font-black uppercase italic mb-4">Aviso de Exoneración de Responsabilidad</h2>
            <p className="text-sm italic leading-relaxed">
              El contenido de PicoCero™ tiene fines puramente informativos y educativos. La información aquí presentada NO sustituye el consejo, diagnóstico o tratamiento de un médico profesional. Siempre busque el consejo de su médico u otro proveedor de salud calificado con cualquier pregunta que pueda tener sobre su condición médica.
            </p>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">1. Uso del Sitio</h2>
            <p>
              Al acceder a este sitio, usted acepta cumplir con estos términos. Las recetas y consejos son guías generales y usted es responsable de validar que los ingredientes sean aptos para su dieta personal según indicado por su médico.
            </p>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">2. Propiedad Intelectual</h2>
            <p>
              Todos los textos, fotografías y logos en PicoCero™ están protegidos por derechos de autor. Queda estrictamente prohibida su reproducción parcial o total con fines comerciales sin autorización previa por escrito.
            </p>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">3. Enlaces a Terceros</h2>
            <p>
              Este sitio contiene enlaces a sitios externos y programas de afiliados (como Hotmart). PicoCero no se hace responsable por el contenido o las políticas de privacidad de dichos sitios.
            </p>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">4. Modificaciones</h2>
            <p>
              Nos reservamos el derecho de modificar estos términos en cualquier momento. El uso continuado del sitio tras dichos cambios constituirá su aceptación de los mismos.
            </p>
          </div>
        </section>
      </div>
    </div>
  );
}
