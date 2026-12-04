'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { buildWhatsAppUrl, trackEvent } from '@/config/offer';

export default function WhatsAppButton() {
  const whatsappUrl = buildWhatsAppUrl(
    'Hola PicoCero, tengo una duda antes de adquirir el Sistema PicoCero 2.0.'
  );

  return (
    <motion.a
      href={whatsappUrl}
      target="_blank"
      rel="noopener noreferrer"
      onClick={() => trackEvent('whatsapp_click', { location: 'floating_button' })}
      initial={{ scale: 0, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      whileHover={{ scale: 1.06 }}
      whileTap={{ scale: 0.95 }}
      className="fixed bottom-8 right-8 z-[60] group hidden md:block"
      aria-label="Asesoría por WhatsApp"
    >
      <div className="relative bg-[#0F291E] text-white px-4 py-3 rounded-full shadow-lg border border-[#C89B3C]/40 flex items-center gap-2.5">
        <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse" />
        <span className="text-xs font-bold tracking-wide">¿Dudas? WhatsApp</span>
      </div>
    </motion.a>
  );
}
