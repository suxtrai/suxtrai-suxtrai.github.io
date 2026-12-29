#!/usr/bin/env python3
"""Genera las páginas estáticas de suxtrai.es.

Qué hace:
  1. Crea las páginas de servicio (/servicios/...), las legales y el sitemap.xml
     a partir de los datos de este archivo.
  2. Pre-renderiza la portada: abre index.html en un navegador sin ventana,
     copia el HTML ya montado por React y lo guarda dentro de index.html para
     que Google, Bing y los navegadores sin JavaScript vean el contenido real.

Uso (desde la raíz del repo):
    pip install playwright && playwright install chromium   # solo la primera vez
    python3 scripts/build.py              # todo
    python3 scripts/build.py --sin-prerender   # solo páginas y sitemap

Vuelve a ejecutarlo cada vez que cambies textos de la portada o de este archivo.
"""
import datetime
import hashlib
import html
import json
import re
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from contenido import ARTICULOS, BACKOFFICE, SECTORES  # noqa: E402
from visuales import resumen_html, cuerpo_con_figuras  # noqa: E402
from blog_md import articulos_md, publicable, hoy  # noqa: E402
SITE = "https://suxtrai.es"
HOY = hoy()  # fecha de Madrid: decide qué artículos programados ya se publican
# Todos los artículos (los de contenido.py y los del panel). Solo se publican los que
# tienen fecha de hoy o anterior y no son borradores; el resto se ve en /panel/.
TODOS_ARTICULOS = list(ARTICULOS) + articulos_md()
_slugs = [a["slug"] for a in TODOS_ARTICULOS]
assert len(_slugs) == len(set(_slugs)), "Hay dos artículos con el mismo slug"
ARTICULOS[:] = [a for a in TODOS_ARTICULOS if publicable(a, HOY)]
UMAMI_ID = "adb6b538-9ae7-48ce-9cd4-6067065a8fb9"

# ---------------------------------------------------------------------------
# Datos del titular para las páginas legales.
# Mientras no exista la SL, el titular es una persona física (un socio).
# Cuando se constituya, cambiad estos datos por los de la sociedad.
# ---------------------------------------------------------------------------
TITULAR = {
    "nombre": "Jon Medina",
    "nif": "",        # pendiente: CIF de la SL cuando se constituya
    "domicilio": "",  # pendiente: domicilio social de la SL
    "email": "contact@suxtrai.es",
}

# ---------------------------------------------------------------------------
# Servicios
# ---------------------------------------------------------------------------
SERVICIOS = [
    {
        "slug": "automatizacion-facturas-albaranes",
        "nav": "Facturas y albaranes",
        "title": "Programa para cruzar albaranes y facturas con IA",
        "meta": "Programa con IA que lee los albaranes y facturas de vuestros proveedores, los cruza y os avisa solo de lo que no cuadra. Para pymes de Bizkaia y España.",
        "h1": "Programa para cruzar albaranes y facturas con IA",
        "lead": "Un programa que lee los albaranes y las facturas de vuestros proveedores, los cruza entre sí y os avisa solo de lo que no cuadra. Es un software de albaranes y facturas con IA, conectado a vuestro ERP o a vuestra contabilidad, que montamos y mantenemos nosotros.",
        "card": "Lectura automática de facturas y albaranes de proveedor y cruce entre ambos para detectar diferencias.",
        "problema": [
            "En muchas empresas alguien comprueba a mano que lo que factura cada proveedor coincide con lo que realmente se entregó. Albarán por albarán, línea por línea.",
            "Como lleva tantas horas, se acaba haciendo tarde, por encima o solo cuando algo huele raro. Y ahí se escapan precios que no son los pactados, cantidades que no cuadran, portes cobrados dos veces o albaranes que nunca se llegan a facturar.",
        ],
        "hacemos": [
            "Lectura de facturas y albaranes en PDF, foto, escáner o correo electrónico.",
            "Extracción de proveedor, fecha, número, líneas, cantidades, precios, descuentos e IVA.",
            "Cruce automático entre albarán, factura y, si lo tenéis, pedido.",
            "Avisos de diferencias: precios distintos a los pactados, cantidades, duplicados y albaranes sin facturar.",
            "Exportación a vuestro programa de contabilidad, ERP o Excel.",
            "Revisión humana solo de las excepciones, con el documento original al lado.",
        ],
        "pasos": [
            ("Recogida", "Los documentos llegan como hasta ahora: por correo, escaneados o con una foto desde el móvil."),
            ("Lectura", "La IA extrae los datos de cada documento, aunque cada proveedor use un formato distinto."),
            ("Cruce", "Se comparan albaranes, facturas y pedidos, y se marcan las diferencias."),
            ("Revisión", "Veis en un panel solo lo que no cuadra y decidís. Lo correcto pasa directamente a contabilidad."),
        ],
        "para": "Empresas que reciben muchos albaranes de proveedores: obra y rehabilitación (fachadas, excavaciones, reformas, instalaciones), mantenimiento, grúas y transporte, logística y distribución, y limpieza y servicios.",
        "faq": [
            ("¿Tenemos que cambiar de programa de contabilidad?", "No. Nos adaptamos a lo que ya usáis y le pasamos los datos revisados: por integración directa, por importación o en una hoja de cálculo."),
            ("¿Y si un documento está mal escaneado o es una foto torcida?", "Se lee igualmente en la mayoría de casos. Cuando la lectura no es fiable, el documento se marca para que lo revise una persona en lugar de darlo por bueno."),
            ("¿Funciona con facturas electrónicas?", "Sí. Si un proveedor ya os envía la factura en formato electrónico, se leen directamente sus datos y el cruce es todavía más fiable."),
            ("¿Cuánto tarda en estar funcionando?", "Normalmente en dos a cuatro semanas hay un prototipo funcionando con vuestros documentos reales. La puesta en producción depende de las integraciones que haga falta."),
            ("¿Hay un programa de albaranes y facturas que se conecte con nuestro ERP?", "Sí, es justo el planteamiento. El programa se conecta con el ERP o la contabilidad que ya usáis, o exporta los datos revisados a Excel, y no hace falta que el equipo cambie de herramienta."),
            ("¿En qué se diferencia de un software de albaranes de los que ya existen?", "Muchos programas piden una plantilla por proveedor o que cambiéis vuestra forma de trabajar. Aquí la IA lee cada formato tal cual llega y lo adaptamos a vuestro caso. Aun así, con pocos albaranes al mes no siempre hace falta IA: una hoja de cálculo bien montada puede bastar."),
        ],
        "secciones": [
            ("¿Programa o servicio?", "¿Es un programa o un servicio?", [
                "Las dos cosas. Lo que recibís es una herramienta que funciona cada día: lee los albaranes y las facturas, los cruza y deja en un panel solo las diferencias, con el documento original al lado. Se conecta con vuestro ERP o con vuestro programa de contabilidad, o exporta a Excel si es lo que usáis.",
                "No es un producto de caja que os instalan y os dejan solos. Lo montamos con vuestros documentos reales, lo conectamos con lo que ya tenéis y lo mantenemos: cuando entra un proveedor nuevo o cambia un formato, lo ajustamos nosotros.",
                'Si estáis comparando opciones antes de decidir, tenéis los <a href="/blog/software-albaranes-constructoras/">criterios para elegir un software de albaranes</a> y la <a href="/blog/plantilla-excel-cruce-albaranes-facturas/">plantilla de Excel</a> para empezar sin programa.',
            ]),
        ],
        "relacionado": "correos-y-documentos",
    },
    {
        "slug": "presupuestos-facturas-automaticos",
        "nav": "Presupuestos y facturación",
        "title": "Presupuestos y facturas automáticos con IA",
        "meta": "Generamos presupuestos y facturas a partir de los datos de vuestro trabajo: partes, servicios realizados y tarifas, sin volver a teclearlos.",
        "h1": "Presupuestos y facturas automáticos",
        "lead": "Convertimos los datos de vuestro trabajo (partes, servicios realizados, mediciones y tarifas) en presupuestos y facturas listos para revisar y enviar. Sin volver a teclear nada.",
        "card": "Presupuestos y facturas creados a partir de los datos de vuestro trabajo, sin pasarlos a mano.",
        "problema": [
            "La información de cada trabajo está repartida: partes en papel, mensajes de WhatsApp, notas del móvil, hojas de cálculo. Pasarla después a un presupuesto o a una factura lleva horas.",
            "Además, en ese paso se pierden cosas: horas extra, desplazamientos o materiales que nunca se llegan a facturar, y presupuestos que salen tarde y se enfrían.",
        ],
        "hacemos": [
            "Presupuestos a partir de una descripción, una medición o las notas de una visita, con vuestras tarifas y plantillas.",
            "Facturas a partir de partes de trabajo o servicios realizados.",
            "Comprobación de que todo lo hecho se factura: horas, kilómetros, esperas, materiales.",
            "Documentos con vuestra imagen y vuestras condiciones.",
            "Conexión con vuestro programa de facturación para no duplicar datos.",
            "Seguimiento de presupuestos enviados y pendientes de respuesta.",
        ],
        "pasos": [
            ("Datos del trabajo", "El equipo registra el trabajo como le resulte más fácil: un formulario, una foto del parte o un mensaje."),
            ("Borrador automático", "Se genera el presupuesto o la factura con vuestras tarifas, conceptos y condiciones."),
            ("Revisión", "Alguien de la oficina lo revisa y lo ajusta si hace falta. Un minuto en lugar de media hora."),
            ("Envío y seguimiento", "Se emite desde vuestro programa y queda registrado para el seguimiento."),
        ],
        "para": "Empresas que facturan muchos trabajos o servicios distintos: obra y reformas, mantenimiento y servicios técnicos, grúas y transporte, estudios de arquitectura e ingeniería, y limpieza y servicios.",
        "faq": [
            ("¿Sustituye a nuestro programa de facturación?", "No. Lo alimenta. Las facturas se siguen emitiendo desde vuestro programa, que es el que debe cumplir los requisitos legales; nosotros preparamos los datos para que no tengáis que teclearlos."),
            ("¿Podemos revisar todo antes de enviarlo?", "Sí, siempre. El sistema prepara el borrador y una persona decide. Podéis automatizar más pasos cuando tengáis confianza en él."),
            ("¿Sirve si cada presupuesto es distinto?", "Sí. Precisamente la IA permite partir de descripciones libres o notas de una visita y convertirlas en partidas con vuestras tarifas."),
        ],
        "secciones": [
            ("Un ejemplo", "Un ejemplo práctico", [
                'Para ver cómo se plantea, hemos montado una demostración para una empresa de grúas y asistencia: del audio del conductor a las líneas listas para facturar, con una persona que valida siempre. Está en el <a href="/caso-practico/facturar-servicios-de-grua/">caso práctico de facturación de servicios de grúa</a>.',
            ]),
        ],
        "relacionado": "automatizacion-facturas-albaranes",
    },
    {
        "slug": "correos-y-documentos",
        "nav": "Correos y documentos",
        "title": "Clasificar correos y documentos con IA",
        "meta": "El correo de la oficina, ordenado solo: cada mensaje y cada adjunto (facturas, albaranes, pedidos, partes) se lee, se clasifica y se archiva donde toca.",
        "h1": "Correos y documentos que se clasifican solos",
        "lead": "Facturas, albaranes, pedidos, partes de trabajo, certificados y avisos llegan mezclados en el mismo buzón. Los leemos al llegar, sacamos los datos, archivamos cada documento donde toca y avisamos a quien tiene que actuar. La oficina deja de hacer de cartero.",
        "card": "Cada correo y cada adjunto leído, clasificado y archivado en su sitio, con aviso a quien le toca.",
        "problema": [
            "En la mayoría de pymes hay un buzón (administración@, info@, facturas@) por el que entra casi todo: facturas de proveedor, albaranes, pedidos de clientes, partes firmados, certificados, reclamaciones. Alguien tiene que abrir cada correo, descargar el adjunto, renombrarlo, guardarlo en su carpeta y reenviarlo a quien corresponda.",
            "Es un trabajo que no se ve, pero se come horas cada día. Y cuando hay prisa, un correo se queda sin leer, una factura vence sin que nadie la haya visto o un pedido se sirve tarde.",
        ],
        "hacemos": [
            "Lectura de cada correo entrante y de sus adjuntos: PDF, fotos, escaneos, Excel o el texto del propio correo.",
            "Clasificación por tipo: factura, albarán, pedido, presupuesto, parte de trabajo, certificado, reclamación u otro.",
            "Extracción de los datos clave: proveedor o cliente, obra o expediente, número, fecha, importe y vencimiento.",
            "Archivo automático con un nombre claro en la carpeta que toca (por proveedor, por obra, por mes), en vuestro servidor, Drive o SharePoint.",
            "Aviso o reenvío a la persona responsable, y alta directa en vuestro ERP o contabilidad cuando aplica.",
            "Bandeja de dudosos: lo que no se puede clasificar con seguridad lo revisa una persona.",
        ],
        "pasos": [
            ("Conexión", "Conectamos el buzón o buzones que usáis hoy. No cambia la dirección a la que os escriben."),
            ("Lectura", "Cada correo y cada adjunto se lee al llegar y se identifica qué es y de quién."),
            ("Archivo y aviso", "El documento se guarda con su nombre y en su carpeta, y se avisa a quien tiene que actuar."),
            ("Revisión", "Solo veis lo dudoso. Lo demás ya está donde tiene que estar, y se puede buscar en segundos."),
        ],
        "para": "Empresas con un buzón de administración que recibe muchos documentos al día: obra y rehabilitación, mantenimiento, grúas y transporte, logística, estudios de arquitectura e ingeniería, limpieza y servicios.",
        "faq": [
            ("¿Tenemos que cambiar de correo o de dirección?", "No. Nos conectamos al buzón que ya usáis (Outlook, Gmail u otro) y los proveedores y clientes siguen escribiendo donde siempre."),
            ("¿Qué pasa con los correos personales o que no son documentos?", "Se quedan como están. Solo se procesan los correos que encajan con los tipos que definamos con vosotros; el resto no se toca."),
            ("¿Dónde se guardan los documentos?", "Donde los guardáis hoy: servidor de la oficina, Google Drive, SharePoint o vuestro ERP. Nosotros nos adaptamos a vuestra estructura de carpetas."),
            ("¿Se puede combinar con el cruce de albaranes y facturas?", "Sí, y es lo habitual: el correo es la puerta de entrada y, una vez clasificadas, las facturas y los albaranes pasan directamente al cruce."),
        ],
        "relacionado": "automatizacion-facturas-albaranes",
    },
]
POR_SLUG = {s["slug"]: s for s in SERVICIOS}

