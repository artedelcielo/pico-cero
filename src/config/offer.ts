/**
 * Configuración centralizada de oferta 100% propia (PicoCero).
 * Cero enlaces de afiliado externos: todo el flujo va a TU checkout de Productor Hotmart
 * y a TU cierre directo por Mercado Pago / WhatsApp.
 */
export const OFFER_CONFIG = {
  siteUrl: "https://www.picocero.lat",
  productName: "Sistema Antojos Reales Sin Picos (50 Recetas + 2 Bonos)",
  // Pega aquí tu link de Productor Hotmart o Mercado Pago en Vercel (.env) o reemplaza el string cuando lo des de alta:
  hotmartCheckoutUrl:
    process.env.NEXT_PUBLIC_HOTMART_CHECKOUT_URL ||
    "https://pay.hotmart.com/E108842629M",
  mercadoPagoUrl: process.env.NEXT_PUBLIC_MERCADOPAGO_URL || "",
  originalPriceUsd: "39.99",
  currentPriceUsd: "13.99",
  originalPriceMxn: "699",
  currentPriceMxn: "299",
  discountBadge: "SISTEMA COMPLETO • 50 ANTOJOS + 2 BONOS POR $16.99 USD",
  whatsappNumber: "5212741418365",
  whatsappDefaultMessage:
    "Hola PicoCero, quiero adquirir el Sistema Completo de 50 Antojos Sin Picos + 2 Bonos ($16.99 USD / $299 MXN).",
  leadMagnetDownloadPath: "/downloads/guia-gratis-5-antojos-picocero.pdf",
  gaMeasurementId: process.env.NEXT_PUBLIC_GA_ID || "",
} as const;

export function buildWhatsAppUrl(customMessage?: string): string {
  const text = encodeURIComponent(customMessage || OFFER_CONFIG.whatsappDefaultMessage);
  return `https://wa.me/${OFFER_CONFIG.whatsappNumber}?text=${text}`;
}

export function buildHotmartCheckoutUrl(source = "picocero_web", customBaseUrl?: string): string {
  const base = customBaseUrl || OFFER_CONFIG.hotmartCheckoutUrl;
  if (!base) {
    return buildWhatsAppUrl(
      `Hola PicoCero, vengo de ${source} y quiero comprar el Sistema Completo de 50 Antojos + 2 Bonos ($16.99 USD / $299 MXN). ¿Me pasas el enlace de pago?`
    );
  }
  const separator = base.includes("?") ? "&" : "?";
  const cleanSource = source.replace(/[^a-zA-Z0-9_-]/g, "_");
  return `${base}${separator}src=${encodeURIComponent(cleanSource)}`;
}

export function buildMercadoPagoUrl(source = "picocero_mp"): string {
  if (OFFER_CONFIG.mercadoPagoUrl) {
    return OFFER_CONFIG.mercadoPagoUrl;
  }
  return buildWhatsAppUrl(
    `Hola PicoCero, quiero pagar el Kit Completo de 50 Antojos ($299 MXN) por Mercado Pago o transferencia SPEI (${source}).`
  );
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
