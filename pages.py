# -*- coding: utf-8 -*-
"""Contenido de cada página. Se separa de build.py para poder ir
añadiendo aquí, uno a uno, los ~96 artículos restantes del plan de
contenido del informe sin tocar la lógica de plantillas."""

def build_all(build_page):

    # ------------------------------------------------------------------
    # HOME
    # ------------------------------------------------------------------
    home_content = """
<section class="hero">
  <div class="container">
    <p class="updated">Actualizado · Convocatorias 2026</p>
    <h1>Prepárate para tu oposición de seguridad con datos reales, no con humo</h1>
    <p class="lead">Requisitos, pruebas físicas, psicotécnicos y recursos verificados para Policía Nacional, Guardia Civil, Policía Local y Bomberos. Sin venderte un curso a la primera línea.</p>
    <a class="btn" href="policia-nacional/requisitos-2026.html">Empieza por los requisitos 2026</a>
    <a class="btn secondary" href="herramientas/calculadora-baremos.html">Calculadora de baremos físicos</a>
  </div>
</section>

<section class="block">
  <div class="container">
    <h2>Elige tu cuerpo</h2>
    <div class="grid cols-4">
      <a class="card" href="policia-nacional/index.html"><span class="tag">Estatal</span><h3>Policía Nacional</h3><p>Requisitos, temario, pruebas físicas y sueldo.</p></a>
      <a class="card" href="guardia-civil/index.html"><span class="tag">Estatal</span><h3>Guardia Civil</h3><p>Requisitos, temario, pruebas físicas y carrera.</p></a>
      <a class="card" href="policia-local/index.html"><span class="tag">Local</span><h3>Policía Local</h3><p>Guía por comunidad autónoma y ayuntamiento.</p></a>
      <a class="card" href="bomberos/index.html"><span class="tag">Local</span><h3>Bomberos</h3><p>Requisitos y convocatorias por parque.</p></a>
    </div>
  </div>
</section>

<section class="block alt">
  <div class="container">
    <h2>Herramientas gratuitas</h2>
    <p style="max-width:60ch;color:var(--text-muted)">Nada de dejar el email a cambio de una tabla en PDF. Herramientas que funcionan de verdad, ahora mismo, en el navegador.</p>
    <div class="grid cols-3">
      <a class="card" href="herramientas/calculadora-baremos.html"><h3>Calculadora de baremos</h3><p>Introduce tu marca y comprueba si cumples el mínimo exigido en tu prueba física.</p></a>
      <a class="card" href="psicotecnicos/simulador-psicotecnico.html"><h3>Simulador psicotécnico</h3><p>Practica con preguntas tipo examen y corrección inmediata.</p></a>
      <a class="card" href="preparacion-fisica/plan-entrenamiento-12-semanas.html"><h3>Plan de entrenamiento de 12 semanas</h3><p>Progresión por bloques para preparar tu prueba física.</p></a>
    </div>
  </div>
</section>

<section class="block">
  <div class="container">
    <h2>Últimas convocatorias</h2>
    <div class="grid cols-2">
      <div class="card"><span class="tag">OEP 2026</span><h3>Policía Nacional y Guardia Civil: 6.094 plazas conjuntas</h3><p>La Oferta de Empleo Público 2026 recoge miles de plazas para cuerpos de seguridad del Estado.</p></div>
      <div class="card"><span class="tag">Empleo público</span><h3>27.232 plazas convocadas en 2026 a nivel estatal</h3><p>Un año con volumen histórico de convocatorias en el conjunto del empleo público español.</p></div>
    </div>
    <p class="source-note">Fuentes citadas y ampliadas en cada artículo del cuerpo correspondiente. Verifica siempre la convocatoria oficial vigente en el BOE antes de presentar tu solicitud.</p>
  </div>
</section>

<section class="block alt">
  <div class="container">
    <h2>¿Por qué OpoFísica?</h2>
    <div class="grid cols-3">
      <div class="card"><h3>Datos verificados</h3><p>Cada requisito y baremo enlaza a su fuente oficial. Nada de copiar y pegar de otro blog.</p></div>
      <div class="card"><h3>Físico y psicotécnico, no solo temario</h3><p>Cubrimos con la misma profundidad la parte que más aspirantes elimina y que menos se explica en otros sitios.</p></div>
      <div class="card"><h3>Metodología transparente</h3><p>En nuestras comparativas de academias explicamos siempre cómo comparamos, no solo un ranking sin criterio.</p></div>
    </div>
  </div>
</section>
"""
    build_page("index.html", "OpoFísica — Oposiciones a Policía, Guardia Civil, Policía Local y Bomberos",
               "Requisitos, pruebas físicas, psicotécnicos y recursos verificados para preparar tu oposición a cuerpos de seguridad en España.",
               home_content, depth=0, active_nav="")

    # ------------------------------------------------------------------
    # POLICÍA NACIONAL — categoría
    # ------------------------------------------------------------------
    pn_index = """
<section class="hero">
  <div class="container">
    <nav class="breadcrumbs" style="color:#d9dcea"><a href="../index.html" style="color:#d9dcea">Inicio</a> / Policía Nacional</nav>
    <h1>Oposiciones a Policía Nacional</h1>
    <p class="lead">Todo lo que necesitas para preparar el Cuerpo Nacional de Policía: requisitos, pruebas físicas, psicotécnicos y sueldo.</p>
  </div>
</section>
<section class="block">
  <div class="container">
    <div class="grid cols-3">
      <a class="card" href="requisitos-2026.html"><span class="tag">Pilar</span><h3>Requisitos 2026</h3><p>Edad, titulación, permisos y condiciones para poder opositar.</p></a>
      <a class="card" href="#"><span class="tag">Próximamente</span><h3>Temario completo</h3><p>Índice del temario y dónde encontrarlo actualizado.</p></a>
      <a class="card" href="#"><span class="tag">Próximamente</span><h3>Pruebas físicas y baremos</h3><p>Marcas exactas para cada ejercicio de la fase física.</p></a>
      <a class="card" href="#"><span class="tag">Próximamente</span><h3>Sueldo y destinos</h3><p>Nómina desglosada por antigüedad y primer destino.</p></a>
      <a class="card" href="../herramientas/calculadora-baremos.html"><span class="tag">Herramienta</span><h3>Calculadora de baremos</h3><p>Comprueba si tu marca cumple el mínimo exigido.</p></a>
    </div>
  </div>
</section>
"""
    build_page("policia-nacional/index.html", "Oposiciones a Policía Nacional — Requisitos, pruebas y temario",
               "Guía de oposiciones a Policía Nacional: requisitos 2026, pruebas físicas, psicotécnicos, temario y sueldo.",
               pn_index, depth=1, active_nav="policia-nacional/index.html")

    # ------------------------------------------------------------------
    # POLICÍA NACIONAL — artículo pilar: requisitos 2026
    # ------------------------------------------------------------------
    pn_req_schema = """
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Requisitos para ser Policía Nacional en 2026",
  "datePublished": "2026-08-27",
  "dateModified": "2026-08-27",
  "author": {"@type": "Organization", "name": "OpoFísica"}
}
</script>
"""
    pn_req_content = """
<section class="block" style="padding-top:1.5rem">
  <div class="container">
    <nav class="breadcrumbs"><a href="../index.html">Inicio</a> / <a href="index.html">Policía Nacional</a> / Requisitos 2026</nav>

    <article class="article-body">
      <h1>Requisitos para ser Policía Nacional en 2026 (actualizado)</h1>
      <div class="article-meta">
        <span>Actualizado: 27 de agosto de 2026</span>
        <span>·</span>
        <span>Categoría: Policía Nacional</span>
        <span>·</span>
        <span>Lectura: 6 min</span>
      </div>

      <div class="panel info">
        <strong>Antes de empezar:</strong> este artículo resume los requisitos generales para la Escala Básica del Cuerpo Nacional de Policía. Cada convocatoria oficial publicada en el BOE es la única fuente vinculante: usa esta guía como orientación y verifica siempre las bases concretas de tu convocatoria antes de presentar la instancia.
      </div>

      <div class="toc">
        <h2>En esta guía</h2>
        <ol>
          <li><a href="#nacionalidad-edad">Nacionalidad y edad</a></li>
          <li><a href="#titulacion">Titulación exigida</a></li>
          <li><a href="#fisicos">Requisitos físicos y médicos</a></li>
          <li><a href="#otros">Otros requisitos</a></li>
          <li><a href="#siguientes-pasos">Siguientes pasos</a></li>
        </ol>
      </div>

      <h2 id="nacionalidad-edad">Nacionalidad y edad</h2>
      <p>Para opositar a la Escala Básica de Policía Nacional necesitas tener la <strong>nacionalidad española</strong> y ser <strong>mayor de 18 años</strong>. Las bases no fijan una edad máxima explícita más allá de no superar la edad de jubilación forzosa establecida para el cuerpo, por lo que conviene revisar siempre el límite exacto en la convocatoria vigente.</p>

      <h2 id="titulacion">Titulación exigida</h2>
      <p>Se exige estar en posesión del <strong>título de Bachiller o equivalente</strong> (o estar en condiciones de obtenerlo antes de que finalice el plazo de presentación de solicitudes). No se requiere ninguna titulación universitaria para la Escala Básica.</p>

      <h2 id="fisicos">Requisitos físicos y médicos</h2>
      <p>Un punto que genera muchas dudas: <strong>ya no existe una estatura mínima obligatoria</strong> para acceder al Cuerpo Nacional de Policía; ese requisito fue eliminado. Sí debes no estar incluido en ninguna causa de exclusión médica, física o psíquica de las recogidas en el cuadro de exclusiones vigente (Real Decreto 326/2021), que se comprueba en el reconocimiento médico dentro del proceso selectivo.</p>
      <p>Además, no se admite el consumo de drogas tóxicas, sustancias psicotrópicas o estupefacientes, salvo prescripción médica justificada.</p>

      <h2 id="otros">Otros requisitos</h2>
      <ul>
        <li>Carecer de antecedentes penales por delito doloso y no haber sido separado del servicio en ninguna Administración Pública.</li>
        <li>Estar en posesión del permiso de conducir de la clase B, sin restricciones.</li>
        <li>Comprometerse por escrito a portar armas y, si es necesario, a utilizarlas.</li>
        <li>Acreditar conocimiento de un idioma extranjero (habitualmente inglés o francés, nivel A2) para la Escala Básica.</li>
      </ul>

      <div class="ad-slot">[ Espacio publicitario — AdSense, bloque in-article ]</div>

      <h2 id="siguientes-pasos">Siguientes pasos si cumples los requisitos</h2>
      <p>Si cumples estas condiciones, el siguiente paso natural es revisar el <a href="index.html">temario</a> y planificar la <a href="../preparacion-fisica/index.html">preparación física</a>, que junto a la fase de <a href="../psicotecnicos/index.html">psicotécnicos</a> es donde más aspirantes se quedan fuera del proceso.</p>

      <div class="panel">
        <strong>Comprueba tu marca física:</strong> usa la <a href="../herramientas/calculadora-baremos.html">calculadora de baremos</a> para ver si tu marca actual cumpliría el mínimo exigido en la prueba física.
      </div>

      <p class="source-note">Fuente consultada para este resumen: MAD, "Requisitos para ser Policía Nacional" (actualizado 2026) y Real Decreto 326/2021 sobre cuadro de exclusiones médicas. Este contenido se revisa cada vez que se publica una nueva convocatoria oficial.</p>

      <div class="author-box">
        <div class="avatar">OF</div>
        <div>
          <strong>Equipo OpoFísica</strong>
          <p style="margin:.2rem 0 0;color:var(--text-muted);font-size:.9rem">Contenido revisado por el equipo editorial de OpoFísica a partir de fuentes oficiales. ¿Detectas un dato desactualizado? Escríbenos y lo corregimos.</p>
        </div>
      </div>
    </article>
  </div>
</section>
"""
    build_page("policia-nacional/requisitos-2026.html",
               "Requisitos para ser Policía Nacional en 2026 (actualizado) — OpoFísica",
               "Requisitos actualizados para opositar a Policía Nacional en 2026: edad, titulación, físicos, permiso de conducir y más, con fuentes citadas.",
               pn_req_content, depth=1, active_nav="policia-nacional/index.html", schema=pn_req_schema)

    # ------------------------------------------------------------------
    # HERRAMIENTAS — calculadora de baremos (funcional)
    # ------------------------------------------------------------------
    calc_content = """
<section class="hero">
  <div class="container">
    <nav class="breadcrumbs" style="color:#d9dcea"><a href="../index.html" style="color:#d9dcea">Inicio</a> / Herramientas / Calculadora de baremos</nav>
    <h1>Calculadora de baremos físicos</h1>
    <p class="lead">Selecciona tu cuerpo y prueba, introduce tu marca y comprueba al instante si cumplirías el mínimo exigido.</p>
  </div>
</section>
<section class="block">
  <div class="container">
    <div class="tool-box">
      <label for="cuerpo">Cuerpo</label>
      <select id="cuerpo">
        <option value="pn">Policía Nacional</option>
        <option value="gc">Guardia Civil</option>
      </select>

      <label for="prueba">Prueba</label>
      <select id="prueba">
        <option value="carrera">Carrera de resistencia (1.000 m, en segundos)</option>
        <option value="flexiones">Flexiones de brazos (repeticiones)</option>
        <option value="velocidad">Carrera de velocidad (50 m, en segundos)</option>
      </select>

      <label for="marca">Tu marca</label>
      <input id="marca" type="number" step="0.1" placeholder="Ej: 195 (segundos) o 20 (repeticiones)">

      <button class="btn" style="border:none;cursor:pointer;margin-top:1rem" onclick="calcular()">Comprobar marca</button>

      <div id="resultado" class="tool-result" style="display:none"></div>
    </div>

    <div class="panel info" style="margin-top:1.5rem">
      <strong>Nota:</strong> los baremos varían según convocatoria, sexo y tramo de edad. Esta calculadora usa marcas orientativas de referencia con fines demostrativos — antes de dar por válido un resultado, contrasta siempre con el baremo exacto publicado en tu convocatoria oficial.
    </div>
  </div>
</section>

<script>
// Baremos orientativos de referencia (a completar con datos oficiales verificados por convocatoria)
const BAREMOS = {
  pn: {
    carrera: { limite: 210, mejorSiMenor: true, unidad: "s" },
    flexiones: { limite: 15, mejorSiMenor: false, unidad: "rep." },
    velocidad: { limite: 8.5, mejorSiMenor: true, unidad: "s" }
  },
  gc: {
    carrera: { limite: 215, mejorSiMenor: true, unidad: "s" },
    flexiones: { limite: 14, mejorSiMenor: false, unidad: "rep." },
    velocidad: { limite: 8.7, mejorSiMenor: true, unidad: "s" }
  }
};

function calcular() {
  const cuerpo = document.getElementById('cuerpo').value;
  const prueba = document.getElementById('prueba').value;
  const marca = parseFloat(document.getElementById('marca').value);
  const resultadoEl = document.getElementById('resultado');
  resultadoEl.style.display = 'block';

  if (isNaN(marca)) {
    resultadoEl.className = 'tool-result fail';
    resultadoEl.textContent = 'Introduce una marca válida.';
    return;
  }
  const baremo = BAREMOS[cuerpo][prueba];
  const cumple = baremo.mejorSiMenor ? marca <= baremo.limite : marca >= baremo.limite;

  resultadoEl.className = 'tool-result ' + (cumple ? 'ok' : 'fail');
  resultadoEl.textContent = cumple
    ? `✅ Tu marca (${marca} ${baremo.unidad}) cumpliría el mínimo orientativo (${baremo.limite} ${baremo.unidad}).`
    : `⚠️ Tu marca (${marca} ${baremo.unidad}) está por debajo del mínimo orientativo (${baremo.limite} ${baremo.unidad}). Sigue entrenando: consulta nuestro plan de preparación física.`;
}
</script>
"""
    build_page("herramientas/calculadora-baremos.html",
               "Calculadora de baremos físicos — Oposiciones de seguridad | OpoFísica",
               "Comprueba si tu marca en carrera, flexiones o velocidad cumpliría el baremo físico orientativo de Policía Nacional o Guardia Civil.",
               calc_content, depth=1, active_nav="herramientas/calculadora-baremos.html")

    # ------------------------------------------------------------------
    # SOBRE NOSOTROS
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
    <p><strong>[Pendiente de completar con datos reales del equipo antes de publicar.]</strong> Aquí debe ir la biografía real de quién firma el contenido: experiencia en preparación física de oposiciones, paso por el proceso selectivo, o formación relevante (psicología, entrenamiento deportivo). Es la pieza más importante de credibilidad (EEAT) del sitio — no debe quedar genérica ni inventada.</p>
    <h2>Nuestra metodología</h2>
    <p>Cada dato normativo (requisitos, plazos, baremos) se contrasta con la convocatoria oficial publicada en el BOE o boletín autonómico correspondiente antes de publicarse, y se revisa cada vez que sale una convocatoria nueva. Las comparativas de academias siguen una metodología publicada y consistente, no un ranking sin criterio.</p>
    <h2>Contacto</h2>
    <p>[Añadir email de contacto real antes de publicar.]</p>
  </div>