E = html.escape

LOGO = ('<a class="logo" href="/" aria-label="SuxtrAI, inicio">'
        '<img src="/assets/isotipo.svg" alt="" width="30" height="32">'
        '<span>suxtr<span>AI</span></span></a>')

# Logo animado de la barra superior: el mismo SVG que usa la portada (index.html)
LOGO_NAV = '''<svg viewBox="0 0 248 64" aria-hidden="true">
        <g transform="translate(2 2) scale(.0802) translate(-278 -266)">
<g fill="none" stroke="#1d99df" stroke-width="24" stroke-linejoin="round" stroke-linecap="butt">
<path d="M629 330 L629 600" class="suxtr-edge2" pathLength="1" style="animation-delay:0.00s"/>
<path d="M441 413 L600 596" class="suxtr-edge2" pathLength="1" style="animation-delay:0.05s"/>
<path d="M337 573 L580 630" class="suxtr-edge2" pathLength="1" style="animation-delay:0.10s"/>
<path d="M776 411 L695 600" class="suxtr-edge2" pathLength="1" style="animation-delay:0.15s"/>
<path d="M901 461 L700 596" class="suxtr-edge2" pathLength="1" style="animation-delay:0.20s"/>
<path d="M633 634 L746 742" class="suxtr-edge2" pathLength="1" style="animation-delay:0.25s"/>
<path d="M927 643 L746 742" class="suxtr-edge2" pathLength="1" style="animation-delay:0.30s"/>
<path d="M895 852 L746 741" class="suxtr-edge2" pathLength="1" style="animation-delay:0.35s"/>
<path d="M752 923 L738 742" class="suxtr-edge2" pathLength="1" style="animation-delay:0.40s"/>
<path d="M593 953 L638 781 L746 742" class="suxtr-edge2" pathLength="1" style="animation-delay:0.45s"/>
</g>
<circle cx="629" cy="328" r="50" fill="#1d99df" class="suxtr-node" style="animation-delay:0.00s"/>
<circle cx="441" cy="413" r="36" fill="#1d99df" class="suxtr-node" style="animation-delay:0.04s"/>
<circle cx="773" cy="411" r="39" fill="#ffffff" class="suxtr-node" style="animation-delay:0.08s"/>
<circle cx="901" cy="461" r="41" fill="#1d99df" class="suxtr-node" style="animation-delay:0.12s"/>
<circle cx="337" cy="575" r="47" fill="#ffffff" class="suxtr-node" style="animation-delay:0.16s"/>
<circle cx="633" cy="634" r="83" fill="#1d99df" class="suxtr-node" style="animation-delay:0.20s"/>
<circle cx="746" cy="742" r="58" fill="#1d99df" class="suxtr-node" style="animation-delay:0.24s"/>
<circle cx="927" cy="643" r="38" fill="#1d99df" class="suxtr-node" style="animation-delay:0.28s"/>
<circle cx="895" cy="845" r="48" fill="#1d99df" class="suxtr-node" style="animation-delay:0.32s"/>
<circle cx="760" cy="923" r="38" fill="#ffffff" class="suxtr-node" style="animation-delay:0.36s"/>
<circle cx="590" cy="953" r="49" fill="#1d99df" class="suxtr-node" style="animation-delay:0.40s"/>
        </g>
        <text class="suxtr-word" style="animation-delay:.3s" x="68" y="45" font-family="'Space Grotesk', Helvetica, sans-serif" font-size="42" font-weight="600" letter-spacing="-1.5">
          <tspan fill="#ffffff">suxtr</tspan><tspan fill="#2f9be0">AI</tspan>
        </text>
</svg>'''


UMAMI_JS = r'''<script>
/* Eventos de Umami: dónde está el botón (zona) y clics en el correo y las redes. */
(function () {
  function zona(el) {
    if (el.closest('.suxtr-nav')) return 'cabecera';
    if (el.closest('.site-footer')) return 'pie';
    if (el.closest('.cta-band')) return 'banda-final';
    if (el.closest('.page-hero')) return 'inicio-pagina';
    return 'contenido';
  }
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('[data-umami-event]').forEach(function (a) {
      a.setAttribute('data-umami-event-zona', zona(a));
    });
  });
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || !window.umami) return;
    var h = (a.getAttribute('href') || '').toLowerCase(), ev = null;
    if (h.indexOf('mailto:') === 0) ev = 'clic-correo';
    else if (h.indexOf('linkedin.com') > -1) ev = 'clic-red-linkedin';
    else if (h.indexOf('instagram.com') > -1) ev = 'clic-red-instagram';
    else if (h.indexOf('tiktok.com') > -1) ev = 'clic-red-tiktok';
    else if (/\/\/(www\.)?(x|twitter)\.com/.test(h)) ev = 'clic-red-x';
    if (ev) window.umami.track(ev, { zona: zona(a) });
  }, true);
})();
</script>
'''


def fecha_corta(iso):
    meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    a, m, d = iso.split("-")
    return f"{int(d)} {meses[int(m) - 1]} {a}"


def menu_blog():
    """Desplegable «Blog» de la barra superior: los artículos más recientes ya publicados."""
    recientes = sorted(ARTICULOS, key=lambda x: x["fecha"], reverse=True)[:5]
    items = "".join(
        f'<a href="/blog/{a["slug"]}/"><span class="suxtr-drop-d">{fecha_corta(a["fecha"])}</span>'
        f'<span class="suxtr-drop-t">{E(a["title"])}</span></a>' for a in recientes)
    return ('<span class="suxtr-drop-h">Últimos artículos</span>' + items
            + '<a href="/blog/" class="suxtr-drop-all">Ver todos los artículos →</a>')


def menu_sectores():
    """Desplegable «Sectores»: una página por sector y, para el resto, la de back office con IA."""
    items = "".join(f'<a href="/sectores/{s["slug"]}/"><span class="suxtr-drop-t">{E(s["nav"])}</span></a>' for s in SECTORES)
    return ('<span class="suxtr-drop-h">Por sector</span>' + items
            + f'<a href="{BACKOFFICE["path"]}"><span class="suxtr-drop-d">¿Otro sector?</span>'
            '<span class="suxtr-drop-t">Back office con IA para cualquier empresa</span></a>'
            + '<a href="/sectores/" class="suxtr-drop-all">Ver todos los sectores →</a>')


