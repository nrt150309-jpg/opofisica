#!/usr/bin/env python3
"""
Generador estático simple para OpoFisica.
No requiere dependencias externas: junta header + contenido + footer
para cada página definida en PAGES y escribe el HTML final.
Reutilizable para añadir los ~96 artículos restantes del plan de contenido.
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

NAV_LINKS = [
    ("Policía Nacional", "policia-nacional/index.html"),
    ("Guardia Civil", "guardia-civil/index.html"),
    ("Policía Local", "policia-local/index.html"),
    ("Bomberos", "bomberos/index.html"),
    ("Preparación física", "preparacion-fisica/index.html"),
    ("Psicotécnicos", "psicotecnicos/index.html"),
    ("Academias", "academias/index.html"),
    ("Herramientas", "herramientas/calculadora-baremos.html"),
]

def rel(path_from_root: str, depth: int) -> str:
    return ("../" * depth) + path_from_root

def render_nav(depth: int, active: str = "") -> str:
    items = []
    for label, path in NAV_LINKS:
        cls = ' aria-current="page"' if path == active else ""
        items.append(f'<li><a href="{rel(path, depth)}"{cls}>{label}</a></li>')
    home = rel("index.html", depth)
    return f"""
<header class="site-header">
  <div class="container">
    <a class="logo" href="{home}">Opo<span>Física</span></a>
    <button class="nav-toggle" onclick="document.getElementById('mainNav').classList.toggle('open')" aria-label="Abrir menú">☰ Menú</button>
    <nav class="main-nav" id="mainNav">
      <ul>
        <li><a href="{home}">Inicio</a></li>
        {''.join(items)}
        <li><a href="{rel('blog/index.html', depth)}">Blog</a></li>
      </ul>
    </nav>
  </div>
</header>
"""

def render_footer(depth: int) -> str:
    home = rel("index.html", depth)
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h4>OpoFísica</h4>
        <p style="color:#cfd3e2">Preparación para oposiciones a Policía Nacional, Guardia Civil, Policía Local y Bomberos: requisitos, físico, psicotécnicos y recursos verificados.</p>
      </div>
      <div>
        <h4>Cuerpos</h4>
        <ul>
          <li><a href="{rel('policia-nacional/index.html', depth)}">Policía Nacional</a></li>
          <li><a href="{rel('guardia-civil/index.html', depth)}">Guardia Civil</a></li>
          <li><a href="{rel('policia-local/index.html', depth)}">Policía Local</a></li>
          <li><a href="{rel('bomberos/index.html', depth)}">Bomberos</a></li>
        </ul>
      </div>
      <div>
        <h4>Preparación</h4>
        <ul>
          <li><a href="{rel('preparacion-fisica/index.html', depth)}">Preparación física</a></li>
          <li><a href="{rel('psicotecnicos/index.html', depth)}">Psicotécnicos</a></li>
          <li><a href="{rel('academias/index.html', depth)}">Academias</a></li>
          <li><a href="{rel('herramientas/calculadora-baremos.html', depth)}">Calculadora de baremos</a></li>
        </ul>
      </div>
      <div>
        <h4>Sitio</h4>
        <ul>
          <li><a href="{rel('sobre-nosotros.html', depth)}">Sobre nosotros</a></li>
          <li><a href="{rel('blog/index.html', depth)}">Blog / convocatorias</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      © 2026 OpoFísica. Contenido informativo, no oficial. Verifica siempre requisitos y plazos en el BOE o boletín autonómico correspondiente antes de presentar tu solicitud.
      &nbsp;·&nbsp;<a href="{rel('aviso-legal.html', depth)}">Aviso legal</a>
      &nbsp;·&nbsp;<a href="{rel('privacidad.html', depth)}">Privacidad</a>
      &nbsp;·&nbsp;<a href="{rel('cookies.html', depth)}">Cookies</a>
    </div>
  </div>
</footer>
"""

PAGE_SHELL = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<style>
{css}
</style>
{schema}
</head>
<body>
{nav}
{content}
{footer}
</body>
</html>
"""

# El CSS se lee una vez y se incrusta directamente en cada página (en vez de
# enlazar a css/style.css con <link>), para que el diseño se vea siempre,
# aunque el usuario mueva o abra el archivo HTML suelto, sin depender de
# que el navegador cargue bien un archivo externo.
with open(os.path.join(ROOT, "css", "style.css"), encoding="utf-8") as _f:
    CSS_CONTENT = _f.read()

def build_page(rel_path: str, title: str, description: str, content: str,
                depth: int, active_nav: str = "", schema: str = "", canonical: str = ""):
    html = PAGE_SHELL.format(
        title=title,
        description=description,
        canonical=canonical or f"https://opofisica.es/{rel_path}",
        css=CSS_CONTENT,
        schema=schema,
        nav=render_nav(depth, active_nav),
        content=content,
        footer=render_footer(depth),
    )
    out_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", rel_path)

def build_sitemap_and_robots(site_url="https://opofisica.es"):
    urls = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith(("__pycache__", "."))]
        for fn in filenames:
            if fn.endswith(".html"):
                rel_path = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace(os.sep, "/")
                urls.append(f"{site_url}/{rel_path}")
    urls.sort()
    body = "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n'
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    robots = f"User-agent: *\nAllow: /\nSitemap: {site_url}/sitemap.xml\n"
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    print(f"wrote sitemap.xml ({len(urls)} urls) and robots.txt")


if __name__ == "__main__":
    import pages
    import pages_more
    import pages_final
    pages.build_all(build_page)
    pages_more.build_more(build_page)
    pages_final.build_final(build_page)
    build_sitemap_and_robots()
