# Guía de Alta 100% Propia — Hotmart Productor + Mercado Pago

> Todos los ingresos son tuyos. Ya se eliminó el antiguo enlace de afiliado en `src/config/offer.ts`. Mientras pegas tus enlaces definitivos abajo, los botones de compra mandan automáticamente a tu WhatsApp con el mensaje de compra inmediata para no perder ni una venta.

---

## 1. Alta en Hotmart como PRODUCTOR (Ventas automáticas 24/7 en LatAm y EE.UU.)

1. Entra a **Hotmart → Productos → Registrar Producto → eBook / Archivo Digital**.
2. Copia y pega estos datos exactos:
   - **Nombre del Producto:** `Sistema Antojos Reales Sin Picos: 50 Recetas + 3 Bonos`
   - **Idioma:** Español (`ES`)
   - **Mercado principal:** Salud y Deportes / Alimentación y Gastronomía
   - **Descripción corta (para checkout y ficha):**
     > Vuelve a disfrutar pan de ajo, waffles, tacos crujientes, postres fríos y aguas frescas en 5 a 15 minutos sin disparar tu glucosa. Incluye 50 recetas modernas con criterio glucémico, la Guía de Supervivencia en OXXO y Taquerías, y un Plan Express de 14 Días con lista de súper.
   - **Formato de entrega:** Área de miembros / Archivos descargables → Sube el archivo:
     `deliverables/PicoCero_Sistema_Antojos_50_Recetas_PRO.pdf`
   - **Precio recomendado:** **`16.99 USD`** (Hotmart convierte automático a MXN, COP, PEN, CLP, EUR, etc.).
   - **Plazo de garantía:** **`7 días`** (obligatorio mínimo y aumenta mucho la confianza de compra).
   - **Página de Ventas:** `https://www.picocero.lat`
3. **Activa pagos locales:** Tarjeta, PayPal, OXXO (México), Efecty/PSE (Colombia).
4. **Cuando Hotmart apruebe el producto (suele ser rápido en eBooks):**
   - Ve a **Hotlinks → Link de Checkout Directo** (ej. `https://pay.hotmart.com/TU_CODIGO`).
   - Pégalo en `NEXT_PUBLIC_HOTMART_CHECKOUT_URL` en Vercel (o directo en `src/config/offer.ts`).

---

## 2. Link Directo en Mercado Pago (Para cierres sin fricción en México ~96% libres)

1. Abre tu app de **Mercado Pago → Cobrar con link de pago**.
2. Título: `PicoCero - Sistema 50 Antojos Sin Picos + 3 Bonos`.
3. Importe: **`$299.00 MXN`**.
4. Medios habilitados: Tarjeta débito/crédito, saldo Mercado Pago, OXXO / SPEI.
5. Copia el link (`https://mpago.la/XXXXXXX`) y pégalo en `NEXT_PUBLIC_MERCADOPAGO_URL` en Vercel (o directo en `src/config/offer.ts`).
6. Cuando alguien pague por Mercado Pago o SPEI, le envías directo por WhatsApp el archivo `PicoCero_Sistema_Antojos_50_Recetas_PRO.pdf` y listo.