MENUS = {"blog": menu_blog, "sectores": menu_sectores}
FLECHA = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'


def actualizar_menu_portada():
    """Rellena los desplegables «Sectores» y «Blog» de la barra de la portada (index.html)."""
    idx = ROOT / "index.html"
    src = idx.read_text(encoding="utf-8")
    nuevo, n = re.subn(r'(<div[^>]*data-menu="(\w+)"[^>]*>).*?(</div>)',
                       lambda m: m.group(1) + MENUS[m.group(2)]() + m.group(3), src, flags=re.S)
    if n:
        idx.write_text(nuevo, encoding="utf-8")
        print("  ✓ menús de la barra en la portada")


def barra(path):
    """Barra superior de las páginas interiores: la misma que la portada, sin el menú hamburguesa.
    Primero los apartados de la portada (en el orden en que aparecen), luego las páginas con desplegable."""
    def desplegable(href, texto, clave, actual):
        cur = ' aria-current="page"' if actual else ""
        return (f'<div class="suxtr-nav-drop"><a href="{href}"{cur} aria-haspopup="true">{texto}{FLECHA}</a>'
                f'<div class="suxtr-drop" data-menu="{clave}">{MENUS[clave]()}</div></div>')
    en_sectores = path.startswith("/sectores/") or path == BACKOFFICE["path"]
    return f"""<div class="suxtr-progress" aria-hidden="true"><div id="suxtr-progress"></div></div>
<header id="suxtr-nav" class="suxtr-nav" data-tint="0" data-theme="dark">
<a href="/" class="suxtr-logo" aria-label="SuxtrAI, inicio">{LOGO_NAV}</a>
<nav class="suxtr-nav-links" aria-label="Principal">
<a href="/#servicios">Servicios</a>
<a href="/#calculadora" class="suxtr-nav-opt">Ahorro</a>
<a href="/#metodo">Método</a>
<a href="/#equipo">Equipo</a>
<a href="/#faq" class="suxtr-nav-opt">FAQ</a>
<span class="suxtr-nav-div" aria-hidden="true"></span>
{desplegable("/sectores/", "Sectores", "sectores", en_sectores)}
{desplegable("/blog/", "Blog", "blog", path.startswith("/blog/"))}
</nav>
<div class="suxtr-nav-actions"><a href="/#contacto" class="suxtr-nav-cta" data-umami-event="cta-hablemos">Hablemos</a></div>
</header>
"""


NAV_JS = r'''<script>
/* Barra superior: transparente sobre la cabecera oscura de la página y, al bajar, teñida con el color
   de la sección que queda detrás (igual que en la portada). También mueve la barra de progreso. */
(function () {
  var nav = document.getElementById('suxtr-nav'), bar = document.getElementById('suxtr-progress'), key = '', pend = false;
  if (!nav) return;
  function update() {
    pend = false;
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight;
    if (bar) bar.style.width = (max > 0 ? Math.min(100, h.scrollTop / max * 100) : 0) + '%';
    var r = nav.getBoundingClientRect(), y = Math.max(0, r.top + r.height / 2), vw = window.innerWidth;
    var rgb = null, sobreHero = false, hits = document.elementsFromPoint(4, y);
    for (var i = 0; i < hits.length && !rgb; i++) {
      if (nav.contains(hits[i])) continue;
      if (hits[i].closest('.page-hero')) sobreHero = true;
      for (var el = hits[i]; el && el !== h; el = el.parentElement) {
        if (el.offsetWidth < vw * 0.9) continue;
        var m = getComputedStyle(el).backgroundColor.match(/[\d.]+/g);
        if (m && (m.length < 4 || +m[3] > 0.5)) { rgb = m.slice(0, 3).map(Number); break; }
      }
    }
    nav.setAttribute('data-tint', sobreHero ? '0' : '1');
    if (!rgb || rgb.join(',') === key) return;
    key = rgb.join(',');
    nav.style.setProperty('--nav-rgb', key);
    nav.setAttribute('data-theme', (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) / 255 < 0.5 ? 'dark' : 'light');
  }
  function pedir() { if (!pend) { pend = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', pedir, { passive: true });
  window.addEventListener('resize', pedir);
  window.addEventListener('load', pedir);
  update();
})();
</script>
'''


def pagina(path, title, meta, cuerpo, schema=None, indexar=True, og_type="website", og_image=None):
    canonical = SITE + path
    if len(title) > 60 and title.endswith(" | SuxtrAI"):
        title = title[: -len(" | SuxtrAI")]
    ld = ""
    for s in (schema or []):
        ld += '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + "</script>\n"
    footer_svc = "".join(f'<a href="/servicios/{s["slug"]}/">{E(s["nav"])}</a>' for s in SERVICIOS)
    footer_sec = "".join(f'<a href="/sectores/{s["slug"]}/">{E(s["nav"])}</a>' for s in SECTORES)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(meta)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{'index, follow' if indexar else 'noindex, follow'}">
<meta name="theme-color" content="#14171a">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="SuxtrAI">
<meta property="og:locale" content="es_ES">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(meta)}">
<meta property="og:image" content="{SITE}{og_image or '/assets/og-suxtrai.jpg'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&family=Space+Grotesk:wght@600&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=7">
{ld}<script defer src="https://cloud.umami.is/script.js" data-website-id="{UMAMI_ID}" data-domains="suxtrai.es,www.suxtrai.es"></script>
{UMAMI_JS}</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
{barra(path)}<main id="contenido">
{cuerpo}
</main>
<footer class="site-footer">
<div class="cols">
<div>{LOGO}<p style="margin:14px 0 0;max-width:34ch">Automatización del back office con IA: facturas, albaranes y presupuestos sin teclear. Desde Bizkaia para toda España.</p></div>
<div><p class="fh">Servicios</p>{footer_svc}</div>
<div><p class="fh">Back office</p><a href="/automatizacion-back-office/">Back office con IA</a>{footer_sec}<a href="/blog/">Blog</a></div>
<div><p class="fh">Empresa</p><a href="/#metodo">Cómo trabajamos</a><a href="/#equipo">Equipo</a><a href="/#faq">Preguntas frecuentes</a></div>
<div><p class="fh">Contacto</p><a href="mailto:contact@suxtrai.es">contact@suxtrai.es</a><a href="/#contacto">Formulario</a><a href="https://www.linkedin.com/company/suxtrai/" rel="noopener" target="_blank">LinkedIn</a><span>Bizkaia · España</span></div>
</div>
<div class="legal-bar"><span>© {datetime.date.today().year} SuxtrAI</span><span><a href="/aviso-legal/">Aviso legal</a> · <a href="/privacidad/">Privacidad</a></span></div>
</footer>
{NAV_JS}</body>
</html>
"""


def cta(titulo="¿Lo vemos con vuestro caso?", texto="Una conversación basta para saber si hay algo que merezca la pena automatizar. Si no lo hay, os lo diremos."):
    return f"""<section class="cta-band"><div class="inner">
<h2>{E(titulo)}</h2>
<p>{E(texto)}</p>
<p><a class="btn btn-light" href="/#contacto" data-umami-event="cta-servicio">Contadnos vuestro caso</a></p>
</div></section>"""


def breadcrumbs(items):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
            for i, (n, u) in enumerate(items)
        ],
    }


def pagina_servicio(s):
    path = f"/servicios/{s['slug']}/"
    rel = POR_SLUG[s["relacionado"]]
    otros = [x for x in SERVICIOS if x["slug"] not in (s["slug"], rel["slug"])][:2]
    problema = "".join(f"<p>{E(p)}</p>" for p in s["problema"])
    hacemos = "".join(f"<li>{E(x)}</li>" for x in s["hacemos"])
    pasos = "".join(
        f'<div class="card"><span class="num">{i + 1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>'
        for i, (t, d) in enumerate(s["pasos"]))
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in s["faq"])
    # secciones extra opcionales: (etiqueta, h2, [párrafos en HTML propio])
    extra = "".join(
        f'<section><div class="inner"><p class="eyebrow">{E(eb)}</p><h2>{E(h2)}</h2>' + "".join(f"<p>{p}</p>" for p in ps) + "</div></section>\n"
        for eb, h2, ps in s.get("secciones", []))
    relacionados = "".join(
        f'<a class="card" href="/servicios/{x["slug"]}/"><h3>{E(x["h1"])}</h3><p>{E(x["card"])}</p><span class="more">Ver servicio →</span></a>'
        for x in [rel] + otros)
    cuerpo = f"""<div class="page-hero"><div class="inner">
