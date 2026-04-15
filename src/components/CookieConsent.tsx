'use client';

import React, { useState, useEffect } from 'react';
import { Cookie, X, Check, Settings, ShieldCheck, Zap, PieChart } from 'lucide-react';
import Link from 'next/link';

export default function CookieConsent() {
  const [isVisible, setIsVisible] = useState(false);
  const [showSettings, setShowSettings] = useState(false);
  const [prefs, setPrefs] = useState({
    essential: true,
    analytics: true,
    marketing: true
  });

  useEffect(() => {
    const consent = localStorage.getItem('picocero-cookie-consent');
    if (!consent) {
      setTimeout(() => setIsVisible(true), 2000);
    }
  }, []);

  const handleAcceptAll = () => {
    localStorage.setItem('picocero-cookie-consent', JSON.stringify({
      essential: true, analytics: true, marketing: true, date: new Date().toISOString()
    }));
    setIsVisible(false);
  };

  const handleSaveSettings = () => {
    localStorage.setItem('picocero-cookie-consent', JSON.stringify({
      ...prefs, date: new Date().toISOString()
    }));
    setIsVisible(false);
  };

  if (!isVisible) return null;

  return (
    <div className="fixed bottom-6 left-6 right-6 md:left-auto md:right-12 md:max-w-md z-[100] animate-in fade-in slide-in-from-bottom-10 duration-700">
      <div className="glass-card p-6 md:p-8 rounded-[2.5rem] border-white/10 bg-slate-950/90 backdrop-blur-2xl shadow-[0_30px_60px_rgba(0,0,0,0.8)] border relative overflow-hidden">
        <div className="absolute top-0 right-0 w-32 h-32 bg-primary/10 rounded-full blur-3xl opacity-50" />
        
        <div className="relative z-10 space-y-6">
          <div className="flex items-center justify-between">
            <div className="w-12 h-12 rounded-2xl bg-primary/20 flex items-center justify-center text-primary">
              <Cookie className="w-6 h-6" />
            </div>
            <button onClick={() => setIsVisible(false)} className="text-slate-500 hover:text-white transition-colors">
              <X className="w-5 h-5" />
            </button>
          </div>

          {!showSettings ? (
            /* VISTA PRINCIPAL */
            <>
              <div className="space-y-2">
                <h4 className="text-xl font-outfit font-black italic uppercase tracking-tight text-white">
                  Privacidad <span className="diamond-gradient-text">Maestra</span>
                </h4>
                <p className="text-sm text-slate-400 font-medium leading-relaxed italic">
                  Usamos cookies para que PicoCero™ brille. ¿Nos das permiso para optimizar tu experiencia y mostrarte contenido a medida?
                </p>
              </div>
              <div className="flex gap-4">
                <button 
                  onClick={handleAcceptAll}
                  className="flex-1 bg-primary text-background py-4 rounded-2xl font-black text-[10px] uppercase tracking-widest hover:scale-[1.03] transition-all elite-glint overflow-hidden"
                >
                  ACEPTAR TODO
                </button>
                <button 
                  onClick={() => setShowSettings(true)}
                  className="flex-1 border border-white/10 text-white py-4 rounded-2xl font-black text-[10px] uppercase tracking-widest hover:bg-white/5 transition-all flex items-center justify-center gap-2"
                >
                  <Settings className="w-3 h-3 text-slate-400" /> CONFIGURAR
                </button>
              </div>
            </>
          ) : (
            /* VISTA DE AJUSTES GRANULARES */
            <div className="space-y-6 animate-in fade-in zoom-in-95 duration-500">
              <h4 className="text-lg font-outfit font-black italic uppercase tracking-tight text-white mb-4">
                Ajustes de <span className="text-primary italic">Control</span>
              </h4>
              
              <div className="space-y-4">
                {/* Esenciales (Bloqueado) */}
                <div className="flex items-center justify-between p-4 rounded-2xl bg-white/5 border border-white/5">
                  <div className="flex items-center gap-3">
                    <ShieldCheck className="w-4 h-4 text-emerald-500" />
                    <span className="text-[10px] font-black uppercase text-white">Esenciales</span>
                  </div>
                  <div className="w-10 h-5 bg-primary/40 rounded-full relative">
                    <div className="absolute right-1 top-1 w-3 h-3 bg-primary rounded-full" />
                  </div>
                </div>

                {/* Analítica */}
                <div 
                  onClick={() => setPrefs({...prefs, analytics: !prefs.analytics})}
                  className="flex items-center justify-between p-4 rounded-2xl bg-white/5 border border-white/5 cursor-pointer hover:bg-white/10 transition-colors"
                >
                  <div className="flex items-center gap-3">
                    <PieChart className="w-4 h-4 text-sky-500" />
                    <span className="text-[10px] font-black uppercase text-white">Analítica</span>
                  </div>
                  <div className={`w-10 h-5 rounded-full relative transition-colors ${prefs.analytics ? 'bg-primary/40' : 'bg-slate-800'}`}>
                    <div className={`absolute top-1 w-3 h-3 rounded-full transition-all ${prefs.analytics ? 'right-1 bg-primary' : 'left-1 bg-slate-600'}`} />
                  </div>
                </div>

                {/* Marketing */}
                <div 
                  onClick={() => setPrefs({...prefs, marketing: !prefs.marketing})}
                  className="flex items-center justify-between p-4 rounded-2xl bg-white/5 border border-white/5 cursor-pointer hover:bg-white/10 transition-colors"
                >
                  <div className="flex items-center gap-3">
                    <Zap className="w-4 h-4 text-amber-500" />
                    <span className="text-[10px] font-black uppercase text-white">Marketing</span>
                  </div>
                  <div className={`w-10 h-5 rounded-full relative transition-colors ${prefs.marketing ? 'bg-primary/40' : 'bg-slate-800'}`}>
                    <div className={`absolute top-1 w-3 h-3 rounded-full transition-all ${prefs.marketing ? 'right-1 bg-primary' : 'left-1 bg-slate-600'}`} />
                  </div>
                </div>
              </div>

              <div className="flex flex-col gap-3">
                <button 
                  onClick={handleSaveSettings}
                  className="w-full bg-white text-background py-4 rounded-2xl font-black text-[10px] uppercase tracking-widest hover:scale-[1.02] transition-all"
                >
                  GUARDAR PREFERENCIAS
                </button>
                <button 
                  onClick={() => setShowSettings(false)}
                  className="w-full p-2 text-[8px] font-black uppercase text-slate-500 hover:text-white transition-colors"
                >
                  Cerrar Ajustes
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
