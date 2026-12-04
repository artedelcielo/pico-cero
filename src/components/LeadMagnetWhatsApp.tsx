'use client';

import React from 'react';
import { MessageCircle, CheckCircle2, ArrowRight, FileText, Download } from 'lucide-react';
import { OFFER_CONFIG, buildWhatsAppUrl, trackEvent } from '@/config/offer';

export default function LeadMagnetWhatsApp() {
  const whatsappUrl = buildWhatsAppUrl(
    'Hola PicoCero, quiero recibir gratis la Guía de 5 Antojos Prohibidos de 5 Minutos + Mini Guía OXXO y Taquerías.'
  );

  return (
    <section id="guia-gratis" className="max-w-7xl mx-auto px-4 w-full">
      <div className="rounded-[2.25rem] md:rounded-[3rem] bg-gradient-to-br from-emerald-950/70 via-slate-900 to-slate-950 border border-emerald-500/30 p-7 md:p-14 relative overflow-hidden">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 items-center">
          <div className="lg:col-span-7 space-y-5">
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-emerald-500/15 border border-emerald-500/35 text-emerald-400 text-[10px] font-black uppercase tracking-[0.22em]">
              <FileText className="w-3.5 h-3.5" /> Muestra Gratuita Antes de Comprar
            </div>

            <h2 className="text-3xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white leading-[1.05]">
              ¿Prefieres probar primero? <br />
              <span className="text-primary">Descarga 5 Antojos Gratis</span>
            </h2>

            <p className="text-slate-300 text-sm md:text-lg leading-relaxed max-w-2xl">
              Llévate sin costo nuestra revista digital de muestra con <strong className="text-white">Pan de Ajo al Sartén, Waffles de Canela, Chilaquiles Crujientes, Mousse de Cacao en 5 min y Agua de Jamaica</strong> + la Mini Guía para sobrevivir al OXXO y taquerías.
            </p>

            <ul className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm text-slate-200 font-medium">
              {[
                'PDF ilustrado estilo revista (8 págs)',
                'Listos en 5 a 12 minutos reales',
                'Incluye Mini Guía OXXO & Taquerías',
                'Cero costo ni compromiso de compra',
              ].map((item) => (
                <li key={item} className="flex items-center gap-2.5">
                  <CheckCircle2 className="w-4 h-4 text-primary shrink-0" />
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="lg:col-span-5 flex flex-col items-stretch gap-3.5 bg-slate-950/80 p-6 md:p-8 rounded-3xl border border-white/10">
            <p className="text-xs font-black uppercase tracking-widest text-slate-400 text-center">
              Descarga inmediata o por WhatsApp
            </p>

            <a
              href={OFFER_CONFIG.leadMagnetDownloadPath}
              target="_blank"
              rel="noopener noreferrer"
              onClick={() => trackEvent('lead_magnet_pdf_download', { location: 'lead_magnet_section' })}
              className="w-full py-4 px-6 rounded-2xl bg-primary text-slate-950 font-black text-sm md:text-base uppercase tracking-wider flex items-center justify-center gap-2.5 hover:brightness-110 active:scale-[0.98] transition-all shadow-xl shadow-emerald-500/20"
            >
              <Download className="w-5 h-5" />
              Descargar Guía Gratis (PDF)
            </a>

            <a
              href={whatsappUrl}
              target="_blank"
              rel="noopener noreferrer"
              onClick={() => trackEvent('whatsapp_lead_click', { location: 'lead_magnet_section' })}
              className="w-full py-3.5 px-5 rounded-2xl bg-[#25D366]/15 border border-[#25D366]/40 text-emerald-300 font-black text-xs md:text-sm uppercase tracking-wider flex items-center justify-center gap-2 hover:bg-[#25D366]/25 transition-all"
            >
              <MessageCircle className="w-4 h-4 text-[#25D366]" />
              También enviármela por WhatsApp
              <ArrowRight className="w-4 h-4" />
            </a>
          </div>
        </div>
      </div>
    </section>
  );
}
