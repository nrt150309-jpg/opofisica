# -*- coding: utf-8 -*-
"""Segunda tanda de contenido: el resto de los 20 artículos prioritarios
del plan del informe, más el simulador psicotécnico y la actualización
de los índices de categoría con enlaces reales."""

def article_shell(crumbs_html, title, meta_extra, body_html, source_note, depth):
    up = "../" * depth
    return f"""
<section class="block" style="padding-top:1.5rem">
  <div class="container">
    <nav class="breadcrumbs">{crumbs_html}</nav>
    <article class="article-body">
      <h1>{title}</h1>
      <div class="article-meta">
        <span>Actualizado: 27 de agosto de 2026</span>
        <span>·</span>
        <span>{meta_extra}</span>
      </div>
      {body_html}
      <p class="source-note">{source_note}</p>
    </article>
  </div>
</section>
"""

def build_more(build_page):
    up1 = "../"

    # ==================================================================
    # 1. Oposiciones Policía Nacional 2026: requisitos, plazas y fechas
    # ==================================================================
    body = """
<div class="panel info">Esta página resume el panorama general de la convocatoria (plazas, calendario, fases). Para el detalle de cada requisito, ve a <a href="requisitos-2026.html">Requisitos 2026</a>; para las marcas físicas, a <a href="pruebas-fisicas.html">Pruebas físicas</a>.</div>
<h2>Plazas convocadas</h2>
<p>La Oferta de Empleo Público (OEP) 2026 recoge un bloque conjunto de <strong>6.094 plazas</strong> para Policía Nacional y Guardia Civil, en un año que varias academias y medios describen como de volumen histórico dentro del empleo público español (más de 27.000 plazas convocadas en el conjunto de la Administración). El reparto exacto entre ambos cuerpos y por escalas se fija en cada convocatoria específica publicada en el BOE.</p>
<h2>Fases del proceso selectivo</h2>
<ol>
  <li><strong>Primera fase de oposición:</strong> examen de conocimientos tipo test.</li>
  <li><strong>Pruebas físicas:</strong> circuito de agilidad, fuerza de tren superior y resistencia (ver detalle en la página de pruebas físicas).</li>
  <li><strong>Pruebas psicotécnicas y de personalidad.</strong></li>
  <li><strong>Reconocimiento médico.</strong></li>
  <li><strong>Entrevista personal</strong> (en algunas convocatorias).</li>
  <li><strong>Curso selectivo</strong> en el Centro de Formación antes de la incorporación definitiva.</li>
</ol>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<h2>Calendario orientativo</h2>
<p>El calendario exacto (apertura de instancias, fecha de examen) varía cada año y se publica junto a la convocatoria oficial. Recomendamos consultar directamente el <a href="https://www.boe.es" target="_blank" rel="noopener">Boletín Oficial del Estado</a> y activar avisos, en lugar de fiarte de fechas de años anteriores.</p>
"""
    build_page("policia-nacional/convocatoria-2026.html",
               "Oposiciones Policía Nacional 2026: plazas, fases y calendario — OpoFísica",
               "Plazas convocadas, fases del proceso selectivo y calendario orientativo de la oposición a Policía Nacional 2026.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Policía Nacional</a> / Convocatoria 2026',
                              "Oposiciones Policía Nacional 2026: plazas, fases y calendario",
                              "Categoría: Policía Nacional", body,
                              "Datos de plazas: OEP 2026 (fuentes citadas en la sección de investigación del proyecto). Verifica siempre la convocatoria oficial vigente antes de inscribirte.", 1),
               depth=1, active_nav="policia-nacional/index.html")

    # ==================================================================
    # 2. Oposiciones Guardia Civil 2026: guía completa
    # ==================================================================
    body = """
<div class="panel info">Guía general de la convocatoria. Requisitos detallados en <a href="requisitos-2026.html">Requisitos 2026</a>, marcas físicas en <a href="pruebas-fisicas.html">Pruebas físicas</a>.</div>
<h2>Plazas y contexto de la convocatoria</h2>
<p>La Guardia Civil comparte con Policía Nacional el bloque de <strong>6.094 plazas</strong> de la OEP 2026 para cuerpos de seguridad del Estado. A diferencia de Policía Nacional, la Guardia Civil es un instituto armado de naturaleza militar, lo que afecta a algunos requisitos de acceso (ver comparativa en <a href="../blog/policia-nacional-vs-guardia-civil.html">diferencias entre ambos cuerpos</a>).</p>
<h2>Fases del proceso</h2>
<ol>
  <li>Examen de conocimientos.</li>
  <li>Pruebas físicas.</li>
  <li>Pruebas psicotécnicas.</li>
  <li>Reconocimiento médico (más exigente que en Policía Nacional al ser instituto militar).</li>
  <li>Periodo de formación en la Academia de Guardias de Baeza (Escala de Cabos y Guardias).</li>
</ol>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<h2>Dónde seguir la convocatoria oficial</h2>
<p>La convocatoria y sus bases se publican en el BOE y en la sede del Ministerio del Interior. No te fíes de calendarios de años anteriores replicados sin fecha en otros sitios.</p>
"""
    build_page("guardia-civil/convocatoria-2026.html",
               "Oposiciones Guardia Civil 2026: guía completa — OpoFísica",
               "Guía de la convocatoria a Guardia Civil 2026: plazas, fases del proceso selectivo y dónde consultar el calendario oficial.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Guardia Civil</a> / Convocatoria 2026',
                              "Oposiciones Guardia Civil 2026: guía completa", "Categoría: Guardia Civil", body,
                              "Datos de plazas: OEP 2026. Verifica siempre la convocatoria oficial vigente antes de inscribirte.", 1),
               depth=1, active_nav="guardia-civil/index.html")

    # ==================================================================
    # 4. Requisitos Guardia Civil 2026
    # ==================================================================
    body = """
<div class="toc"><h2>En esta guía</h2><ol>
<li><a href="#nacionalidad-edad">Nacionalidad y edad</a></li>
<li><a href="#titulacion">Titulación</a></li>
<li><a href="#fisicos">Estatura y requisitos físicos</a></li>
<li><a href="#otros">Otros requisitos</a></li>
</ol></div>
<h2 id="nacionalidad-edad">Nacionalidad y edad</h2>
<p>Se exige <strong>nacionalidad española</strong> y tener cumplidos <strong>18 años</strong>, con un límite superior orientativo en torno a los <strong>40 años</strong> (el límite exacto lo fija cada convocatoria).</p>
<h2 id="titulacion">Titulación</h2>
<p>Se pide estar en posesión del título de <strong>Graduado en ESO o equivalente</strong> — un nivel de titulación menor que el exigido en Policía Nacional (Bachiller).</p>
<h2 id="fisicos">Estatura y requisitos físicos</h2>
<p>A diferencia de Policía Nacional, la Guardia Civil <strong>sí mantiene una estatura mínima orientativa</strong>: en torno a 1,60 m para hombres y 1,55 m para mujeres, aunque esta cifra debe confirmarse en cada convocatoria, ya que como instituto de naturaleza militar aplica su propio cuadro de exclusiones médicas. Debes superar además evaluaciones de visión, audición, movilidad y estabilidad cardiovascular.</p>
<h2 id="otros">Otros requisitos</h2>
<ul>
  <li>Carecer de antecedentes penales y no haber sido separado de ninguna Administración Pública.</li>
  <li>Permiso de conducir de clase B.</li>
  <li>Comprometerse por escrito a portar y usar armas cuando sea necesario.</li>
  <li>No haber sido expulsado de centros de formación militares o de seguridad.</li>
</ul>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<div class="panel">Si cumples los requisitos, el siguiente paso es revisar las <a href="pruebas-fisicas.html">pruebas físicas y baremos</a> y comprobar tu marca con la <a href="../herramientas/calculadora-baremos.html">calculadora</a>.</div>
"""
    build_page("guardia-civil/requisitos-2026.html",
               "Requisitos para ser Guardia Civil en 2026 (actualizado) — OpoFísica",
               "Requisitos actualizados para opositar a Guardia Civil en 2026: edad, titulación, estatura y requisitos físicos, con fuentes citadas.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Guardia Civil</a> / Requisitos 2026',
                              "Requisitos para ser Guardia Civil en 2026 (actualizado)", "Categoría: Guardia Civil", body,
                              "Fuente consultada: MAD, \"Requisitos para ser Guardia Civil\" (actualizado 2026). La estatura mínima y el límite de edad exacto deben confirmarse en cada convocatoria oficial.", 1),
               depth=1, active_nav="guardia-civil/index.html")

    # ==================================================================
    # 5. Pruebas físicas Policía Nacional
    # ==================================================================
    body = """
<p>El examen físico de Policía Nacional (Escala Básica) consta de tres pruebas eliminatorias. No se puede sacar cero en ninguna de ellas.</p>
<table>
<tr><th>Prueba</th><th>Qué mide</th><th>Marca para nota máxima (10) — hombres</th><th>Marca para nota máxima (10) — mujeres</th></tr>
<tr><td>Circuito de agilidad</td><td>Coordinación, rapidez y reacción</td><td>≤ 8,2 s</td><td>≤ 9,3 s</td></tr>
<tr><td>Fuerza de tren superior</td><td>Dominadas (hombres) / suspensión en barra (mujeres)</td><td>≥ 17 dominadas</td><td>≥ 95 s en suspensión</td></tr>
<tr><td>Carrera de resistencia (1.000 m)</td><td>Capacidad aeróbica</td><td>≤ 2:54 min</td><td>≤ 3:24 min</td></tr>
</table>
<div class="panel info">Estas marcas corresponden a la puntuación máxima (10); existe una marca mínima de aprobado, más baja, que varía según la convocatoria y el tramo de edad. Confírmala siempre en las bases oficiales antes de planificar tu entrenamiento con precisión de examen.</div>
<div class="ad-slot">[ Espacio publicitario — AdSense / afiliación material deportivo ]</div>
<h2>Cómo prepararte</h2>
<p>Las tres pruebas exigen trabajo combinado de velocidad-agilidad, fuerza de tirón (dominadas) y resistencia aeróbica. Consulta nuestro <a href="../preparacion-fisica/plan-entrenamiento-12-semanas.html">plan de entrenamiento de 12 semanas</a> y comprueba tu progreso con la <a href="../herramientas/calculadora-baremos.html">calculadora de baremos</a>.</p>
"""
    build_page("policia-nacional/pruebas-fisicas.html",
               "Pruebas físicas de la Policía Nacional: baremos y marcas — OpoFísica",
               "Las tres pruebas físicas de Policía Nacional (circuito de agilidad, fuerza y resistencia) con las marcas para la puntuación máxima, hombres y mujeres.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Policía Nacional</a> / Pruebas físicas',
                              "Pruebas físicas de la Policía Nacional: baremos y marcas", "Categoría: Preparación física", body,
                              "Fuente consultada: MAD, \"¿Cómo son las pruebas físicas de Policía Nacional?\" (actualizado 2026). Las marcas mínimas de aprobado (distintas de la nota máxima aquí mostrada) deben verificarse en la convocatoria vigente.", 1),
               depth=1, active_nav="policia-nacional/index.html")

    # ==================================================================
    # 6. Pruebas físicas Guardia Civil
    # ==================================================================
    body = """
<p>La batería física de Guardia Civil es similar en concepto a la de Policía Nacional (agilidad, fuerza, resistencia), pero con marcas y estructura de puntuación propias, fijadas en su convocatoria específica.</p>
<div class="panel info">A diferencia de Policía Nacional, no hemos podido verificar en esta investigación una tabla pública de marcas exactas y consistente para Guardia Civil equivalente a la de Policía Nacional. En lugar de publicar cifras sin confirmar, te remitimos a las bases oficiales de la convocatoria vigente y a fuentes especializadas como referencia mientras completamos la verificación: <a href="https://oposicionesia.com/blog/pruebas-fisicas-guardia-civil-2026-marcas-baremo-entrenamiento" target="_blank" rel="noopener">ejemplo de tabla de marcas (fuente externa, contrastar con el BOE)</a>.</div>
<h2>Estructura habitual de la prueba</h2>
<ul>
  <li>Prueba de velocidad / circuito.</li>
  <li>Prueba de fuerza (dominadas o equivalente).</li>
  <li>Prueba de resistencia (carrera de media distancia).</li>
  <li>En algunas convocatorias, prueba de natación.</li>
</ul>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<h2>Cómo prepararte</h2>
<p>Usa el mismo <a href="../preparacion-fisica/plan-entrenamiento-12-semanas.html">plan de entrenamiento de 12 semanas</a> que para Policía Nacional: la base física exigida (agilidad, fuerza de tirón, resistencia) es equivalente aunque las marcas exactas difieran.</p>
"""
    build_page("guardia-civil/pruebas-fisicas.html",
               "Pruebas físicas de la Guardia Civil: estructura y preparación — OpoFísica",
               "Estructura de la prueba física de Guardia Civil y cómo prepararla, con remisión a fuentes oficiales para las marcas exactas vigentes.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Guardia Civil</a> / Pruebas físicas',
                              "Pruebas físicas de la Guardia Civil", "Categoría: Preparación física", body,
                              "Pendiente de verificación directa con tabla oficial de baremos por convocatoria — este artículo se actualizará en cuanto se confirme la tabla vigente con la fuente primaria.", 1),
               depth=1, active_nav="guardia-civil/index.html")

    # ==================================================================
    # 7. Diferencias entre Policía Nacional y Guardia Civil
    # ==================================================================
    body = """
<table>
<tr><th></th><th>Policía Nacional</th><th>Guardia Civil</th></tr>
<tr><td>Naturaleza</td><td>Cuerpo civil</td><td>Instituto armado de naturaleza militar</td></tr>
<tr><td>Ámbito principal</td><td>Núcleos urbanos y capitales de provincia</td><td>Zonas rurales, carreteras, fronteras, mar (Servicio Marítimo)</td></tr>
<tr><td>Ministerio</td><td>Interior</td><td>Interior (funciones) y Defensa (aspectos militares)</td></tr>
<tr><td>Titulación mínima</td><td>Bachiller o equivalente</td><td>ESO o equivalente</td></tr>
<tr><td>Estatura mínima</td><td>No exigida</td><td>Sí exigida (orientativa, verificar convocatoria)</td></tr>
<tr><td>Centro de formación</td><td>Escuela Nacional de Policía (Ávila)</td><td>Academia de Guardias de Baeza (Jaén)</td></tr>
<tr><td>Sueldo base inicial (bruto aprox.)</td><td>~2.000-2.100 €/mes</td><td>~1.800-1.900 € netos/mes primer año</td></tr>
</table>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<h2>¿Cuál elegir?</h2>
<p>No hay una respuesta universal: quien prefiere trabajo en entorno urbano y no quiere vínculo con estructura militar suele inclinarse por Policía Nacional; quien busca destino rural, carretera o unidades especializadas (SEPRONA, Servicio Marítimo, Tráfico) valora más la Guardia Civil. El requisito de titulación (Bachiller vs. ESO) también condiciona la elección para quien no tiene el Bachiller.</p>
"""
    build_page("blog/policia-nacional-vs-guardia-civil.html",
               "Diferencias entre Policía Nacional y Guardia Civil: cuál elegir — OpoFísica",
               "Comparativa clara entre Policía Nacional y Guardia Civil: naturaleza, ámbito de actuación, requisitos, formación y sueldo.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Blog</a> / Policía Nacional vs. Guardia Civil',
                              "Diferencias entre Policía Nacional y Guardia Civil: cuál elegir", "Categoría: Blog / actualidad", body,
                              "Cifras de sueldo resumidas de los artículos específicos de cada cuerpo (ver Policía Nacional → Sueldo y Guardia Civil → Sueldo). Verifica siempre datos de titulación y estatura en la convocatoria vigente.", 1),
               depth=1, active_nav="")

    # ==================================================================
    # 8 y 9. Temarios
    # ==================================================================
    for path, cuerpo, crumbs_cat, nav_active in [
        ("policia-nacional/temario.html", "Policía Nacional", "policia-nacional", "policia-nacional/index.html"),
        ("guardia-civil/temario.html", "Guardia Civil", "guardia-civil", "guardia-civil/index.html"),
    ]:
        body = f"""
<p>El temario de {cuerpo} se organiza, como es habitual en oposiciones de cuerpos de seguridad, en varios bloques temáticos. La estructura exacta y el número de temas los fija cada convocatoria — el siguiente índice es una guía orientativa de los bloques que suelen aparecer:</p>
<h2>Bloques habituales</h2>
<ul>
  <li><strong>Ciencias jurídicas:</strong> Constitución Española, Derecho Penal, Derecho Procesal, Derechos Humanos.</li>
  <li><strong>Organización del Estado y de la institución:</strong> estructura de las Administraciones Públicas y del propio cuerpo.</li>
  <li><strong>Ciencias sociales:</strong> Unión Europea, sociología, actualidad.</li>
  <li><strong>Materias técnico-científicas:</strong> según cuerpo (criminalística, seguridad vial, etc.).</li>
  <li><strong>Ofimática e idioma extranjero.</strong></li>
</ul>
<div class="panel info">No publicamos aquí el temario oficial completo porque cambia con cada convocatoria y difiere entre editoriales. Descárgalo siempre de la convocatoria oficial o de una editorial especializada actualizada al año en curso.</div>
<div class="ad-slot">[ Espacio publicitario — AdSense + afiliación libros de temario ]</div>
"""
        build_page(path, f"Temario de {cuerpo} 2026: índice y estructura — OpoFísica",
                   f"Estructura orientativa del temario de {cuerpo}: bloques de ciencias jurídicas, organización institucional, ciencias sociales y materias técnicas.",
                   article_shell(f'<a href="../index.html">Inicio</a> / <a href="index.html">{cuerpo}</a> / Temario',
                                  f"Temario de {cuerpo} 2026: índice y estructura", f"Categoría: {cuerpo}", body,
                                  "Estructura orientativa basada en el formato habitual de oposiciones de cuerpos de seguridad. El temario exacto y vigente se publica siempre junto a la convocatoria oficial.", 1),
                   depth=1, active_nav=nav_active)

    # ==================================================================
    # 10. Simulador de test psicotécnico (herramienta funcional)
    # ==================================================================
    sim_body = """
<div class="tool-box">
  <p id="simIntro">5 preguntas tipo examen (series numéricas y razonamiento). Responde y comprueba tu resultado al final.</p>
  <div id="simQuestions"></div>
  <button class="btn" style="border:none;cursor:pointer" onclick="corregirSimulador()">Corregir</button>
  <div id="simResultado" class="tool-result" style="display:none"></div>
</div>
<div class="panel info" style="margin-top:1.5rem">Estas preguntas son de práctica general de razonamiento, no un extracto de ningún examen oficial. Sirven para calentar el tipo de razonamiento que se pide, no como banco de preguntas reales.</div>

<script>
const PREGUNTAS = [
  { enunciado: "1) Completa la serie: 2, 4, 8, 16, __", opciones: ["24", "32", "20", "18"], correcta: 1 },
  { enunciado: "2) Completa la serie: 1, 1, 2, 3, 5, 8, __", opciones: ["11", "12", "13", "10"], correcta: 2 },
  { enunciado: "3) ¿Qué número falta? 3, 6, 9, 12, __", opciones: ["14", "15", "16", "18"], correcta: 1 },
  { enunciado: "4) 100, 90, 81, 73, __ (diferencia decrece de 1 en 1)", opciones: ["66", "65", "64", "67"], correcta: 0 },
  { enunciado: "5) Completa: 5, 10, 20, 40, __", opciones: ["60", "70", "80", "45"], correcta: 2 }
];

function pintarPreguntas() {
  const cont = document.getElementById('simQuestions');
  cont.innerHTML = PREGUNTAS.map((p, i) => `
    <div style="margin:1.2rem 0">
      <label>${p.enunciado}</label>
      ${p.opciones.map((op, j) => `
        <label style="font-weight:400;display:flex;gap:.5rem;align-items:center;margin:.3rem 0">
          <input type="radio" name="p${i}" value="${j}"> ${op}
        </label>`).join('')}
    </div>
  `).join('');
}
pintarPreguntas();

function corregirSimulador() {
  let aciertos = 0;
  PREGUNTAS.forEach((p, i) => {
    const sel = document.querySelector(`input[name="p${i}"]:checked`);
    if (sel && parseInt(sel.value) === p.correcta) aciertos++;
  });
  const el = document.getElementById('simResultado');
  el.style.display = 'block';
  el.className = 'tool-result ' + (aciertos >= 4 ? 'ok' : 'fail');
  el.textContent = `Aciertos: ${aciertos} de 5. ` + (aciertos >= 4
    ? '¡Buen ritmo de razonamiento numérico!'
    : 'Practica series numéricas a diario 10-15 minutos: es una cuestión de entrenamiento, no de talento innato.');
}
</script>
"""
    build_page("psicotecnicos/simulador-psicotecnico.html",
               "Simulador de test psicotécnico online gratis — OpoFísica",
               "Practica gratis con 5 preguntas tipo examen de series numéricas y razonamiento, con corrección inmediata.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Psicotécnicos</a> / Simulador',
                              "Simulador de test psicotécnico online gratis", "Categoría: Psicotécnicos", sim_body,
                              "Preguntas de elaboración propia con fines de práctica; no proceden de ningún examen oficial.", 1),
               depth=1, active_nav="psicotecnicos/index.html")

    # ==================================================================
    # 11. Ejemplos de test psicotécnico de la Policía
    # ==================================================================
    body = """
<p>Los test psicotécnicos de cuerpos de seguridad suelen combinar varios tipos de prueba. Conocer el formato ayuda más que memorizar respuestas concretas (que cambian cada convocatoria):</p>
<h2>Tipos de prueba más habituales</h2>
<ul>
  <li><strong>Series numéricas y alfanuméricas:</strong> encontrar el patrón y completar la secuencia (practica en nuestro <a href="simulador-psicotecnico.html">simulador</a>).</li>
  <li><strong>Razonamiento abstracto / figuras:</strong> identificar la figura que sigue una secuencia visual.</li>
  <li><strong>Test de personalidad:</strong> cuestionarios largos (tipo 16PF o similar) que buscan perfiles de estabilidad emocional, no "aciertos".</li>
  <li><strong>Test de aptitud verbal:</strong> sinónimos, antónimos, comprensión de textos breves.</li>
  <li><strong>Test situacional:</strong> escenarios hipotéticos de actuación policial, valorando criterio y proporcionalidad de la respuesta.</li>
</ul>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<h2>Cómo se puntúa</h2>
<p>En los test de aptitud (numéricos, verbales, abstractos) suele haber una puntuación por aciertos con corrección por errores. En los test de personalidad no existe una "respuesta correcta" en el sentido clásico: se valora la coherencia de tus respuestas a lo largo de todo el cuestionario, por lo que no tiene sentido intentar "engañar" al test respondiendo de forma calculada.</p>
"""
    build_page("psicotecnicos/ejemplos-test-policia.html",
               "Ejemplos de test psicotécnico de la Policía: tipos y cómo se puntúan — OpoFísica",
               "Tipos de test psicotécnico en oposiciones de policía (series, figuras, personalidad, situacional) y cómo se puntúa cada uno.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Psicotécnicos</a> / Ejemplos de test',
                              "Ejemplos de test psicotécnico de la Policía: tipos y cómo se puntúan", "Categoría: Psicotécnicos", body,
                              "Descripción general de formatos habituales en procesos de selección de cuerpos de seguridad; el contenido exacto de cada test lo determina la empresa/organismo evaluador de cada convocatoria.", 1),
               depth=1, active_nav="psicotecnicos/index.html")

    # ==================================================================
    # 12. Plan de entrenamiento de 12 semanas
    # ==================================================================
    body = """
<p>Plan orientativo de 12 semanas para llegar en forma a las tres pruebas físicas (agilidad, fuerza de tirón, resistencia). Ajusta el volumen a tu nivel de partida y consulta a un profesional si vienes de una lesión o de una vida muy sedentaria.</p>
<table>
<tr><th>Semanas</th><th>Foco</th><th>Contenido orientativo</th></tr>
<tr><td>1-3</td><td>Base y técnica</td><td>2 sesiones/semana de carrera continua suave + técnica de dominada asistida + movilidad</td></tr>
<tr><td>4-6</td><td>Fuerza de tirón + velocidad</td><td>Progresión en dominadas (negativas, asistidas, series), sprints cortos, circuito técnico</td></tr>
<tr><td>7-9</td><td>Intensidad específica</td><td>Series de 1.000 m a ritmo objetivo, dominadas a marca, simulacro de circuito de agilidad cronometrado</td></tr>
<tr><td>10-11</td><td>Pico de forma</td><td>Simulacros completos de las 3 pruebas encadenadas, como en el examen real</td></tr>
<tr><td>12</td><td>Descarga</td><td>Reducir volumen un 40-50%, mantener intensidad baja, llegar descansado al examen</td></tr>
</table>
<div class="panel">Comprueba tu progreso en cualquier momento con la <a href="../herramientas/calculadora-baremos.html">calculadora de baremos</a>.</div>
<div class="ad-slot">[ Espacio publicitario — Afiliación material deportivo ]</div>
<h2>Material recomendado</h2>
<p>Cronómetro, barra de dominadas y calzado adecuado son la inversión con más impacto por euro invertido. Iremos publicando comparativas específicas de cada categoría de material en la sección de <a href="../academias/index.html">academias y recursos</a>.</p>
"""
    build_page("preparacion-fisica/plan-entrenamiento-12-semanas.html",
               "Plan de entrenamiento de 12 semanas para pruebas físicas de oposiciones — OpoFísica",
               "Plan orientativo de 12 semanas, por bloques, para preparar el circuito de agilidad, las dominadas y la carrera de resistencia de las oposiciones de seguridad.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Preparación física</a> / Plan de 12 semanas',
                              "Plan de entrenamiento de 12 semanas para pruebas físicas de oposiciones", "Categoría: Preparación física", body,
                              "Plan de elaboración propia con criterios generales de periodización deportiva. No sustituye la valoración de un preparador físico o médico si partes de lesión o condición médica relevante.", 1),
               depth=1, active_nav="preparacion-fisica/index.html")

    # ==================================================================
    # 13 y 14. Comparativas de academias
    # ==================================================================
    academias_pn = [
        ("Adams", "adams.es", "Gran academia multi-oposición con mucha trayectoria y contenido.", "Enfoque generalista, no específico de cuerpos de seguridad."),
        ("MAD", "mad.es", "Editorial y academia con fuerte producción de contenido informativo.", "Al ser tan grande, la atención personalizada puede variar por sede."),
        ("GeoPol", "academia-geopol.es", "Especializada en cuerpos de seguridad, trato más cercano.", "Menor volumen de contenido gratuito fuera de su curso."),
        ("Future Cops", "academiafuturecops.es", "Enfoque específico en Policía y Guardia Civil, presencial en Madrid y online.", "Cobertura geográfica presencial limitada."),
        ("Centropol", "academiacentropol.com", "Especializada en Policía Nacional y Guardia Civil.", "Poca información pública sobre resultados/aprobados."),
    ]
    academias_gc = [
        ("MAD", "mad.es", "Gran producción de contenido y materiales propios.", "Generalista dentro del mundo oposiciones."),
        ("Academia Pinto", "academiapinto.es", "Especializada en pruebas físicas de Guardia Civil.", "Foco más estrecho, menos volumen de temario propio."),
        ("Patrio", "patrio.es", "Academia específica de preparación para Guardia Civil.", "Menor tamaño que las grandes editoriales."),
        ("Academia Centro Guardia Civil", "academiacentroguardiacivil.es", "Especialización 100% en Guardia Civil.", "Cobertura geográfica y opiniones verificables limitadas."),
        ("Seras", "seras.es", "Buen detalle de plazas y convocatoria de Guardia Civil/Defensa.", "Menos volumen de contenido sobre preparación física/psicotécnica."),
    ]

    def tabla_academias(lista):
        filas = "".join(f"<tr><td>{n}</td><td>{d}</td><td>{f}</td><td>{deb}</td></tr>" for n, d, f, deb in lista)
        return f"""
<table><tr><th>Academia</th><th>Dominio</th><th>Fortalezas</th><th>A tener en cuenta</th></tr>{filas}</table>
"""

    for path, cuerpo, lista, nav_active in [
        ("academias/mejores-academias-policia-nacional.html", "Policía Nacional", academias_pn, "academias/index.html"),
        ("academias/mejores-academias-guardia-civil.html", "Guardia Civil", academias_gc, "academias/index.html"),
    ]:
        body = f"""
<div class="panel info"><strong>Metodología:</strong> esta comparativa se basa en información pública de cada academia (especialización, modalidad, presencia online) recopilada en agosto de 2026. No hemos recibido pago de ninguna de ellas por aparecer ni por su posición en la tabla. Los precios exactos cambian con frecuencia: solicita presupuesto actualizado directamente antes de decidir.</div>
{tabla_academias(lista)}
<div class="ad-slot">[ Espacio publicitario — Leads / afiliación academias ]</div>
<h2>Cómo elegir</h2>
<p>Antes de matricularte, pide siempre: (1) el temario actualizado a la convocatoria vigente, (2) si el precio incluye correcciones/tutorías o solo acceso a material, (3) opiniones verificables de antiguos alumnos, y (4) política de cancelación. No existe una "mejor academia" universal: depende de si necesitas más estructura (presencial) o más flexibilidad (online), y de tu presupuesto.</p>
"""
        build_page(path, f"Mejores academias online para {cuerpo}: comparativa — OpoFísica",
                   f"Comparativa con metodología transparente de academias de preparación para {cuerpo}: fortalezas, especialización y qué tener en cuenta.",
                   article_shell(f'<a href="../index.html">Inicio</a> / <a href="index.html">Academias</a> / {cuerpo}',
                                  f"Mejores academias online para {cuerpo}: comparativa", "Categoría: Academias", body,
                                  "Información recopilada de las webs públicas de cada academia citada. Verifica precios y condiciones actuales directamente con cada una antes de matricularte.", 1),
                   depth=1, active_nav=nav_active)

    # ==================================================================
    # 15 y 16. Sueldos
    # ==================================================================
    body_pn = """
<table>
<tr><th>Concepto (bruto)</th><th>Importe mensual aprox.</th></tr>
<tr><td>Sueldo base</td><td>861,46 €</td></tr>
<tr><td>Complemento de destino</td><td>445-520 €</td></tr>
<tr><td>Complemento específico</td><td>620 €</td></tr>
<tr><td>Trienios (cada 3 años)</td><td>30-32 €</td></tr>
<tr><td>Pagas extra (junio y diciembre)</td><td>~744,56 € cada una</td></tr>
</table>
<h2>Durante la formación y primer destino</h2>
<ul>
  <li><strong>En la academia:</strong> 1.000-1.200 €/mes brutos.</li>
  <li><strong>En prácticas en comisaría:</strong> 1.600-1.900 €/mes brutos.</li>
  <li><strong>Ya en plantilla, sin trienios:</strong> en torno a 2.000 €/mes brutos; con complementos de destino altos y especialidades, puede llegar a 2.300-2.500 €/mes brutos.</li>
</ul>
<div class="panel info">Todas las cifras son <strong>brutas</strong>; el neto depende de tu situación personal (IRPF, Seguridad Social). Los complementos varían según destino y unidad.</div>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
"""
    body_gc = """
<table>
<tr><th>Concepto (bruto)</th><th>Importe mensual aprox.</th></tr>
<tr><td>Sueldo base</td><td>861,46 €</td></tr>
<tr><td>Complemento de destino (nivel 17)</td><td>445,50 €</td></tr>
<tr><td>Complemento específico</td><td>553,31 €</td></tr>
<tr><td>Trienios (cada 3 años)</td><td>31,53 €</td></tr>
<tr><td>Pagas extra (junio y diciembre)</td><td>744,56 € cada una</td></tr>
</table>
<h2>Cifras totales orientativas</h2>
<ul>
  <li><strong>Primer año, sin antigüedad:</strong> en torno a 1.800-1.900 €/mes <strong>netos</strong>.</li>
  <li><strong>Bruto sin pagas extra ni antigüedad:</strong> ~1.860 €/mes.</li>
  <li><strong>Bruto anual general:</strong> 27.000-28.000 € (~2.300 €/mes de media).</li>
  <li><strong>Con ascenso a Suboficial:</strong> puede superar los 2.500 €/mes netos.</li>
</ul>
<div class="panel info">Cifras brutas salvo donde se indica "netos". Varían según unidad, destino y complementos específicos de cada puesto.</div>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
"""
    build_page("policia-nacional/sueldo.html",
               "Sueldo de la Policía Nacional: nómina desglosada — OpoFísica",
               "Desglose del sueldo de un Policía Nacional: sueldo base, complementos, pagas extra y cifras durante la academia y las prácticas.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Policía Nacional</a> / Sueldo',
                              "Sueldo de la Policía Nacional: nómina desglosada", "Categoría: Policía Nacional", body_pn,
                              "Fuente consultada: MAD, \"Sueldo de un Policía Nacional\" (actualizado 2026). Confirma cifras exactas de tu unidad/destino directamente en tu nómina o con tu sección de personal.", 1),
               depth=1, active_nav="policia-nacional/index.html")
    build_page("guardia-civil/sueldo.html",
               "Sueldo de la Guardia Civil: cuánto se cobra el primer año — OpoFísica",
               "Desglose del sueldo de un Guardia Civil: sueldo base, complementos, y cifras netas orientativas del primer año.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Guardia Civil</a> / Sueldo',
                              "Sueldo de la Guardia Civil: cuánto se cobra el primer año", "Categoría: Guardia Civil", body_gc,
                              "Fuente consultada: MAD, \"Sueldo de un Guardia Civil\" (actualizado 2026). Confirma cifras exactas de tu unidad/destino directamente en tu nómina o con tu sección de personal.", 1),
               depth=1, active_nav="guardia-civil/index.html")

    # ==================================================================
    # 18. Cuánto cuesta prepararse una oposición completa
    # ==================================================================
    body = """
<p>Estimación orientativa del gasto total de un opositor de cuerpos de seguridad, de principio a fin. No es una cifra fija: depende mucho de si haces preparación 100% autodidacta o con academia, y de cuántas convocatorias necesites.</p>
<table>
<tr><th>Concepto</th><th>Rango orientativo</th></tr>
<tr><td>Curso online en academia (12-18 meses)</td><td>800 € - 2.500 €</td></tr>
<tr><td>Preparación presencial con preparador físico</td><td>50 € - 100 €/mes</td></tr>
<tr><td>Libros de temario (si no van incluidos en el curso)</td><td>150 € - 400 €</td></tr>
<tr><td>Material deportivo básico (calzado, cronómetro, barra)</td><td>100 € - 300 €</td></tr>
<tr><td>Tasas de examen por convocatoria</td><td>20 € - 40 € aprox. por convocatoria</td></tr>
<tr><td>Psicólogo/preparador de entrevista (opcional, puntual)</td><td>60 € - 150 € por sesión</td></tr>
</table>
<div class="panel info">Con una preparación 100% autodidacta (sin academia) el gasto puede bajar a unos pocos cientos de euros en libros y material; con academia presencial de alta gama puede superar los 3.000 € en todo el proceso. Ninguna cifra aquí es una tarifa oficial: son rangos orientativos de mercado.</div>
<div class="ad-slot">[ Espacio publicitario — Leads academias ]</div>
<h2>¿Merece la pena pagar academia?</h2>
<p>Depende sobre todo de tu capacidad de autodisciplina y de si partes de cero en las materias. La estructura y las correcciones de una academia aceleran la preparación para muchas personas, pero no son requisito para aprobar. Consulta nuestra <a href="mejores-academias-policia-nacional.html">comparativa de academias</a> antes de decidir.</p>
"""
    build_page("academias/cuanto-cuesta-prepararse.html",
               "Cuánto cuesta prepararse una oposición de policía completa — OpoFísica",
               "Estimación orientativa del coste total de preparar una oposición de cuerpos de seguridad: academia, material, tasas y preparación física.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Academias</a> / Cuánto cuesta prepararse',
                              "Cuánto cuesta prepararse una oposición de policía completa", "Categoría: Academias", body,
                              "Rangos orientativos elaborados a partir de precios públicos habituales del sector; no son una cotización real ni de una academia concreta.", 1),
               depth=1, active_nav="academias/index.html")

    # ==================================================================
    # 19. Requisitos para ser Bombero
    # ==================================================================
    body = """
<div class="panel info"><strong>Importante:</strong> a diferencia de Policía Nacional o Guardia Civil, las oposiciones de Bombero dependen de cada ayuntamiento, diputación o comunidad autónoma — no existe una convocatoria única nacional. Los requisitos siguientes son el <strong>común denominador habitual</strong>; siempre varían en algún punto según la convocatoria concreta.</p>
<h2>Edad</h2>
<p>La normativa marco fija un mínimo de 16 años, pero en la práctica casi todas las convocatorias exigen <strong>18 años cumplidos</strong>. El límite máximo también varía por convocatoria.</p>
<h2>Nacionalidad</h2>
<p>Depende de la convocatoria: algunas exigen nacionalidad española, otras admiten a ciudadanos de la Unión Europea en las condiciones generales de acceso al empleo público.</p>
<h2>Titulación</h2>
<ul>
  <li><strong>Subgrupo C1</strong> (el más frecuente): Bachiller o Técnico de grado medio.</li>
  <li><strong>Subgrupo C2</strong> (algunas convocatorias): Graduado en ESO.</li>
</ul>
<h2>Permiso de conducir</h2>
<p>Varía entre permiso B, C o C+E según la convocatoria y el momento en que se exige (algunas lo piden para presentarte, otras para tomar posesión de la plaza).</p>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<h2>Otros requisitos habituales</h2>
<ul>
  <li>Superar pruebas físicas específicas (natación, fuerza, resistencia — ver detalle en cada convocatoria).</li>
  <li>No tener causas de exclusión médica.</li>
  <li>No haber sido separado de ninguna Administración Pública.</li>
  <li>En algunas convocatorias, estatura mínima (por ejemplo, valores en torno a 1,65 m hombres / 1,60 m mujeres se han visto en algunas bases — no es un requisito universal).</li>
</ul>
"""
    build_page("bomberos/requisitos.html",
               "Requisitos para ser Bombero en España: guía 2026 — OpoFísica",
               "Requisitos comunes para opositar a Bombero en España: edad, titulación, permiso de conducir y aviso sobre las variaciones por convocatoria.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Bomberos</a> / Requisitos',
                              "Requisitos para ser Bombero en España: guía 2026", "Categoría: Bomberos", body,
                              "Fuente consultada: formacion.ninja, \"Requisitos para ser bombero\" (actualizado 2026). Al no existir convocatoria única, verifica siempre las bases del ayuntamiento/organismo concreto al que optas.", 1),
               depth=1, active_nav="bomberos/index.html")

    # ==================================================================
    # 20. Oposiciones Policía Local: guía por comunidad autónoma
    # ==================================================================
    body = """
<div class="panel info">Al igual que en Bomberos, no existe una única convocatoria nacional de Policía Local: cada ayuntamiento (dentro del marco que fija su comunidad autónoma) publica la suya. Esta guía recoge los requisitos comunes; los detalles específicos (estatura, pruebas físicas exactas, plazo) los fija cada convocatoria local.</p>
<h2>Requisitos comunes</h2>
<ul>
  <li><strong>Nacionalidad:</strong> española.</li>
  <li><strong>Edad:</strong> mínimo 18 años; máximo, según la edad de jubilación forzosa.</li>
  <li><strong>Titulación:</strong> Graduado en ESO o equivalente.</li>
  <li><strong>Permiso de conducir:</strong> clase B como mínimo; muchas convocatorias exigen también A2 (motocicleta).</li>
  <li><strong>Sin antecedentes penales</strong> y sin haber sido separado de ninguna Administración Pública.</li>
</ul>
<h2>Lo que varía por comunidad autónoma o ayuntamiento</h2>
<p><strong>Estatura mínima:</strong> cada vez más ayuntamientos la eliminan, pero algunas convocatorias todavía exigen valores orientativos (por ejemplo, en torno a 1,65 m hombres / 1,60 m mujeres). Hay que comprobarlo convocatoria a convocatoria.</p>
<p><strong>Empadronamiento:</strong> algunos municipios exigen o puntúan estar empadronado en la localidad; otros no lo piden.</p>
<p><strong>Pruebas físicas y temario:</strong> cada comunidad autónoma tiene su propio marco (por ejemplo, distintas academias regionales de seguridad pública), por lo que las marcas físicas y el temario específico difieren de una región a otra.</p>
<div class="ad-slot">[ Espacio publicitario — AdSense ]</div>
<h2>Cómo encontrar tu convocatoria</h2>
<p>Consulta el boletín oficial de tu provincia (BOP) o comunidad autónoma, y la sede electrónica de tu ayuntamiento. Iremos añadiendo guías específicas por ciudad en esta misma sección.</p>
"""
    build_page("policia-local/requisitos-por-comunidad.html",
               "Oposiciones a Policía Local: guía por comunidad autónoma — OpoFísica",
               "Requisitos comunes de las oposiciones a Policía Local en España y qué aspectos varían según la comunidad autónoma o el ayuntamiento.",
               article_shell('<a href="../index.html">Inicio</a> / <a href="index.html">Policía Local</a> / Requisitos por comunidad',
                              "Oposiciones a Policía Local: guía por comunidad autónoma", "Categoría: Policía Local", body,
                              "Fuente consultada: MAD, \"Cómo ser Policía Local\" (actualizado 2026). Al depender de cada ayuntamiento, verifica siempre la convocatoria local concreta.", 1),
               depth=1, active_nav="policia-local/index.html")

    # ==================================================================
    # Índices de categoría actualizados con enlaces reales
    # ==================================================================
    def cat_index(titulo, desc, cards, herramienta_card=None):
        cards_html = "".join(
            f'<a class="card" href="{href}"><span class="tag">{tag}</span><h3>{h3}</h3><p>{p}</p></a>'
            for tag, href, h3, p in cards
        )
        if herramienta_card:
            cards_html += herramienta_card
        return f"""
<section class="hero">
  <div class="container">
    <nav class="breadcrumbs" style="color:#d9dcea"><a href="../index.html" style="color:#d9dcea">Inicio</a> / {titulo}</nav>
    <h1>{titulo}</h1>
    <p class="lead">{desc}</p>
  </div>
</section>
<section class="block">
  <div class="container">
    <div class="grid cols-3">{cards_html}</div>
  </div>
</section>
"""

    build_page("policia-nacional/index.html",
               "Oposiciones a Policía Nacional — Requisitos, pruebas y temario",
               "Guía de oposiciones a Policía Nacional: requisitos 2026, pruebas físicas, psicotécnicos, temario y sueldo.",
               cat_index("Oposiciones a Policía Nacional",
                         "Todo lo que necesitas para preparar el Cuerpo Nacional de Policía: requisitos, pruebas físicas, psicotécnicos y sueldo.",
                         [("Pilar", "convocatoria-2026.html", "Convocatoria 2026", "Plazas, fases del proceso y calendario."),
                          ("Pilar", "requisitos-2026.html", "Requisitos 2026", "Edad, titulación, permisos y condiciones."),
                          ("Pilar", "pruebas-fisicas.html", "Pruebas físicas y baremos", "Marcas exactas para cada ejercicio."),
                          ("Pilar", "temario.html", "Temario", "Estructura orientativa por bloques."),
                          ("Pilar", "sueldo.html", "Sueldo y nómina", "Desglose por conceptos y antigüedad."),
                          ("Herramienta", "../herramientas/calculadora-baremos.html", "Calculadora de baremos", "Comprueba si tu marca cumple el mínimo.")]),
               depth=1, active_nav="policia-nacional/index.html")

    build_page("guardia-civil/index.html",
               "Oposiciones a Guardia Civil — Requisitos, pruebas y temario",
               "Guía de oposiciones a Guardia Civil: requisitos 2026, pruebas físicas, temario y sueldo.",
               cat_index("Oposiciones a Guardia Civil",
                         "Todo lo que necesitas para preparar la Guardia Civil: requisitos, pruebas físicas, temario y sueldo.",
                         [("Pilar", "convocatoria-2026.html", "Convocatoria 2026", "Plazas, fases del proceso y calendario."),
                          ("Pilar", "requisitos-2026.html", "Requisitos 2026", "Edad, titulación, estatura y condiciones."),
                          ("Pilar", "pruebas-fisicas.html", "Pruebas físicas", "Estructura de la prueba y cómo prepararla."),
                          ("Pilar", "temario.html", "Temario", "Estructura orientativa por bloques."),
                          ("Pilar", "sueldo.html", "Sueldo y nómina", "Cifras netas y brutas orientativas."),
                          ("Comparativa", "../blog/policia-nacional-vs-guardia-civil.html", "Guardia Civil vs. Policía Nacional", "Diferencias clave entre ambos cuerpos.")]),
               depth=1, active_nav="guardia-civil/index.html")

    build_page("policia-local/index.html",
               "Oposiciones a Policía Local — Guía por comunidad autónoma",
               "Guía de oposiciones a Policía Local en España: requisitos comunes y variaciones por comunidad autónoma.",
               cat_index("Oposiciones a Policía Local",
                         "Guía de acceso a Policía Local: requisitos comunes y lo que cambia según la comunidad autónoma o el ayuntamiento.",
                         [("Pilar", "requisitos-por-comunidad.html", "Requisitos por comunidad", "Comunes y variaciones locales."),
                          ("Herramienta", "../herramientas/calculadora-baremos.html", "Calculadora de baremos", "Comprueba tu marca física.")]),
               depth=1, active_nav="policia-local/index.html")

    build_page("bomberos/index.html",
               "Oposiciones a Bombero — Requisitos y convocatorias",
               "Guía de oposiciones a Bombero en España: requisitos comunes y aviso sobre convocatorias por ayuntamiento.",
               cat_index("Oposiciones a Bombero",
                         "Requisitos y preparación para opositar a Bombero: al no haber convocatoria única, aquí tienes el marco común.",
                         [("Pilar", "requisitos.html", "Requisitos", "Edad, titulación y permiso de conducir."),
                          ("Herramienta", "../herramientas/calculadora-baremos.html", "Calculadora de baremos", "Comprueba tu marca física.")]),
               depth=1, active_nav="bomberos/index.html")

    build_page("preparacion-fisica/index.html",
               "Preparación física para oposiciones de seguridad — OpoFísica",
               "Plan de entrenamiento, técnica por prueba y material recomendado para preparar el examen físico de oposiciones.",
               cat_index("Preparación física",
                         "Planifica tu preparación física para el examen: plan de 12 semanas, técnica por ejercicio y herramientas para medir tu progreso.",
                         [("Pilar", "plan-entrenamiento-12-semanas.html", "Plan de 12 semanas", "Progresión por bloques hasta el examen."),
                          ("Herramienta", "../herramientas/calculadora-baremos.html", "Calculadora de baremos", "Comprueba si tu marca cumple el mínimo."),
                          ("Pilar", "../policia-nacional/pruebas-fisicas.html", "Marcas exactas por prueba", "Circuito, dominadas y carrera de resistencia.")]),
               depth=1, active_nav="preparacion-fisica/index.html")

    build_page("psicotecnicos/index.html",
               "Psicotécnicos y entrevista personal — OpoFísica",
               "Test psicotécnicos y entrevista personal en oposiciones de seguridad: tipos de prueba, ejemplos y simulador gratuito.",
               cat_index("Psicotécnicos y entrevista",
                         "La fase donde más aspirantes se quedan fuera, con la misma profundidad que le damos al temario.",
                         [("Herramienta", "simulador-psicotecnico.html", "Simulador de test psicotécnico", "Practica gratis con corrección inmediata."),
                          ("Pilar", "ejemplos-test-policia.html", "Ejemplos de test", "Tipos de prueba y cómo se puntúan.")]),
               depth=1, active_nav="psicotecnicos/index.html")

    build_page("academias/index.html",
               "Academias de oposiciones a cuerpos de seguridad — Comparativas | OpoFísica",
               "Comparativas con metodología transparente de academias de preparación de oposiciones a Policía Nacional, Guardia Civil y más.",
               cat_index("Academias",
                         "Comparativas con metodología transparente — sin cobrar por posición en la tabla.",
                         [("Comparativa", "mejores-academias-policia-nacional.html", "Mejores academias — Policía Nacional", "Comparativa con fortalezas y a tener en cuenta."),
                          ("Comparativa", "mejores-academias-guardia-civil.html", "Mejores academias — Guardia Civil", "Comparativa con fortalezas y a tener en cuenta."),
                          ("Guía de coste", "cuanto-cuesta-prepararse.html", "Cuánto cuesta prepararse", "Rangos orientativos de gasto total.")]),
               depth=1, active_nav="academias/index.html")
