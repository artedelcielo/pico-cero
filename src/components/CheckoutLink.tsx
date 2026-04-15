'use client';

import React from 'react';

interface CheckoutLinkProps {
  children: React.ReactNode;
  className?: string;
  baseUrl?: string;
}

/**
 * CheckoutLink - Sistema de Reseteo Dinámico de Urgencia
 * 
 * Este componente inyecta un timestamp único en cada clic para forzar 
 * a Hotmart a reconocer la visita como nueva y reiniciar el contador 
 * de escasez de 15 minutos.
 */
export default function CheckoutLink({ 
  children, 
  className = "", 
  baseUrl = "https://pay.hotmart.com/L101237086P?off=n70vr1bw&checkoutMode=10" 
}: CheckoutLinkProps) {
  
  const handleRedirect = (e: React.MouseEvent) => {
    e.preventDefault();
    // Añadimos el timestamp dinámico para romper la caché de sesión de Hotmart
    const freshUrl = `${baseUrl}&t=${Date.now()}`;
    window.open(freshUrl, '_blank');
  };

  return (
    <button 
      onClick={handleRedirect} 
      className={`cursor-pointer border-none p-0 m-0 outline-none block text-left ${className}`}
      aria-label="Comprar libro"
    >
      {children}
    </button>
  );
}

