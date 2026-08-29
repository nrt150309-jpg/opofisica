# -*- coding: utf-8 -*-
"""Cierre del sitio para dejarlo listo para publicar: 'Sobre nosotros'
con autoría real, índice del blog y páginas legales (aviso legal,
privacidad, cookies) necesarias antes de solicitar AdSense."""

def build_final(build_page):

    # ------------------------------------------------------------------
    # SOBRE NOSOTROS (reemplaza el placeholder)
    # ------------------------------------------------------------------
    sobre_content = """
<section class="hero">
  <div class="container">
    <nav class="breadcrumbs" style="color:#d9dcea"><a href="index.html" style="color:#d9dcea">Inicio</a> / Sobre nosotros</nav>
    <h1>Sobre OpoFísica</h1>
    <p class="lead">Un proyecto independiente para opositores a cuerpos de seguridad, sin academia detrás vendiendo curso.</p>
  </div>
</section>
<section class="block">
  <div class="container">
    <div class="author-box" style="margin-top:0">
      <div class="avatar">N</div>
      <div>
        <strong>Nauzet — fundador de OpoFísica</strong>
        <p style="margin:.2rem 0 0;color:var(--text-muted);font-size:.95rem">OpoFísica nace de una idea sencilla: la información sobre oposiciones a cuerpos de seguridad está dispersa y, muchas veces, mezclada con la venta de un curso. Este proyecto lo creo y lo mantengo yo, Nauzet, con un compromiso claro: cada dato que publicamos (requisitos, baremos, sueldos) se contrasta con la fuente oficial antes de subirse, y se revisa cada vez que sale una convocatoria nueva.</p>
      </div>
    </div>

    <h2>Por qué existe este proyecto</h2>
    <p>La mayoría de sitios sobre oposiciones a Policía Nacional, Guardia Civil, Policía Local o Bomberos pertenecen a una academia que, antes o después, te va a intentar vender su curso. Aquí no: comparamos academias con una metodología publicada, construimos herramientas gratuitas de verdad (no un email a cambio de un PDF) y cubrimos la preparación física y psicotécnica con la misma seriedad que el temario, que es donde más aspirantes se quedan fuera y menos se explica en otros sitios.</p>

    <h2>Nuestra metodología</h2>
    <p>Cada dato normativo (requisitos, plazos, baremos) se contrasta con la convocatoria oficial publicada en el BOE o boletín autonómico correspondiente antes de publicarse, y se revisa cada vez que sale una convocatoria nueva. Las comparativas de academias siguen una metodología publicada y consistente, no un ranking sin criterio. Cuando un dato no lo hemos podido verificar al 100%, lo decimos explícitamente en el propio artículo en lugar de inventarlo.</p>

    <h2>Contacto</h2>
    <p>¿Ves un dato desactualizado o un error? Escríbenos a <a href="mailto:contacto@opofisica.es">contacto@opofisica.es</a> y lo corregimos.</p>
  </div>
</section>
"""
    build_page("sobre-nosotros.html", "Sobre nosotros — OpoFísica",
               "OpoFísica es un proyecto independiente creado por Nauzet para opositores a cuerpos de seguridad, con datos verificados y sin academia detrás.",
               sobre_content, depth=0)

    # ------------------------------------------------------------------
    # BLOG / ACTUALIDAD (reemplaza el placeholder)
    # ------------------------------------------------------------------
    blog_content = """
<section class="hero">
  <div class="container">
    <nav class="breadcrumbs" style="color:#d9dcea"><a href="../index.html" style="color:#d9dcea">Inicio</a> / Blog</nav>
    <h1>Blog y actualidad</h1>
    <p class="lead">Convocatorias, cambios normativos y comparativas entre cuerpos.</p>
  </div>
</section>
<section class="block">
  <div class="container">
    <div class="grid cols-3">
      <a class="card" href="policia-nacional-vs-guardia-civil.html"><span class="tag">Comparativa</span><h3>Policía Nacional vs. Guardia Civil</h3><p>Diferencias clave: naturaleza, ámbito, requisitos, formación y sueldo.</p></a>
      <a class="card" href="../policia-nacional/convocatoria-2026.html"><span class="tag">Convocatoria</span><h3>OEP 2026: plazas y calendario</h3><p>Resumen de la Oferta de Empleo Público 2026 para Policía Nacional y Guardia Civil.</p></a>
      <a class="card" href="../academias/cuanto-cuesta-prepararse.html"><span class="tag">Guía</span><h3>Cuánto cuesta prepararse una oposición</h3><p>Rangos orientativos de gasto total, con y sin academia.</p></a>
    </div>
    <div class="panel info">Iremos añadiendo aquí un resumen mensual de convocatorias abiertas por comunidad autónoma y ayuntamiento, tal y como recoge nuestro plan de contenido.</div>
  </div>
</section>
"""
    build_page("blog/index.html", "Blog y convocatorias — OpoFísica",
               "Actualidad, convocatorias y comparativas entre Policía Nacional, Guardia Civil, Policía Local y Bomberos.",
               blog_content, depth=1)

    # ------------------------------------------------------------------
    # LEGAL: Aviso legal / Privacidad / Cookies
    # ------------------------------------------------------------------
    placeholder_note = """
<div class="panel info"><strong>Antes de publicar:</strong> los campos entre corchetes [ ] son obligatorios y no se pueden dejar así — complétalos con tus datos reales (identidad, forma jurídica, dirección, email) antes de que el sitio sea visible al público. Si operas como autónomo, basta con tu nombre completo, NIF y una dirección de contacto; no necesitas constituir una empresa para tener estas páginas.</div>
"""

    aviso_content = f"""
<section class="hero"><div class="container">
  <nav class="breadcrumbs" style="color:#d9dcea"><a href="index.html" style="color:#d9dcea">Inicio</a> / Aviso legal</nav>
  <h1>Aviso legal</h1>
</div></section>
<section class="block"><div class="container">
{placeholder_note}
<h2>1. Datos del titular</h2>
<p>En cumplimiento del deber de información recogido en el artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y Comercio Electrónico, se informa:</p>
<ul>
  <li><strong>Titular:</strong> Nauzet [Apellidos]</li>
  <li><strong>NIF/DNI:</strong> [completar]</li>
  <li><strong>Domicilio:</strong> [completar]</li>
  <li><strong>Email de contacto:</strong> contacto@opofisica.es</li>
  <li><strong>Dominio:</strong> opofisica.es [o el dominio finalmente elegido]</li>
</ul>
<h2>2. Objeto</h2>
<p>OpoFísica es un sitio web informativo sobre oposiciones a Policía Nacional, Guardia Civil, Policía Local y Bomberos en España. El contenido tiene carácter divulgativo y no oficial: no sustituye en ningún caso a la convocatoria oficial publicada en el BOE o boletín autonómico correspondiente.</p>
<h2>3. Condiciones de uso</h2>
<p>El acceso a este sitio web es gratuito. El usuario se compromete a hacer un uso adecuado de los contenidos y a no emplearlos para fines ilícitos. El titular no garantiza la ausencia total de errores en los contenidos, si bien se compromete a corregir cualquier error que se le comunique a la mayor brevedad.</p>
<h2>4. Propiedad intelectual</h2>
<p>Los textos, diseño y demás contenidos originales de este sitio son propiedad de su titular, salvo donde se cite expresamente otra fuente. Queda prohibida su reproducción total o parcial sin autorización.</p>
<h2>5. Publicidad y enlaces de afiliación</h2>
<p>Este sitio puede mostrar publicidad a través de Google AdSense y enlaces de afiliación (incluido el Programa de Afiliados de Amazon EU), por los que podemos recibir una comisión sin coste adicional para el usuario. Esto no condiciona nuestra valoración editorial de los productos o academias mencionados.</p>
<h2>6. Legislación aplicable</h2>
<p>Las presentes condiciones se rigen por la legislación española.</p>
</div></section>
"""
    build_page("aviso-legal.html", "Aviso legal — OpoFísica",
               "Aviso legal de OpoFísica: identificación del titular, condiciones de uso y propiedad intelectual.",
               aviso_content, depth=0)

    privacidad_content = f"""
<section class="hero"><div class="container">
  <nav class="breadcrumbs" style="color:#d9dcea"><a href="index.html" style="color:#d9dcea">Inicio</a> / Política de privacidad</nav>
  <h1>Política de privacidad</h1>
</div></section>
<section class="block"><div class="container">
{placeholder_note}
<h2>1. Responsable del tratamiento</h2>
<p>Nauzet [Apellidos], con contacto en <a href="mailto:contacto@opofisica.es">contacto@opofisica.es</a>, es responsable del tratamiento de los datos personales recogidos a través de este sitio, conforme al Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).</p>
<h2>2. Datos que recogemos</h2>
<ul>
  <li><strong>Formularios de contacto/newsletter:</strong> nombre y email que nos facilites voluntariamente.</li>
  <li><strong>Formularios de "recibe información de academias":</strong> nombre, email, provincia y oposición de interés.</li>
  <li><strong>Datos de navegación:</strong> a través de cookies y herramientas analíticas (ver <a href="cookies.html">Política de cookies</a>).</li>
</ul>
<h2>3. Finalidad</h2>
<p>Usamos tus datos para responder tus consultas, enviarte la newsletter si te suscribes (siempre con opción de baja) y, si lo aceptas expresamente en el formulario correspondiente, para ponerte en contacto con academias colaboradoras que puedan ofrecerte información sobre su curso.</p>
<h2>4. Base legal</h2>
<p>El consentimiento que prestas al rellenar cada formulario. Puedes retirarlo en cualquier momento escribiendo a nuestro email de contacto.</p>
<h2>5. Conservación</h2>
<p>Conservamos tus datos mientras exista una finalidad para su tratamiento o hasta que solicites su supresión.</p>
<h2>6. Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a <a href="mailto:contacto@opofisica.es">contacto@opofisica.es</a>. También puedes reclamar ante la <a href="https://www.aepd.es" target="_blank" rel="noopener">Agencia Española de Protección de Datos</a>.</p>
<h2>7. Terceros</h2>
<p>Usamos Google AdSense (publicidad) y podemos usar herramientas de analítica web que implican tratamiento de datos por parte de Google. Consulta la <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">política de privacidad de Google</a> para más información.</p>
</div></section>
"""
    build_page("privacidad.html", "Política de privacidad — OpoFísica",
               "Política de privacidad de OpoFísica: qué datos recogemos, con qué finalidad y cómo ejercer tus derechos RGPD.",
               privacidad_content, depth=0)

    cookies_content = f"""
<section class="hero"><div class="container">
  <nav class="breadcrumbs" style="color:#d9dcea"><a href="index.html" style="color:#d9dcea">Inicio</a> / Política de cookies</nav>
  <h1>Política de cookies</h1>
</div></section>
<section class="block"><div class="container">
{placeholder_note}
<h2>¿Qué son las cookies?</h2>
<p>Pequeños archivos que se almacenan en tu navegador al visitar una web, usados para recordar tus preferencias o para fines analíticos y publicitarios.</p>
<h2>Cookies que usamos</h2>
<table>
<tr><th>Tipo</th><th>Finalidad</th><th>¿Requiere consentimiento?</th></tr>
<tr><td>Técnicas</td><td>Funcionamiento básico del sitio (menú, formularios)</td><td>No</td></tr>
<tr><td>Analíticas</td><td>Medir visitas y comportamiento agregado (p. ej. Google Analytics)</td><td>Sí</td></tr>
<tr><td>Publicitarias (Google AdSense)</td><td>Mostrar anuncios, en algunos casos personalizados</td><td>Sí</td></tr>
</table>
<h2>Cómo gestionar las cookies</h2>
<p>Puedes aceptar, rechazar o configurar las cookies desde el panel de consentimiento que se muestra en tu primera visita, y modificar tu decisión en cualquier momento desde la configuración de tu navegador.</p>
<div class="panel info">Antes de publicar el sitio, añade un banner de consentimiento de cookies real (CMP) — esta página describe la política, pero no sustituye al banner que pide el consentimiento explícito antes de cargar cookies analíticas o publicitarias, obligatorio en España.</div>
</div></section>
"""
    build_page("cookies.html", "Política de cookies — OpoFísica",
               "Qué cookies usa OpoFísica (técnicas, analíticas y publicitarias) y cómo puedes gestionarlas.",
               cookies_content, depth=0)