<div class="crumbs"><a href="/">Inicio</a> / <a href="/servicios/">Servicios</a> / {E(s['nav'])}</div>
<h1>{E(s['h1'])}</h1>
<p class="lead">{E(s['lead'])}</p>
<div class="actions"><a class="btn btn-light" href="/#contacto" data-umami-event="cta-servicio">Hablemos de vuestro caso</a><a class="btn btn-ghost" href="#como">Cómo funciona</a></div>
</div></div>
<section><div class="inner">
<p class="eyebrow">El problema</p>
<h2>Lo que pasa hoy</h2>
{problema}
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué hacemos</p>
<h2>Qué incluye</h2>
<ul class="checks">{hacemos}</ul>
</div></section>
<section id="como"><div class="inner">
<p class="eyebrow">Cómo funciona</p>
<h2>En cuatro pasos</h2>
<div class="grid">{pasos}</div>
</div></section>
<section><div class="inner">
<p class="eyebrow">Para quién</p>
<h2>Para qué empresas es</h2>
<p>{E(s['para'])}</p>
<p>Trabajamos desde Bizkaia con empresas de toda España, en remoto y presencial cuando el proyecto lo pide.</p>
</div></section>
{extra}<section><div class="inner">
<p class="eyebrow">Preguntas frecuentes</p>
<h2>Dudas habituales</h2>
{faq}
</div></section>
{cta()}
{bloque_guias(guias_de("servicios", s["slug"]))}
<section><div class="inner">
<p class="eyebrow">También os puede interesar</p>
<div class="grid">{relacionados}</div>
</div></section>"""
    schema = [
        {
            "@context": "https://schema.org", "@type": "Service",
            "name": s["title"], "description": s["meta"], "url": SITE + path,
            "serviceType": s["h1"],
            "provider": {"@type": "Organization", "name": "SuxtrAI", "url": SITE + "/"},
            "areaServed": [{"@type": "AdministrativeArea", "name": "Bizkaia"}, {"@type": "Country", "name": "España"}],
        },
        breadcrumbs([("Inicio", "/"), ("Servicios", "/servicios/"), (s["nav"], path)]),
        {
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]],
        },
    ]
    return path, pagina(path, f"{s['title']} | SuxtrAI", s["meta"], cuerpo, schema)

CASO_PATH = "/caso-practico/facturar-servicios-de-grua/"


def pagina_caso():
    path = CASO_PATH
    h1 = "Caso práctico: facturar servicios de grúa y asistencia con IA"
    meta = "Demostración con datos de ejemplo de cómo la IA convierte el cierre de un servicio de grúa en líneas facturables, con una persona que valida siempre."
    faq = [
        ("¿Es un cliente real?", "No. Es una demostración con datos de ejemplo, montada para un tipo de empresa concreto: grúas y asistencia en carretera. Las cifras de esta página no son de ninguna empresa."),
        ("¿Sustituye a nuestro ERP o a nuestro programa de contabilidad?", "No. No tocamos vuestros sistemas: la herramienta prepara los servicios valorados y los exporta (por ejemplo en CSV o Excel) para que vuestro programa emita la factura como hasta ahora."),
        ("¿Y si el conductor no avisa de un extra?", "Entonces no hay nada que facturar, y es el riesgo principal de este caso. Por eso la captura tiene que costarle al conductor lo mínimo: un audio o un mensaje, no un formulario."),
    ]
    pasos = [
        ("El encargo entra con el precio abierto", "Un servicio llega asignado a un precio base (en el ejemplo, 58 € sin IVA). Hasta que no se sabe qué ha pasado en el sitio, no se puede facturar."),
        ("El conductor lo cuenta con una nota de voz", "Patines y cabrestante, una hora y cuarto de espera y 23 km. Sin rellenar nada más: lo que ya diría por teléfono a la oficina."),
        ("La IA lo convierte en líneas facturables", "Cada línea indica el baremo que aplica y cita las palabras del conductor de las que sale. En el ejemplo, el servicio pasa de 58,00 € a 161,30 €, 103,30 € de extras que hay que poder justificar."),
        ("Si hay un dato dudoso, pregunta", "En un parte en papel con un número manchado, la IA no adivina si son 18 o 16 km: lo marca y pregunta a una persona."),
        ("Una persona valida y se exporta", "Quien lleva la facturación revisa las líneas con el audio o el parte al lado, y exporta los servicios valorados para su programa de contabilidad y un informe en Excel."),
    ]
    pasos_html = "".join(
        f'<div class="card"><span class="num">{i + 1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(pasos))
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    cuerpo = f"""<div class="page-hero"><div class="inner">
<div class="crumbs"><a href="/">Inicio</a> / Caso práctico</div>
<h1>{E(h1)}</h1>
<p class="lead">Una demostración con datos de ejemplo para una empresa de grúas y asistencia en carretera: del aviso del conductor a las líneas listas para facturar. No es un cliente real; es el tipo de problema que sabemos resolver.</p>
<div class="actions"><a class="btn btn-light" href="/#contacto" data-umami-event="cta-caso">Hablemos de vuestro caso</a><a class="btn btn-ghost" href="#como">Ver el recorrido</a></div>
</div></div>
<section><div class="inner">
<p class="eyebrow">El problema</p>
<h2>El precio se decide cuando llega la grúa</h2>
<p>En muchos servicios de asistencia nadie sabe lo que va a costar hasta que el conductor llega: depende de las esperas, los kilómetros, el material que haga falta o los días que el vehículo se queda en un pabellón.</p>
<p>Esos datos viven en notas, llamadas y partes en papel. Convertirlos en factura lleva horas a la oficina, y cuando no da tiempo se acumulan servicios sin emitir y se pierden extras que nadie llegó a cobrar.</p>
</div></section>
<section id="como"><div class="inner">
<p class="eyebrow">El recorrido</p>
<h2>Así funciona en la demostración</h2>
<div class="grid">{pasos_html}</div>
</div></section>
<section><div class="inner">
<p class="eyebrow">Con datos de ejemplo</p>
<h2>Qué pasa cuando hay un atraso</h2>
<p>La demostración incluye un atraso de 48 servicios sin facturar. La IA lee las notas libres de los conductores y encuentra 6 extras que nadie había cobrado.</p>
<ul class="checks">
<li>4.198,37 € de servicios pendientes de facturar.</li>
<li>De ellos, 457,47 € son extras que se habrían perdido.</li>
<li>Avisos de servicios duplicados, sin expediente o con kilómetros fuera de lo normal.</li>
</ul>
<p>Son cifras de un ejemplo, no un resultado de ningún cliente. Con vuestros datos reales, el primer paso sería medirlo.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Control</p>
<h2>La IA lee, el código calcula, una persona valida</h2>
<p>La IA interpreta el audio o el parte; los importes los calcula el programa con vuestros baremos, no la IA; y una persona revisa siempre antes de emitir. Cada euro se puede comprobar contra la frase o el documento de donde sale.</p>
<p>Es una demostración: para llevarla a producción hace falta partir de vuestros baremos y de ejemplos reales, y conectarla con los sistemas que ya usáis. Lo razonable es empezar con un piloto pequeño sobre una parte de vuestros servicios.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Preguntas frecuentes</p>
<h2>Dudas habituales</h2>
{faq_html}
</div></section>
{cta("¿Os pasa algo parecido?", "Contadnos cómo se factura hoy en vuestra empresa y os enseñamos cómo funcionaría con vuestros propios datos.")}
<section><div class="inner">
<p class="eyebrow">Más información</p>
<div class="grid">
<a class="card" href="/sectores/transporte-gruas/"><span class="num">Sector</span><h3>IA para empresas de transporte y grúas</h3><p>Partes, kilómetros y esperas convertidos en facturas sin teclear.</p><span class="more">Ver sector →</span></a>
<a class="card" href="/servicios/presupuestos-facturas-automaticos/"><span class="num">Servicio</span><h3>{E(POR_SLUG["presupuestos-facturas-automaticos"]["h1"])}</h3><p>{E(POR_SLUG["presupuestos-facturas-automaticos"]["card"])}</p><span class="more">Ver servicio →</span></a>
</div>
</div></section>"""
    schema = [
        breadcrumbs([("Inicio", "/"), ("Caso práctico", path)]),
        {
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
        },
    ]
    return path, pagina(path, "Caso práctico: facturar servicios de grúa con IA | SuxtrAI", meta, cuerpo, schema)


def pagina_servicios():
    path = "/servicios/"
    cards = "".join(
        f'<a class="card" href="/servicios/{s["slug"]}/"><span class="num">/{i + 1:02d}</span><h3>{E(s["h1"])}</h3><p>{E(s["card"])}</p><span class="more">Ver servicio →</span></a>'
        for i, s in enumerate(SERVICIOS))
    cuerpo = f"""<div class="page-hero"><div class="inner">
<div class="crumbs"><a href="/">Inicio</a> / Servicios</div>
<h1>Automatización del back office: facturas, albaranes, presupuestos y correos</h1>
<p class="lead">Solo hacemos una cosa: quitar papeleo administrativo. Facturas y albaranes de proveedor, presupuestos y facturación a clientes, y el correo y los documentos que entran cada día en la oficina.</p>
</div></div>
<section><div class="inner">
<p class="eyebrow">Qué hacemos</p>
<h2>Tres servicios, un mismo objetivo</h2>
<p>Se combinan según el caso: el correo es la puerta de entrada, las facturas y albaranes se cruzan y lo que hacéis se factura sin teclear. Si no tenéis claro por dónde empezar, empezad por una sesión de diagnóstico. Y si queréis ver cómo se plantea uno, tenéis un <a href="/caso-practico/facturar-servicios-de-grua/">caso práctico de facturación para una empresa de grúas</a>.</p>
<div class="grid">{cards}</div>
</div></section>
{cta()}"""
    schema = [breadcrumbs([("Inicio", "/"), ("Servicios", path)])]
    return path, pagina(path, "Servicios de IA para el back office de pymes | SuxtrAI",
                        "Automatizamos el back office de pymes: facturas y albaranes de proveedor, presupuestos y facturación, y correos y documentos clasificados solos.",
                        cuerpo, schema)


# Servicios retirados (diciembre 2026): la URL sigue existiendo y redirige a la página más parecida.
REDIRECCIONES = {
    "/servicios/asistente-ia-documentacion/": "/servicios/correos-y-documentos/",
    "/servicios/formacion-ia-empresas/": "/servicios/",
    "/servicios/asesoramiento-ia/": "/automatizacion-back-office/",
    "/servicios/desarrollo-ia-a-medida/": "/servicios/",
}


def pagina_redireccion(origen, destino):
    url = SITE + destino
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Esta página se ha movido | SuxtrAI</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={destino}">
<script>location.replace({json.dumps(destino)} + location.hash);</script>
</head>
<body>
<p>Esta página se ha movido a <a href="{destino}">{url}</a>.</p>
</body>
</html>
"""


def fila(k, v):
    # las filas sin dato no se muestran
    return f"<tr><th>{E(k)}</th><td>{v}</td></tr>" if v else ""


