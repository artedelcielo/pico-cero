'use client';

import React from 'react';
import { buildHotmartCheckoutUrl, trackEvent } from '@/config/offer';

interface CheckoutLinkProps {
  children: React.ReactNode;
  className?: string;
  baseUrl?: string;
  source?: string;
}

/**
 * CheckoutLink - Enlace oficial de afiliado Hotmart con parámetro `src` para
 * atribución garantizada por ubicación dentro de la página.
 */
export default function CheckoutLink({
  children,
  className = '',
  baseUrl,
  source = 'picocero_cta',
}: CheckoutLinkProps) {
  const href = buildHotmartCheckoutUrl(source, baseUrl);

  const handleClick = () => {
    trackEvent('begin_checkout', { source, destination: 'hotmart' });
  };

  return (
    <a
      href={href}
      target="_blank"
      rel="noopener noreferrer sponsored"
      onClick={handleClick}
      className={`cursor-pointer border-none outline-none block text-left ${className}`}
      aria-label="Acceder al Recetario Maestro en Hotmart"
    >
      {children}
    </a>
  );
}
