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
import SecurityShield from "@/components/SecurityShield";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
});

const outfit = Outfit({
  subsets: ["latin"],
  variable: "--font-outfit",
});

export const metadata: Metadata = {
  title: "PicoCero | Recetas ricas para vivir mejor",
  description: "Disfruta de la comida que amas sin descuidar tu azúcar. Recetas fáciles, consejos humanos y todo lo que necesitas para una vida plena.",
  verification: {
    google: "WVY5w25B8whEaxu6gM1XjsccSwRQkMpeHQQ0ua-oYMY",
  },
  other: {
    "google-adsense-account": "ca-pub-8215050790743863",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="es" className={`${inter.variable} ${outfit.variable}`} suppressHydrationWarning>
      <body className="min-h-screen font-sans bg-background text-foreground flex flex-col selection:bg-primary selection:text-background select-none">
        <Script 
          async 
          src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8215050790743863" 
          crossOrigin="anonymous"
          strategy="afterInteractive"
        />
        <BioluminescentBackground />
        
        <div className="w-full bg-primary py-1.5 md:py-2 px-4 flex items-center justify-center gap-4 animate-pulse-soft">
          <span className="text-background font-black text-[9px] md:text-[10px] uppercase tracking-[0.2em] flex items-center gap-2 text-center leading-none">
            <Sparkles className="w-3 h-3 fill-background shrink-0" /> 
            65% DCTO EN EL RECETARIO MAESTRO — ÚLTIMAS HORAS
          </span>
        </div>

        <Header />

        <main className="flex-1 relative z-10">
          {children}
        </main>

        <footer className="border-t border-white/5 bg-slate-900/50 py-20">
          <div className="max-w-7xl mx-auto px-4 grid grid-cols-1 md:grid-cols-3 gap-16 text-sm">
            <div>
              <h3 className="font-outfit font-black text-2xl mb-6 italic text-[#10b981]">PicoCero™</h3>
              <p className="text-slate-500 leading-relaxed text-base">
                Estamos aquí para que vivas mejor. No se trata de prohibir, sino de aprender a comer lo que te gusta cuidando lo más importante: tu salud.
              </p>
            </div>
            <div>
              <h4 className="font-black text-xs uppercase tracking-widest text-slate-400 mb-6">Nuestra Web</h4>
              <ul className="space-y-4 text-slate-500 font-bold">
                <li><Link href="/nosotros" className="hover:text-[#10b981] transition-colors">Sobre Nosotros</Link></li>
                <li><Link href="/privacidad" className="hover:text-[#10b981] transition-colors">Privacidad</Link></li>
                <li><Link href="/terminos" className="hover:text-[#10b981] transition-colors">Términos y Condiciones</Link></li>
                <li><Link href="/contacto" className="hover:text-[#10b981] transition-colors">Contacto</Link></li>
                <li><Link href="/recetas" className="hover:text-[#10b981] transition-colors">Todas las Recetas</Link></li>
              </ul>
            </div>
            <div className="glass-card p-8 rounded-3xl border-white/5 bg-black/20">
              <h4 className="font-black text-xs uppercase tracking-widest text-[#d4af37] mb-4 flex items-center gap-2">
                <ShieldCheck className="w-4 h-4 fill-[#d4af37]" /> 
                Aviso Importante
              </h4>
              <p className="text-xs text-slate-500 leading-relaxed font-medium">
                PicoCero es un portal informativo para ayudarte en tu día a día. Recuerda que cada cuerpo es distinto y siempre debes seguir las indicaciones de tu médico de confianza.
              </p>
            </div>
          </div>
          <div className="max-w-7xl mx-auto px-4 mt-20 pt-10 border-t border-white/5 text-center text-[10px] text-slate-600 font-black uppercase tracking-[0.2em]">
            © 2026 PicoCero / Recetas con Amor
          </div>
        </footer>
        <CookieConsent />
        <WhatsAppButton />
        <SecurityShield />
      </body>
    </html>
  );
}