def pagina_aviso_legal():
    path = "/aviso-legal/"
    t = TITULAR
    cuerpo = f"""<div class="page-hero"><div class="inner"><div class="crumbs"><a href="/">Inicio</a> / Aviso legal</div><h1>Aviso legal</h1></div></div>
<section class="legal"><div class="inner">
<p class="updated">Última actualización: {HOY}</p>
<h2>1. Datos identificativos</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de los datos del titular de este sitio web:</p>
<table>
{fila("Titular", E(t["nombre"]))}
{fila("NIF", E(t["nif"]))}
{fila("Domicilio", E(t["domicilio"]))}
{fila("Correo electrónico", f'<a href="mailto:{t["email"]}">{t["email"]}</a>')}
{fila("Sitio web", "suxtrai.es")}
</table>
<p>SuxtrAI es el nombre comercial del proyecto. Mientras se completa su constitución como sociedad, el titular del sitio es la persona indicada arriba.</p>
<h2>2. Objeto</h2>
<p>Este sitio web informa sobre los servicios de automatización del back office con inteligencia artificial que ofrece SuxtrAI y permite contactar con nosotros. Acceder y navegar por él implica aceptar las condiciones de este aviso legal.</p>
<h2>3. Condiciones de uso</h2>
<p>Quien utiliza el sitio se compromete a hacerlo de forma lícita y a no emplearlo para actividades que dañen los derechos de terceros o el funcionamiento del sitio.</p>
<h2>4. Propiedad intelectual e industrial</h2>
<p>Los textos, diseños, logotipos, imágenes y código de este sitio pertenecen a su titular o se usan con autorización. No se permite su reproducción, distribución o transformación sin permiso expreso, salvo para uso personal y privado.</p>
<h2>5. Responsabilidad</h2>
<p>Procuramos que la información sea correcta y esté actualizada, pero no garantizamos la ausencia de errores ni la disponibilidad continua del sitio. La información publicada es orientativa y no constituye una oferta vinculante; cada proyecto se concreta en una propuesta específica.</p>
<h2>6. Enlaces</h2>
<p>Los enlaces a sitios de terceros (por ejemplo, redes sociales) se ofrecen como referencia. No somos responsables de sus contenidos ni de sus políticas.</p>
<h2>7. Protección de datos</h2>
<p>El tratamiento de los datos personales que nos facilites se explica en la <a href="/privacidad/">política de privacidad</a>.</p>
<h2>8. Legislación aplicable</h2>
<p>Este aviso legal se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a la ley; cuando la otra parte sea consumidora, los de su domicilio.</p>
</div></section>"""
    return path, pagina(path, "Aviso legal | SuxtrAI", "Aviso legal e información del titular del sitio web suxtrai.es.", cuerpo)


def pagina_privacidad():
    path = "/privacidad/"
    t = TITULAR
    cuerpo = f"""<div class="page-hero"><div class="inner"><div class="crumbs"><a href="/">Inicio</a> / Privacidad</div><h1>Política de privacidad</h1></div></div>
<section class="legal"><div class="inner">
<p class="updated">Última actualización: {HOY}</p>
<p>Esta política explica qué datos personales tratamos cuando usas suxtrai.es o nos escribes, para qué los usamos y qué derechos tienes, conforme al Reglamento (UE) 2016/679 (RGPD) y a la Ley Orgánica 3/2018 (LOPDGDD).</p>
<h2>1. Responsable del tratamiento</h2>
<table>
{fila("Responsable", E(t["nombre"]) + " (SuxtrAI)")}
{fila("NIF", E(t["nif"]))}
{fila("Domicilio", E(t["domicilio"]))}
{fila("Contacto", f'<a href="mailto:{t["email"]}">{t["email"]}</a>')}
</table>
<h2>2. Qué datos tratamos y para qué</h2>
<table>
<tr><th>Formulario de contacto</th><td>Nombre y empresa, correo electrónico, el mensaje que nos escribas y los intereses que marques. Los usamos para responder a tu consulta y, si lo pides, preparar una propuesta.</td></tr>
<tr><th>Correo electrónico</th><td>Los datos que incluyas al escribirnos a {t["email"]}, con la misma finalidad.</td></tr>
<tr><th>Estadísticas de visitas</th><td>Usamos Umami, una herramienta de analítica que no utiliza cookies ni guarda tu dirección IP. Solo obtenemos datos agregados y anónimos (páginas vistas, país, tipo de dispositivo, clics en botones) para mejorar la web.</td></tr>
<tr><th>Asistente del chat</th><td>Las preguntas que escribes en el chat de la portada y la conversación en curso se envían a Cloudflare para que un modelo de IA genere la respuesta. No las guardamos ni las usamos para otra cosa. Por favor, no escribas datos personales en el chat.</td></tr>
</table>
<p>No tomamos decisiones automatizadas ni elaboramos perfiles con tus datos.</p>
<h2>3. Base legal</h2>
<p>Tratamos los datos del formulario y del correo con tu consentimiento, que das al enviarlos (art. 6.1.a RGPD), y para aplicar a petición tuya medidas previas a un posible contrato (art. 6.1.b RGPD). Puedes retirar tu consentimiento cuando quieras escribiéndonos.</p>
<h2>4. Cuánto tiempo los conservamos</h2>
<p>El tiempo necesario para atender tu consulta. Si no llegamos a colaborar, los eliminamos como máximo doce meses después del último contacto. Si eres cliente, los conservamos mientras dure la relación y, después, durante los plazos que exige la ley.</p>
<h2>5. Destinatarios</h2>
<p>No cedemos tus datos a terceros salvo obligación legal. Para que la web funcione usamos proveedores que tratan datos por nuestra cuenta, con contratos que les obligan a protegerlos:</p>
<ul>
<li><strong>Web3Forms</strong>: envía a nuestro correo los mensajes del formulario.</li>
<li><strong>Proveedor de correo electrónico</strong> de suxtrai.es: recibe y guarda los mensajes.</li>
<li><strong>GitHub Pages</strong>: aloja la web.</li>
<li><strong>Umami</strong>: estadísticas anónimas de visitas.</li>
<li><strong>Cloudflare</strong>: genera las respuestas del asistente del chat con su servicio de IA (Workers AI), sin usar las conversaciones para entrenar modelos.</li>
<li><strong>Google Fonts</strong>: sirve las tipografías de la web; al cargarlas, tu navegador se conecta con servidores de Google, que reciben tu dirección IP.</li>
</ul>
<p>Algunos de estos proveedores pueden tratar datos fuera del Espacio Económico Europeo. En ese caso, la transferencia se ampara en decisiones de adecuación de la Comisión Europea (como el Marco de Privacidad de Datos UE-EE. UU.) o en cláusulas contractuales tipo.</p>
<h2>6. Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad escribiendo a <a href="mailto:{t["email"]}">{t["email"]}</a>. Si consideras que no hemos tratado bien tus datos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener" target="_blank">www.aepd.es</a>).</p>
<h2>7. Cookies</h2>
<p>Esta web no usa cookies propias ni de terceros con fines de análisis o publicidad, por eso no te mostramos un aviso de cookies. Si en el futuro añadimos alguna que lo requiera, te pediremos el consentimiento antes.</p>
<h2>8. Cambios</h2>
<p>Podemos actualizar esta política. La fecha de la última actualización aparece al principio.</p>
</div></section>"""
    return path, pagina(path, "Política de privacidad | SuxtrAI", "Cómo trata SuxtrAI los datos personales de quienes visitan suxtrai.es o nos escriben.", cuerpo)


ORG = {"@type": "Organization", "name": "SuxtrAI", "url": SITE + "/", "@id": SITE + "/#org"}
# Autor de los artículos del blog (aparece en la firma y en los datos estructurados).
AUTOR = {"@type": "Person", "name": "Jon Medina", "url": SITE + "/#equipo", "worksFor": {"@id": SITE + "/#org"}}
POR_SLUG_SECTOR = {s["slug"]: s for s in SECTORES}


def portada(slug):
    """Ruta de la portada del artículo (assets/blog/<slug>.jpg); cadena vacía si todavía no se ha generado."""
    return f"/assets/blog/{slug}.jpg" if (ROOT / "assets" / "blog" / f"{slug}.jpg").exists() else ""


def miniatura(a):
    p = portada(a["slug"])
    return f'<img class="thumb" src="{p}" alt="" width="1200" height="630" loading="lazy" decoding="async">' if p else ""


def tarjeta_articulo(a, num=""):
    n = f'<span class="num">{num}</span>' if num else ""
    return (f'<a class="card" href="/blog/{a["slug"]}/">{miniatura(a)}{n}<h3>{E(a["h1"])}</h3>'
            f'<p>{E(a["resumen"])}</p><span class="more">Leer →</span></a>')


def guias_de(tipo, slug):
    """Artículos del blog relacionados con un servicio o un sector (según el campo 'relacion')."""
    return [a for a in sorted(ARTICULOS, key=lambda x: x["fecha"], reverse=True)
            if slug in a.get("relacion", {}).get(tipo, [])]


def bloque_guias(arts, titulo="Guías relacionadas", todas=None):
    if not arts:
        return ""
    mas = f'<p style="margin-top:22px"><a href="{todas}">Ver todos los artículos del sector →</a></p>' if todas else ""
    cards = "".join(
        tarjeta_articulo(a) for a in arts)
    return f'''<section><div class="inner">
<p class="eyebrow">Guías</p>
<h2>{E(titulo)}</h2>
<div class="grid">{cards}</div>{mas}
</div></section>'''


def hero(crumbs, h1, lead, acciones=True):
    migas = " / ".join(f'<a href="{u}">{E(n)}</a>' if u else E(n) for n, u in crumbs)
    botones = ('<div class="actions"><a class="btn btn-light" href="/#contacto" data-umami-event="cta-servicio">Hablemos de vuestro caso</a></div>' if acciones else "")
    return f"""<div class="page-hero"><div class="inner">
<div class="crumbs">{migas}</div>
<h1>{E(h1)}</h1>
<p class="lead">{E(lead)}</p>
{botones}
</div></div>"""


def bloque_faq(faq):
    items = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    return f"""<section><div class="inner">
<p class="eyebrow">Preguntas frecuentes</p>
<h2>Dudas habituales</h2>
{items}
</div></section>"""


def schema_faq(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def tipos_html(s):
    return '<ul class="tags">' + "".join(f"<li>{E(t)}</li>" for t in s.get("tipos", [])) + "</ul>"


def tarjeta_sector(s):
    return (f'<a class="card" href="/sectores/{s["slug"]}/"><h3>{E(s["nav"])}</h3><p>{E(s["card"])}</p>'
            f'{tipos_html(s)}<span class="more">Ver sector →</span></a>')


def grid_sectores(excluir=None):
    return '<div class="grid">' + "".join(tarjeta_sector(s) for s in SECTORES if s["slug"] != excluir) + "</div>"


def pagina_backoffice():
    b = BACKOFFICE
    cuerpo = hero([("Inicio", "/"), ("Back office con IA", None)], b["h1"], b["lead"]) + b["cuerpo"].replace("{{SECTORES}}", grid_sectores()) + bloque_faq(b["faq"]) + cta()
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": b["title"], "description": b["meta"],
         "url": SITE + b["path"], "serviceType": "Automatización del back office", "provider": ORG,
         "areaServed": [{"@type": "AdministrativeArea", "name": "Bizkaia"}, {"@type": "Country", "name": "España"}]},
        breadcrumbs([("Inicio", "/"), ("Back office con IA", b["path"])]),
        schema_faq(b["faq"]),
    ]
    return b["path"], pagina(b["path"], f'{b["title"]} | SuxtrAI', b["meta"], cuerpo, schema)