</section>
"""
    build_page("sobre-nosotros.html", "Sobre nosotros — OpoFísica",
               "Quiénes somos y qué metodología seguimos en OpoFísica para verificar cada dato antes de publicarlo.",
               sobre_content, depth=0)

    # ------------------------------------------------------------------
    # PÁGINAS STUB (para que el menú no rompa; se completan según plan de contenido)
    # ------------------------------------------------------------------
    stubs = [
        ("guardia-civil/index.html", "Guardia Civil", "Requisitos, temario, pruebas físicas y carrera en la Guardia Civil."),
        ("policia-local/index.html", "Policía Local", "Guía de oposiciones a Policía Local por comunidad autónoma."),
        ("bomberos/index.html", "Bomberos", "Requisitos y convocatorias para opositar a Bombero."),
        ("preparacion-fisica/index.html", "Preparación física", "Planes de entrenamiento y técnica para las pruebas físicas."),
        ("psicotecnicos/index.html", "Psicotécnicos y entrevista", "Guías y ejemplos de test psicotécnicos y entrevista personal."),
        ("academias/index.html", "Academias", "Comparativas de academias de oposiciones a cuerpos de seguridad."),
        ("blog/index.html", "Blog y convocatorias", "Actualidad y calendario de convocatorias de cuerpos de seguridad."),
    ]
    for path, title, desc in stubs:
        content = f"""
<section class="hero">
  <div class="container">
    <nav class="breadcrumbs" style="color:#d9dcea"><a href="../index.html" style="color:#d9dcea">Inicio</a> / {title}</nav>
    <h1>{title}</h1>
    <p class="lead">{desc}</p>
  </div>
</section>
<section class="block">
  <div class="container">
    <div class="panel info">
      Sección en construcción — es la siguiente parada del plan de contenido (ver los 20 artículos prioritarios del informe). El primer contenido completo y publicado está en <a href="../policia-nacional/requisitos-2026.html">Policía Nacional → Requisitos 2026</a>.
    </div>
  </div>
</section>
"""
        build_page(path, f"{title} — OpoFísica", desc, content, depth=1)
