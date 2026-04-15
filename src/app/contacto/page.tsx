'use client';

import React from 'react';
import { Mail, MessageCircle, Send, ShieldCheck, Zap } from 'lucide-react';
import { motion } from 'framer-motion';

export default function Contacto() {
  const whatsappUrl = "https://wa.me/522741418365?text=Hola%20PicoCero%2C%20tengo%20una%20duda%20sobre%20el%20sitio.";

  return (
    <div className="min-h-screen pt-32 pb-24 px-4 bg-background">
      <div className="max-w-5xl mx-auto">
        <header className="text-center mb-20">
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/10 border border-primary/20 text-primary text-[10px] font-black uppercase tracking-[0.3em] mb-8"
          >
            <ShieldCheck className="w-3 h-3 fill-primary" /> Conexión Humana
          </motion.div>
          <h1 className="text-5xl md:text-8xl font-outfit font-black italic tracking-tighter uppercase text-white mb-6">
            ESTAMOS <br /> <span className="diamond-gradient-text uppercase">PARA TI</span>
          </h1>
          <p className="text-slate-400 text-xl md:text-2xl font-medium max-w-2xl mx-auto leading-relaxed">
            Dudas sobre una receta, soporte del recetario o solo quieres decir hola. <br />
            <span className="text-white">Respondemos más rápido de lo que sube tu azúcar.</span>
          </p>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-start">
          {/* Columna de Acción Directa */}
          <motion.div 
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            className="space-y-8"
          >
            <a 
              href={whatsappUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="group block p-10 rounded-[3rem] bg-emerald-500/10 border border-emerald-500/20 hover:bg-emerald-500/20 transition-all duration-500 relative overflow-hidden"
            >
              <MessageCircle className="w-12 h-12 text-emerald-400 mb-6 group-hover:scale-110 transition-transform" />
              <h3 className="text-3xl font-outfit font-black text-white italic uppercase tracking-tighter mb-4">WhatsApp Directo</h3>
              <p className="text-emerald-100/60 mb-8 font-medium">Asesoría personalizada en segundos. Ideal para dudas sobre comprar el libro.</p>
              <div className="flex items-center gap-4 text-emerald-400 font-black text-xs uppercase tracking-[0.4em] group-hover:translate-x-4 transition-transform">
                CHATEAR AHORA <Zap className="w-4 h-4 fill-emerald-400" />
              </div>
              {/* Brillo */}
              <div className="absolute top-0 right-0 w-32 h-32 bg-emerald-500/10 blur-[60px] rounded-full" />
            </a>

            <div className="p-10 rounded-[3rem] bg-white/5 border border-white/5 space-y-8">
              <div className="flex items-center gap-6">
                <div className="w-14 h-14 rounded-2xl bg-primary/20 flex items-center justify-center">
                  <Mail className="w-7 h-7 text-primary" />
                </div>
                <div>
                  <h4 className="text-[10px] font-black uppercase tracking-widest text-slate-500 mb-1">Escríbenos a:</h4>
                  <p className="text-xl font-outfit font-black text-white">contacto.picocero@gmail.com</p>
                </div>
              </div>
            </div>
          </motion.div>

          {/* Formulario de Soporte */}
          <motion.form 
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            className="p-10 md:p-14 rounded-[3.5rem] bg-slate-900 border border-white/10 shadow-2xl space-y-8"
            onSubmit={(e) => e.preventDefault()}
          >
            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
              <div className="space-y-4">
                <label className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500 ml-4">Tu Nombre</label>
                <input 
                  type="text" 
                  placeholder="Ej: Juan Pérez"
                  className="w-full bg-white/5 border border-white/10 focus:border-primary outline-none p-5 rounded-2xl text-white font-medium transition-all"
                />
              </div>
              <div className="space-y-4">
                <label className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500 ml-4">Tu Correo</label>
                <input 
                  type="email" 
                  placeholder="ejemplo@correo.com"
                  className="w-full bg-white/5 border border-white/10 focus:border-primary outline-none p-5 rounded-2xl text-white font-medium transition-all"
                />
              </div>
            </div>

            <div className="space-y-4">
              <label className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500 ml-4">Tu Mensaje</label>
              <textarea 
                rows={5}
                placeholder="¿En qué podemos ayudarte hoy?"
                className="w-full bg-white/5 border border-white/10 focus:border-primary outline-none p-5 rounded-2xl text-white font-medium transition-all resize-none"
              />
            </div>

            <button className="w-full bg-primary text-background py-6 rounded-[2rem] font-black text-[14px] uppercase tracking-[0.45em] italic flex items-center justify-center gap-4 hover:scale-[1.02] active:scale-95 transition-all shadow-[0_20px_40px_rgba(16,185,129,0.3)]">
              ENVIAR MENSAJE <Send className="w-5 h-5 fill-background" />
            </button>
          </motion.form>
        </div>
      </div>
    </div>
  );
}