def pagina_sectores():
    path = "/sectores/"
    cuerpo = hero([("Inicio", "/"), ("Sectores", None)], "Automatización del back office por sectores",
                  "El papeleo cambia según el sector, pero el problema es el mismo: horas pasando facturas, albaranes, partes y correos a mano. Así lo aplicamos en cada uno.") + f"""
<section><div class="inner">
<p class="eyebrow">Sectores</p>
<h2>Elige el tuyo</h2>
{grid_sectores()}
<p style="margin-top:24px">¿No está tu sector? El método es el mismo para cualquier empresa con mucho papeleo. <a href="/automatizacion-back-office/">Ver cómo automatizamos el back office</a>.</p>
</div></section>""" + cta()
    return path, pagina(path, "IA para el back office por sectores | SuxtrAI",
                        "Automatizamos facturas, albaranes, presupuestos y correos en obra y construcción, mantenimiento, grúas, logística, arquitectura e ingeniería, y limpieza.",
                        cuerpo, [breadcrumbs([("Inicio", "/"), ("Sectores", path)])])


def pagina_sector(s):
    path = f"/sectores/{s['slug']}/"
    para = (f'<section><div class="inner"><p class="eyebrow">Para quién</p><h2>Qué empresas entran en {E(s["nav"].lower())}</h2>'
            f'{tipos_html(s)}<p>Y cualquier otra empresa del sector con mucho papeleo. Si la vuestra no aparece, contadnos cómo trabajáis.</p></div></section>\n')
    cuerpo = (hero([("Inicio", "/"), ("Sectores", "/sectores/"), (s["nav"], None)], s["h1"], s["lead"])
              + para + s["cuerpo"] + bloque_guias(guias_de("sectores", s["slug"])[:6], "Guías para " + s["nav"].lower(), f"/blog/sectores/{s['slug']}/")
              + bloque_faq(s["faq"]) + cta()
              + f'<section><div class="inner"><p class="eyebrow">Otros sectores</p>{grid_sectores(s["slug"])}</div></section>')
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": s["title"], "description": s["meta"], "url": SITE + path,
         "serviceType": "Automatización del back office", "provider": ORG, "audience": {"@type": "BusinessAudience", "name": s["nav"]},
         "areaServed": [{"@type": "AdministrativeArea", "name": "Bizkaia"}, {"@type": "Country", "name": "España"}]},
        breadcrumbs([("Inicio", "/"), ("Sectores", "/sectores/"), (s["nav"], path)]),
        schema_faq(s["faq"]),
    ]
    return path, pagina(path, f"{s['title']} | SuxtrAI", s["meta"], cuerpo, schema)


def fecha_es(iso):
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    a, m, d = iso.split("-")
    return f"{int(d)} de {meses[int(m) - 1]} de {a}"


def articulos_de_sector(slug):
    return [a for a in sorted(ARTICULOS, key=lambda x: x["fecha"], reverse=True) if slug in a.get("relacion", {}).get("sectores", [])]


def sectores_con_blog():
    return [s for s in SECTORES if articulos_de_sector(s["slug"])]


def filtro_sectores(actual=None):
    """Fila de sectores del blog: enlaces normales (funcionan sin JavaScript y Google los sigue)."""
    def chip(texto, url, activo, n=None):
        num = f' <span class="n">{n}</span>' if n is not None else ""
        cur = ' aria-current="page"' if activo else ""
        return f'<a href="{url}"{cur}>{E(texto)}{num}</a>'
    chips = chip("Todos", "/blog/", actual is None, len(ARTICULOS)) + "".join(
        chip(s["nav"], f"/blog/sectores/{s['slug']}/", actual == s["slug"], len(articulos_de_sector(s["slug"])))
        for s in sectores_con_blog())
    return f'<nav class="chips" aria-label="Artículos por sector">{chips}</nav>'


def pagina_blog():
    path = "/blog/"
    items = "".join(
        tarjeta_articulo(a, fecha_es(a["fecha"])) for a in sorted(ARTICULOS, key=lambda x: x["fecha"], reverse=True))
    cuerpo = hero([("Inicio", "/"), ("Blog", None)], "Blog: automatización del back office",
                  "Guías prácticas para quitar papeleo en la oficina: facturas, albaranes, presupuestos y cómo aplicar la IA sin complicaciones.", acciones=False) + f"""
<section><div class="inner">{filtro_sectores()}<div class="grid">{items}</div></div></section>""" + cta()
    return path, pagina(path, "Blog de automatización del back office con IA | SuxtrAI",
                        "Guías prácticas sobre facturas, albaranes, presupuestos y automatización administrativa con IA para pymes.",
                        cuerpo, [breadcrumbs([("Inicio", "/"), ("Blog", path)])])


def etiquetas_sector(a):
    sl = [x for x in a.get("relacion", {}).get("sectores", []) if x in POR_SLUG_SECTOR]
    if not sl:
        return ""
    return '<p class="sector-tags">' + "".join(f'<a href="/blog/sectores/{x}/">{E(POR_SLUG_SECTOR[x]["nav"])}</a>' for x in sl) + "</p>"


def resumen_lista(puntos):
    """Bloque «En resumen» de los artículos escritos desde el panel."""
    if not puntos:
        return ""
    return '<div class="tldr"><p class="label">En resumen</p><ul>' + "".join(f"<li>{E(p)}</li>" for p in puntos) + "</ul></div>"


def bloque_fuentes(fuentes):
    """Lista de fuentes al final de un artículo (sobre todo en los de normativa)."""
    if not fuentes:
        return ""
    items = "".join(f'<li><a href="{E(u)}" rel="noopener" target="_blank">{E(n)}</a></li>' for n, u in fuentes)
    return f'<div class="fuentes"><p class="label">Fuentes</p><ul>{items}</ul></div>'


def pagina_blog_sector(s_):
    path = f"/blog/sectores/{s_['slug']}/"
    arts = articulos_de_sector(s_["slug"])
    items = "".join(tarjeta_articulo(a, fecha_es(a["fecha"])) for a in arts)
    nombre = s_["nav"].lower()
    cuerpo = hero([("Inicio", "/"), ("Blog", "/blog/"), (s_["nav"], None)], f"Blog para empresas de {nombre}",
                  f"Guías para quitar papeleo en {nombre}: {s_['card'][0].lower() + s_['card'][1:]}", acciones=False) + f"""
<section><div class="inner">{filtro_sectores(s_['slug'])}<div class="grid">{items}</div>
<p style="margin-top:28px">¿Queréis ver cómo lo aplicamos en vuestro sector? <a href="/sectores/{s_['slug']}/">Back office con IA para {E(nombre)}</a>.</p>
</div></section>""" + cta()
    schema = [breadcrumbs([("Inicio", "/"), ("Blog", "/blog/"), (s_["nav"], path)]),
              {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"Blog para empresas de {nombre}", "url": SITE + path,
               "hasPart": [{"@type": "BlogPosting", "headline": a["h1"], "url": f"{SITE}/blog/{a['slug']}/"} for a in arts]}]
    return path, pagina(path, f"Blog de back office para {nombre} | SuxtrAI",
                        f"Artículos prácticos para empresas de {nombre}: facturas, albaranes, partes, presupuestos y cómo automatizarlos con IA.", cuerpo, schema)


def pagina_articulo(a):
    path = f"/blog/{a['slug']}/"
    # "Sigue leyendo": los tres artículos más afines (comparten servicio o sector); a igualdad, los más recientes
    def afinidad(x):
        rx, ra = x.get("relacion", {}), a.get("relacion", {})
        return -sum(len(set(rx.get(k, [])) & set(ra.get(k, []))) for k in ("servicios", "sectores"))
    resto = sorted([x for x in ARTICULOS if x["slug"] != a["slug"]], key=lambda x: x["fecha"], reverse=True)
    otros = "".join(
        tarjeta_articulo(x) for x in sorted(resto, key=afinidad)[:3])
    modificado = a.get("modificado", a["fecha"])
    actualizado = f" · Actualizado el {fecha_es(modificado)}" if modificado != a["fecha"] else ""
    r = a.get("relacion", {})
    rel_cards = "".join(
        f'<a class="card" href="/servicios/{sl}/"><span class="num">Servicio</span><h3>{E(POR_SLUG[sl]["h1"])}</h3><p>{E(POR_SLUG[sl]["card"])}</p><span class="more">Ver servicio →</span></a>'
        for sl in r.get("servicios", [])
    ) + "".join(
        f'<a class="card" href="/sectores/{sl}/"><span class="num">Sector</span><h3>{E(POR_SLUG_SECTOR[sl]["nav"])}</h3><p>{E(POR_SLUG_SECTOR[sl]["card"])}</p><span class="more">Ver sector →</span></a>'
        for sl in r.get("sectores", []))
    bloque_rel = (f'<section><div class="inner"><p class="eyebrow">Para aplicarlo</p><div class="grid">{rel_cards}</div></div></section>'
                  if rel_cards else "")
    cuerpo = f"""<div class="page-hero"><div class="inner">
<div class="crumbs"><a href="/">Inicio</a> / <a href="/blog/">Blog</a></div>
<h1>{E(a['h1'])}</h1>
<p class="lead">{E(a['resumen'])}</p>
<p class="updated" style="color:#9aa3ad;margin-top:18px">Por {AUTOR["name"]} · Publicado el {fecha_es(a['fecha'])}{actualizado}</p>
{etiquetas_sector(a)}
</div></div>
<section class="article"><div class="inner">
{resumen_html(a['slug']) or resumen_lista(a.get('en_resumen'))}
{cuerpo_con_figuras(a['slug'], a['cuerpo'])}
{bloque_fuentes(a.get('fuentes'))}
</div></section>
{bloque_faq(a['faq']) if a.get('faq') else ''}
{bloque_rel}
{cta("¿Queréis automatizarlo?", "Os enseñamos cómo funcionaría con vuestros propios documentos.")}
<section><div class="inner"><p class="eyebrow">Sigue leyendo</p><div class="grid">{otros}</div></div></section>"""
    schema = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["h1"], "description": a["meta"],
         "datePublished": a["fecha"], "dateModified": modificado, "inLanguage": "es",
         "mainEntityOfPage": SITE + path, "image": SITE + (portada(a["slug"]) or "/assets/og-suxtrai.jpg"),
         "author": AUTOR, "publisher": {**ORG, "logo": {"@type": "ImageObject", "url": SITE + "/assets/suxtrai-logo.jpg"}}},
        breadcrumbs([("Inicio", "/"), ("Blog", "/blog/"), (a["h1"], path)]),
    ]
    if a.get("faq"):
        schema.append(schema_faq(a["faq"]))
    return path, pagina(path, f"{a['title']} | SuxtrAI", a["meta"], cuerpo, schema, og_type="article", og_image=portada(a["slug"]) or None)


