import type { Metadata } from "next";
import { Fraunces, Plus_Jakarta_Sans } from "next/font/google";
import "./globals.css";
import { ShieldCheck, Sparkles } from "lucide-react";
import Header from "@/components/Header";
import Link from "next/link";
import Script from "next/script";
import CookieConsent from "@/components/CookieConsent";
import WhatsAppButton from "@/components/WhatsAppButton";
import { OFFER_CONFIG } from "@/config/offer";

const fraunces = Fraunces({
  subsets: ["latin"],
  variable: "--font-fraunces",
  weight: ["500", "600", "700", "800"],
});

const jakarta = Plus_Jakarta_Sans({
  subsets: ["latin"],
  variable: "--font-jakarta",
  weight: ["400", "500", "600", "700", "800"],
});

export const metadata: Metadata = {
  metadataBase: new URL(OFFER_CONFIG.siteUrl),
  title: "PicoCero™ 2.0 | Sistema Antojos Reales Sin Picos de Glucosa",
  description:
    "Edición oficial 2026: 50 recetas modernas en 5–15 min (panes, tacos crujientes, postres fríos y bebidas) + Guía de OXXO & Taquerías y Plan de 14 Días. Pago seguro por Hotmart o Mercado Pago.",
  verification: {
    google: "WVY5w25B8whEaxu6gM1XjsccSwRQkMpeHQQ0ua-oYMY",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  const gaId = OFFER_CONFIG.gaMeasurementId;

  return (
    <html lang="es" className={`${fraunces.variable} ${jakarta.variable}`} suppressHydrationWarning>
      <body className="min-h-screen font-sans bg-[#FAF7F2] text-[#1C1917] flex flex-col selection:bg-[#0F291E] selection:text-white">
        {gaId && (
          <>
            <Script
              src={`https://www.googletagmanager.com/gtag/js?id=${gaId}`}
              strategy="afterInteractive"
            />
            <Script id="ga4-init" strategy="afterInteractive">
              {`window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', '${gaId}');`}
            </Script>
          </>
        )}

        {/* Announcement Bar estilo Shopify */}
        <div className="w-full bg-[#0F291E] text-[#FAF7F2] py-2.5 px-4 flex items-center justify-center gap-2.5 border-b border-[#C89B3C]/30">
          <Sparkles className="w-3.5 h-3.5 text-[#C89B3C] shrink-0" />
          <span className="text-[11px] md:text-xs font-bold tracking-[0.06em] uppercase text-center leading-tight">
            Lanzamiento PicoCero™ 2.0 • 50 Antojos + Guía OXXO &amp; Plan 14 Días • Entrega Digital Inmediata
          </span>
        </div>

        <Header />

        <main className="flex-1 relative z-10">{children}</main>

        <footer className="border-t border-[#E6DFD3] bg-[#F1EBE0]/70 py-16">
          <div className="max-w-7xl mx-auto px-4 md:px-6 grid grid-cols-1 md:grid-cols-3 gap-12 text-sm">
            <div>
              <h3 className="font-editorial font-bold text-2xl mb-4 text-[#0F291E]">
                PicoCero™ <span className="text-[#C89B3C]">2.0</span>
              </h3>
              <p className="text-[#57534E] leading-relaxed text-sm">
                Editorial gastronómica enfocada en antojos reales sin picos glucémicos, diseñada con ingredientes accesibles y criterio nutricional práctico.
              </p>
            </div>
            <div>
              <h4 className="font-extrabold text-[11px] uppercase tracking-[0.18em] text-[#78716C] mb-5">
                Tienda y Confianza
              </h4>
              <ul className="space-y-3 text-[#44403C] font-semibold">
                <li>
                  <Link href="/#comprar" className="hover:text-[#0F291E] transition-colors">
                    Obtener Sistema Completo
                  </Link>
                </li>
                <li>
                  <Link href="/#guia-gratis" className="hover:text-[#0F291E] transition-colors">
                    Guía Gratuita (5 Antojos)
                  </Link>
                </li>
                <li>
                  <Link href="/nosotros" className="hover:text-[#0F291E] transition-colors">
                    Sobre la Marca
                  </Link>
                </li>
                <li>
                  <Link href="/contacto" className="hover:text-[#0F291E] transition-colors">
                    Soporte al Cliente
                  </Link>
                </li>
                <li>
                  <Link href="/privacidad" className="hover:text-[#0F291E] transition-colors">
                    Privacidad
                  </Link>
                  {" · "}
                  <Link href="/terminos" className="hover:text-[#0F291E] transition-colors">
                    Términos
                  </Link>
                </li>
              </ul>
            </div>
            <div className="p-7 rounded-2xl bg-white border border-[#E6DFD3]">
              <h4 className="font-extrabold text-[11px] uppercase tracking-[0.16em] text-[#0F291E] mb-3 flex items-center gap-2">
                <ShieldCheck className="w-4 h-4 text-[#C89B3C]" />
                Aviso Nutricional Responsable
              </h4>
              <p className="text-xs text-[#57534E] leading-relaxed">
                PicoCero™ 2.0 es una guía digital práctica de cocina y hábitos glucémicos. No sustituye diagnóstico ni tratamiento médico profesional; consulta siempre a tu especialista.
              </p>
            </div>
          </div>
          <div className="max-w-7xl mx-auto px-4 md:px-6 mt-12 pt-8 border-t border-[#E6DFD3] flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-[#78716C] font-semibold">
            <span>© 2026 PicoCero™ • Todos los derechos reservados</span>
            <span>Pago protegido vía Hotmart &amp; Mercado Pago</span>
          </div>
        </footer>
        <CookieConsent />
        <WhatsAppButton />
      </body>
    </html>
  );
}
