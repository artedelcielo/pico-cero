'use client';

import React, { useState, useEffect } from 'react';
import Link from 'next/link';

export default function CookieConsent() {
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    const consent = localStorage.getItem('picocero-cookie-consent');
    if (!consent) {
      const timer = setTimeout(() => setIsVisible(true), 1800);
      return () => clearTimeout(timer);
    }
  }, []);

  const accept = (analytics: boolean) => {
    localStorage.setItem(
      'picocero-cookie-consent',
      JSON.stringify({ essential: true, analytics, date: new Date().toISOString() })
    );
    setIsVisible(false);
  };

  if (!isVisible) return null;

  return (
    <div className="fixed bottom-20 md:bottom-6 left-4 right-4 md:right-auto md:max-w-sm z-[70]">
      <div className="p-4 rounded-2xl bg-white border border-[#E6DFD3] shadow-xl flex flex-col gap-3 text-xs text-[#57534E]">
        <p className="leading-relaxed">
          Usamos cookies esenciales y medición anónima para tu acceso digital. Consulta{' '}
          <Link href="/privacidad" className="underline font-bold text-[#0F291E]">
            Privacidad
          </Link>
          .
        </p>
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => accept(true)}
            className="flex-1 py-2 px-3 rounded-full bg-[#0F291E] text-white font-bold hover:bg-[#194030] transition-colors"
          >
            Aceptar
          </button>
          <button
            type="button"
            onClick={() => accept(false)}
            className="py-2 px-3 rounded-full border border-[#D6CEC0] text-[#44403C] font-semibold hover:bg-[#FAF7F2] transition-colors"
          >
            Solo esenciales
          </button>
        </div>
      </div>
    </div>
  );
}
