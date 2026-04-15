'use client';

import React from 'react';
import { Heart, ShieldCheck, Star, Users, Utensils } from 'lucide-react';
import { motion } from 'framer-motion';

export default function SobreNosotros() {
  return (
    <div className="min-h-screen pt-32 pb-24 px-4 bg-background">
      <div className="max-w-4xl mx-auto">
        <header className="text-center mb-24">
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary/10 border border-primary/20 text-primary text-[10px] font-black uppercase tracking-[0.3em] mb-8"
          >
            <Star className="w-3 h-3 fill-primary" /> Nuestra Historia
          </motion.div>
          <h1 className="text-5xl md:text-8xl font-outfit font-black italic tracking-tighter uppercase text-white mb-8">
            SABOR QUE <br /> <span className="diamond-gradient-text uppercase">CURA EL ALMA</span>
          </h1>
          <p className="text-slate-400 text-xl md:text-3xl font-medium leading-relaxed italic">
            "PicoCero™ nació de una idea simple: Nadie debería tener que elegir entre su comida favorita y su salud."
          </p>
        </header>

        <section className="space-y-16 text-slate-300 text-lg md:text-xl leading-relaxed font-medium">
          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="p-10 md:p-14 rounded-[3.5rem] bg-slate-900 border border-white/5 shadow-2xl space-y-8"
          >
            <h2 className="text-3xl font-outfit font-black text-white italic uppercase tracking-tighter flex items-center gap-4">
              <Utensils className="w-8 h-8 text-primary" /> El Origen
            </h2>
            <p>
              En México, la comida es mucho más que nutrición; es familia, es fiesta y es identidad. Sin embargo, para millones de nosotros que vivimos con diabetes o buscamos controlar nuestra glucosa, sentarse a la mesa se había convertido en un campo de batalla lleno de miedos y prohibiciones.
            </p>
            <p>
              Vimos cómo nuestras recetas tradicionales —esas que han pasado de generación en generación— eran tachadas de "prohibidas". Decidimos que eso tenía que cambiar.
            </p>
          </motion.div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <motion.div 
               initial={{ opacity: 0, scale: 0.95 }}
               whileInView={{ opacity: 1, scale: 1 }}
               viewport={{ once: true }}
               className="p-10 rounded-[2.5rem] bg-white/5 border border-white/5 space-y-6"
            >
              <Users className="w-10 h-10 text-primary" />
              <h3 className="text-xl font-outfit font-black text-white uppercase italic tracking-widest">Nuestra Comunidad</h3>
              <p className="text-base text-slate-400 leading-relaxed">
                PicoCero™ no es solo un sitio de recetas; es un refugio para quienes buscan retomar el control de su vida sin sacrificar el placer de un buen taco, un mole o unos chilaquiles.
              </p>
            </motion.div>

            <motion.div 
               initial={{ opacity: 0, scale: 0.95 }}
               whileInView={{ opacity: 1, scale: 1 }}
               viewport={{ once: true }}
               transition={{ delay: 0.1 }}
               className="p-10 rounded-[2.5rem] bg-white/5 border border-white/5 space-y-6"
            >
              <ShieldCheck className="w-10 h-10 text-emerald-400" />
              <h3 className="text-xl font-outfit font-black text-white uppercase italic tracking-widest">Ciencia y Sabor</h3>
              <p className="text-base text-slate-400 leading-relaxed">
                Cada ingrediente en nuestras recetas es seleccionado bajo un estricto criterio: impacto glucémico mínimo y sabor máximo. Usamos la ciencia para blindar tu salud.
              </p>
            </motion.div>
          </div>

          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-center py-20 border-t border-white/5"
          >
            <Heart className="w-16 h-16 text-primary mx-auto mb-8 animate-pulse-soft" />
            <h2 className="text-4xl font-outfit font-black text-white italic uppercase tracking-tighter mb-6">
              NUESTRO COMPROMISO <br /> <span className="diamond-gradient-text uppercase">ERES TÚ</span>
            </h2>
            <p className="max-w-2xl mx-auto text-slate-500 italic">
              Estamos aquí para acompañarte en cada comida, recordándote que cuidar tu azúcar puede ser la experiencia más deliciosa de tu día. Bienvenidos a la familia PicoCero.
            </p>
          </motion.div>
        </section>
      </div>
    </div>
  );
}
