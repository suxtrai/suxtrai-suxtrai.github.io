"""Textos de las páginas de back office, sectores y blog.

Cada página lleva su HTML en "cuerpo". Usa solo etiquetas sencillas: h2, h3, p, ul/li,
strong y enlaces internos. build.py se encarga de la cabecera, el pie y los datos estructurados.
"""

# ---------------------------------------------------------------------------
# Página pilar
# ---------------------------------------------------------------------------
BACKOFFICE = {
    "path": "/automatizacion-back-office/",
    "title": "Automatización del back office con IA para pymes",
    "meta": "Facturas, albaranes, presupuestos, correos y documentos: automatizamos el trabajo administrativo de las pymes con IA, conectada a vuestras herramientas.",
    "h1": "Automatización del back office con IA para pymes",
    "lead": "Facturas de proveedor, albaranes, presupuestos, partes de trabajo, correos y documentos que nadie encuentra. El trabajo administrativo que no se ve pero se come horas cada semana. Lo automatizamos con IA y lo conectamos con las herramientas que ya usáis.",
    "faq": [
        ("¿Qué es exactamente el back office?", "Es todo el trabajo administrativo que sostiene la empresa sin estar de cara al cliente: compras, facturación, revisión de albaranes, presupuestos, archivo de documentos, conciliaciones e informes."),
        ("¿Hace falta cambiar de ERP o de programa de contabilidad?", "No. La IA se coloca delante de vuestras herramientas: lee, ordena y prepara los datos, y se los pasa a vuestro ERP, a contabilidad o a una hoja de cálculo."),
        ("¿La IA lo hace todo sola?", "Hace el trabajo repetitivo y marca lo dudoso. Las decisiones y las excepciones las sigue viendo una persona, pero solo esas, no todos los documentos."),
        ("¿Por dónde se empieza?", "Por un diagnóstico: vemos qué tareas os quitan más tiempo y cuál conviene automatizar primero."),
    ],
    "cuerpo": """
<section><div class="inner">
<p class="eyebrow">El problema</p>
<h2>Horas de oficina que no aportan nada</h2>
<p>En casi todas las pymes hay una o varias personas dedicadas a pasar datos de un sitio a otro: del PDF del proveedor al programa de contabilidad, del parte de trabajo a la factura, del correo del cliente al pedido. Es trabajo necesario, pero no aporta valor y es donde se cuelan los errores.</p>
<p>Además, como lleva tanto tiempo, lo importante se hace tarde: los albaranes se revisan a fin de mes (o nunca), los presupuestos salen días después de la visita y hay trabajos que se olvidan de facturar.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué automatizamos</p>
<h2>Las tareas que más tiempo se comen</h2>
<div class="grid">
<a class="card" href="/servicios/automatizacion-facturas-albaranes/"><h3>Facturas y albaranes de proveedor</h3><p>Lectura automática y cruce entre albarán, factura y pedido. Solo revisáis lo que no cuadra.</p><span class="more">Ver servicio →</span></a>
<a class="card" href="/servicios/presupuestos-facturas-automaticos/"><h3>Presupuestos y facturación</h3><p>Presupuestos y facturas a partir de partes, mediciones y servicios realizados, con vuestras tarifas.</p><span class="more">Ver servicio →</span></a>
<div class="card"><h3>Pedidos que llegan por correo</h3><p>Pedidos de clientes en PDF, Excel o texto del correo que pasan solos a vuestro ERP, listos para servir.</p></div>
<a class="card" href="/servicios/correos-y-documentos/"><h3>Correos y documentos</h3><p>Cada correo y cada adjunto a su carpeta, a su responsable o a su flujo, sin que nadie lo tenga que leer primero.</p><span class="more">Ver servicio →</span></a>
<div class="card"><h3>Informes que se hacen solos</h3><p>Resúmenes de compras, márgenes por obra o trabajos pendientes de facturar, generados cada semana.</p></div>
<div class="card"><h3>Partes y certificaciones</h3><p>Partes de trabajo, de máquina o de servicio convertidos en certificaciones y facturas, sin que se quede nada sin cobrar.</p></div>
</div>
</div></section>
<section><div class="inner">
<p class="eyebrow">Cómo lo hacemos</p>
<h2>IA para lo repetitivo, personas para las excepciones</h2>
<ul class="checks">
<li><strong>Sin cambiar vuestra forma de trabajar.</strong> Los documentos siguen llegando por correo, escáner o foto del móvil.</li>
<li><strong>Lectura con IA, no con plantillas.</strong> Entiende formatos distintos de cada proveedor sin configurar uno a uno.</li>
<li><strong>Revisión solo de lo dudoso.</strong> Lo que cuadra pasa solo; lo que no, se os muestra con el documento original al lado.</li>
<li><strong>Conectado a lo que ya usáis.</strong> ERP, programa de contabilidad, hojas de cálculo o correo.</li>
<li><strong>Por fases.</strong> Empezamos por la tarea que más compensa y medimos el resultado antes de seguir.</li>
</ul>
</div></section>
<section><div class="inner">
<p class="eyebrow">Por sectores</p>
<h2>Cómo se aplica en vuestro sector</h2>
{{SECTORES}}
</div></section>
""",
}

