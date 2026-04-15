'use client';

import React from 'react';
import { ShieldCheck } from 'lucide-react';
import { motion } from 'framer-motion';

export default function Privacidad() {
  return (
    <div className="min-h-screen pt-32 pb-24 px-4 bg-background">
      <div className="max-w-3xl mx-auto space-y-12">
        <header className="text-left border-b border-white/10 pb-10">
          <motion.div 
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-[10px] font-black uppercase tracking-[0.3em] mb-8"
          >
            <ShieldCheck className="w-3 h-3 fill-emerald-400" /> Seguridad Total
          </motion.div>
          <h1 className="text-4xl md:text-6xl font-outfit font-black italic tracking-tighter uppercase text-white mb-4">
            AVISO DE <br /> <span className="diamond-gradient-text uppercase">PRIVACIDAD</span>
          </h1>
          <p className="text-slate-500 text-sm font-bold uppercase tracking-widest">Última actualización: Abril 2026</p>
        </header>

        <section className="prose prose-invert prose-slate max-w-none text-slate-400 font-medium leading-relaxed space-y-8">
          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">1. Identidad y Responsable</h2>
            <p>
              PicoCero™ es responsable del tratamiento de sus datos personales. Valoramos su confianza y nos comprometemos a proteger su información con los más altos estándares de seguridad digital.
            </p>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">2. Datos que Recabamos</h2>
            <p>
              Para mejorar su experiencia, recabamos datos de navegación de forma anónima a través de cookies (ver Sección 4) y, en caso de que usted nos contacte voluntariamente, su nombre y dirección de correo electrónico a través de nuestros formularios de contacto o WhatsApp.
            </p>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">3. Finalidad del Tratamiento</h2>
            <p>
              Sus datos son utilizados exclusivamente para:
            </p>
            <ul className="list-disc pl-6 space-y-2">
              <li>Responder a sus dudas y comentarios.</li>
              <li>Personalizar su experiencia en el sitio.</li>
              <li>Analizar el tráfico para mejorar nuestras recetas y contenidos.</li>
              <li>Cumplir con las políticas de monetización y publicidad (Google AdSense).</li>
            </ul>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">4. Política de Cookies y Publicidad</h2>
            <p>
              PicoCero utiliza cookies propias y de terceros (como Google AdSense y Google Analytics) para mostrar anuncios relevantes basados en sus intereses. Usted puede desactivar las cookies en cualquier momento desde la configuración de su navegador.
            </p>
          </div>

          <div className="space-y-4">
            <h2 className="text-white text-xl font-black uppercase italic tracking-tight">5. Contacto Legal</h2>
            <p>
              Para ejercer sus derechos ARCO (Acceso, Rectificación, Cancelación u Oposición), puede escribirnos directamente a: <span className="text-primary">contacto.picocero@gmail.com</span>
            </p>
          </div>
        </section>
      </div>
    </div>
  );
}
