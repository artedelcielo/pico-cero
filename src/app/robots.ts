import { MetadataRoute } from 'next';
import { OFFER_CONFIG } from '@/config/offer';

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: '*',
        allow: '/',
        disallow: ['/api/', '/_next/', '/private/'],
      },
    ],
    sitemap: `${OFFER_CONFIG.siteUrl}/sitemap.xml`,
  };
}