# ---------------------------------------------------------------------------
# Sectores
# ---------------------------------------------------------------------------
SECTORES = [
    {
        "slug": "construccion-reformas",
        "nav": "Obra y construcción",
        "tipos": ["Rehabilitación de edificios", "Fachadas y cubiertas", "Excavaciones y movimiento de tierras", "Reformas", "Obra civil", "Demoliciones", "Instalaciones (electricidad, fontanería, climatización)", "Pintura e impermeabilización"],
        "title": "Albaranes y facturas con IA para obra, reformas y rehabilitación",
        "meta": "Automatizamos albaranes y facturas de proveedor en constructoras y reformas: coste real por obra, cruce con lo pactado y presupuestos desde la visita.",
        "h1": "Automatización de albaranes y facturas para constructoras y reformas",
        "lead": "Albaranes que se pierden entre obras, facturas de proveedor que nadie cruza y presupuestos que salen tarde. Automatizamos esa parte para que la oficina vaya al ritmo de las obras y sepáis cuánto cuesta cada una mientras se hace.",
        "card": "Albaranes por obra, cruce con facturas, certificaciones y presupuestos desde mediciones.",
        "faq": [
            ("¿Se pueden imputar los albaranes a cada obra?", "Sí. Al leer el albarán se identifica la obra (por referencia, dirección de entrega o pedido) y el coste queda asignado. Si el albarán no trae datos suficientes, el sistema no adivina: lo deja en una bandeja para que alguien lo asigne."),
            ("¿Sirve para presupuestos de reforma muy distintos entre sí?", "Sí. Se parte de las notas de la visita o de una medición y se generan las partidas con vuestras tarifas. Siempre lo revisa alguien antes de enviarlo."),
            ("¿Los encargados tienen que aprender una herramienta nueva?", "No necesariamente. Los albaranes pueden seguir llegando como hoy: una foto desde el móvil, un PDF por correo o papel escaneado en la oficina."),
            ("¿Funciona con facturas de subcontratas y de alquiler de maquinaria?", "Sí. Son documentos con otro formato, pero el planteamiento es el mismo: se leen, se asignan a la obra y se comparan con lo pactado."),
            ("¿Tenemos que cambiar de programa de gestión o de contabilidad?", "No. Nos adaptamos al que uséis. Los datos revisados se pasan por integración, por importación o en una hoja de cálculo."),
            ("¿Cuánto cuesta?", "No publicamos tarifas porque cada solución se construye a medida. Trabajamos por fases cerradas: el alcance y la propuesta de cada fase se definen con vosotros antes de empezar. El diagnóstico inicial sirve para concretarlo."),
            ("¿Cuánto tarda en verse algo funcionando?", "Normalmente entre dos y cuatro semanas hay un prototipo con vuestros documentos reales. La puesta en producción depende de las integraciones que haga falta."),
            ("¿Qué pasa con los precios pactados con cada proveedor?", "Son información confidencial y se tratan como tal: firmamos acuerdo de confidencialidad, trabajamos con proveedores que no usan vuestros datos para entrenar modelos y, si hace falta, se despliega en vuestra infraestructura."),
        ],
        "cuerpo": """
<section><div class="inner">
<p class="eyebrow">Lo que pasa hoy</p>
<h2>Muchas obras, muchos proveedores, mucho papel</h2>
<p>En una empresa de construcción, reformas o rehabilitación llegan cada semana decenas de albaranes de almacenes de materiales, alquiler de maquinaria y subcontratas. A menudo viajan en la furgoneta, se fotografían con el móvil o se quedan en la obra.</p>
<p>A fin de mes llegan las facturas y toca comprobar, una a una, que lo facturado coincide con lo entregado y con el precio pactado. Como es tan pesado, se hace por encima, y así se pagan materiales que no llegaron o precios que no eran los acordados. Y saber cuánto lleva gastado cada obra se convierte en un trabajo de días.</p>
<p>El resultado es que el margen de una obra se conoce cuando ya está terminada, justo cuando ya no se puede corregir nada.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Dónde se escapa el dinero</p>
<h2>Los descuadres de siempre</h2>
<div class="grid">
<div class="card"><h3>Precios que no son los pactados</h3><p>La factura aplica la tarifa general en lugar del precio acordado o de un descuento. Con decenas de líneas por factura, nadie lo ve.</p></div>
<div class="card"><h3>Material que no llegó o llegó a medias</h3><p>Se factura el pedido completo y a la obra llegó una parte. Sin el albarán delante, se paga igual.</p></div>
<div class="card"><h3>Albaranes que nunca se facturan</h3><p>No es dinero perdido, pero el coste de la obra queda incompleto y el margen que creéis tener no es el real.</p></div>
<div class="card"><h3>Portes y recargos no acordados</h3><p>Aparecen en la factura sin que nadie los pactara. Son pequeños, pero se repiten en cada pedido.</p></div>
<div class="card"><h3>Facturas duplicadas</h3><p>El mismo albarán en dos facturas, o la misma factura recibida dos veces por correo.</p></div>
<div class="card"><h3>Gasto sin obra asignada</h3><p>Cuando el albarán no dice a qué obra va, el gasto acaba en «varios» y el coste real de cada obra se conoce tarde.</p></div>
</div>
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué automatizamos</p>
<h2>Qué cambia con IA</h2>
<ul class="checks">
<li>Los albaranes se leen al llegar (foto, PDF o correo) y se asignan a su obra.</li>
<li>Las facturas de proveedor se cruzan automáticamente con sus albaranes y con los precios pactados.</li>
<li>Avisos de diferencias: cantidades, precios, portes, albaranes sin facturar o facturas duplicadas.</li>
<li>Coste acumulado por obra actualizado cada día, no a fin de mes.</li>
<li>Presupuestos de reforma a partir de las notas de la visita o de una medición, con vuestras partidas y tarifas.</li>
<li>Partes de máquina y de cuadrilla (horas, viajes, toneladas) convertidos en certificaciones y facturas, útil en excavaciones y movimiento de tierras.</li>
<li>Certificaciones de subcontratas comprobadas contra lo contratado y contra la certificación anterior.</li>
</ul>
<p>Más detalle en el <a href="/servicios/automatizacion-facturas-albaranes/">programa de albaranes y facturas con IA</a> y en <a href="/servicios/presupuestos-facturas-automaticos/">presupuestos y facturas automáticos</a>.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Cómo funciona</p>
<h2>Así queda el día a día en la oficina</h2>
<div class="grid">
<div class="card"><span class="num">01</span><h3>Llega el albarán</h3><p>El encargado hace una foto, el almacén lo manda por correo o llega en PDF. Cada uno sigue trabajando como hasta ahora.</p></div>
<div class="card"><span class="num">02</span><h3>Se lee y se asigna</h3><p>La IA extrae proveedor, líneas, cantidades y precios, e identifica la obra por referencia, dirección o pedido. Si duda, lo marca.</p></div>
<div class="card"><span class="num">03</span><h3>Se cruza con la factura</h3><p>Cuando llega la factura se compara con sus albaranes y con los precios pactados. Solo se señalan las diferencias.</p></div>
<div class="card"><span class="num">04</span><h3>Veis el coste de cada obra</h3><p>El gasto por obra se actualiza según llegan los documentos. Lo correcto pasa a contabilidad; lo dudoso lo revisa una persona.</p></div>
</div>
</div></section>
<section><div class="inner">
<p class="eyebrow">Documentos</p>
<h2>Qué documentos leemos</h2>
<ul class="checks">
<li><strong>Albaranes de materiales</strong> en foto del móvil, PDF o papel escaneado, con o sin anotaciones a mano.</li>
<li><strong>Facturas de proveedores</strong>, de subcontratas y de alquiler de maquinaria.</li>
<li><strong>Tarifas o precios pactados</strong> con cada proveedor, para compararlos con lo facturado.</li>
<li><strong>Notas de visita y mediciones</strong>, para preparar presupuestos de reforma.</li>
</ul>
</div></section>
<section><div class="inner">
<p class="eyebrow">Por dónde empezar</p>
<h2>Un proveedor, unas cuantas obras</h2>
<p>No hace falta cambiarlo todo. Lo habitual es empezar por uno o dos proveedores con mucho volumen y varias obras en marcha: en dos a cuatro semanas hay un prototipo funcionando con vuestros documentos reales, y se mide frente a cómo lo hacéis hoy.</p>
<p>Si compensa, se amplía a más proveedores y obras. Si no, lo sabéis pronto y con poco gasto. Podéis ver cómo encaja en el conjunto del <a href="/automatizacion-back-office/">back office con IA</a>.</p>
</div></section>
""",
    },
    {
        "slug": "talleres-mantenimiento",
        "nav": "Mantenimiento",
        "tipos": ["Mantenimiento de edificios y comunidades", "Climatización y calefacción", "Ascensores", "Protección contra incendios", "Mantenimiento industrial", "Talleres de vehículos y maquinaria"],
        "title": "IA para empresas de mantenimiento: partes, órdenes y facturas",
        "meta": "Automatizamos el back office de empresas de mantenimiento y talleres: partes y órdenes de trabajo, contratos, recambios y presupuestos sin teclear.",
        "h1": "IA para empresas de mantenimiento y talleres",
        "lead": "Partes de trabajo, órdenes de reparación, contratos de mantenimiento, recambios que llegan con su albarán y facturas al cliente. Automatizamos la parte administrativa para que los técnicos no dependan de la oficina ni la oficina de los técnicos.",
        "card": "Partes, órdenes de trabajo, contratos y recambios al día.",
        "faq": [
            ("¿Se integra con nuestro programa de gestión del taller?", "En la mayoría de casos sí, por integración directa o por importación. Lo vemos en el diagnóstico con vuestro programa concreto."),
            ("¿Y si un recambio llega sin pedido?", "Se marca como incidencia para que alguien decida si se acepta, se devuelve o se asigna a una orden de trabajo."),
        ],
        "cuerpo": """
<section><div class="inner">
<p class="eyebrow">Lo que pasa hoy</p>
<h2>Los técnicos trabajan, la oficina se atasca</h2>
<p>En una empresa de mantenimiento o un taller cada intervención mueve papel: el aviso, el parte o la orden de trabajo, los recambios pedidos a varios proveedores con sus albaranes, las horas de cada técnico, el presupuesto que hay que aprobar y la factura final. Y encima, los contratos de mantenimiento con sus revisiones periódicas y su facturación recurrente.</p>
<p>Cuando todo eso se pasa a mano, las facturas de recambios no se comprueban contra lo pedido, hay horas que no se cargan a la orden y los presupuestos tardan en salir.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué automatizamos</p>
<h2>Qué cambia con IA</h2>
<ul class="checks">
<li>Lectura de albaranes y facturas de recambios y cruce con los pedidos y las órdenes de trabajo.</li>
<li>Presupuestos de reparación a partir del diagnóstico del técnico, con vuestros precios de mano de obra y recambios.</li>
<li>Facturas al cliente preparadas a partir de la orden de trabajo cerrada.</li>
<li>Avisos de órdenes terminadas pendientes de facturar.</li>
<li>Facturación periódica de los contratos de mantenimiento, con las intervenciones fuera de contrato añadidas aparte.</li>
</ul>
<p>Más detalle en <a href="/servicios/automatizacion-facturas-albaranes/">automatización de facturas y albaranes</a>.</p>
</div></section>
""",
    },
    {
        "slug": "transporte-gruas",
        "nav": "Grúas y transporte",
        "tipos": ["Grúas de asistencia en carretera", "Grúas autopropulsadas", "Grúas torre", "Plataformas elevadoras", "Transporte especial", "Alquiler de maquinaria con operador"],
        "title": "IA para transporte y grúas: facturación automática",
        "meta": "Facturación automática para transporte y grúas de asistencia: partes, kilómetros, esperas y peajes convertidos en facturas sin teclear.",
        "h1": "IA para empresas de transporte y grúas",
        "lead": "Cada servicio genera un parte con kilómetros, horas de espera, peajes y suplementos. Pasarlo a factura a mano lleva horas y siempre se escapa algo. Lo automatizamos.",
        "card": "Partes de servicio, kilómetros y esperas convertidos en facturas sin teclear.",
        "faq": [
            ("¿Funciona con las tarifas de cada aseguradora o cliente?", "Sí. Cada cliente tiene sus tarifas y condiciones, y el sistema aplica las que tocan a cada servicio. Lo que no encaja se marca para revisarlo."),
            ("¿Los conductores tienen que cambiar cómo rellenan el parte?", "No necesariamente. Se puede leer el parte tal y como se hace hoy, aunque sea en papel y con una foto. Si queréis, también se puede pasar a un formulario en el móvil."),
        ],
        "cuerpo": """
<section><div class="inner">
<p class="eyebrow">Lo que pasa hoy</p>
<h2>Cada servicio es una factura distinta</h2>
<p>En el transporte y la asistencia en carretera cada servicio es diferente: salida, kilómetros con y sin carga, horas de espera, peajes, trabajo nocturno o en festivo, suplementos. Y cada cliente o aseguradora tiene sus propias tarifas y su forma de recibir la factura.</p>
<p>Todo eso suele estar en partes en papel, en mensajes o en una hoja de cálculo. Convertirlo en facturas lleva horas en la oficina y es fácil olvidarse de un suplemento o de una espera, que es dinero que no se cobra.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué automatizamos</p>
<h2>Qué cambia con IA</h2>
<ul class="checks">
<li>Lectura del parte de servicio, aunque sea una foto del papel.</li>
<li>Cálculo de cada línea con las tarifas de ese cliente: kilómetros, esperas, peajes y suplementos.</li>
<li>Factura preparada en vuestro programa de facturación, lista para revisar y enviar.</li>
<li>Avisos de servicios realizados que aún no se han facturado.</li>
<li>Lectura de facturas de proveedores (combustible, talleres, peajes) y cruce con lo esperado.</li>
</ul>
<p>Más detalle en <a href="/servicios/presupuestos-facturas-automaticos/">presupuestos y facturas automáticos</a>. Y tenéis un <a href="/caso-practico/facturar-servicios-de-grua/">caso práctico con datos de ejemplo</a> de cómo se convierte el aviso de un conductor en líneas facturables.</p>
</div></section>
""",
    },
    {
        "slug": "distribucion-mayoristas",
        "nav": "Logística y distribución",
        "tipos": ["Transporte de mercancías", "Almacenes y operadores logísticos", "Paquetería y última milla", "Distribuidores y mayoristas", "Almacenes de materiales de construcción"],
        "title": "IA para logística y distribución: pedidos, albaranes y facturas",
        "meta": "Para empresas de logística, transporte de mercancías y distribución: pedidos por correo al ERP, albaranes de entrega firmados y facturas cruzadas con lo recibido.",
        "h1": "IA para logística, transporte de mercancías y distribución",
        "lead": "Pedidos de clientes en PDF, Excel o en el cuerpo del correo, albaranes de entrega y CMR firmados, y facturas de proveedores y transportistas que hay que cruzar con lo recibido. Automatizamos las puntas del proceso para que el almacén y los camiones no esperen a la oficina.",
        "card": "Pedidos por correo al ERP, albaranes de entrega y facturas cruzadas con lo recibido.",
        "faq": [
            ("¿Entiende pedidos escritos de forma libre?", "Sí. La IA reconoce los productos aunque el cliente use su propia descripción o su referencia, y pregunta cuando no está segura."),
            ("¿Qué pasa con los precios especiales de cada cliente?", "Se aplican las tarifas que tengáis en el ERP para cada cliente; si un pedido trae un precio distinto, se marca para revisar."),
        ],
        "cuerpo": """
<section><div class="inner">
<p class="eyebrow">Lo que pasa hoy</p>
<h2>Teclear pedidos y comprobar facturas</h2>
<p>En la distribución el volumen está en los detalles: decenas de pedidos al día que llegan cada uno en un formato, y facturas de proveedores que hay que comprobar contra lo que realmente entró en el almacén.</p>
<p>Teclear los pedidos en el ERP retrasa la preparación y provoca errores de referencia o de cantidad. Y comprobar las facturas de compra se suele dejar para cuando hay tiempo.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué automatizamos</p>
<h2>Qué cambia con IA</h2>
<ul class="checks">
<li>Lectura de pedidos de clientes desde el correo (PDF, Excel o texto) y alta automática en el ERP.</li>
<li>Reconocimiento de productos por descripción o referencia del cliente.</li>
<li>Facturas de proveedor cruzadas con pedidos de compra y entradas de almacén.</li>
<li>Avisos de precios distintos a la tarifa, faltas y duplicados.</li>
<li>Albaranes de entrega y CMR firmados leídos y archivados con su pedido, para facturar en cuanto se entrega.</li>
<li>Facturas de transportistas subcontratados comprobadas contra los portes realizados.</li>
</ul>
<p>Más detalle en <a href="/servicios/automatizacion-facturas-albaranes/">automatización de facturas y albaranes</a>.</p>
</div></section>
""",
    },
    {
        "slug": "arquitectura-ingenieria",
        "nav": "Arquitectura e ingeniería",
        "tipos": ["Estudios de arquitectura", "Ingenierías", "Aparejadores y arquitectos técnicos", "Dirección de obra y project management", "Topografía", "Coordinación de seguridad y salud"],
        "title": "IA para estudios de arquitectura e ingenierías: facturas y documentos",
        "meta": "Automatizamos el back office de estudios de arquitectura e ingenierías: honorarios por hitos, certificaciones, facturas de colaboradores y correos de obra.",
        "h1": "Back office con IA para estudios de arquitectura e ingenierías",
        "lead": "Honorarios por fases, certificaciones de obra, facturas de colaboradores y cientos de correos con contratistas y clientes. Automatizamos esa parte para que el equipo técnico dedique sus horas a los proyectos y no al papeleo.",
        "card": "Honorarios por hitos, certificaciones y correos de obra ordenados y facturados a tiempo.",
        "faq": [
            ("¿Sirve para facturar honorarios por fases o hitos?", "Sí. Se parte del contrato o de la propuesta de honorarios de cada proyecto y, cuando una fase se marca como terminada, se prepara la factura con su porcentaje. Siempre la revisa alguien antes de emitirla."),
            ("¿Podéis ayudarnos con las certificaciones de obra?", "Sí. Se leen las mediciones y la certificación del contratista, se comparan con el presupuesto contratado y con la certificación anterior, y se marcan las partidas que no cuadran para que la dirección facultativa las revise."),
            ("¿Qué hacéis con los correos de cada proyecto?", "Se clasifican por proyecto y por tipo (planos, facturas, actas, requerimientos) y los adjuntos se guardan en la carpeta del proyecto con un nombre claro. Así no depende de que cada uno archive lo suyo."),
        ],
        "cuerpo": """
<section><div class="inner">
<p class="eyebrow">Lo que pasa hoy</p>
<h2>Técnicos haciendo de administrativos</h2>
<p>En un estudio de arquitectura o una ingeniería pequeña, el papeleo lo acaban haciendo las mismas personas que llevan los proyectos: preparar la factura de honorarios cuando se entrega una fase, revisar certificaciones de obra, pagar a colaboradores e ingenierías externas y archivar los correos de cada proyecto.</p>
<p>Como no es su trabajo principal, se hace tarde: hay fases entregadas que se facturan semanas después, certificaciones que se revisan por encima y documentos que nadie encuentra cuando hacen falta.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué automatizamos</p>
<h2>Qué cambia con IA</h2>
<ul class="checks">
<li>Facturas de honorarios preparadas por hito o por fase, según el contrato de cada proyecto.</li>
<li>Comprobación de certificaciones de obra contra el presupuesto contratado y la certificación anterior.</li>
<li>Facturas de colaboradores y proveedores leídas, imputadas a su proyecto y comprobadas contra lo acordado.</li>
<li>Correos y adjuntos de cada proyecto clasificados y archivados en su carpeta.</li>
<li>Presupuestos de honorarios a partir de la descripción del encargo, con vuestras tarifas.</li>
</ul>
<p>Más detalle en <a href="/servicios/correos-y-documentos/">correos y documentos que se clasifican solos</a> y en <a href="/servicios/presupuestos-facturas-automaticos/">presupuestos y facturas automáticos</a>.</p>
</div></section>
""",
    },
    {
        "slug": "limpieza-servicios",
        "nav": "Limpieza y servicios",
        "tipos": ["Limpieza de oficinas y comunidades", "Limpieza industrial", "Jardinería", "Control de plagas", "Facility services", "Conserjería y mantenimiento ligero"],
        "title": "IA para empresas de limpieza y servicios: partes y facturas",
        "meta": "Automatizamos la facturación de empresas de limpieza y servicios: partes por centro, servicios extra, facturas recurrentes y albaranes de productos.",
        "h1": "Back office con IA para empresas de limpieza y servicios",
        "lead": "Decenas de centros, servicios recurrentes, extras que se piden por teléfono y partes firmados por el cliente. Automatizamos la facturación y el papeleo para que cada servicio hecho se cobre y la oficina no viva a fin de mes.",
        "card": "Partes por centro, extras y facturación recurrente sin teclear.",
        "faq": [
            ("¿Sirve para facturación recurrente con extras?", "Sí. La cuota fija de cada centro se prepara sola cada mes y los servicios extra (limpiezas puntuales, cristales, abrillantados) se añaden a partir de los partes, para que no se quede ninguno sin facturar."),
            ("¿Qué pasa con los partes en papel firmados por el cliente?", "Se leen a partir de una foto o un escaneo: centro, fecha, horas, servicio y firma. Si falta algo o no se lee bien, se marca para revisarlo."),
            ("¿Puede controlar el gasto en productos por centro?", "Sí. Los albaranes y facturas de productos y material se leen y se imputan al centro, y se comparan con los precios pactados con el proveedor."),
        ],
        "cuerpo": """
<section><div class="inner">
<p class="eyebrow">Lo que pasa hoy</p>
<h2>Muchos centros, muchos partes, muchas facturas pequeñas</h2>
<p>Una empresa de limpieza, jardinería o servicios trabaja con muchos clientes a la vez, cada uno con su contrato, sus horas y sus extras. Los partes llegan en papel, por WhatsApp o en una hoja de cálculo, y a fin de mes alguien tiene que juntarlo todo para facturar.</p>
<p>En ese paso se escapan los servicios extra que se pidieron de palabra, las horas de más y los centros con condiciones especiales. Y el gasto en productos y material por centro casi nunca se llega a conocer.</p>
</div></section>
<section><div class="inner">
<p class="eyebrow">Qué automatizamos</p>
<h2>Qué cambia con IA</h2>
<ul class="checks">
<li>Lectura de partes de trabajo, aunque sean una foto del papel firmado.</li>
<li>Facturas mensuales por centro preparadas solas, con la cuota fija y los extras realizados.</li>
<li>Avisos de servicios hechos que no se han facturado y de centros por encima de las horas pactadas.</li>
<li>Albaranes y facturas de productos imputados a cada centro y comprobados contra lo pactado.</li>
<li>Presupuestos de nuevos servicios a partir de la visita, con vuestras tarifas.</li>
</ul>
<p>Más detalle en <a href="/servicios/presupuestos-facturas-automaticos/">presupuestos y facturas automáticos</a> y en <a href="/servicios/automatizacion-facturas-albaranes/">facturas y albaranes de proveedor</a>.</p>
</div></section>
""",
    },
]

# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------
ARTICULOS = [
    {
        "slug": "cruzar-albaranes-con-facturas",
        "fecha": "2026-11-23",
        "modificado": "2026-11-27",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes"], "sectores": ["construccion-reformas", "distribucion-mayoristas", "talleres-mantenimiento"]},
        "title": "Cómo cruzar albaranes con facturas sin hacerlo a mano",
        "meta": "Guía práctica para cruzar albaranes con facturas de proveedor: errores habituales, cómo hacerlo bien en Excel y cuándo compensa automatizarlo con IA.",
        "h1": "Cómo cruzar albaranes con facturas de proveedor sin hacerlo a mano",
        "resumen": "Por qué conviene cruzar albaranes con facturas, qué errores se detectan, cómo organizarlo en una hoja de cálculo y cuándo compensa automatizarlo.",
        "cuerpo": """
<p>Comprobar que lo que factura cada proveedor coincide con lo que realmente se recibió es una de esas tareas que todas las empresas saben que deberían hacer y casi ninguna hace bien. No por descuido, sino porque hacerlo a mano lleva muchísimo tiempo.</p>
<h2>Por qué merece la pena cruzar albaranes y facturas</h2>
<p>El albarán es la prueba de lo que se entregó; la factura, lo que se cobra. Entre uno y otro aparecen diferencias con más frecuencia de lo que parece, casi siempre sin mala intención: un error al teclear, una tarifa antigua, un porte que se cobra dos veces. Si nadie compara, esas diferencias se pagan.</p>
<h2>Los errores más habituales</h2>
<ul>
<li><strong>Precio distinto al pactado:</strong> la factura aplica la tarifa general en lugar del precio acordado o el descuento.</li>
<li><strong>Cantidades:</strong> se factura más material del que consta en el albarán, o se factura un pedido completo que llegó a medias.</li>
<li><strong>Albaranes facturados dos veces</strong> en facturas distintas.</li>
<li><strong>Portes y recargos</strong> que no estaban acordados.</li>
<li><strong>Albaranes que nunca se facturan:</strong> no es dinero perdido, pero sí descuadres en el coste real de cada trabajo u obra.</li>
</ul>
<h2>Cómo hacerlo bien a mano</h2>
<p>Si todavía no queréis automatizar nada, una hoja de cálculo bien organizada ya ayuda mucho:</p>
<ol>
<li>Registrad cada albarán al recibirlo, no a fin de mes: proveedor, número, fecha, obra o pedido y líneas con cantidad.</li>
<li>Al llegar la factura, marcad qué albaranes incluye y comparad línea a línea cantidades y precios con la tarifa pactada.</li>
<li>Dejad una columna de estado (cuadra, diferencia, pendiente) y otra de comentario para reclamar.</li>
<li>Una vez al mes, filtrad los albaranes sin facturar y los facturados dos veces.</li>
</ol>
<p>Para empezar rápido, tenéis una <a href="/blog/plantilla-excel-cruce-albaranes-facturas/">plantilla de Excel para cruzar albaranes con facturas</a> que hace las comparaciones y marca las diferencias. Y si queréis un repaso más amplio antes de pagar, la <a href="/blog/comprobar-factura-proveedor-antes-de-pagar/">lista de comprobaciones para una factura de proveedor</a>.</p>
<p>El problema es el tiempo: con muchos proveedores, registrar y comparar se convierte en horas cada semana, y es justo lo primero que se deja de hacer cuando hay prisa.</p>
<h2>Cuándo compensa automatizarlo</h2>
<p>Compensa cuando recibís muchos albaranes al mes, de varios proveedores y en formatos distintos (PDF, papel, foto), o cuando necesitáis saber el coste real de cada obra o trabajo sin esperar al cierre.</p>
<p>Con IA el proceso es el mismo de la lista anterior, pero sin teclear: los albaranes y las facturas se leen al llegar, sea cual sea el formato; se cruzan entre sí y con los precios pactados, y solo se os enseñan las diferencias, con el documento original al lado para decidir. Lo que cuadra pasa directamente a contabilidad.</p>
<p>Si trabajáis en obra o reformas, el siguiente paso es <a href="/blog/imputar-albaranes-a-obra/">imputar cada albarán a su obra</a> y <a href="/blog/control-costes-por-obra/">controlar el coste de cada obra</a>. Y si queréis ver cómo funcionaría con vuestros documentos, lo explicamos en la página del <a href="/servicios/automatizacion-facturas-albaranes/">programa para cruzar albaranes y facturas</a>.</p>
""",
    },
    {
        "slug": "ocr-o-ia-para-leer-facturas",
        "fecha": "2026-11-23",
        "modificado": "2026-11-27",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes"], "sectores": ["construccion-reformas"]},
        "title": "OCR o IA para leer facturas: diferencias",
        "meta": "Diferencias entre el OCR tradicional y la lectura de facturas con IA: plantillas, formatos distintos, errores y cuándo conviene cada uno.",
        "h1": "OCR o IA para leer facturas: qué diferencia hay",
        "resumen": "El OCR convierte la imagen en texto; la IA entiende qué es cada dato. Cuándo basta con uno y cuándo hace falta la otra.",
        "cuerpo": """
<p>Cuando una empresa quiere dejar de teclear facturas, la primera palabra que aparece es OCR. Pero leer el texto de una factura no es lo mismo que entenderla, y esa diferencia es la que explica por qué muchas implantaciones de OCR acaban con alguien corrigiendo datos igualmente.</p>
<h2>Qué hace el OCR</h2>
<p>El reconocimiento óptico de caracteres (OCR) convierte una imagen o un PDF escaneado en texto. Es una tecnología madura y muy fiable para eso: sabe qué letras y números hay en la página.</p>
<p>Lo que no sabe es qué significa cada cosa. Para extraer el número de factura, la fecha o el total, el OCR tradicional necesita reglas o plantillas: «el total está abajo a la derecha, después de la palabra TOTAL». Funciona bien con pocos proveedores que siempre envían el mismo formato.</p>
<h2>Qué añade la IA</h2>
<p>Los modelos de IA actuales no se limitan a leer el texto: interpretan el documento como lo haría una persona. Reconocen cuál es el proveedor, qué líneas son conceptos y cuáles descuentos, dónde está la base imponible aunque cada proveedor la llame de forma distinta, o que un número escrito a mano en un albarán es una cantidad.</p>
<ul>
<li><strong>Sin plantillas por proveedor:</strong> un proveedor nuevo o un cambio de formato no rompe nada.</li>
<li><strong>Documentos difíciles:</strong> fotos torcidas, albaranes con anotaciones a mano, tablas con muchas líneas.</li>
<li><strong>Contexto:</strong> puede comprobar que las líneas suman el total o que el IVA es coherente, y avisar cuando algo no cuadra.</li>
</ul>
<h2>¿Y los errores?</h2>
<p>Ningún sistema acierta el cien por cien. La diferencia está en qué hace cuando duda. Un buen sistema con IA indica su nivel de confianza en cada dato y manda a revisión humana solo lo dudoso, en lugar de dar por bueno un dato mal leído.</p>
<h2>Cuál necesita tu empresa</h2>
<p>Si recibís pocas facturas, siempre de los mismos proveedores y en PDF digital, un OCR con plantillas puede ser suficiente. Si tenéis muchos proveedores, formatos variados, albaranes en papel o fotos desde la obra, la IA os ahorrará el mantenimiento de plantillas y gran parte de la corrección manual.</p>
<p>Y si el objetivo no es solo leer, sino cruzar facturas con albaranes y pedidos, la IA es casi imprescindible. Lo contamos en <a href="/blog/cruzar-albaranes-con-facturas/">cómo cruzar albaranes con facturas</a>. Y si estáis eligiendo herramienta, <a href="/blog/software-albaranes-constructoras/">qué mirar antes de elegir un software de albaranes</a>.</p>
""",
    },
    {
        "slug": "tareas-administrativas-automatizar-pyme",
        "fecha": "2026-11-23",
        "modificado": "2026-11-27",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes", "presupuestos-facturas-automaticos"], "sectores": ["construccion-reformas"]},
        "title": "7 tareas administrativas que una pyme puede automatizar",
        "meta": "Las tareas de back office que más tiempo quitan en una pyme y que ya se pueden automatizar con IA: facturas, albaranes, presupuestos y pedidos.",
        "h1": "7 tareas administrativas que una pyme puede automatizar con IA",
        "resumen": "De la lectura de facturas a los informes semanales: dónde está el tiempo de la oficina y qué parte se puede automatizar ya.",
        "cuerpo": """
<p>No hace falta un gran proyecto para notar la IA en la oficina. Las mejores primeras automatizaciones son tareas pequeñas, repetitivas y que hoy dependen de que alguien teclee datos. Estas son siete de las más habituales en pymes.</p>
<h2>1. Registrar facturas de proveedor</h2>
<p>Leer cada factura y pasar proveedor, fecha, importes e IVA al programa de contabilidad. Es la tarea más fácil de automatizar y la que antes se nota. <a href="/blog/ocr-o-ia-para-leer-facturas/">Aquí explicamos la diferencia entre OCR e IA</a> para hacerlo.</p>
<h2>2. Cruzar albaranes con facturas</h2>
<p>Comprobar que lo facturado coincide con lo entregado y con el precio pactado. Automatizado, solo revisáis las diferencias. <a href="/blog/cruzar-albaranes-con-facturas/">Guía completa</a> y <a href="/blog/plantilla-excel-cruce-albaranes-facturas/">plantilla de Excel</a> para empezar.</p>
<h2>3. Preparar presupuestos</h2>
<p>Convertir las notas de una visita, una medición o la petición de un cliente en un presupuesto con vuestras partidas y tarifas. Un borrador en minutos que alguien revisa y envía. En reformas, <a href="/blog/presupuesto-reforma-desde-visita/">cómo preparar el presupuesto a partir de la visita</a>.</p>
<h2>4. Facturar trabajos y servicios</h2>
<p>Pasar partes de trabajo, horas, kilómetros o materiales a factura sin volver a teclearlos, y detectar lo que se ha hecho y no se ha facturado.</p>
<h2>5. Dar de alta pedidos que llegan por correo</h2>
<p>Leer pedidos en PDF, Excel o en el propio correo y darlos de alta en el ERP sin intervención, con aviso cuando algo no está claro.</p>
<h2>6. Clasificar correos y documentos</h2>
<p>Enviar cada documento a su carpeta, su responsable o su flujo de trabajo: facturas a contabilidad, pedidos a almacén, consultas a quien corresponda.</p>
<h2>7. Informes semanales</h2>
<p>Compras del mes, coste por obra, trabajos pendientes de facturar o presupuestos sin respuesta, generados solos cada lunes en lugar de montarlos a mano. Para obras, mirad <a href="/blog/control-costes-por-obra/">control de costes por obra</a>.</p>
<h2>Por dónde empezar</h2>
<p>Elegid la tarea que más horas os quita y que siga siempre los mismos pasos. Automatizad solo esa, medid el resultado y después pasad a la siguiente. En el <a href="/automatizacion-back-office/">back office con IA</a> explicamos cómo lo planteamos. Y lo normal es empezar por un diagnóstico.</p>
""",
    },
    {
        "slug": "control-costes-por-obra",
        "fecha": "2026-11-27",
        "title": "Control de costes por obra: cómo saber lo que llevas gastado",
        "meta": "Cómo controlar el coste real de cada obra: qué datos registrar, dónde se descuadra casi siempre y cómo tener el gasto al día sin esperar al cierre de mes.",
        "h1": "Control de costes por obra: cómo saber lo que llevas gastado sin esperar al cierre",
        "resumen": "El presupuesto de obra solo sirve si se compara con el gasto real a tiempo. Qué registrar, dónde se descuadra y cómo no depender del cierre de mes.",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes"], "sectores": ["construccion-reformas"]},
        "cuerpo": """
<p>En muchas constructoras y empresas de reformas, saber si una obra ha dado dinero es algo que se descubre al terminarla. Para entonces ya no hay nada que corregir. El control de costes consiste justo en lo contrario: comparar lo presupuestado con lo gastado mientras la obra sigue en marcha, a tiempo de actuar.</p>
<h2>Qué hay que comparar</h2>
<p>La comparación útil es entre el presupuesto y el gasto real, y cuanto más desglosada, mejor. Con un solo total por obra solo sabréis que os habéis pasado, no en qué. Lo habitual es separar por capítulos o partidas y, dentro de cada una, por tipo de gasto:</p>
<ul>
<li><strong>Materiales</strong>, que llegan con un albarán.</li>
<li><strong>Subcontratas</strong>, que se certifican o facturan por trabajo hecho.</li>
<li><strong>Maquinaria y medios auxiliares</strong>, normalmente alquilados.</li>
<li><strong>Mano de obra propia</strong>, a partir de los partes de horas.</li>
</ul>
<h2>De dónde sale el gasto real</h2>
<p>La fuente más temprana del gasto de materiales no es la factura, sino el albarán. El albarán llega el día que se entrega el material; la factura puede tardar semanas. Si esperáis a la factura para registrar el gasto, siempre iréis con retraso.</p>
<p>Por eso conviene registrar los albaranes al recibirlos y usar las facturas para confirmar y cerrar, no para descubrir el gasto. Lo explicamos con más detalle en <a href="/blog/imputar-albaranes-a-obra/">cómo imputar los albaranes a cada obra</a>.</p>
<h2>Dónde se descuadra casi siempre</h2>
<ul>
<li><strong>Gasto sin obra asignada.</strong> Albaranes que no dicen a qué obra van y acaban en un cajón o en «varios».</li>
<li><strong>Registro a fin de mes.</strong> Los documentos se acumulan y se pasan todos juntos, cuando ya es tarde para reaccionar.</li>
<li><strong>Facturas que llegan tarde.</strong> El gasto existe, pero no consta hasta que llega el papel.</li>
<li><strong>Cambios del cliente sin presupuestar.</strong> Se hace el trabajo adicional, se gasta el material y no se refleja ni en el presupuesto ni en la facturación.</li>
<li><strong>Precios distintos a los pactados.</strong> El coste real es mayor que el previsto sin que nadie lo note. Es el problema que tratamos en <a href="/blog/cruzar-albaranes-con-facturas/">cómo cruzar albaranes con facturas</a>.</li>
</ul>
<h2>Un método sencillo para empezar</h2>
<ol>
<li>Dad a cada obra un código corto y único, y pedid a los proveedores que lo incluyan en pedidos y albaranes.</li>
<li>Registrad cada albarán el día que llega, con su obra y, si podéis, su partida.</li>
<li>Una vez por semana, comparad el gasto acumulado de cada obra con su presupuesto, partida por partida.</li>
<li>Fijad un umbral de desviación (por ejemplo, un 10 % sobre lo previsto en una partida) a partir del cual se revisa qué ha pasado.</li>
<li>Cuando llegue la factura, cruzadla con sus albaranes antes de pagarla.</li>
<li>Al cerrar la obra, anotad las desviaciones y su causa para ajustar los próximos presupuestos.</li>
</ol>
<h2>Dónde ayuda la automatización</h2>
<p>El método funciona, pero depende de que alguien registre cada albarán y cada factura a tiempo, y es lo primero que se abandona cuando hay mucha obra en marcha. La parte que más se puede automatizar es justo esa: leer los albaranes al llegar (aunque sean una foto desde la obra), asignarlos a su obra, cruzarlos con la factura y mostrar el coste acumulado actualizado.</p>
<p>Si queréis ver cómo se aplicaría en vuestra empresa, lo contamos en <a href="/sectores/construccion-reformas/">automatización de albaranes y facturas para constructoras y reformas</a>.</p>
""",
    },
    {
        "slug": "imputar-albaranes-a-obra",
        "fecha": "2026-11-27",
        "title": "Imputar albaranes a obra: método y errores habituales",
        "meta": "Cómo asignar cada albarán de materiales a su obra y partida: referencia de obra, quién lo anota, errores habituales y cómo automatizarlo.",
        "h1": "Cómo imputar los albaranes a cada obra: método y errores habituales",
        "resumen": "Un albarán sin obra es un gasto sin dueño. Cómo conseguir que cada albarán llegue con su obra asignada y qué hacer con los que no la traen.",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes"], "sectores": ["construccion-reformas"]},
        "cuerpo": """
<p>Imputar un albarán es asignar su coste a la obra (y, si se puede, a la partida) a la que corresponde. Parece un trámite menor, pero de él depende que el coste de cada obra sea fiable. Un albarán sin obra es un gasto sin dueño: se paga, pero no se sabe a quién cargarlo.</p>
<h2>Por qué falla la imputación</h2>
<ul>
<li><strong>El albarán no dice la obra.</strong> El proveedor solo pone el nombre de la empresa, y quien recogió el material dijo de palabra para qué obra era.</li>
<li><strong>Llega tarde a la oficina.</strong> Los albaranes viajan en la furgoneta, en la cartera del encargado o en una carpeta de la obra, y llegan juntos al final de la semana o del mes.</li>
<li><strong>Está ilegible.</strong> Una foto torcida, un papel arrugado o una anotación a mano que nadie entiende pasadas unas semanas.</li>
<li><strong>El material sirve para varias obras.</strong> Un pedido grande que se reparte entre dos o tres obras y que nadie divide.</li>
<li><strong>La dirección de entrega no coincide.</strong> El material se entrega en el almacén, en casa del encargado o en una dirección que no es la de la obra.</li>
</ul>
<h2>Cómo imputar bien</h2>
<ol>
<li><strong>Un código de obra corto y único</strong> (por ejemplo, el año y un número correlativo). Comunicádselo a los proveedores y pedid que figure en el pedido y en el albarán.</li>
<li><strong>Quien pide o recoge el material anota la obra</strong>, en el momento. Es mucho más fácil que averiguarlo semanas después.</li>
<li><strong>Foto del albarán el mismo día</strong>, con el papel plano y bien iluminado, y enviada a un único sitio (un correo o una carpeta compartida).</li>
<li><strong>La oficina registra el albarán al recibirlo</strong>, no a fin de mes, con su obra y su partida.</li>
<li><strong>Los repartos se dividen</strong> por unidades o por porcentajes, y se anota el criterio.</li>
<li><strong>Se revisa cada semana</strong> la lista de albaranes sin obra asignada, antes de que se acumulen.</li>
</ol>
<h2>Qué hacer con los albaranes sin obra</h2>
<p>Lo peor es dejarlos en «varios» y esperar a que alguien se acuerde. Conviene tener una bandeja de «pendientes de asignar» con una persona responsable, y revisarla con una frecuencia fija. Una pista habitual para resolverlos es la dirección de entrega, la fecha o el número de pedido: casi siempre alguien sabe a qué obra correspondía.</p>
<h2>Cómo ayuda la IA</h2>
<p>La lectura automática del albarán extrae proveedor, líneas, cantidades y precios, y busca en el documento los datos que indican la obra: la referencia, la dirección de entrega o el número de pedido. Cuando los encuentra, propone la obra; cuando no está seguro, no inventa: lo deja marcado para que una persona lo asigne con el documento original delante.</p>
<p>Así el coste de cada obra se mantiene al día sin que nadie tenga que teclear cada albarán. Y con el gasto asignado, el siguiente paso es <a href="/blog/control-costes-por-obra/">controlar los costes por obra</a> y <a href="/blog/cruzar-albaranes-con-facturas/">cruzar los albaranes con las facturas</a> antes de pagarlas. Si queréis verlo aplicado a vuestro caso, lo explicamos en <a href="/servicios/automatizacion-facturas-albaranes/">automatización de facturas y albaranes</a>.</p>
""",
    },
    {
        "slug": "presupuesto-reforma-desde-visita",
        "fecha": "2026-11-27",
        "title": "Presupuesto de reforma: cómo hacerlo rápido tras la visita",
        "meta": "Cómo preparar presupuestos de reforma más rápido: qué anotar en la visita, cómo estructurar las partidas y cuándo ayuda la IA con las notas.",
        "h1": "Presupuesto de reforma: cómo prepararlo rápido a partir de la visita",
        "resumen": "Qué anotar en la visita, cómo estructurar las partidas y dónde se pierde el tiempo al pasar las notas a presupuesto, y cómo acortarlo.",
        "relacion": {"servicios": ["presupuestos-facturas-automaticos"], "sectores": ["construccion-reformas"]},
        "cuerpo": """
<p>En una reforma, el cliente suele pedir varios presupuestos y se queda, en buena medida, con el que le llega antes y con más claridad. Pero cada reforma es distinta y preparar el presupuesto lleva horas: hay que pasar las notas de la visita a partidas, ponerles precio y maquetarlo todo. Estas son algunas ideas para acortar ese camino.</p>
<h2>Qué conviene anotar en la visita</h2>
<p>Un presupuesto rápido empieza con unas buenas notas. Si faltan datos, hay que volver a llamar al cliente o volver a la obra.</p>
<ul>
<li><strong>Mediciones:</strong> metros cuadrados, metros lineales y unidades de cada espacio a reformar.</li>
<li><strong>Fotos</strong> del estado actual y de cualquier detalle que condicione el trabajo.</li>
<li><strong>Alcance:</strong> qué entra y qué no, dicho en voz alta con el cliente y anotado.</li>
<li><strong>Calidades y materiales</strong> que ha elegido el cliente, o los que le habéis propuesto.</li>
<li><strong>Condicionantes:</strong> acceso, escaleras, ascensor, horarios, permisos o normas de la comunidad.</li>
<li><strong>Plazos</strong> que espera el cliente.</li>
</ul>
<h2>Estructurar el presupuesto por partidas</h2>
<p>Un presupuesto claro se organiza por capítulos (demolición, albañilería, fontanería, electricidad, alicatados, carpintería, pintura…) y, dentro de cada uno, por partidas con unidad, cantidad, precio unitario e importe. Conviene incluir también lo que no está incluido, el plazo estimado y las condiciones de pago.</p>
<p>Cuanto más desglosado, más fácil es defenderlo ante el cliente y, después, comparar lo presupuestado con lo gastado de verdad (<a href="/blog/control-costes-por-obra/">control de costes por obra</a>).</p>
<h2>Dónde se pierde el tiempo</h2>
<ul>
<li><strong>Pasar las notas a partidas.</strong> Interpretar la libreta o el audio de la visita y convertirlo en conceptos presupuestables.</li>
<li><strong>Buscar precios.</strong> Si no hay un tarifario propio actualizado, cada partida es una búsqueda.</li>
<li><strong>Maquetar.</strong> Poner el presupuesto en la plantilla de la empresa, con su imagen y sus condiciones.</li>
<li><strong>Revisar.</strong> Comprobar que no falta nada y que las sumas cuadran.</li>
</ul>
<h2>Mantened un tarifario propio</h2>
<p>La base de un presupuesto rápido es un tarifario de partidas con vuestro precio unitario, revisado cada cierto tiempo con los precios reales de proveedores y subcontratas. Con él, presupuestar es medir y multiplicar; sin él, es empezar de cero cada vez.</p>
<h2>Dónde ayuda la IA</h2>
<p>La IA es especialmente útil en el primer paso: convertir las notas de la visita, una medición o incluso un audio en un borrador de partidas, usando vuestro tarifario y vuestra plantilla. Propone; no decide. Una persona del equipo revisa el borrador, ajusta lo que haga falta y lo envía.</p>
<p>No sustituye vuestro criterio sobre qué hace falta en una reforma, pero sí el tiempo de tecleo y de maquetación. Lo contamos en <a href="/servicios/presupuestos-facturas-automaticos/">presupuestos y facturas automáticos</a>, y el contexto del sector en <a href="/sectores/construccion-reformas/">constructoras y reformas</a>.</p>
""",
    },
    {
        "slug": "software-albaranes-constructoras",
        "fecha": "2026-11-27",
        "title": "Software de albaranes para constructoras: qué mirar",
        "meta": "Criterios para elegir un software de albaranes en una constructora o empresa de reformas: captura, imputación a obra, cruce con facturas e integración.",
        "h1": "Software para gestionar albaranes en una constructora: qué mirar antes de elegir",
        "resumen": "Hay muchas herramientas y no todas resuelven el mismo problema. Los criterios para comparar y las preguntas que conviene hacer antes de contratar.",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes"], "sectores": ["construccion-reformas"]},
        "cuerpo": """
<p>«Software de albaranes» puede significar cosas muy distintas: un módulo de compras dentro de un programa de gestión de obra, una aplicación que lee documentos, una hoja de cálculo bien montada o un sistema con IA. Antes de comparar productos conviene tener claro qué problema se quiere resolver.</p>
<h2>Primero, qué problema queréis resolver</h2>
<ul>
<li><strong>Saber el coste real de cada obra</strong> mientras se hace.</li>
<li><strong>Comprobar las facturas de proveedor</strong> contra lo que llegó y contra los precios pactados.</li>
<li><strong>Dejar de teclear</strong> albaranes y facturas a mano.</li>
</ul>
<p>Muchas herramientas resuelven bien una de las tres y regular las otras. Saber cuál os duele más evita pagar por funciones que no vais a usar.</p>
<h2>Criterios para comparar</h2>
<ol>
<li><strong>Captura.</strong> ¿Se puede hacer una foto desde la obra? ¿Acepta PDF por correo? ¿Y papel escaneado con anotaciones a mano?</li>
<li><strong>Lectura.</strong> ¿Necesita una plantilla por proveedor o entiende formatos distintos? Si tenéis muchos proveedores, esto marca la diferencia: lo explicamos en <a href="/blog/ocr-o-ia-para-leer-facturas/">OCR o IA para leer facturas</a>.</li>
<li><strong>Imputación a obra y partida.</strong> ¿Asigna el albarán a su obra, o solo lo archiva?</li>
<li><strong>Cruce con la factura.</strong> ¿Compara cantidades y precios con los albaranes y con lo pactado, y avisa de las diferencias?</li>
<li><strong>Integración.</strong> ¿Se conecta con vuestro programa de contabilidad o de gestión, o al menos exporta a Excel?</li>
<li><strong>Revisión de excepciones.</strong> ¿Qué ocurre cuando duda? Lo ideal es que lo marque y os enseñe el documento original al lado, no que lo dé por bueno.</li>
<li><strong>Datos.</strong> ¿Dónde se guardan, quién puede verlos y si se pueden exportar si algún día cambiáis de herramienta?</li>
</ol>
<h2>Opciones habituales y cuándo encajan</h2>
<ul>
<li><strong>Hoja de cálculo.</strong> Suficiente con pocos proveedores y poco volumen. Barata, pero depende de que alguien teclee todo. Tenéis una <a href="/blog/plantilla-excel-cruce-albaranes-facturas/">plantilla de Excel para cruzar albaranes con facturas</a> para empezar.</li>
<li><strong>Programa de gestión de obra o ERP con módulo de compras.</strong> Buena opción si ya lo tenéis y lo usáis bien; el reto suele ser alimentarlo con los datos de los albaranes.</li>
<li><strong>Herramientas de OCR con plantillas.</strong> Funcionan cuando los formatos son pocos y estables.</li>
<li><strong>Lectura con IA a medida.</strong> Es el <a href="/servicios/automatizacion-facturas-albaranes/">software de albaranes con IA</a> que montamos nosotros. Encaja cuando hay muchos proveedores, formatos variados o fotos desde la obra, y cuando se quiere el cruce con facturas y la imputación a obra. Requiere un proyecto, pero se adapta a vuestro caso.</li>
</ul>
<p>No siempre hace falta IA. Si recibís veinte albaranes al mes de tres proveedores, una buena hoja de cálculo os puede bastar.</p>
<h2>Preguntas para hacer antes de contratar</h2>
<ul>
<li>¿Puedo probarlo con mis documentos reales, no con los de la demo?</li>
<li>¿Qué pasa con un albarán mal escaneado o con un proveedor nuevo?</li>
<li>¿Cuánto tarda en estar funcionando y qué tengo que preparar yo?</li>
<li>¿Quién lo mantiene después y cuánto cuesta?</li>
<li>¿Puedo llevarme mis datos si decido cambiar?</li>
</ul>
<p>Si queréis ver cómo lo planteamos nosotros para empresas del sector, está en <a href="/sectores/construccion-reformas/">automatización de albaranes y facturas para constructoras y reformas</a>.</p>
""",
    },
    {
        "slug": "plantilla-excel-cruce-albaranes-facturas",
        "fecha": "2026-11-27",
        "title": "Plantilla Excel para cruzar albaranes y facturas",
        "meta": "Plantilla de Excel para comprobar facturas de proveedor contra albaranes: cantidades, precios pactados, diferencias y albaranes sin facturar. Descarga directa.",
        "h1": "Plantilla de Excel para cruzar albaranes con facturas de proveedor",
        "resumen": "Una hoja de cálculo lista para registrar albaranes, compararlos con las facturas y ver qué no cuadra. Cómo usarla y cuándo se queda corta.",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes"], "sectores": ["construccion-reformas", "distribucion-mayoristas"]},
        "cuerpo": """
<p>Si queréis empezar a comprobar las facturas de proveedor contra los albaranes sin cambiar de herramienta, una hoja de cálculo bien organizada ya recorre buena parte del camino. Hemos preparado una plantilla de Excel que hace las comparaciones por vosotros: solo hay que registrar los documentos.</p>
<p><a class="btn btn-dark" href="/assets/plantilla-cruce-albaranes-facturas.xlsx" download data-umami-event="descarga-plantilla-cruce">Descargar la plantilla (Excel)</a></p>
<h2>Qué incluye</h2>
<ul>
<li><strong>Albaranes:</strong> una línea por cada línea de albarán, con proveedor, obra, concepto, cantidad recibida y precio pactado. A su derecha, columnas calculadas que muestran cuánto se ha facturado, la diferencia y el estado.</li>
<li><strong>Facturas:</strong> una línea por cada línea de factura, indicando a qué albarán corresponde.</li>
<li><strong>Resumen:</strong> cuántas líneas cuadran, cuántas tienen diferencias, cuántas están sin facturar y el importe pendiente.</li>
<li><strong>Instrucciones:</strong> los pasos y los estados posibles.</li>
</ul>
<p>El estado de cada línea puede ser: cuadra, sin facturar, precio distinto, facturado de menos o facturado de más (o duplicado). Se colorea solo, para localizar las diferencias de un vistazo. Los errores que detecta son los que describimos en <a href="/blog/cruzar-albaranes-con-facturas/">cómo cruzar albaranes con facturas sin hacerlo a mano</a>.</p>
<h2>Cómo usarla</h2>
<ol>
<li>Descargad el archivo y borrad las filas de ejemplo (el proveedor «Ejemplo S.L.»), sin tocar las columnas en gris.</li>
<li>Cuando llegue un albarán, anotad cada línea en la hoja «Albaranes» con el precio pactado con ese proveedor.</li>
<li>Cuando llegue una factura, anotad cada línea en la hoja «Facturas», con el número del albarán al que corresponde y el concepto escrito igual que en el albarán.</li>
<li>Revisad la columna «Estado» y la hoja «Resumen». Reclamad al proveedor lo que no cuadre.</li>
<li>Al cerrar el mes, filtrad por «Sin facturar» para ver qué albaranes están pendientes.</li>
</ol>
<h2>Dónde se queda corta</h2>
<p>La plantilla compara bien, pero no lee: alguien tiene que teclear cada albarán y cada factura. Con pocos proveedores y poco volumen es razonable. Cuando se acumulan muchos documentos, en formatos distintos y con fotos desde la obra, el tecleo es lo primero que se deja de hacer, y con él, el control.</p>
<p>Ahí es donde compensa automatizar la lectura y el cruce. Lo explicamos en <a href="/servicios/automatizacion-facturas-albaranes/">automatización de facturas y albaranes</a>, y para elegir herramienta, en <a href="/blog/software-albaranes-constructoras/">software de albaranes para constructoras: qué mirar</a>.</p>
""",
    },
    {
        "slug": "comprobar-factura-proveedor-antes-de-pagar",
        "fecha": "2026-11-27",
        "title": "Qué comprobar en una factura de proveedor antes de pagar",
        "meta": "Lista de verificación para revisar facturas de proveedor antes de pagarlas: datos formales, albarán, precio pactado, cantidades, IVA, duplicados y vencimiento.",
        "h1": "Qué comprobar en una factura de proveedor antes de pagarla: lista de verificación",
        "resumen": "Diez comprobaciones, de los datos formales al cruce con el albarán, para no pagar de más. Y cuáles se pueden automatizar.",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes"], "sectores": ["construccion-reformas", "distribucion-mayoristas"]},
        "cuerpo": """
<p>Pagar una factura sin revisarla es pagar lo que el proveedor diga. Revisarla a fondo lleva tiempo, así que casi siempre se hace por encima. Esta lista ayuda a ordenar la revisión: qué mirar, en qué orden y qué parte se puede automatizar.</p>
<h2>Comprobaciones formales</h2>
<ol>
<li><strong>Datos del emisor y del destinatario.</strong> Razón social y NIF correctos, y a nombre de vuestra empresa actual. Una factura con datos erróneos puede dar problemas después.</li>
<li><strong>Número y fecha.</strong> Que el número sea coherente con la serie del proveedor y que no lo hayáis recibido ya.</li>
<li><strong>Descripción de lo facturado.</strong> Conceptos claros, que permitan saber qué se compra y para qué.</li>
</ol>
<p>Los requisitos formales de una factura los regula el Reglamento de facturación (Real Decreto 1619/2012). Ante cualquier duda sobre si una factura es válida a efectos fiscales, lo mejor es consultarlo con vuestra gestoría.</p>
<h2>Comprobaciones contra lo recibido y lo pactado</h2>
<ol start="4">
<li><strong>Cantidades frente al albarán.</strong> Que no se facture más de lo entregado, ni un pedido completo cuando llegó una parte.</li>
<li><strong>Precios frente a lo pactado.</strong> Que se apliquen la tarifa y el descuento acordados, no el precio general.</li>
<li><strong>Descuentos.</strong> Que aparezcan los que corresponden por volumen o por pago anticipado.</li>
<li><strong>Portes y recargos.</strong> Que solo figuren los acordados.</li>
</ol>
<h2>Comprobaciones de cálculo y de control</h2>
<ol start="8">
<li><strong>Importes.</strong> Que las líneas sumen la base imponible, que el tipo de IVA sea el que toca y que la cuota y el total estén bien calculados.</li>
<li><strong>Duplicados.</strong> Que el mismo albarán no aparezca en otra factura y que no hayáis recibido la misma factura dos veces por correo.</li>
<li><strong>Vencimiento y forma de pago.</strong> Que coincidan con lo acordado con el proveedor.</li>
</ol>
<h2>Qué se puede automatizar</h2>
<p>Las comprobaciones 4 a 9 son mecánicas: comparar cantidades y precios con el albarán y con la tarifa, sumar líneas y detectar duplicados. Son justo las que más tiempo llevan y las que antes se dejan de hacer. Un sistema de lectura con IA extrae los datos de cada factura, los cruza con sus albaranes y solo os enseña las diferencias, con el documento original al lado.</p>
<p>Las primeras (datos formales y vencimiento) siguen requiriendo criterio, pero se revisan mucho más rápido cuando lo demás ya viene comprobado.</p>
<p>Si queréis empezar con una hoja de cálculo, tenéis la <a href="/blog/plantilla-excel-cruce-albaranes-facturas/">plantilla de Excel para cruzar albaranes con facturas</a>. Y para ver el método completo, <a href="/blog/cruzar-albaranes-con-facturas/">cómo cruzar albaranes con facturas sin hacerlo a mano</a>. Si lo queréis automatizado, está en <a href="/servicios/automatizacion-facturas-albaranes/">automatización de facturas y albaranes</a>.</p>
""",
    },
    {
        "slug": "factura-electronica-obligatoria-pymes-bizkaia",
        "fecha": "2026-12-17",
        "title": "Factura electrónica obligatoria 2027-2028: guía para pymes de Bizkaia",
        "meta": "Fechas de la factura electrónica entre empresas, qué tendréis que hacer al recibirlas y cómo prepararos si trabajáis en obra, mantenimiento o logística.",
        "h1": "Factura electrónica obligatoria entre empresas: qué cambia para una pyme de Bizkaia y cómo prepararse",
        "resumen": "Las fechas de la factura electrónica entre empresas, qué cambia al recibir facturas de proveedor y cinco pasos para prepararse, con lo que se sabe del encaje con TicketBAI.",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes", "correos-y-documentos"], "sectores": ["construccion-reformas", "talleres-mantenimiento", "distribucion-mayoristas"]},
        "cuerpo": """
<p>Hasta ahora, en la mayoría de pymes la factura de un proveedor llega como un PDF adjunto en un correo, o en papel junto a la mercancía. Alguien la abre, la revisa por encima, la pasa a la gestoría y se paga. Eso va a cambiar. La Ley Crea y Crece (Ley 18/2022) obliga a que las facturas entre empresas y profesionales sean electrónicas, y en 2026 el Gobierno aprobó el reglamento y la orden que ponen las fechas.</p>
<h2>Las fechas</h2>
<p>Según la Orden HAC/1028/2026, en vigor desde el 6 de octubre de 2026:</p>
<ul>
<li><strong>6 de octubre de 2027:</strong> empresas y profesionales con más de 8 millones de euros de volumen de operaciones. Tendrán que emitir, enviar y recibir facturas electrónicas, e informar de su estado y de los pagos.</li>
<li><strong>6 de octubre de 2028:</strong> el resto de empresas y profesionales. Las sociedades de hasta 8 millones también tendrán que informar del estado y de los pagos.</li>
<li><strong>6 de octubre de 2029:</strong> los autónomos (personas físicas) empiezan a informar del estado y de los pagos.</li>
</ul>
<p>Para una pyme de obra, grúas o mantenimiento, la fecha que cuenta para emitir es octubre de 2028. Pero a la hora de recibir, los proveedores grandes empezarán a mandar facturas electrónicas desde octubre de 2027.</p>
<h2>Qué es exactamente una factura electrónica</h2>
<p>Un PDF no es una factura electrónica a estos efectos. La factura tiene que ir en un formato estructurado que un programa pueda leer sin interpretar nada: UBL, CII, EDIFACT o Facturae. Se envía a través de una plataforma privada de facturación o de la solución pública y gratuita de la Agencia Tributaria.</p>
<p>La novedad que más trabajo va a dar no es el formato, sino lo que pasa después de recibirla:</p>
<ul>
<li><strong>Aceptar o rechazar la factura</strong>, con fecha. Si no la rechazáis, se da por aceptada.</li>
<li><strong>Comunicar cuándo la pagáis</strong>, también con fecha.</li>
<li><strong>Hacerlo en un plazo corto:</strong> las guías publicadas hablan de cuatro días, sin contar fines de semana ni festivos nacionales.</li>
</ul>
<p>Dicho de otro modo: si una factura viene con un precio que no es el pactado o con material que no llegó, habrá que darse cuenta en días, no cuando alguien la revise a final de mes.</p>
<h2>¿Y en Bizkaia, con TicketBAI?</h2>
<p>Si vuestra empresa tiene el domicilio fiscal en Bizkaia, ya trabajáis con TicketBAI y Batuz, que sirven para que la Hacienda Foral reciba la información de cada factura que emitís. Verifactu, el sistema equivalente del Estado, no os afecta.</p>
<p>La factura electrónica entre empresas es otra cosa: regula cómo se envía la factura de una empresa a otra, no cómo se informa a Hacienda. Las guías especializadas indican que en el País Vasco se aplicará adaptada mediante acuerdos con las Haciendas Forales, y el reglamento prevé que los sistemas sean compatibles. Todavía no hay mucho detalle publicado, así que lo sensato es preguntar a vuestra gestoría y a quien os da el programa de facturación cómo lo van a resolver.</p>
<h2>Qué cambia en el día a día</h2>
<p>Pensad en una empresa de rehabilitación con veinte obras abiertas. Cada semana llegan albaranes de varios proveedores, muchos en papel o en foto desde la obra, y a final de mes llegan las facturas. Alguien tiene que comprobar que lo facturado coincide con lo entregado y con el precio pactado, y apuntar cada gasto a su obra.</p>
<p>Con la factura electrónica:</p>
<ul>
<li><strong>Lo bueno:</strong> las facturas llegarán con los datos ya ordenados (cantidades, precios, referencias de albarán), así que leerlas deja de ser un problema.</li>
<li><strong>Lo que no cambia:</strong> los albaranes seguirán llegando en papel o por foto, y el <a href="/blog/cruzar-albaranes-con-facturas/">cruce entre albarán y factura</a> habrá que seguir haciéndolo.</li>
<li><strong>Lo que se complica:</strong> con un plazo de días para aceptar o rechazar, revisar las facturas «cuando haya tiempo» deja de funcionar.</li>
</ul>
<h2>Cómo prepararse en cinco pasos</h2>
<ol>
<li><strong>Haced una lista de vuestros proveedores grandes.</strong> Los que facturan más de 8 millones al año serán los primeros en mandaros facturas electrónicas, desde octubre de 2027.</li>
<li><strong>Preguntad a vuestro programa de facturación y a la gestoría</strong> cómo vais a emitir y recibir, si a través de su plataforma o de la solución de la Agencia Tributaria, y cómo encaja con TicketBAI.</li>
<li><strong>Centralizad la recepción.</strong> Un único buzón o una única carpeta para todas las facturas de proveedor, en lugar de correos repartidos entre varias personas.</li>
<li><strong>Digitalizad los albaranes al recibirlos</strong> y <a href="/blog/imputar-albaranes-a-obra/">apuntadlos a su obra</a> o servicio desde el primer día. Sin albaranes ordenados no hay forma de revisar una factura en cuatro días.</li>
<li><strong>Decidid quién acepta y quién rechaza.</strong> Una persona responsable y una regla clara: qué diferencias se aceptan y cuáles obligan a hablar con el proveedor. La <a href="/blog/comprobar-factura-proveedor-antes-de-pagar/">lista de comprobaciones de una factura de proveedor</a> os sirve de punto de partida.</li>
</ol>
<h2>Dónde puede ayudar la automatización</h2>
<p>La parte mecánica de este proceso (leer albaranes y facturas, cruzarlos, detectar diferencias de cantidades o precios y avisar de duplicados) se puede automatizar con IA. Así la persona que revisa solo mira las facturas que no cuadran, con el albarán al lado, y puede aceptar o rechazar a tiempo. En SuxtrAI montamos este tipo de sistemas para pymes de obra, mantenimiento, grúas o logística, sobre los documentos y programas que ya usáis: lo tenéis en <a href="/servicios/automatizacion-facturas-albaranes/">facturas y albaranes de proveedor</a> y en <a href="/servicios/correos-y-documentos/">correos y documentos</a>.</p>
<p>Si queréis ver cómo quedaría con vuestras facturas y albaranes, <a href="/#contacto">hablamos</a>.</p>
<p><em>Este artículo es informativo. Para cualquier duda sobre vuestras obligaciones fiscales, consultad con vuestra gestoría.</em></p>
""",
    },
    {
        "slug": "ticketbai-bizkaia-que-se-puede-automatizar",
        "fecha": "2026-12-22",
        "title": "TicketBAI en Bizkaia: qué controla y qué podéis automatizar",
        "meta": "TicketBAI solo controla las facturas que emitís. Qué se puede automatizar sin tocarlo, en qué se diferencia de Batuz, Verifactu y la factura electrónica, y las multas.",
        "h1": "TicketBAI en Bizkaia: qué controla, qué no y qué podéis automatizar sin tocarlo",
        "resumen": "TicketBAI solo afecta a las facturas que emitís. Os contamos qué controla, cómo encaja con Batuz, Verifactu y la factura electrónica, qué multas hay y qué parte del papeleo se puede automatizar sin tocarlo.",
        "relacion": {"servicios": ["automatizacion-facturas-albaranes", "presupuestos-facturas-automaticos"], "sectores": ["construccion-reformas", "transporte-gruas", "talleres-mantenimiento"]},
        "faq": [
            ("¿TicketBAI afecta a las facturas que recibo de mis proveedores?",
             "No. TicketBAI controla las facturas que emite cada empresa con su programa de facturación. Las facturas de proveedor las controla TicketBAI en el programa del proveedor. Eso sí, en Bizkaia las facturas recibidas se anotan en el LROE (modelo 240 para sociedades, 140 para autónomos)."),
            ("Si automatizo la lectura de facturas de proveedor, ¿necesito un programa homologado para TicketBAI?",
             "No. Leer, comprobar y ordenar facturas recibidas no es emitir facturas, así que no hace falta un software garante. El software garante solo es obligatorio para el programa con el que emitís vuestras facturas."),
            ("¿Verifactu me afecta si mi empresa está en Bizkaia?",
             "No. Verifactu es el sistema de la Agencia Tributaria para el territorio común. Si vuestro domicilio fiscal está en Bizkaia, Gipuzkoa o Álava, lo que se os aplica es TicketBAI."),
            ("¿Puedo hacer las facturas en Word o en Excel?",
             "No desde que TicketBAI es obligatorio. Cada factura tiene que salir de un programa de facturación garante, que la firma, la encadena con la anterior, le añade el código TicketBAI y el QR y envía el registro a la Hacienda Foral."),
            ("Me he equivocado en una factura ya emitida. ¿La puedo borrar y hacerla de nuevo?",
             "No. Las facturas quedan encadenadas y borrar o modificar una deja rastro. Lo correcto es emitir una factura rectificativa desde el mismo programa."),
        ],
        "fuentes": [
            ("Batuz: web oficial de la Hacienda Foral de Bizkaia", "https://www.batuz.eus/"),
            ("Cámara de Comercio de Bilbao: posibles multas por no adaptarse a TicketBAI (mayo de 2025)", "https://www.camarabilbao.com/retail/ticketbai-bizkaia-posibles-multas-adaptarse-normativa-202505270800/"),
            ("Revista Zergak (Gobierno Vasco), n.º 70: implantación de Batuz según la Norma Foral 8/2023", "https://www.euskadi.eus/contenidos/informacion/zergak70/es_def/adjuntos/Zergak_Art1_Egia_CAST.pdf"),
            ("Wolters Kluwer: qué es el modelo 240 de Bizkaia y qué incluye", "https://www.wolterskluwer.com/es-es/expert-insights/modelo-240-bizkaia-que-es-y-como-presentarlo"),
            ("Factura365: Verifactu aplazado al 6 de octubre de 2028 (Real Decreto-ley 43/2026)", "https://factura365.es/blog/verifactu-2028-real-decreto-ley-43-2026"),
        ],
        "cuerpo": """
<p>Cuando hablamos con empresas de Bizkaia sobre automatizar facturas y albaranes, casi siempre sale la misma duda: «¿Esto no nos va a dar problemas con TicketBAI?». Es lógico. TicketBAI llegó con prisas, con programas nuevos y con multas serias, y nadie quiere volver a tocar la facturación.</p>
<p>La respuesta corta es que TicketBAI solo controla una parte del papeleo: las facturas que emitís. Todo lo demás (las facturas de proveedor, los albaranes, los presupuestos, los correos) queda fuera, y es justo donde más horas se pierden. Aquí os contamos dónde está la línea.</p>
<h2>Qué es TicketBAI, en tres líneas</h2>
<p>TicketBAI es el sistema de las tres Haciendas Forales vascas para controlar la facturación. Cada factura que emite una empresa o un autónomo con domicilio fiscal en Euskadi tiene que salir de un programa de facturación garante (homologado), que hace cuatro cosas:</p>
<ul>
<li><strong>Firma la factura</strong> electrónicamente.</li>
<li><strong>La encadena con la anterior</strong>, de modo que no se puede borrar ni cambiar una sin dejar rastro.</li>
<li><strong>Le añade un código TicketBAI y un QR</strong>, con el que el cliente puede comprobarla en la web de la Hacienda Foral.</li>
<li><strong>Envía el registro a Hacienda</strong> en el momento de emitirla.</li>
</ul>
<p>En Bizkaia, TicketBAI forma parte de Batuz, que añade el LROE (Libro Registro de Operaciones Económicas) y los borradores de IVA, IRPF y Sociedades que prepara Hacienda. La Norma Foral 8/2023 lo implantó por tramos entre enero de 2024 y enero de 2026. Desde el 1 de enero de 2026 lo tienen que cumplir todas las empresas y autónomos de Bizkaia, salvo los pocos casos exonerados.</p>
<h2>Lo que TicketBAI controla y lo que no</h2>
<p>TicketBAI mira <strong>las facturas que emitís</strong>: las que hacéis a vuestros clientes. No entra en cómo trabajáis por dentro.</p>
<ul>
<li><strong>Facturas emitidas:</strong> sí. Tienen que salir del programa garante, con su código y su QR.</li>
<li><strong>Facturas de proveedor (recibidas):</strong> no. Esas ya pasaron por el TicketBAI del proveedor. Vosotros solo tenéis que registrarlas en el LROE.</li>
<li><strong>Albaranes, partes de trabajo y presupuestos:</strong> no. No son facturas.</li>
<li><strong>Correos, pedidos y documentos de obra:</strong> no.</li>
</ul>
<p>Hay un matiz importante: aunque TicketBAI no mire las facturas recibidas, Batuz sí. En Bizkaia las sociedades presentan el LROE con el modelo 240, que incluye un apartado de facturas y gastos recibidos, y los autónomos con el modelo 140. Los plazos habituales son el 25 de abril, julio y octubre y el 31 de enero, aunque cada empresa tiene su periodicidad. Es decir: las facturas de proveedor tienen que estar ordenadas y bien anotadas, pero cómo las leáis, las comprobéis o las archivéis es cosa vuestra.</p>
<h2>TicketBAI, Batuz, Verifactu y factura electrónica: quién es quién</h2>
<p>En los últimos meses han salido tantos nombres que es fácil mezclarlos. Así quedan para una pyme de Bizkaia:</p>
<div class="tablewrap"><table class="cmp">
<thead><tr><th>Sistema</th><th>Qué controla</th><th>¿Os afecta en Bizkaia?</th><th>Desde cuándo</th></tr></thead>
<tbody>
<tr><th>TicketBAI</th><td>Las facturas que emitís, a través de un programa garante</td><td class="si">Sí</td><td>Obligatorio para todos desde el 1 de enero de 2026</td></tr>
<tr><th>Batuz (LROE)</th><td>El libro de facturas emitidas y recibidas, gastos e ingresos</td><td class="si">Sí</td><td>Con el mismo calendario que TicketBAI</td></tr>
<tr><th>Verifactu</th><td>Lo mismo que TicketBAI, pero de la Agencia Tributaria</td><td class="no">No: es para el territorio común</td><td>Aplazado al 6 de octubre de 2028</td></tr>
<tr><th>Factura electrónica entre empresas</th><td>Cómo se envía la factura de una empresa a otra, en formato estructurado</td><td class="si">Sí, adaptada con las Haciendas Forales</td><td>Octubre de 2027 (más de 8 M€) y octubre de 2028 (resto)</td></tr>
</tbody></table></div>
<p style="font-size:14px;color:#5f6770">Verifactu: fecha del Real Decreto-ley 43/2026, pendiente de convalidación. Factura electrónica: Orden HAC/1028/2026.</p>
<p>La factura electrónica es lo que viene ahora, y la explicamos con detalle en <a href="/blog/factura-electronica-obligatoria-pymes-bizkaia/">qué cambia con la factura electrónica obligatoria para una pyme de Bizkaia</a>.</p>
<h2>Las multas</h2>
<p>El régimen sancionador de TicketBAI en Bizkaia es duro, y conviene conocerlo para no tomárselo a la ligera. Según el resumen de la Cámara de Comercio de Bilbao:</p>
<ul>
<li><strong>No usar un programa TicketBAI:</strong> el 20 % de la cifra de negocio del año anterior, con un mínimo de 20.000 €. Si se repite, el 30 %, con un mínimo de 30.000 €.</li>
<li><strong>Fallos puntuales</strong> que afecten a menos del 2 % de las operaciones: 2.000 € por cada operación.</li>
<li><strong>Manipular el programa o borrar registros:</strong> el 20 % de la cifra de negocio, con un mínimo de 40.000 €. Si se repite, el 30 %, con un mínimo de 60.000 €.</li>
<li>Si se acepta la sanción y se paga en plazo, se reduce un 30 %.</li>
</ul>
<p>Todas estas multas tienen que ver con cómo emitís y registráis vuestras facturas. Ninguna depende de cómo leáis una factura de proveedor o de si apuntáis un albarán a mano o con un programa.</p>
<h2>Qué podéis automatizar sin tocar TicketBAI</h2>
<p>La regla es sencilla: <strong>la automatización prepara los datos y vuestro programa TicketBAI emite la factura</strong>. Mientras se respete eso, hay mucho margen:</p>
<ol>
<li><strong>Leer las facturas de proveedor</strong> que llegan en PDF, en papel o por correo, y sacar sus datos sin teclear.</li>
<li><strong><a href="/blog/cruzar-albaranes-con-facturas/">Cruzarlas con los albaranes</a></strong> y con los precios pactados, y avisar solo de lo que no cuadra.</li>
<li><strong>Dejar las facturas recibidas listas para el LROE</strong>, con proveedor, base, IVA y fecha bien anotados, para que la gestoría no tenga que perseguir papeles a final de trimestre.</li>
<li><strong><a href="/blog/imputar-albaranes-a-obra/">Apuntar cada albarán a su obra</a></strong> o a su servicio desde el primer día.</li>
<li><strong>Preparar presupuestos y partes de trabajo</strong> para que, cuando toque facturar, la factura se haga en vuestro programa TicketBAI con todo ya rellenado.</li>
<li><strong>Ordenar los correos</strong> con facturas, pedidos y documentos, y archivarlos donde toca.</li>
</ol>
<p>Ninguna de estas tareas emite facturas ni toca el encadenamiento, así que TicketBAI no cambia nada. Y son las que más horas se comen en una oficina de obra, de grúas o de mantenimiento.</p>
<h2>Lo que no se debe automatizar por fuera</h2>
<ul>
<li><strong>Generar facturas fuera de vuestro programa garante.</strong> Una factura hecha con una plantilla, con un script o con cualquier herramienta que no sea TicketBAI incumple la norma, aunque los datos estén bien.</li>
<li><strong>Corregir o borrar facturas ya emitidas.</strong> Si hay un error, se hace una factura rectificativa en el mismo programa. Nunca se «arregla» la original.</li>
<li><strong>Enviar datos a Hacienda por vuestra cuenta</strong> saltándoos el programa o la gestoría.</li>
</ul>
<h2>Cinco preguntas para cualquier proveedor de automatización</h2>
<p>Sea quien sea (nosotros incluidos), antes de contratar nada que toque vuestros documentos preguntad esto:</p>
<ol>
<li>¿Vuestra herramienta emite facturas o solo prepara datos? Si las emite, ¿está dada de alta como software garante TicketBAI?</li>
<li>¿Toca algo de lo que ya lleva nuestro programa de facturación o nuestra gestoría?</li>
<li>¿Dónde se guardan nuestros documentos y quién puede verlos?</li>
<li>¿Qué pasa cuando la herramienta no está segura de un dato? ¿Lo marca para revisión o lo da por bueno?</li>
<li>¿Podemos probarlo antes con nuestros propios albaranes y facturas, incluidos los peores?</li>
</ol>
<h2>En SuxtrAI lo hacemos así</h2>
<p>Lo que montamos nunca emite facturas ni toca vuestro programa TicketBAI ni lo que lleva la gestoría. Leemos los documentos que ya tenéis, los cruzamos y os enseñamos lo que no cuadra. La factura la seguís haciendo donde siempre. Lo tenéis explicado en <a href="/servicios/automatizacion-facturas-albaranes/">facturas y albaranes de proveedor</a> y en <a href="/servicios/presupuestos-facturas-automaticos/">presupuestos y facturación</a>.</p>
<p>Si queréis verlo con vuestros documentos, <a href="/#contacto">hablamos</a>.</p>
<p><em>Este artículo es informativo y recoge la normativa a diciembre de 2026. Para cualquier duda sobre vuestras obligaciones fiscales, consultad con vuestra gestoría.</em></p>
""",
    },
]
