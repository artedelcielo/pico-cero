import React from 'react';

export default function TerminosPage() {
  return (
    <div className="max-w-3xl mx-auto px-4 md:px-6 py-16 md:py-24 space-y-8 text-[#1C1917]">
      <div className="space-y-2 border-b border-[#E6DFD3] pb-6">
        <span className="text-xs font-extrabold uppercase tracking-wider text-[#C89B3C]">Legal</span>
        <h1 className="font-editorial text-4xl font-bold text-[#0F291E]">Términos y Condiciones</h1>
        <p className="text-xs text-[#78716C] font-semibold">Edición Digital 2026 • PicoCero™</p>
      </div>

      <div className="space-y-6 text-sm text-[#44403C] leading-relaxed bg-white p-8 rounded-3xl border border-[#E6DFD3]">
        <section className="space-y-2">
          <h2 className="font-editorial text-lg font-bold text-[#0F291E]">1. Producto Digital y Licencia</h2>
          <p>
            La compra del Sistema PicoCero™ 2.0 otorga una licencia personal de uso doméstico para los archivos digitales entregados (libro PRO y bonos tácticos). Queda prohibida su reventa o distribución comercial no autorizada.
          </p>
        </section>
        <section className="space-y-2">
          <h2 className="font-editorial text-lg font-bold text-[#0F291E]">2. Descargo Informativo</h2>
          <p>
            Todo el material gastronómico tiene fines educativos y culinarios. Si vives con diabetes diagnosticada, resistencia a la insulina o condición metabólica, consulta siempre con tu médico tratante antes de realizar cambios en tu dieta o medicación.
          </p>
        </section>
        <section className="space-y-2">
          <h2 className="font-editorial text-lg font-bold text-[#0F291E]">3. Garantía de 7 Días</h2>
          <p>
            Contamos con garantía total de satisfacción durante los primeros 7 días naturales a partir de tu compra.
          </p>
        </section>
      </div>
    </div>
  );
}
