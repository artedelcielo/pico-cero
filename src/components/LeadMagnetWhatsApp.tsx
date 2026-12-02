'use client';

import React from 'react';
import { MessageCircle, CheckCircle2, ArrowRight, FileText } from 'lucide-react';
import { buildWhatsAppUrl, trackEvent } from '@/config/offer';

export default function LeadMagnetWhatsApp() {
  const whatsappUrl = buildWhatsAppUrl(
    'Hola PicoCero, quiero recibir gratis la Guía de 7 Desayunos y Cenas Mexicanas sin Picos + Lista de Súper.'
  );

  return (
    <section className="max-w-7xl mx-auto px-4 w-full">
      <div className="rounded-[2.5rem] md:rounded-[3.5rem] bg-gradient-to-br from-emerald-950/60 via-slate-900 to-slate-950 border border-emerald-500/25 p-8 md:p-16 relative overflow-hidden">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 items-center">
          <div className="lg:col-span-7 space-y-6">
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-emerald-400 text-[10px] font-black uppercase tracking-[0.25em]">
              <FileText className="w-3.5 h-3.5" /> Regalo Gratis Antes de Comprar
            </div>

            <h2 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white leading-[1.05]">
              ¿Aún no estás seguro? <br />
              <span className="text-primary">Prueba 7 días gratis primero</span>
            </h2>

            <p className="text-slate-300 text-base md:text-lg leading-relaxed max-w-2xl">
              Te enviamos directo a tu WhatsApp nuestra mini-guía gratuita con{' '}
              <strong className="text-white">7 desayunos y cenas caseras con ingredientes de mercado</strong>{' '}
              para que pruebes el sabor antes de adquirir el pack completo de 200+ recetas.
            </p>

            <ul className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm text-slate-200 font-medium">
              {[
                'Ingredientes baratos de mercado o súper',
                'Listos en 15 minutos sin complicaciones',
                'Incluye lista rápida de compras',
                'Sin costo ni compromiso de compra',
              ].map((item) => (
                <li key={item} className="flex items-center gap-2.5">
                  <CheckCircle2 className="w-4 h-4 text-primary shrink-0" />
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="lg:col-span-5 flex flex-col items-stretch gap-4 bg-slate-950/70 p-6 md:p-8 rounded-3xl border border-white/10">
            <p className="text-xs font-black uppercase tracking-widest text-slate-400 text-center">
              Entrega inmediata por WhatsApp
            </p>
            <a
              href={whatsappUrl}
              target="_blank"
              rel="noopener noreferrer"
              onClick={() => trackEvent('whatsapp_lead_click', { location: 'lead_magnet_section' })}
              className="w-full py-5 px-6 rounded-2xl bg-[#25D366] text-slate-950 font-black text-sm md:text-base uppercase tracking-wider flex items-center justify-center gap-3 hover:brightness-110 active:scale-[0.98] transition-all shadow-xl shadow-emerald-500/20"
            >
              <MessageCircle className="w-5 h-5" />
              Quiero mi Guía Gratis
              <ArrowRight className="w-4 h-4" />
            </a>
            <p className="text-[11px] text-slate-400 text-center leading-relaxed">
              Al dar clic se abrirá tu WhatsApp con el mensaje listo para enviártela al instante.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}
