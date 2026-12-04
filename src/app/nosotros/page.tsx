import React from 'react';
import { Heart, ShieldCheck, Star, Users } from 'lucide-react';

export default function NosotrosPage() {
  return (
    <div className="max-w-4xl mx-auto px-4 md:px-6 py-16 md:py-24 space-y-12 text-[#1C1917]">
      <div className="space-y-4">
        <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-[#E9F2EC] text-[#0F291E] text-xs font-extrabold uppercase tracking-wider">
          Nuestra Historia
        </span>
        <h1 className="font-editorial text-4xl md:text-6xl font-bold text-[#0F291E] leading-tight">
          Comida real y sabor de casa sin vivir peleado con tu glucosa
        </h1>
        <p className="text-[#57534E] text-lg md:text-xl leading-relaxed">
          PicoCero™ nació con un objetivo claro: dejar atrás las dietas imposibles llenas de ingredientes raros y devolver el placer de comer pan caliente, tacos, postres y bebidas mexicanas con criterio nutricional práctico.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="p-8 rounded-3xl bg-white border border-[#E6DFD3] space-y-3">
          <Heart className="w-6 h-6 text-[#C89B3C]" />
          <h2 className="font-editorial text-2xl font-bold text-[#0F291E]">Sabor Familiar</h2>
          <p className="text-sm text-[#57534E] leading-relaxed">
            No necesitas cocinar distinto al resto de tu familia. Ajustamos la matriz de harina, grasa saludable y fibra para que todos disfruten el mismo platillo.
          </p>
        </div>

        <div className="p-8 rounded-3xl bg-white border border-[#E6DFD3] space-y-3">
          <ShieldCheck className="w-6 h-6 text-[#0F291E]" />
          <h2 className="font-editorial text-2xl font-bold text-[#0F291E]">Criterio Honesto</h2>
          <p className="text-sm text-[#57534E] leading-relaxed">
            Cada fórmula en la Edición 2.0 indica porciones mexicanas claras, orden de ingesta y sustituciones disponibles en cualquier súper o mercado local.
          </p>
        </div>
      </div>

      <div className="p-8 md:p-10 rounded-3xl bg-[#0F291E] text-white flex flex-col md:flex-row items-center justify-between gap-6">
        <div className="space-y-2">
          <div className="flex items-center gap-2 text-[#C89B3C] text-xs font-extrabold uppercase tracking-widest">
            <Users className="w-4 h-4" /> Comunidad en México y LATAM
          </div>
          <h3 className="font-editorial text-2xl font-bold">¿Listo para conocer el Sistema 2.0?</h3>
        </div>
        <a
          href="/#comprar"
          className="px-6 py-3.5 rounded-full bg-[#C89B3C] text-[#1C1917] font-extrabold text-sm shrink-0 flex items-center gap-2"
        >
          <Star className="w-4 h-4 fill-[#1C1917]" /> Ver Sistema Completo
        </a>
      </div>
    </div>
  );
}