# ---------------------------------------------------------------------------
# Panel privado del blog: calendario de artículos, editor y estadísticas.
# Vive en el Worker de panel-worker/ (login con GitHub, solo el equipo). Aquí solo se
# genera su contenido en _panel/, que GitHub Pages no publica (carpeta con "_").
# suxtrai.es/panel/ solo redirige al Worker. El enlace de Umami lo pone el Worker.
# ---------------------------------------------------------------------------
REPO = "suxtrai/suxtrai-suxtrai.github.io"
PANEL_URL = "https://suxtrai-panel.suxtrai-es.workers.dev"


def estado_articulo(a):
    if a.get("borrador"):
        return "borrador", "Borrador"
    if a["fecha"] > HOY:
        return "programado", f"Programado: sale el {fecha_es(a['fecha'])}"
    return "publicado", f"Publicado el {fecha_es(a['fecha'])}"


def pagina_panel():
    path = "/panel/"  # las rutas "PANEL:/…" son del Worker; el resto apunta a suxtrai.es
    orden = {"programado": 0, "borrador": 1, "publicado": 2}
    # primero lo que viene (programados por fecha), luego borradores y luego lo publicado, lo más reciente arriba
    arts = sorted(TODOS_ARTICULOS, key=lambda a: a["fecha"], reverse=True)
    arts = sorted(arts, key=lambda a: (orden[estado_articulo(a)[0]], a["fecha"] if estado_articulo(a)[0] == "programado" else ""))
    filas = ""
    for a in arts:
        clave, texto = estado_articulo(a)
        ver = f'<a href="/blog/{a["slug"]}/" target="_blank">Ver</a>' if clave == "publicado" else ""
        if a.get("origen") == "panel":
            editar = f'<a href="PANEL:/editor/#/collections/blog/entries/{a["slug"]}">Editar</a>'
        else:
            editar = '<span title="Este artículo está en scripts/contenido.py">En el código</span>'
        filas += (f'<tr class="{clave}"><td><span class="estado {clave}">{E(texto)}</span></td>'
                  f'<td>{E(a["h1"])}</td><td class="acc">{ver} {editar}</td></tr>')
    n = {k: sum(1 for a in TODOS_ARTICULOS if estado_articulo(a)[0] == k) for k in orden}
    stats = "<!--ESTADISTICAS-->"  # el Worker pone aquí el enlace de Umami
    cuerpo = hero([("Inicio", "/"), ("Panel del blog", None)], "Panel del blog",
                  "Escribid y programad artículos, mirad qué sale cada semana y cómo funcionan.", acciones=False) + f"""
<section class="article panel"><div class="inner">
<!--USUARIO-->
<div class="actions"><a class="btn" href="PANEL:/editor/#/collections/blog/new">Escribir un artículo</a> <a class="btn btn-ghost" href="PANEL:/editor/">Abrir el editor</a> <a class="btn btn-ghost" href="#estadisticas">Ver estadísticas</a></div>
<div class="kpis"><div><b>{n['programado']}</b><span>programados</span></div><div><b>{n['borrador']}</b><span>borradores</span></div><div><b>{n['publicado']}</b><span>publicados</span></div></div>
<h2>Calendario de artículos</h2>
<p>Un artículo programado sale solo a primera hora del día de su fecha. Esta lista se actualiza cada vez que se publica la web (como mínimo, cada mañana).</p>
<div class="tablewrap"><table class="cmp"><thead><tr><th>Estado</th><th>Artículo</th><th></th></tr></thead><tbody>{filas}</tbody></table></div>
<h2 id="estadisticas">Estadísticas</h2>
<p>Visitas de la web y de cada artículo (apartado «Pages»), de Umami. Las búsquedas en Google, en <a href="https://search.google.com/search-console?resource_id=sc-domain:suxtrai.es" rel="noopener" target="_blank">Search Console</a>.</p>
{stats}
<h2>Cómo se usa</h2>
<ol>
<li><strong>Entrar:</strong> suxtrai.es/panel lleva aquí. Se entra con «Entrar con GitHub» (hay que estar en la organización suxtrai) y la sesión dura 30 días. En el editor, «Iniciar sesión con GitHub» usa esa misma sesión.</li>
<li><strong>Escribir:</strong> rellenad título, fecha, entradilla, el «En resumen», las preguntas frecuentes y el texto. Los apartados van con «## Título».</li>
<li><strong>Programar:</strong> poned la fecha en que tiene que salir y desmarcad «Borrador». Si la fecha es hoy o ya ha pasado, sale en unos minutos.</li>
<li><strong>Guardar:</strong> al guardar, la web se vuelve a generar sola. La portada del artículo para redes también se crea sola.</li>
</ol>
</div></section>"""
    html = pagina(path, "Panel del blog | SuxtrAI", "Panel interno del blog de SuxtrAI.", cuerpo, indexar=False)
    html = html.replace('href="/', f'href="{SITE}/').replace('src="/', f'src="{SITE}/').replace("PANEL:/", "/")
    html = html.replace('content="noindex, follow"', 'content="noindex, nofollow"')
    return html


