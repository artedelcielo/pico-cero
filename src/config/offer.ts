/**
 * Configuración centralizada de oferta, afiliación Hotmart, WhatsApp y analítica.
 * Al pasar a un producto propio, solo actualiza hotmartCheckoutUrl y los precios aquí.
 */
export const OFFER_CONFIG = {
  siteUrl: "https://www.picocero.lat",
  // Hotlink oficial de Hotmart con Order Bump ($12.99 USD) — incluye go.hotmart.com para atribución garantizada
  hotmartCheckoutUrl: "https://go.hotmart.com/D104886444I?ap=c7c0",
  hotmartSalesPageUrl: "https://go.hotmart.com/D104886444I",
  originalPriceUsd: "29.99",
  currentPriceUsd: "12.99",
  discountBadge: "57% DCTO HOY — PACK COMPLETO POR $12.99 USD",
  whatsappNumber: "5212741418365",
  whatsappDefaultMessage:
    "Hola PicoCero, quiero recibir la Guía Gratis de 7 Desayunos y Cenas sin Picos + info del Recetario Completo.",
  gaMeasurementId: process.env.NEXT_PUBLIC_GA_ID || "",
} as const;

export function buildHotmartCheckoutUrl(source = "picocero_web", customBaseUrl?: string): string {
  const base = customBaseUrl || OFFER_CONFIG.hotmartCheckoutUrl;
  const separator = base.includes("?") ? "&" : "?";
  const cleanSource = source.replace(/[^a-zA-Z0-9_-]/g, "_");
  return `${base}${separator}src=${encodeURIComponent(cleanSource)}`;
}

export function buildWhatsAppUrl(customMessage?: string): string {
  const text = encodeURIComponent(customMessage || OFFER_CONFIG.whatsappDefaultMessage);
  return `https://wa.me/${OFFER_CONFIG.whatsappNumber}?text=${text}`;
}

export function trackEvent(eventName: string, params: Record<string, string> = {}): void {
  if (typeof window === "undefined") return;
  const w = window as unknown as {
    gtag?: (cmd: string, event: string, data?: Record<string, string>) => void;
  };
  if (typeof w.gtag === "function") {
    w.gtag("event", eventName, params);
  }
}
