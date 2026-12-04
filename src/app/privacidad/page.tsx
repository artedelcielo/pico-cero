import React from 'react';

export default function PrivacidadPage() {
  return (
    <div className="max-w-3xl mx-auto px-4 md:px-6 py-16 md:py-24 space-y-8 text-[#1C1917]">
      <div className="space-y-2 border-b border-[#E6DFD3] pb-6">
        <span className="text-xs font-extrabold uppercase tracking-wider text-[#C89B3C]">Legal</span>
        <h1 className="font-editorial text-4xl font-bold text-[#0F291E]">Política de Privacidad</h1>
        <p className="text-xs text-[#78716C] font-semibold">Actualización: Edición 2026 • PicoCero™</p>
      </div>

      <div className="space-y-6 text-sm text-[#44403C] leading-relaxed bg-white p-8 rounded-3xl border border-[#E6DFD3]">
        <section className="space-y-2">
          <h2 className="font-editorial text-lg font-bold text-[#0F291E]">1. Uso de Información y Checkout</h2>
          <p>
            PicoCero™ no almacena datos bancarios ni tarjetas de crédito directamente en nuestros servidores. Todos los pagos se procesan de manera cifrada a través de Hotmart o Mercado Pago bajo sus respectivas políticas de seguridad PCI-DSS.
          </p>
        </section>
        <section className="space-y-2">
          <h2 className="font-editorial text-lg font-bold text-[#0F291E]">2. Medición Anónima</h2>
          <p>
            Utilizamos cookies técnicas básicas y analítica agregada para mejorar la experiencia de compra y entrega digital de guías. Puedes gestionar tus preferencias desde el aviso correspondiente.
          </p>
        </section>
        <section className="space-y-2">
          <h2 className="font-editorial text-lg font-bold text-[#0F291E]">3. Contacto de Derechos</h2>
          <p>Para cualquier solicitud sobre privacidad escríbenos a contacto.picocero@gmail.com.</p>
        </section>
      </div>
    </div>
  );
}