def redireccion_panel(destino):
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">
<title>Panel del blog | SuxtrAI</title><meta http-equiv="refresh" content="0; url={destino}">
<link rel="canonical" href="{destino}"></head>
<body><p>El panel del blog está en <a href="{destino}">{destino}</a>.</p></body></html>
"""


def panel():
    """Contenido del panel en _panel/ (lo sirve el Worker) y redirecciones desde suxtrai.es/panel/."""
    privado = ROOT / "_panel"
    privado.mkdir(exist_ok=True)
    (privado / "index.html").write_text(pagina_panel(), encoding="utf-8")
    (privado / "config.yml").write_text(config_editor(), encoding="utf-8")
    viejo = ROOT / "panel" / "editor" / "config.yml"
    if viejo.exists():
        viejo.unlink()
    for ruta, destino in (("panel", PANEL_URL + "/"), ("panel/editor", PANEL_URL + "/editor/")):
        (ROOT / ruta).mkdir(parents=True, exist_ok=True)
        (ROOT / ruta / "index.html").write_text(redireccion_panel(destino), encoding="utf-8")
    print("  ✓ _panel/ (panel privado) y /panel/ → " + PANEL_URL)


def campos_editor():
    """Campos del editor (Sveltia CMS); servicios y sectores salen de los mismos datos que la web."""
    def opciones(lista, etiqueta):
        return [{"label": x[etiqueta], "value": x["slug"]} for x in lista]
    return [
        {"name": "title", "label": "Título para Google", "widget": "string", "hint": "Menos de 60 caracteres. Es lo que sale en el buscador."},
        {"name": "h1", "label": "Titular del artículo", "widget": "string", "required": False, "hint": "Si lo dejáis vacío se usa el título."},
        {"name": "fecha", "label": "Fecha de publicación", "widget": "datetime", "time_format": False, "format": "YYYY-MM-DD", "date_format": "DD/MM/YYYY",
         "hint": "El artículo sale solo ese día a primera hora."},
        {"name": "borrador", "label": "Borrador (no publicar todavía)", "widget": "boolean", "default": True},
        {"name": "meta", "label": "Descripción para Google", "widget": "text", "hint": "Menos de 155 caracteres."},
        {"name": "resumen", "label": "Entradilla", "widget": "text", "hint": "Dos frases bajo el titular y en la tarjeta del blog."},
        {"name": "en_resumen", "label": "En resumen (3 puntos)", "widget": "list", "field": {"name": "punto", "label": "Punto", "widget": "string"}, "required": False},
        {"name": "servicios", "label": "Servicios relacionados", "widget": "select", "multiple": True, "required": False, "options": opciones(SERVICIOS, "nav")},
        {"name": "sectores", "label": "Sectores relacionados", "widget": "select", "multiple": True, "required": False, "options": opciones(SECTORES, "nav")},
        {"name": "etiqueta", "label": "Etiqueta de la portada", "widget": "string", "required": False, "hint": "Texto pequeño de la imagen para redes, p. ej. GRÚAS Y TRANSPORTE."},
        {"name": "faq", "label": "Preguntas frecuentes", "widget": "list", "required": False,
         "fields": [{"name": "pregunta", "label": "Pregunta", "widget": "string"}, {"name": "respuesta", "label": "Respuesta", "widget": "text"}]},
        {"name": "fuentes", "label": "Fuentes", "widget": "list", "required": False,
         "fields": [{"name": "nombre", "label": "Nombre", "widget": "string"}, {"name": "url", "label": "Enlace", "widget": "string"}]},
        {"name": "body", "label": "Texto", "widget": "markdown"},
    ]


def config_editor():
    config = {
        "backend": {"name": "github", "repo": REPO, "branch": "main", "base_url": PANEL_URL, "auth_endpoint": "auth"},
        "site_url": SITE, "display_url": SITE, "locale": "es",
        "media_folder": "assets/blog/subidas", "public_folder": "/assets/blog/subidas",
        "collections": [{
            "name": "blog", "label": "Artículos", "label_singular": "Artículo",
            "folder": "contenido/blog", "create": True, "extension": "md", "format": "frontmatter",
            "slug": "{{slug}}", "identifier_field": "title", "summary": "{{fecha}} · {{title}}",
            "sortable_fields": ["fecha", "title"], "preview_path": "blog/{{slug}}/",
            "fields": campos_editor(),
        }],
    }
    import yaml
    return "# Generado por scripts/build.py: no editar a mano.\n" + yaml.safe_dump(config, allow_unicode=True, sort_keys=False)


def llms_txt():
    lineas = [
        "# SuxtrAI",
        "",
        "> Automatización del back office de pymes con inteligencia artificial: lectura de facturas y albaranes de proveedor, cruce con pedidos, presupuestos y facturación sin teclear, clasificación de correos y documentos. Para obra y construcción, mantenimiento, grúas y transporte, logística, arquitectura e ingeniería, y limpieza y servicios. Con base en Bizkaia y clientes en toda España. Contacto: contact@suxtrai.es.",
        "",
        "## Páginas principales",
        f"- [Back office con IA]({SITE}{BACKOFFICE['path']}): qué tareas administrativas automatizamos y cómo",
        f"- [Servicios]({SITE}/servicios/): todos los servicios",
    ]
    lineas += [f"- [{s['h1']}]({SITE}/servicios/{s['slug']}/): {s['card']}" for s in SERVICIOS]
    lineas += ["", "## Sectores"] + [f"- [{s['nav']}]({SITE}/sectores/{s['slug']}/): {s['card']}" for s in SECTORES]
    lineas += ["", "## Guías"] + [f"- [{a['h1']}]({SITE}/blog/{a['slug']}/): {a['resumen']}" for a in ARTICULOS]
    lineas += ["", "## Opcional", f"- [Aviso legal]({SITE}/aviso-legal/)", f"- [Privacidad]({SITE}/privacidad/)", ""]
    (ROOT / "llms.txt").write_text("\n".join(lineas), encoding="utf-8")
    print("  ✓ llms.txt")


LASTMOD = Path(__file__).resolve().parent / "lastmod.json"
HUELLAS = {}


def huella(texto):
    """Resumen del contenido sin los datos que cambian solos (fecha de actualización, año del pie)."""
    texto = re.sub(r"Última actualización: \d{4}-\d{2}-\d{2}", "", texto)
    texto = re.sub(r"© \d{4}", "", texto)
    texto = texto.replace(UMAMI_JS, "")  # los eventos de analítica no cuentan como cambio de contenido
    # la barra superior tampoco: su desplegable del blog cambia con cada artículo nuevo
    texto = re.sub(r'<div class="suxtr-drop"[^>]*>.*?</div>', "", texto, flags=re.S)
    texto = texto.replace(NAV_JS, "")
    texto = re.sub(r"site\.css\?v=\d+", "site.css?v=2", texto)  # subir la versión del CSS no cuenta como cambio de contenido
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()[:16]


def escribir(path, contenido):
    HUELLAS[path] = huella(contenido)
    destino = ROOT / path.strip("/") / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(contenido, encoding="utf-8")
    print("  ✓", path)


def sitemap(paths):
    prio = {"/": "1.0", "/automatizacion-back-office/": "0.9", "/servicios/": "0.9", "/sectores/": "0.8", "/blog/": "0.7"}
    # lastmod: solo se actualiza la fecha de las páginas cuyo contenido ha cambiado desde la última vez.
    # La portada se compara sin el bloque pre-renderizado (que se regenera en cada ejecución).
    previo = json.loads(LASTMOD.read_text(encoding="utf-8")) if LASTMOD.exists() else {}
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    home = re.sub(re.escape(INICIO) + r".*?" + re.escape(FIN) + r"\n?", "", home, flags=re.S)
    HUELLAS["/"] = huella(home)
    estado = {}
    urls = []
    for p in paths:
        ant = previo.get(p)
        lm = ant["lastmod"] if ant and ant["huella"] == HUELLAS[p] else HOY
        estado[p] = {"huella": HUELLAS[p], "lastmod": lm}
        pr = prio.get(p, "0.3" if p in ("/aviso-legal/", "/privacidad/") else "0.8")
        urls.append(f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{lm}</lastmod>\n    <priority>{pr}</priority>\n  </url>")
    LASTMOD.write_text(json.dumps(estado, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    print("  ✓ sitemap.xml")


# ---------------------------------------------------------------------------
# Pre-renderizado de la portada
# ---------------------------------------------------------------------------
INICIO = "<!-- PRERENDER:INICIO (generado por scripts/build.py, no editar a mano) -->"
FIN = "<!-- PRERENDER:FIN -->"
# ids que se conservan para que funcionen los enlaces internos (#contacto...) sin JavaScript
ANCLAS = {"top", "servicios", "sectores", "calculadora", "metodo", "porque", "equipo", "faq", "contacto"}

JS_EXTRAER = """() => {
  const root = document.getElementById('dc-root');
  const c = root.cloneNode(true);
  c.querySelectorAll('video, canvas, iframe, script').forEach(e => e.remove());
  const escrito = c.querySelector('#suxtr-hero-type');
  if (escrito) escrito.textContent = 'Facturas y albaranes sin\\u00a0teclear.';
  const cursor = c.querySelector('#suxtr-hero-cursor');
  if (cursor) cursor.remove();
  c.querySelectorAll('[id]').forEach(e => { if (!ANCLAS.includes(e.id)) e.removeAttribute('id'); });
  c.querySelectorAll('[aria-live]').forEach(e => e.removeAttribute('aria-live'));
  const estilos = [...document.head.querySelectorAll('style')]
    .map(s => s.textContent)
    .filter(t => t.includes('scroll-behavior'))
    .join('\\n');
  return { html: c.innerHTML, css: estilos };
}"""


TPL_ABRE = '<script type="text/x-dc-template" id="suxtr-tpl">'
TPL_CARGA = ("<script>(function(){var t=document.getElementById('suxtr-tpl');if(!t)return;"
             "var d=document.createElement('div');d.innerHTML=t.textContent;t.replaceWith(d.firstElementChild)})();</script>")


def envolver_plantilla(src):
    """Mete la plantilla <x-dc> dentro de un <script> para que los buscadores no la lean
    como texto duplicado (ya tienen la copia pre-renderizada). Un script la restaura
    antes de que arranque support.js (que va con defer)."""
    if TPL_ABRE in src:
        return src
    i = src.index("<x-dc>")
    j = src.index("</x-dc>") + len("</x-dc>")
    plantilla = src[i:j]
    assert "</script" not in plantilla.lower() and "<!--" not in plantilla
    return src[:i] + TPL_ABRE + plantilla + "</script>\n" + TPL_CARGA + src[j:]


def servidor():
    class Silencioso(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = partial(Silencioso, directory=str(ROOT))
    srv = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def prerender():
    from playwright.sync_api import sync_playwright
    idx = ROOT / "index.html"
    src = idx.read_text(encoding="utf-8")
    # quitar el pre-renderizado anterior antes de volver a generarlo
    src = re.sub(re.escape(INICIO) + r".*?" + re.escape(FIN) + r"\n?", "", src, flags=re.S)
    src = envolver_plantilla(src)
    idx.write_text(src, encoding="utf-8")

    srv = servidor()
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.add_init_script("window.SUXTR_PRERENDER = true")  # sin escena 3D en la copia
        pg.route("**/cloud.umami.is/**", lambda r: r.abort())
        pg.goto(url, wait_until="networkidle")
        pg.wait_for_selector("#dc-root #contacto", timeout=20000)
        # recorrer la página para que se muestren las secciones que aparecen al hacer scroll
        alto = pg.evaluate("document.body.scrollHeight")
        for y in range(0, alto + 900, 450):
            pg.evaluate(f"window.scrollTo(0, {y})")
            pg.wait_for_timeout(120)
        pg.wait_for_timeout(1500)
        pg.evaluate("window.scrollTo(0, 0)")
        pg.wait_for_timeout(300)
        datos = pg.evaluate(JS_EXTRAER.replace("ANCLAS", json.dumps(sorted(ANCLAS))))
        b.close()
    srv.shutdown()

    contenido = datos["html"]
    bloque = (
        f"{INICIO}\n"
        f'<style>x-dc{{display:none!important}}</style>\n'
        f'<div id="suxtr-prerender">\n<style>{datos["css"]}</style>\n{contenido}\n</div>\n'
        # en cuanto la web real crea #dc-root se quita la copia, antes de que se pinte nada (sin saltos de diseño)
        "<script>(function(){var p=document.getElementById('suxtr-prerender');if(!p)return;"
        "var o=new MutationObserver(function(){if(document.getElementById('dc-root')){o.disconnect();p.remove();}});"
        "o.observe(document.body,{childList:true,subtree:true})})();</script>\n"
        f"{FIN}\n"
    )
    src = envolver_plantilla(src)
    src = src.replace(TPL_ABRE, bloque + TPL_ABRE, 1)
    idx.write_text(src, encoding="utf-8")
    print(f"  ✓ portada pre-renderizada ({len(contenido) // 1024} KB de HTML)")


def main():
    print("Generando páginas…")
    paths = ["/"]
    generadores = ([pagina_backoffice, pagina_servicios] + [partial(pagina_servicio, s) for s in SERVICIOS]
                   + [pagina_caso] + [pagina_sectores] + [partial(pagina_sector, s) for s in SECTORES]
                   + [pagina_blog] + [partial(pagina_blog_sector, s) for s in sectores_con_blog()] + [partial(pagina_articulo, a) for a in ARTICULOS]
                   + [pagina_aviso_legal, pagina_privacidad])
    for fn in generadores:
        path, contenido = fn()
        escribir(path, contenido)
        paths.append(path)
    for origen, destino in REDIRECCIONES.items():
        d = ROOT / origen.strip("/") / "index.html"
        d.parent.mkdir(parents=True, exist_ok=True)
        d.write_text(pagina_redireccion(origen, destino), encoding="utf-8")
        print("  ↪", origen, "→", destino)
    actualizar_menu_portada()
    sitemap(paths)
    llms_txt()
    # Artículos programados o en borrador: si existe una página antigua suya, se quita
    for a in TODOS_ARTICULOS:
        if not publicable(a, HOY):
            viejo = ROOT / "blog" / a["slug"] / "index.html"
            if viejo.exists():
                viejo.unlink()
                viejo.parent.rmdir() if not any(viejo.parent.iterdir()) else None
                print("  ✗ /blog/" + a["slug"] + "/ (todavía no se publica)")
    panel()  # fuera del sitemap
    if "--sin-prerender" not in sys.argv:
        print("Pre-renderizando la portada…")
        prerender()
    pendientes = [k for k, v in TITULAR.items() if not v]
    if pendientes:
        print("\nAviso: faltan datos del titular en scripts/build.py:", ", ".join(pendientes))


if __name__ == "__main__":
    main()
