'use client';

import React from 'react';
import { MessageCircle, Download, CheckCircle2 } from 'lucide-react';
import { OFFER_CONFIG, buildWhatsAppUrl, trackEvent } from '@/config/offer';

export default function LeadMagnetWhatsApp() {
  const waUrl = buildWhatsAppUrl(
    'Hola PicoCero, acabo de descargar la Guía Express de 5 Antojos y quiero resolver una duda.'
  );

  return (
    <section
      id="guia-gratis"
      className="max-w-6xl mx-auto px-4 md:px-6 my-16 md:my-24 scroll-mt-24"
    >
      <div className="rounded-[2rem] bg-white border border-[#E6DFD3] shadow-[0_24px_60px_-20px_rgba(15,41,30,0.12)] overflow-hidden grid grid-cols-1 lg:grid-cols-12 items-center">
        <div className="lg:col-span-5 h-full min-h-[280px] relative bg-[#F1EBE0]">
          <img
            src="/images/v2/lead-guide-mockup.jpg"
            alt="Guía Express Gratuita 5 Antojos Sin Picos"
            className="w-full h-full object-cover"
          />
          <span className="absolute top-4 left-4 px-3.5 py-1.5 rounded-full bg-[#0F291E] text-white text-[11px] font-bold uppercase tracking-wider shadow">
            Descarga Gratuita • PDF 8 Págs.
          </span>
        </div>

        <div className="lg:col-span-7 p-7 md:p-11 space-y-6">
          <div className="space-y-3">
            <span className="text-[11px] font-extrabold uppercase tracking-[0.2em] text-[#C89B3C]">
              ¿Quieres comprobar la calidad antes de comprar?
            </span>
            <h2 className="font-editorial text-3xl md:text-4xl font-bold text-[#0F291E] leading-[1.1]">
              Llévate hoy gratis nuestra Guía Express de 5 Antojos Reales
            </h2>
            <p className="text-[#57534E] text-sm md:text-base leading-relaxed">
              Prepara en menos de 10 minutos el Pan de Ajo al Sartén, Waffles Proteicos, Tacos Dorados de Nopal, Mousse de Chocolate y Agua Metabólica de Jamaica. Sin registro ni correos molestos.
            </p>
          </div>

          <ul className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-xs md:text-sm font-semibold text-[#1C1917]">
            {[
              'Medidas de cocina mexicana (tazas y cucharas)',
              'Explicación exacta del orden de ingesta',
              'Lista rápida de súper con marcas reales',
              'Cero costo • PDF listo para tu celular',
            ].map((item) => (
              <li key={item} className="flex items-start gap-2">
                <CheckCircle2 className="w-4 h-4 text-[#0F291E] shrink-0 mt-0.5" />
                <span>{item}</span>
              </li>
            ))}
          </ul>

          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-3 pt-2">
            <a
              href={OFFER_CONFIG.leadMagnetDownloadPath}
              download="Guia-Gratis-5-Antojos-PicoCero.pdf"
              onClick={() => trackEvent('lead_magnet_download', { location: 'guia_gratis_section' })}
              className="px-6 py-4 rounded-full bg-[#0F291E] hover:bg-[#194030] text-white font-bold text-sm flex items-center justify-center gap-2.5 shadow-md transition-all"
            >
              <Download className="w-4 h-4 text-[#C89B3C]" />
              Descargar Guía Gratis (PDF)
            </a>

            <a
              href={waUrl}
              target="_blank"
              rel="noopener noreferrer"
              onClick={() => trackEvent('whatsapp_lead_click', { location: 'guia_gratis_section' })}
              className="px-6 py-4 rounded-full bg-[#F1EBE0] hover:bg-[#E6DFD3] text-[#0F291E] font-bold text-sm flex items-center justify-center gap-2 transition-all"
            >
              <MessageCircle className="w-4 h-4" />
              Pedir por WhatsApp
            </a>
          </div>
        </div>
      </div>
    </section>
  );
}
