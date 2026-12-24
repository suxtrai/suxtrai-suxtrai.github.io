# suxtrai.es

Web oficial de **SuxtrAI**: automatización del back office de pymes con IA (facturas, albaranes, presupuestos, correos y documentos). Bizkaia.

Publicada con GitHub Pages en https://suxtrai.es

## Estructura
- `index.html` — la portada (exportada de Claude Design, con SEO añadido). Incluye una copia del HTML ya montado (pre-renderizado) entre los comentarios `PRERENDER:INICIO` y `PRERENDER:FIN` para buscadores y navegadores sin JavaScript. No la edites a mano.
- `servicios/`, `aviso-legal/`, `privacidad/` — páginas generadas por `scripts/build.py`
- `scripts/build.py` — genera las páginas interiores, el `sitemap.xml` y el pre-renderizado de la portada
- `assets/site.css` — estilos de las páginas interiores
- `support.js` — runtime que renderiza la página
- `vendor/` — React, ReactDOM y Babel servidos desde el propio repo
- `assets/` — imágenes, logo, favicon e imagen para redes (og)
- `robots.txt`, `sitemap.xml` — indexación en Google
- `chatbot/` — Worker de Cloudflare que da respuestas con IA al chat de la portada (gratis; ver `chatbot/README.md`)

## Blog: panel, programación y estadísticas
- **Panel:** https://suxtrai.es/panel/ lleva al panel privado (Worker en `panel-worker/`, login con GitHub, solo la organización suxtrai). Calendario de artículos (programados, borradores y publicados) y estadísticas de Umami.
- **Editor:** dentro del panel (Sveltia CMS). «Iniciar sesión con GitHub» usa la sesión del panel, sin tokens. Cada artículo se guarda como `contenido/blog/<slug>.md`. El contenido del panel se genera en `_panel/`, que GitHub Pages no publica.
- **Programación:** un artículo sale si su fecha es hoy o anterior (hora de Madrid) y no es borrador. La acción `.github/workflows/publicar.yml` regenera la web al guardar desde el editor y cada mañana, crea la portada para redes y publica.
- Los artículos antiguos siguen en `scripts/contenido.py` (con sus figuras propias) y también respetan la fecha.
- Para la pestaña de estadísticas, poned el enlace para compartir de Umami en `UMAMI_SHARE` (`scripts/build.py`).

## Cómo contribuir
1. Crea una rama: `git checkout -b mi-cambio`
2. Haz tus cambios y pruébalos en local: `python3 -m http.server 8000` → http://localhost:8000
3. Si has cambiado textos de la portada o de las páginas, regenera:
   ```
   pip install playwright markdown pyyaml && playwright install chromium   # solo la primera vez
   python3 scripts/build.py
   ```
   Los textos de servicios y legales se editan en `scripts/build.py`, no en los HTML generados.
4. Abre un Pull Request y pide revisión a otro socio.

- `manifest.webmanifest`, `404.html`, `favicon.ico`: icono de pestaña/instalación y página de error con el isotipo.
- `assets/isotipo.svg`, `favicon.svg`, `icon-*.png`, `apple-touch-icon.png`, `og-suxtrai.jpg`: isotipo en vectorial y derivados.
