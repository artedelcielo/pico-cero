'use client';

import React from 'react';
import { CheckCircle2, ArrowRight } from 'lucide-react';
import { motion } from 'framer-motion';

interface Step {
  title: string;
  description: string;
  highlight?: string;
}

interface ActionProtocolProps {
  title: string;
  subtitle: string;
  steps: Step[];
}

export default function ActionProtocol({ title, subtitle, steps }: ActionProtocolProps) {
  return (
    <div className="my-24 relative">
      {/* Background Accent */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-full h-full bg-primary/5 blur-[100px] rounded-full pointer-events-none" />

      <div className="relative z-10">
        <div className="mb-12">
          <h4 className="text-primary font-black text-xs uppercase tracking-[0.3em] mb-4 flex items-center gap-2">
            <div className="w-8 h-px bg-primary/30" /> Protocolo de Acción Inmediata
          </h4>
          <h2 className="text-4xl md:text-5xl font-outfit font-black italic uppercase tracking-tighter text-white">
            {title}
          </h2>
          <p className="text-slate-400 font-medium italic mt-2">{subtitle}</p>
        </div>

        <div className="grid gap-6">
          {steps.map((step, index) => (
            <motion.div 
              key={index}
              initial={{ opacity: 0, x: -20 }}
              whileInView={{ opacity: 1, x: 0 }}
              viewport={{ once: true }}
              transition={{ delay: index * 0.1 }}
              className="group relative"
            >
              <div className="glass-card p-8 rounded-[2rem] border-white/5 bg-white/5 hover:bg-white/[0.08] transition-all hover:border-primary/30 group-hover:translate-x-2">
                <div className="flex flex-col md:flex-row md:items-center gap-8">
                  {/* Step Number Badge */}
                  <div className="flex-shrink-0">
                    <div className="w-14 h-14 rounded-2xl bg-slate-900 border border-white/10 flex items-center justify-center relative overflow-hidden">
                      <div className="absolute inset-0 bg-gradient-to-br from-primary/20 to-transparent" />
                      <span className="text-2xl font-black italic text-primary relative z-10">0{index + 1}</span>
                    </div>
                  </div>

                  <div className="flex-grow">
                    <h5 className="text-white font-black text-xl uppercase tracking-tight mb-2 flex items-center gap-3">
                      {step.title}
                      <CheckCircle2 className="w-5 h-5 text-primary opacity-0 group-hover:opacity-100 transition-opacity" />
                    </h5>
                    <p className="text-slate-400 leading-relaxed text-lg">
                      {step.description}
                      {step.highlight && (
                        <span className="block mt-4 px-4 py-2 bg-primary/10 border border-primary/20 rounded-xl text-primary text-sm font-black uppercase italic tracking-widest w-fit">
                          {step.highlight}
                        </span>
                      )}
                    </p>
                  </div>

                  <div className="hidden md:block opacity-0 group-hover:opacity-100 transition-all group-hover:translate-x-2">
                    <ArrowRight className="w-8 h-8 text-primary/40" />
                  </div>
                </div>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Action Button */}
        <div className="mt-12 flex justify-center">
            <div className="px-8 py-3 rounded-full bg-primary/10 border border-primary/20 text-primary text-[10px] font-black uppercase tracking-[0.2em] animate-pulse">
                Comienza tu Transformación Hoy
            </div>
        </div>
      </div>
    </div>
  );
}

