import type { Metadata } from "next";
import { Inter, Outfit } from "next/font/google";
import "./globals.css";
import { ShieldCheck, Sparkles } from "lucide-react";
import BioluminescentBackground from "@/components/BioluminescentBackground";
import Header from "@/components/Header";
import Link from "next/link";
import Script from "next/script";
import CookieConsent from "@/components/CookieConsent";
import WhatsAppButton from "@/components/WhatsAppButton";
import { OFFER_CONFIG } from "@/config/offer";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
});

const outfit = Outfit({
  subsets: ["latin"],
  variable: "--font-outfit",
});

export const metadata: Metadata = {
  metadataBase: new URL(OFFER_CONFIG.siteUrl),
  title: "PicoCero™ | 50 Antojos Reales Sin Picos de Azúcar (Recetario + Guías)",
  description:
    "Vuelve a disfrutar pan de ajo, waffles, tacos crujientes, postres fríos y bebidas mexicanas en 5 a 15 minutos sin disparar tu glucosa. Incluye Guía de OXXO & Taquerías y Plan de 14 Días.",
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
    <html lang="es" className={`${inter.variable} ${outfit.variable}`} suppressHydrationWarning>
      <body className="min-h-screen font-sans bg-background text-foreground flex flex-col selection:bg-primary selection:text-background">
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

        <BioluminescentBackground />

        <div className="w-full bg-primary py-2 px-4 flex items-center justify-center gap-3">
          <span className="text-background font-black text-[10px] md:text-xs uppercase tracking-[0.16em] flex items-center gap-2 text-center leading-tight">
            <Sparkles className="w-3.5 h-3.5 fill-background shrink-0" />
            {OFFER_CONFIG.discountBadge}
          </span>
        </div>

        <Header />

        <main className="flex-1 relative z-10">{children}</main>

        <footer className="border-t border-white/5 bg-slate-900/50 py-20">
          <div className="max-w-7xl mx-auto px-4 grid grid-cols-1 md:grid-cols-3 gap-16 text-sm">
            <div>
              <h3 className="font-outfit font-black text-2xl mb-6 italic text-[#10b981]">
                PicoCero™
              </h3>
              <p className="text-slate-400 leading-relaxed text-base">
                Comida real y sabor de casa adaptado para cuidar tu glucosa, sin ingredientes caros ni dietas imposibles.
              </p>
            </div>
            <div>
              <h4 className="font-black text-xs uppercase tracking-widest text-slate-400 mb-6">
                Nuestra Web
              </h4>
              <ul className="space-y-4 text-slate-400 font-bold">
                <li>
                  <Link href="/nosotros" className="hover:text-[#10b981] transition-colors">
                    Sobre Nosotros
                  </Link>
                </li>
                <li>
                  <Link href="/privacidad" className="hover:text-[#10b981] transition-colors">
                    Privacidad
                  </Link>
                </li>
                <li>
                  <Link href="/terminos" className="hover:text-[#10b981] transition-colors">
                    Términos y Condiciones
                  </Link>
                </li>
                <li>
                  <Link href="/contacto" className="hover:text-[#10b981] transition-colors">
                    Contacto
                  </Link>
                </li>
                <li>
                  <Link href="/#comprar" className="hover:text-[#10b981] transition-colors">
                    Obtener Sistema Completo
                  </Link>
                </li>
              </ul>
            </div>
            <div className="glass-card p-8 rounded-3xl border-white/5 bg-black/20">
              <h4 className="font-black text-xs uppercase tracking-widest text-[#d4af37] mb-4 flex items-center gap-2">
                <ShieldCheck className="w-4 h-4 fill-[#d4af37]" />
                Aviso Importante
              </h4>
              <p className="text-xs text-slate-400 leading-relaxed font-medium">
                PicoCero es un portal informativo de cocina práctica. No sustituye orientación médica ni nutricional personalizada; sigue siempre las indicaciones de tu médico.
              </p>
            </div>
          </div>
          <div className="max-w-7xl mx-auto px-4 mt-20 pt-10 border-t border-white/5 text-center text-[10px] text-slate-500 font-black uppercase tracking-[0.2em]">
            © 2026 PicoCero / Cocina Casera Sin Picos
          </div>
        </footer>
        <CookieConsent />
        <WhatsAppButton />
      </body>
    </html>
  );
}
