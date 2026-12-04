import React from 'react';
import { Mail, MessageCircle, ShieldCheck } from 'lucide-react';
import { buildWhatsAppUrl } from '@/config/offer';

export default function ContactoPage() {
  const waUrl = buildWhatsAppUrl('Hola PicoCero, necesito ayuda con mi compra o descarga.');

  return (
    <div className="max-w-4xl mx-auto px-4 md:px-6 py-16 md:py-24 space-y-10 text-[#1C1917]">
      <div className="space-y-3 text-center max-w-2xl mx-auto">
        <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-[#E9F2EC] text-[#0F291E] text-xs font-extrabold uppercase tracking-wider">
          Soporte Directo
        </span>
        <h1 className="font-editorial text-4xl md:text-5xl font-bold text-[#0F291E]">
          Estamos aquí para ayudarte
        </h1>
        <p className="text-[#57534E] text-base">
          ¿Dudas con tu descarga, tu acceso en Hotmart, pago vía Mercado Pago o algún ingrediente? Escríbenos directo.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <a
          href={waUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="p-8 rounded-3xl bg-white border border-[#E6DFD3] hover:border-[#0F291E] transition-all space-y-3"
        >
          <MessageCircle className="w-7 h-7 text-[#0F291E]" />
          <h2 className="font-editorial text-2xl font-bold text-[#0F291E]">Atención por WhatsApp</h2>
          <p className="text-sm text-[#57534E]">Respuesta rápida para entregas directas, comprobantes Mercado Pago y dudas sobre el kit.</p>
          <span className="inline-block text-xs font-extrabold uppercase tracking-wider text-[#C89B3C] pt-1">
            Abrir chat →
          </span>
        </a>

        <div className="p-8 rounded-3xl bg-white border border-[#E6DFD3] space-y-3">
          <Mail className="w-7 h-7 text-[#C89B3C]" />
          <h2 className="font-editorial text-2xl font-bold text-[#0F291E]">Correo Oficial</h2>
          <p className="text-sm font-bold text-[#1C1917]">contacto.picocero@gmail.com</p>
          <p className="text-xs text-[#57534E] flex items-center gap-1.5 pt-2">
            <ShieldCheck className="w-4 h-4 text-[#0F291E]" /> Garantía de respuesta en menos de 24 horas hábiles.
          </p>
        </div>
      </div>
    </div>
  );
}
