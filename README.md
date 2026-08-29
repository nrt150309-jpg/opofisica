# OpoFísica — web (versión inicial)

Web estática (HTML/CSS/JS puro, sin dependencias) generada a partir del
informe de nicho. Incluye: home, categoría Policía Nacional con el
primer artículo pilar completo ("Requisitos 2026"), una calculadora de
baremos funcional, página "Sobre nosotros" y páginas de las demás
categorías (en construcción, ya enlazadas en el menú).

## Ver la web en tu ordenador antes de publicar

1. Abre una terminal dentro de esta carpeta.
2. Ejecuta: `python3 -m http.server 8000`
3. Abre `http://localhost:8000` en el navegador.

## Publicarla gratis (0 €) con GitHub Pages

1. Crea una cuenta gratuita en https://github.com (si no tienes).
2. Crea un repositorio nuevo, público, llamado por ejemplo `opofisica`.
3. Sube todos los archivos de esta carpeta a ese repositorio (botón
   "Add file" → "Upload files", o con `git` si lo prefieres).
4. Ve a **Settings → Pages** del repositorio, en "Branch" elige
   `main` y carpeta `/ (root)`, guarda.
5. En 1-2 minutos tu web estará publicada en:
   `https://TUUSUARIO.github.io/opofisica/`

Alternativas igual de gratuitas si prefieres: **Cloudflare Pages** o
**Netlify** (arrastras la carpeta y ya está publicada, sin necesidad
de usar git).

## Cuando tengas presupuesto (dominio propio)

1. Compra `opofisica.es` (o el dominio que prefieras) en un registrador
   (~10-15 €/año).
2. En GitHub Pages: Settings → Pages → "Custom domain" → escribe tu
   dominio. GitHub te indicará el registro DNS (CNAME) que debes añadir
   en el panel de tu registrador.

## Añadir el resto del contenido (plan de 100 artículos del informe)

Todo el HTML se genera desde `pages.py` con `build.py`. Para añadir un
artículo nuevo:

1. Abre `pages.py`.
2. Copia el bloque de `pn_req_content` / `build_page(...)` de
   "Requisitos 2026" como plantilla.
3. Cambia el texto, el título, la descripción y la ruta de salida.
4. Verifica cada dato normativo (requisitos, plazos, baremos) contra
   la fuente oficial antes de publicarlo — así lo recomienda el
   informe, y es lo que de verdad diferencia este proyecto de la
   competencia.
5. Ejecuta `python3 build.py` de nuevo y sube los cambios.

## Pendiente antes de publicar en serio

- [x] "Sobre nosotros" con autoría real (Nauzet).
- [x] Aviso legal, Política de privacidad y Política de cookies
      (plantillas listas, ver siguiente punto).
- [x] `sitemap.xml` y `robots.txt` generados automáticamente.
- [ ] **Rellenar los campos entre corchetes `[ ]`** en `aviso-legal.html`,
      `privacidad.html` y `cookies.html` (apellidos, NIF, dirección) —
      son obligatorios antes de que el sitio sea público.
- [ ] Cambiar `contacto@opofisica.es` por tu email real de contacto
      (o crea ese correo cuando tengas el dominio).
- [ ] Añadir un banner de consentimiento de cookies real (CMP) antes
      de activar Google Analytics/AdSense — la página de cookies solo
      describe la política, no sustituye al banner.
- [ ] Verificar con la convocatoria oficial vigente los datos de cada
      artículo de requisitos y los baremos de la calculadora (son
      valores orientativos de referencia, no oficiales) — cada
      artículo indica su fuente y qué falta por confirmar.
- [ ] Cuando compres el dominio definitivo, actualiza `site_url` en
      `build_sitemap_and_robots()` dentro de `build.py` (ahora mismo
      usa `opofisica.es` como referencia) y vuelve a ejecutar
      `python3 build.py`.
- [ ] Sustituir los bloques `<div class="ad-slot">` por el código real
      de AdSense una vez aprobada la cuenta.

## Contenido pendiente (fuera del lanzamiento inicial)

Los **20 artículos/herramientas prioritarios** del plan de contenido
del informe están completos. Los **30 artículos secundarios** y los
**50 de expansión** (sección 5.2 y 5.3 del informe) quedan como
calendario de publicación para después del lanzamiento — así lo
recomienda el propio plan (2-3 artículos/semana los primeros meses),
en lugar de publicarlos todos de golpe sin poder verificar cada dato
con el mismo cuidado.
