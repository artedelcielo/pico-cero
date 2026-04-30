import fs from 'fs';
import path from 'path';

const BASE_URL = 'https://picocero.lat';

// Función para obtener todas las rutas MDX
function getMdxRoutes(dir, routes = []) {
    const files = fs.readdirSync(dir);

    files.forEach(file => {
        const filePath = path.join(dir, file);
        const stat = fs.statSync(filePath);

        if (stat.isDirectory()) {
            getMdxRoutes(filePath, routes);
        } else if (file === 'page.mdx') {
            // Convertir la ruta del sistema de archivos a una URL
            let route = filePath
                .replace(path.join(process.cwd(), 'src/app'), '')
                .replace('/page.mdx', '')
                .replace(/\\/g, '/');
            
            if (route) {
                routes.push(route);
            }
        }
    });

    return routes;
}

// Rutas estáticas principales
const staticRoutes = [
    '',
    '/recetas',
    '/nosotros',
    '/privacidad',
    '/terminos',
    '/contacto'
];

async function generateSitemap() {
    const recipesDir = path.join(process.cwd(), 'src/app/recetas');
    const recipeRoutes = getMdxRoutes(recipesDir);
    
    const allRoutes = [...staticRoutes, ...recipeRoutes];
    
    const sitemap = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    ${allRoutes.map(route => `
    <url>
        <loc>${BASE_URL}${route}</loc>
        <lastmod>${new Date().toISOString().split('T')[0]}</lastmod>
        <changefreq>${route === '' ? 'daily' : 'monthly'}</changefreq>
        <priority>${route === '' ? '1.0' : (route.includes('recetas/') ? '0.8' : '0.5')}</priority>
    </url>`).join('')}
</urlset>`;

    fs.writeFileSync(path.join(process.cwd(), 'public/sitemap.xml'), sitemap);
    console.log(`Sitemap generado con ${allRoutes.length} rutas.`);
}

generateSitemap();
