/* Portada 3D de suxtrai.es: papeles que vuelan y, al bajar, se leen, se cruzan, se archivan y forman el logo.
   WebGL2 sin librerías. La arranca componentDidMount() de index.html con SuxtrPortada.iniciar(seccion).

   Escenas (s va de 0 a 4 según el scroll):
     0 tornado · 1 lectura (haz de luz) · 2 cruce pedido/albarán/factura · 3 archivo por filas · 4 logo
   Para cambiar una escena: la posición de cada papel está en ESCENAS[n], la cámara en camara(n) y el texto en index.html. */
(function () {
  'use strict';
  var AZUL = [0.114, 0.6, 0.875], ALTO = 1.414;
  var clamp = function (x, a, b) { return x < a ? a : x > b ? b : x; };
  var mix = function (a, b, t) { return a + (b - a) * t; };
  var suave = function (x) { x = clamp(x, 0, 1); return x * x * x * (x * (x * 6 - 15) + 10); };
  var paso = function (a, b, x) { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };

  /* ---------- cuaterniones ---------- */
  function euler(o, x, y, z) {
    var a = Math.cos(x / 2), b = Math.sin(x / 2), c = Math.cos(y / 2), d = Math.sin(y / 2), e = Math.cos(z / 2), f = Math.sin(z / 2);
    // primero z, luego x, luego y
    o[0] = c * b * e + d * a * f; o[1] = d * a * e - c * b * f; o[2] = c * a * f - d * b * e; o[3] = c * a * e + d * b * f;
    return o;
  }
  function por(o, a, b) {
    var x = a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], y = a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0],
      z = a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], w = a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2];
    o[0] = x; o[1] = y; o[2] = z; o[3] = w; return o;
  }
  function interpolar(o, a, b, t) {
    var s = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3] < 0 ? -1 : 1, l = 0, i;
    for (i = 0; i < 4; i++) { o[i] = mix(a[i], b[i] * s, t); l += o[i] * o[i]; }
    l = Math.sqrt(l) || 1; for (i = 0; i < 4; i++) o[i] /= l;
    return o;
  }

  /* ---------- documentos (se dibujan en un canvas, no hay imágenes que descargar) ---------- */
  var F = '"Inter Tight",Helvetica,Arial,sans-serif', TINTA = '#1b2229', GRIS = '#7b858f';
  function dibujar(doc, W) {
    var H = Math.round(W * ALTO), k = W / 100, col = document.createElement('canvas'), mas = document.createElement('canvas');
    col.width = W; col.height = H; mas.width = W >> 1; mas.height = H >> 1;
    var c = col.getContext('2d'), m = mas.getContext('2d');
    c.scale(k, k); m.scale(k / 2, k / 2);
    c.fillStyle = doc.papel || '#fbfaf6'; c.fillRect(0, 0, 100, 142);
    m.fillStyle = '#000'; m.fillRect(0, 0, 100, 142); m.fillStyle = '#fff';
    function t(s, x, y, tam, peso, color, dato, der) {
      c.font = (peso || 400) + ' ' + tam + 'px ' + F; c.fillStyle = color || TINTA; c.textAlign = der ? 'right' : 'left'; c.fillText(s, x, y);
      if (dato) { var w = c.measureText(s).width; m.fillRect((der ? x - w : x) - 1.2, y - tam * 0.95, w + 2.4, tam * 1.3); }
    }
    function r(x, y, w, h, color) { c.fillStyle = color; c.fillRect(x, y, w, h); }
    function l(x, y, x2, y2, color, g) { c.strokeStyle = color || '#c9cfd4'; c.lineWidth = g || 0.35; c.beginPath(); c.moveTo(x, y); c.lineTo(x2, y2); c.stroke(); }
    function firma(x, y, e) {
      c.strokeStyle = '#1f3fa8'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(x, y);
      for (var i = 0; i < 26; i++) c.lineTo(x + i * 0.9 * e, y + Math.sin(i * 1.7) * 3.6 * e * (1 - i / 34) + Math.sin(i * 0.6) * 1.6);
      c.stroke();
    }
    var a = doc.color || '#1d99df';
    if (doc.tipo === 'correo') {
      r(0, 0, 100, 7, '#4d5b68');
      c.fillStyle = a; c.beginPath(); c.arc(16, 20, 7, 0, 7); c.fill(); t(doc.de[0], 13.6, 22.8, 8, 600, '#fff');
      t(doc.de, 27, 18.5, 5, 600, TINTA, 1); t('para administracion@', 27, 24.5, 3.6, 400, GRIS);
      t(doc.titulo, 9, 40, 6.4, 600, TINTA, 1); l(9, 45, 91, 45);
      for (var q = 0; q < 9; q++) r(9, 52 + q * 5.6 + (q > 4 ? 5 : 0), [78, 82, 70, 80, 38, 76, 81, 64, 30][q], 1.7, '#c4cad0');
      for (q = 0; q < 2; q++) {
        c.strokeStyle = '#c9cfd4'; c.lineWidth = 0.4; c.strokeRect(9 + q * 42, 116, 38, 14); r(12 + q * 42, 119, 6, 8, q ? '#1d99df' : '#e2574c');
        t(q ? 'albaran.jpg' : 'factura.pdf', 21 + q * 42, 124.6, 4, 500, TINTA, 1);
      }
    } else {
      if (doc.banda) r(0, 0, 100, 26, a);
      var cab = doc.banda ? '#fff' : TINTA;
      c.fillStyle = doc.banda ? '#fff' : a; c.beginPath(); c.arc(13, 14, 4.4, 0, 7); c.fill();
      t(doc.de, 20.5, 13.6, 4, 700, cab); t(doc.sub || 'Bizkaia', 20.5, 18.6, 3.2, 400, doc.banda ? 'rgba(255,255,255,.8)' : GRIS);
      t(doc.titulo, 92, 16, doc.titulo.length > 8 ? 4.9 : 6, 700, doc.banda ? '#fff' : a, 0, 1);
      t(doc.num, 8, 37, 4.6, 600, TINTA, 1); t(doc.fecha, 92, 37, 4.4, 500, TINTA, 1, 1);
      t(doc.cliente || 'Obra Getxo, 12 viviendas', 8, 44.5, 4, 400, '#4a545e', 1);
      r(8, 51, 84, 7, doc.papel ? 'rgba(0,0,0,.09)' : '#e9edf0');
      t(doc.cab ? doc.cab[0] : 'Concepto', 10, 55.8, 3.4, 600, '#56606a'); t(doc.cab ? doc.cab[1] : 'Cant.', 90, 55.8, 3.4, 600, '#56606a', 0, 1);
      doc.filas.forEach(function (f, i) {
        var y = 65.5 + i * 9.2;
        t(f[0], 10, y, 4.2, i === doc.clave ? 600 : 400);
        if (doc.mano) { c.save(); c.translate(88, y); c.rotate(-0.1); t(f[1], 0, 0.6, 6.2, 600, '#1f3fa8', 1, 1); c.restore(); }
        else t(f[1], 90, y, 4.4, 600, TINTA, 1, 1);
        l(8, y + 3, 92, y + 3, doc.papel ? 'rgba(0,0,0,.16)' : '#dde2e6');
      });
      if (doc.total) { r(50, 116, 42, 13, doc.banda ? a : '#e9edf0'); t('Total', 52.5, 124.2, 3.8, 500, doc.banda ? '#fff' : TINTA); t(doc.total, 90, 124.3, 4.7, 700, doc.banda ? '#fff' : TINTA, 1, 1); r(8, 118, 30, 1.6, '#cfd5da'); r(8, 122.5, 24, 1.6, '#cfd5da'); }
      if (doc.mano) { c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 0.4; c.strokeRect(50, 110, 42, 21); t('Recibido', 52, 114.6, 3.2, 400, '#56606a'); firma(56, 122, 1.1); r(8, 116, 32, 1.6, 'rgba(0,0,0,.14)'); r(8, 121, 26, 1.6, 'rgba(0,0,0,.14)'); }
    }
    return [col, mas];
  }
  var MAT = [['Mortero seco 25 kg', '40'], ['Adhesivo C2TE, palé', '3'], ['Malla fibra 50 m', '6'], ['Perfil aluminio 2,5 m', '24']];
  var con = function (n) { return MAT.map(function (f, i) { return i === 1 ? [f[0], n] : f; }); };
  var DOCS = [
    { tipo: 'f', titulo: 'FACTURA', de: 'Materiales Nerbioi', num: 'F-2026/1184', fecha: '14/12/2026', banda: 1, filas: MAT, total: '2.318,40 €' },
    { tipo: 'f', titulo: 'FACTURA', de: 'Áridos Ibaizabal', num: 'A-0932', fecha: '11/12/2026', color: '#14324a', filas: [['Arena lavada 0/4', '12 t'], ['Grava 6/12', '8 t'], ['Transporte', '2'], ['Descarga', '1']], total: '684,20 €' },
    { tipo: 'f', titulo: 'FACTURA', de: 'Grúas Lekeitio', num: '26-417', fecha: '09/12/2026', color: '#e0752d', banda: 1, filas: [['Grúa 60 t, media jornada', '1'], ['Desplazamiento', '38 km'], ['Operario', '4 h'], ['Permiso vía pública', '1']], total: '912,00 €' },
    { tipo: 'a', titulo: 'ALBARÁN', de: 'Materiales Nerbioi', num: 'ALB 5521', fecha: '02/12/2026', filas: con('2'), mano: 1 },
    { tipo: 'a', titulo: 'ALBARÁN', de: 'Áridos Ibaizabal', num: 'ALB 0871', fecha: '03/12/2026', papel: '#f7c9cf', color: '#8c2f42', filas: [['Arena lavada 0/4', '6 t'], ['Grava 6/12', '8 t'], ['Zahorra', '4 t']], mano: 1 },
    { tipo: 'a', titulo: 'ALBARÁN', de: 'Ferretería Zorrotza', num: 'ALB 2290', fecha: '04/12/2026', papel: '#f8e7a0', color: '#7a5a10', filas: [['Tornillo 5x60, caja', '10'], ['Taco químico', '4'], ['Disco corte 230', '15']], mano: 1 },
    { tipo: 'p', titulo: 'PRESUPUESTO', de: 'Reformas Artea', num: 'P-311', fecha: '10/12/2026', color: '#0f7a86', cliente: 'Comunidad Itsasalde 4', filas: [['Andamio y protección', '1'], ['Picado de fachada', '320 m²'], ['Aislamiento 8 cm', '320 m²'], ['Revoco acrílico', '320 m²'], ['Limpieza final', '1']], total: '38.450 €' },
    { tipo: 'correo', titulo: 'Factura de diciembre', de: 'Materiales Nerbioi' },
    { tipo: 't', titulo: 'PARTE', de: 'Urdaibai', num: 'Parte 784', fecha: '12/12/2026', papel: '#d8eaf6', color: '#174f7a', banda: 1, cliente: 'Revisión de caldera', cab: ['Tarea', 'Horas'], filas: [['Desplazamiento', '0,5'], ['Revisión y limpieza', '2'], ['Cambio de válvula', '1']], mano: 1 }
  ];
  var CLAVE = [
    { tipo: 'pe', titulo: 'PEDIDO', de: 'Obra Getxo', num: 'PED 208', fecha: '28/11/2026', color: '#14324a', cliente: 'Para: Materiales Nerbioi', filas: con('3'), clave: 1 },
    { tipo: 'a', titulo: 'ALBARÁN', de: 'Materiales Nerbioi', num: 'ALB 5521', fecha: '02/12/2026', papel: '#f8e7a0', color: '#7a5a10', filas: con('2'), mano: 1, clave: 1 },
    { tipo: 'f', titulo: 'FACTURA', de: 'Materiales Nerbioi', num: 'F-2026/1184', fecha: '14/12/2026', banda: 1, filas: con('3'), total: '2.318,40 €', clave: 1 }
  ];
  // columna del archivo -> capas de textura
  var COLUMNAS = [[0, 1, 2], [3, 4, 5], [6], [7], [8]];

  /* ---------- isotipo: [x, y, radio, blanco] y aristas, en las unidades del SVG ---------- */
  var NODOS = [[629, 328, 50], [441, 413, 36], [773, 411, 39, 1], [901, 461, 41], [337, 575, 47, 1], [633, 634, 83], [746, 742, 58], [927, 643, 38], [895, 845, 48], [760, 923, 38, 1], [590, 953, 49]];
  var ARISTAS = [[0, 5], [1, 5], [4, 5], [2, 5], [3, 5], [5, 6], [7, 6], [8, 6], [9, 6], [10, 6]];
  var ZN = [0.5, -0.7, -0.5, 0.6, 0.3, 0, 0.25, -0.6, 0.7, -0.3, 0.5], EL = 1 / 112;
  function nodo(i) { var n = NODOS[i]; return [(n[0] - 630) * EL, (640 - n[1]) * EL, ZN[i], n[2] * EL]; }

  /* ---------- sombreadores ---------- */
  var COMUN = '#version 300 es\nprecision highp float;\n';
  var VS_PAPEL = COMUN + `
  layout(location=0) in vec2 a; layout(location=1) in vec4 i0; layout(location=2) in vec4 q; layout(location=3) in vec4 i2; layout(location=4) in vec4 i3;
  uniform mat4 V; uniform vec4 P; uniform vec2 F; uniform float T;
  out vec2 uv; out vec3 n; out vec3 w; out float margen; flat out vec4 d; flat out vec4 tinte; out float dist;
  vec3 gira(vec3 v){ return v + 2.*cross(q.xyz, cross(q.xyz, v) + q.w*v); }
  void main(){
    float z0 = -(V*vec4(i0.xyz,1.)).z;
    margen = clamp(abs(z0-F.x)/max(z0,1.)*F.y, 0., .34);
    vec2 t = vec2(1.,${ALTO}), p = (a-.5)*(t+2.*margen);
    uv = p/t+.5; uv.y = 1.-uv.y;
    float c = cos(i2.z), s = sin(i2.z), e = p.x*c+p.y*s, b = i2.y;
    float f = abs(b)*.16, g = p.y*3.4 + T*3. + i2.z*7.;
    float z = b*(e*e-.12) + f*sin(g);
    vec3 nl = normalize(vec3(-2.*b*e*c, -2.*b*e*s - f*3.4*cos(g), 1.));
    n = gira(nl); w = i0.xyz + gira(vec3(p,z)*i0.w);
    vec4 v = V*vec4(w,1.); dist = -v.z; d = i2; tinte = i3;
    gl_Position = vec4(v.x*P.x - v.z*P.z, v.y*P.y - v.z*P.w, -v.z*1.004-.4, -v.z);
  }`;
  var FS_PAPEL = COMUN + `precision highp sampler2DArray;
  in vec2 uv; in vec3 n; in vec3 w; in float margen; flat in vec4 d; flat in vec4 tinte; in float dist;
  uniform sampler2DArray C, M; uniform vec3 ojo, fondo; uniform vec2 puerta, niebla; uniform vec4 fila; uniform float luz, pase; out vec4 o;
  void main(){
    vec2 t = vec2(1.,${ALTO}), h = abs((uv-.5)*t)-t*.5+.012;
    float s = length(max(h,0.))+min(max(h.x,h.y),0.)-.012;
    float px = max(margen, fwidth(s)*.75), al = 1.-smoothstep(-px,px,s);
    if(pase<.5 ? al<.985 : (al>=.985||al<.004)) discard;
    vec3 N = normalize(n), E = normalize(ojo-w); bool dorso = dot(N,E)<0.; if(dorso) N=-N;
    vec2 u = clamp(uv,0.,1.); float lod = margen*22.;
    vec3 c = texture(C,vec3(u,d.x),lod).rgb; float m = texture(M,vec3(u,d.x),lod).r;
    if(dorso){ c = mix(vec3(.93,.93,.92), c, .16); m = 0.; }
    c *= c; vec3 base = c;
    if(tinte.a>0.) c = mix(c, tinte.rgb*tinte.rgb*(.62+.5*dot(c,vec3(.33))), tinte.a);
    vec3 L = normalize(vec3(-.45,.75,.62)), R = normalize(vec3(.8,.15,-.7));
    float dif = max(dot(N,L)*.72+.28,0.), tr = max(-dot(N,L),0.)*.28, rim = pow(1.-max(dot(N,E),0.),3.);
    vec3 H = normalize(L+E); float esp = pow(max(dot(N,H),0.),38.)*.12;
    vec3 r = c*(vec3(1.02,1.,.96)*dif*1.05 + tr + vec3(.05,.09,.14)) + esp;
    r += vec3(.05,.34,.75)*(rim*.5+max(dot(N,R),0.)*.55)*(.35+.65*c);
    float g = exp(-abs(w.x-puerta.x)*1.5)*puerta.y;
    r += (c*.8+.2)*vec3(.06,.42,.95)*g*1.5;
    float leido = max(d.w, puerta.y*smoothstep(puerta.x-.1, puerta.x+.1, w.x));
    r = mix(r, r*vec3(.30,.66,1.)+vec3(.0,.13,.34), m*leido*.85*(1.-tinte.a));
    r += tinte.rgb*tinte.rgb*tinte.a*.22;
    if(fila.z>0. && !dorso){
      vec2 q2 = vec2((uv.x-.5)*.5, uv.y-fila.x); vec2 k = abs(q2)-vec2(.225,fila.y); float sd = max(k.x,k.y);
      vec3 cf = d.x<.5 ? vec3(.02,.38,.85) : vec3(1.,.26,.03);
      float linea = 1.-smoothstep(.002,.0045,abs(sd));
      r = mix(r, r*mix(vec3(1.),cf+.35,.7), (1.-step(0.,sd))*fila.z*.75);
      r = mix(r, cf, linea*fila.z); r += cf*exp(-max(sd,0.)*38.)*step(0.,sd)*fila.z*.28;
    }
    r *= luz;
    float nb = 1.-exp(-max(dist-niebla.x,0.)*niebla.y);
    r = mix(r, fondo, nb);
    al *= smoothstep(.9,2.4,dist);
    o = vec4(sqrt(max(r,0.))*al, al);
  }`;
  var VS_LUZ = COMUN + `layout(location=0) in vec2 a; layout(location=1) in vec4 i0; layout(location=2) in vec4 i1; layout(location=3) in float i2;
  uniform mat4 V; uniform vec4 P; out vec2 u; flat out vec4 c;
  void main(){ u=a*2.-1.; c=vec4(i1.rgb,i2); vec4 v=V*vec4(i0.xyz,1.); v.xy+=u*vec2(i0.w,i1.a);
    c.rgb*=smoothstep(.6,2.5,-v.z);
    gl_Position=vec4(v.x*P.x-v.z*P.z, v.y*P.y-v.z*P.w, -v.z*1.004-.4, -v.z); }`;
  var FS_LUZ = COMUN + `in vec2 u; flat in vec4 c; out vec4 o;
  void main(){ vec2 k=max(1.-u*u,0.); float f = c.a>.5 ? pow(k.x,3.)*k.y*k.y*.55+exp(-abs(u.x)*26.)*k.y*k.y : pow(max(1.-dot(u,u),0.),3.); o=vec4(c.rgb*f,0.); }`;
  var VS_FONDO = COMUN + `out vec2 u; void main(){ vec2 a=vec2((gl_VertexID<<1)&2,gl_VertexID&2); u=a; gl_Position=vec4(a*2.-1.,0.,1.); }`;
  var FS_FONDO = COMUN + `in vec2 u; uniform vec4 foco; uniform float asp; out vec4 o;
  float r(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
  void main(){ vec2 p=(u-foco.xy)*vec2(asp,1.); float a=exp(-dot(p,p)*foco.z), b=exp(-dot(p,p)*foco.z*7.);
    vec3 c=vec3(.021,.029,.041)+vec3(.035,.115,.19)*a*foco.w+vec3(.03,.13,.22)*b*foco.w*.6; o=vec4(c+(r(gl_FragCoord.xy)-.5)/150.,1.); }`;

  function Portada(sec) {
    var lienzo = sec.querySelector('canvas'), quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
    // sin tarjeta gráfica (o sin WebGL2) se queda una imagen fija con los textos debajo; ?3d=1 lo fuerza para probar
    var gl = lienzo.getContext('webgl2', { alpha: false, antialias: false, powerPreference: 'high-performance', failIfMajorPerformanceCaveat: !/[?&]3d=1/.test(location.search) });
    var info = gl && gl.getExtension('WEBGL_debug_renderer_info'), nombre = info ? gl.getParameter(info.UNMASKED_RENDERER_WEBGL) : '';
    if (!gl || (/swiftshader|llvmpipe|basic render/i.test(nombre) && !/[?&]3d=1/.test(location.search))) { sec.setAttribute('data-3d', 'no'); return; }
    var beats = [].slice.call(sec.querySelectorAll('[data-escena]')), chips = [].slice.call(sec.querySelectorAll('[data-ancla]')), pista = sec.querySelector('[data-pista]');
    var movil = Math.min(innerWidth, innerHeight) < 640, N = movil ? 230 : 380, semilla = 7;
    var azar = function () { semilla = (semilla * 16807) % 2147483647; return semilla / 2147483647; };

    /* --- programas --- */
    function prog(vs, fs) {
      var p = gl.createProgram();
      [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); gl.attachShader(p, s); p['s' + x[0]] = s; });
      gl.linkProgram(p); return p;
    }
    function uniformes(p) {
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('portada3d: ' + (gl.getProgramInfoLog(p) || '') + (gl.getShaderInfoLog(p['s' + gl.VERTEX_SHADER]) || '') + (gl.getShaderInfoLog(p['s' + gl.FRAGMENT_SHADER]) || ''));
      var o = { p: p }, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS), i, u;
      for (i = 0; i < n; i++) { u = gl.getActiveUniform(p, i); o[u.name] = gl.getUniformLocation(p, u.name); }
      return o;
    }
    var pPapel = prog(VS_PAPEL, FS_PAPEL), pLuz = prog(VS_LUZ, FS_LUZ), pFondo = prog(VS_FONDO, FS_FONDO), uP, uL, uF;

    /* --- geometría --- */
    var gx = 8, gy = 10, vert = [], ind = [], i, j, k;
    for (j = 0; j <= gy; j++) for (i = 0; i <= gx; i++) vert.push(i / gx, j / gy);
    for (j = 0; j < gy; j++) for (i = 0; i < gx; i++) { k = j * (gx + 1) + i; ind.push(k, k + 1, k + gx + 1, k + 1, k + gx + 2, k + gx + 1); }
    var datos = new Float32Array((N + 3) * 16), nLuz = 160, luces = new Float32Array(nLuz * 9);
    function vao(malla, indices, buf, paso_, attrs) {
      var v = gl.createVertexArray(); gl.bindVertexArray(v);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(malla), gl.STATIC_DRAW);
      gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(indices), gl.STATIC_DRAW);
      var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, buf.byteLength, gl.DYNAMIC_DRAW);
      var of = 0; attrs.forEach(function (n, x) { gl.enableVertexAttribArray(x + 1); gl.vertexAttribPointer(x + 1, n, gl.FLOAT, false, paso_ * 4, of * 4); gl.vertexAttribDivisor(x + 1, 1); of += n; });
      return { v: v, b: b, a: attrs };
    }
    var vPapel = vao(vert, ind, datos, 16, [4, 4, 4, 4]), vLuz = vao([0, 0, 1, 0, 0, 1, 1, 1], [0, 1, 2, 1, 3, 2], luces, 9, [4, 4, 1]), vNada = gl.createVertexArray();

    /* --- texturas: una por fotograma para no bloquear la página --- */
    function matriz(n, W, unidad) {
      var H = Math.round(W * ALTO), c = gl.createTexture(), m = gl.createTexture(), an = gl.getExtension('EXT_texture_filter_anisotropic');
      [[c, gl.RGBA8, W, H], [m, gl.R8, W >> 1, H >> 1]].forEach(function (x, z) {
        gl.activeTexture(gl.TEXTURE0 + unidad + z); gl.bindTexture(gl.TEXTURE_2D_ARRAY, x[0]);
        gl.texStorage3D(gl.TEXTURE_2D_ARRAY, Math.floor(Math.log2(x[3])) + 1, x[1], x[2], x[3], n);
        gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
        gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        if (an) gl.texParameterf(gl.TEXTURE_2D_ARRAY, an.TEXTURE_MAX_ANISOTROPY_EXT, 4);
      });
      return {
        u: unidad, sube: function (capa, doc) {
          var x = dibujar(doc, W);
          gl.activeTexture(gl.TEXTURE0 + unidad); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, capa, W, H, 1, gl.RGBA, gl.UNSIGNED_BYTE, x[0]);
          gl.activeTexture(gl.TEXTURE1 + unidad); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, capa, W >> 1, H >> 1, 1, gl.RED, gl.UNSIGNED_BYTE, x[1]);
        }, mips: function () { [0, 1].forEach(function (z) { gl.activeTexture(gl.TEXTURE0 + unidad + z); gl.generateMipmap(gl.TEXTURE_2D_ARRAY); }); }
      };
    }
    var tBase = matriz(DOCS.length, movil ? 320 : 448, 0), tClave = matriz(3, movil ? 640 : 896, 2);

    /* --- papeles --- */
    var papeles = [], porCol = Math.floor(N / 5), aristaN = movil ? 8 : 12, nNodos = N - ARISTAS.length * aristaN, suma = 0, reparto = [], centros = NODOS.map(function (_, x) { return nodo(x); });
    NODOS.forEach(function (n) { suma += n[2] * n[2]; });
    NODOS.forEach(function (n, x) { var c = Math.round(nNodos * n[2] * n[2] / suma); for (var y = 0; y < c; y++) reparto.push([x, y, c]); });
    while (reparto.length < nNodos) reparto.push([5, reparto.length % 60, 60]);
    reparto.length = nNodos;
    ARISTAS.forEach(function (a, x) { for (var y = 0; y < aristaN; y++) reparto.push([-1 - x, y]); });
    for (i = reparto.length - 1; i > 0; i--) { j = Math.floor(azar() * (i + 1)); k = reparto[i]; reparto[i] = reparto[j]; reparto[j] = k; }
    for (i = 0; i < N; i++) {
      var col = i % 5, capas = COLUMNAS[col], R = reparto[i], p = {
        i: i, col: col, fila: Math.floor(i / 5), capa: capas[Math.floor(azar() * capas.length)], r: [azar(), azar(), azar(), azar(), azar(), azar()],
        carril: i % 12, turno: Math.floor(i / 12), retardo: azar(), ox: 0, oy: 0, vx: 0, vy: 0, prof: 0, lp: [0, 0, 0], lq: [0, 0, 0, 1], le: 0.3, tinte: AZUL
      };
      if (R[0] >= 0) { // sobre la esfera de un nodo
        var ce = centros[R[0]], y = 1 - 2 * (R[1] + 0.5) / R[2], an2 = R[1] * 2.39996, rr = Math.sqrt(1 - y * y), d = [Math.cos(an2) * rr, y, Math.sin(an2) * rr];
        p.lp = [ce[0] + d[0] * ce[3] * 0.9, ce[1] + d[1] * ce[3] * 0.9, ce[2] + d[2] * ce[3] * 0.9];
        euler(p.lq, -Math.asin(d[1]), Math.atan2(d[0], d[2]), 0);
        p.le = ce[3] * Math.sqrt(4 * Math.PI / R[2] / ALTO) * 1.12; if (NODOS[R[0]][3]) p.tinte = [1, 1, 1];
      } else {
        var ar = ARISTAS[-1 - R[0]], A = centros[ar[0]], B = centros[ar[1]], dx = B[0] - A[0], dy = B[1] - A[1], dz = B[2] - A[2], L = Math.hypot(dx, dy, dz), u0 = A[3] / L, u1 = 1 - B[3] / L, tt = mix(u0, u1, (R[1] + 0.5) / aristaN);
        p.lp = [A[0] + dx * tt, A[1] + dy * tt, A[2] + dz * tt]; euler(p.lq, 0, 0, Math.atan2(-dx, dy));
        p.le = Math.max(0.17, L * (u1 - u0) / aristaN / ALTO * 1.05); p.arista = 1;
      }
      papeles.push(p);
    }
    var polvo = []; for (i = 0; i < nLuz - 30; i++) polvo.push([azar() * 26 - 13, azar() * 16 - 8, azar() * 18 - 11, 0.012 + azar() * 0.03, azar() * 6.3]);

    var ancho = 1, alto = 1, vert_ = false, escala = 1, qGiro = [0, 0, 0, 1], logoGiro = 0, q1 = [0, 0, 0, 1];

    /* --- dónde está cada papel en cada escena: escribe o = {p, q, e, b(curva), l(leído), t(tinte)} --- */
    var ESCENAS = [
      function tornado(p, o, t) {
        var r = p.r, suelto = r[5] < 0.13, h = ((r[1] + t * (0.012 + 0.02 * r[2])) % 1), y = (h - 0.5) * 13, rad = (0.9 + 4.6 * Math.pow(h, 1.25)) * (0.55 + 0.75 * r[2]);
        if (suelto) rad = 6 + 4.5 * r[2];
        var a = r[0] * 6.283 + t * (suelto ? 0.16 : 1.15 / (0.8 + rad * 0.42)), ejeX = Math.sin(y * 0.42 + t * 0.32) * 0.75;
        o.p[0] = ejeX + Math.cos(a) * rad; o.p[1] = y + Math.sin(a * 2 + r[3] * 6) * 0.35; o.p[2] = Math.sin(a) * rad;
        euler(o.q, (r[3] - 0.5) * 2.2 + Math.sin(t * 0.9 + r[0] * 9) * 0.5, -a + 1.57 + (r[4] - 0.5) * 1.5, (r[2] - 0.5) * 2.4 + t * (r[3] - 0.5) * 0.7);
        o.e = 0.98 * paso(0, 0.06, h) * paso(1, 0.94, h); o.b = (r[4] - 0.5) * 1.5 + Math.sin(t * 1.6 + r[1] * 20) * 0.3; o.l = 0; o.t = 0;
      },
      function lectura(p, o, t) {
        var r = p.r, capa = Math.floor(p.carril / 3), nt = Math.ceil(N / 12), sep = 1.34, largo = nt * sep, x = ((p.turno * sep + (capa % 2) * 0.67 + t * 0.85) % largo) - largo * 0.52;
        var g = 1 - paso(-3.4, -0.15, x), y = (p.carril % 3 - 1) * 1.78, c = Math.min(1, -(x + 0.1) / 6) * g;
        o.p[0] = x + g * (r[0] - 0.5) * 2.2; o.p[1] = y * (1 + c * 0.35) + g * ((r[1] - 0.5) * 3.4 + Math.sin(t * 0.8 + r[2] * 6) * 0.5); o.p[2] = -capa * 3.1 + g * (r[2] - 0.35) * 4.5;
        euler(o.q, g * ((r[3] - 0.5) * 4 + t * 0.35), g * ((r[4] - 0.5) * 4.6 + t * 0.4 * (r[0] - 0.5)), g * (r[2] - 0.5) * 4);
        o.e = 1.12 * paso(-largo * 0.52, -largo * 0.52 + 1.5, x) * paso(largo * 0.48, largo * 0.48 - 1.5, x); o.b = g * (r[1] - 0.5) * 1.5; o.l = 0; o.t = 0;
      },
      function cruce(p, o, t) {
        var r = p.r, a = r[0] * 6.283 + t * 0.045, rad = 8 + 6 * r[2];
        o.p[0] = Math.cos(a) * rad; o.p[1] = (r[1] - 0.5) * 15 + Math.sin(t * 0.3 + r[3] * 6) * 0.3; o.p[2] = -9 + Math.sin(a) * rad * 0.55;
        euler(o.q, (r[3] - 0.5) * 1.6 + t * 0.05, (r[4] - 0.5) * 2 + t * 0.06, (r[2] - 0.5) * 2); o.e = 1; o.b = (r[4] - 0.5) * 0.9; o.l = 1; o.t = 0;
      },
      function archivo(p, o, t) {
        var paso3 = 0.235 * 76 / porCol, z = 4.2 - p.fila * paso3, onda = ((t * 3.2) % 26) - 4, dz = (4.2 - z) - onda, ola = Math.exp(-dz * dz * 0.5);
        // de vez en cuando sale un documento: el que alguien ha pedido
        var ciclo = Math.floor(t / 2.6), sube = p.col === (ciclo * 2) % 5 && p.fila === 5 + (ciclo * 7) % 15 ? Math.sin(Math.PI * clamp((t / 2.6 - ciclo) * 1.1, 0, 1)) : 0;
        o.p[0] = (p.col - 2) * 1.42; o.p[1] = ola * 0.2 + Math.pow(sube, 0.6) * 1.05; o.p[2] = z;
        euler(o.q, -0.3 + ola * 0.34 + sube * 0.12, 0, 0); o.e = 1.16; o.b = 0; o.l = sube; o.t = 0;
      },
      function logo(p, o, t) {
        var c = Math.cos(logoGiro), s = Math.sin(logoGiro), l = p.lp, lat = 1 + Math.sin(t * 1.5 - (Math.abs(l[0]) + Math.abs(l[1])) * 0.9) * 0.018;
        o.p[0] = (l[0] * c + l[2] * s) * lat; o.p[1] = l[1] * lat; o.p[2] = (-l[0] * s + l[2] * c) * lat;
        por(o.q, qGiro, p.lq); o.e = p.le; o.b = 0; o.l = 0; o.t = p.tinte[0] === 1 ? 0.55 : 0.9;
      }
    ];
    function claves(n, x, o, t) { // los tres documentos grandes, x = 0 pedido, 1 albarán, 2 factura
      var f = Math.sin(t * 0.7 + x * 2) * 0.04;
      if (n === 2) {
        if (vert_) { o.p[0] = [0, -0.98, 0.98][x]; o.p[1] = [1.1, -0.55, -0.55][x] + f; o.p[2] = [-1.5, 0, 0.1][x]; o.e = [1.7, 1.78, 1.78][x]; euler(o.q, -0.03, [0, 0.16, -0.16][x], [0.03, 0.03, -0.03][x]); }
        else { o.p[0] = (x - 1) * 2.62; o.p[1] = [0, 0.1, 0][x] + f; o.p[2] = [0, 0.5, 0][x]; o.e = 2.36; euler(o.q, -0.03, (1 - x) * 0.26, (1 - x) * 0.018); }
        o.b = 0.02;
      } else if (n < 2) { o.p[0] = 1 + x * 2.2; o.p[1] = -9 - x * 1.4; o.p[2] = 3; o.e = 2; euler(o.q, -1.2, 0.9 * (x - 1), 1.2); o.b = 0.6; }
      else { o.p[0] = [2, 1, 0][x] * 1.42 - 2.84; o.p[1] = n === 3 ? 0 : -9; o.p[2] = n === 3 ? 4.5 : 0; o.e = 1.16; euler(o.q, -0.3, 0, 0); o.b = 0; }
    }

    /* --- cámara: posición, objetivo, desplazamiento en pantalla, foco, desenfoque, niebla (inicio, densidad), foco del fondo --- */
    function camara(n) {
      return (vert_ ? [
        { o: [0, 0.6, 17], m: [0, 0, 0], d: [0, 0.34], f: [15, 0.32], n: [15, 0.09], b: [0.5, 0.7, 2.2, 1] },
        { o: [-1.6, 1.4, 16], m: [0.1, 0, 0], d: [0, 0.4], f: [16, 0.3], n: [16, 0.1], b: [0.5, 0.7, 2, 1] },
        { o: [0, 0, 13.6], m: [0, 0, 0], d: [0, 0.26], f: [13.4, 0.32], n: [14, 0.17], b: [0.5, 0.68, 2.4, 0.9] },
        { o: [2.2, 9.4, 24.5], m: [0, 0.2, 0.2], d: [0.12, 0.27], f: [22, 0.22], n: [22, 0.09], b: [0.5, 0.75, 2.6, 0.9] },
        { o: [0, 0, 22.5], m: [0, 0, 0], d: [0, 0.27], f: [21, 0.3], n: [24, 0.05], b: [0.5, 0.67, 3, 1.5] }
      ] : [
        { o: [0, 1.2, 14.5], m: [0, 0.2, 0], d: [0.42, 0], f: [12.5, 0.3], n: [13, 0.1], b: [0.71, 0.55, 1.5, 1] },
        { o: [-3.2, 1.7, 13], m: [0.4, -0.1, 0], d: [0.12, 0.2], f: [13, 0.3], n: [13, 0.11], b: [0.56, 0.6, 1.4, 1] },
        { o: [-0.7, 0.35, 13.6], m: [0, 0, 0], d: [0.38, 0.12], f: [13.2, 0.32], n: [14, 0.17], b: [0.68, 0.5, 1.4, 0.9] },
        { o: [4.2, 6.4, 14], m: [0, 0, 0.6], d: [0.46, 0.14], f: [12.4, 0.25], n: [13, 0.105], b: [0.66, 0.7, 1.6, 0.9] },
        { o: [0, 0, 15.6], m: [0, 0, 0], d: [0.4, -0.04], f: [14.6, 0.3], n: [18, 0.05], b: [0.7, 0.5, 2.2, 1.5] }
      ])[n];
    }

    /* --- estado --- */
    var V = new Float32Array(16), ojo = [0, 0, 0], proy = [1, 1, 0, 0], raton = { x: 9, y: 9, vx: 0, vy: 0, cx: 0, cy: 0 }, orden = papeles.slice();
    var A0 = { p: [0, 0, 0], q: [0, 0, 0, 1], e: 1, b: 0, l: 0, t: 0 }, B0 = { p: [0, 0, 0], q: [0, 0, 0, 1], e: 1, b: 0, l: 0, t: 0 }, O = { p: [0, 0, 0], q: [0, 0, 0, 1], e: 1, b: 0, l: 0, t: 0 };
    function mirar(o, m) {
      var zx = o[0] - m[0], zy = o[1] - m[1], zz = o[2] - m[2], l = Math.hypot(zx, zy, zz); zx /= l; zy /= l; zz /= l;
      var xx = zz, xz = -zx; l = Math.hypot(xx, xz); xx /= l; xz /= l;
      var yx = zy * xz, yy = zz * xx - zx * xz, yz = -zy * xx;
      V.set([xx, yx, zx, 0, 0, yy, zy, 0, xz, yz, zz, 0, -(xx * o[0] + xz * o[2]), -(yx * o[0] + yy * o[1] + yz * o[2]), -(zx * o[0] + zy * o[1] + zz * o[2]), 1]);
    }
    function proyectar(x, y, z) { // -> [x, y] en píxeles CSS
      var vx = V[0] * x + V[4] * y + V[8] * z + V[12], vy = V[1] * x + V[5] * y + V[9] * z + V[13], vz = -(V[2] * x + V[6] * y + V[10] * z + V[14]);
      return [(vx * proy[0] / vz + proy[2] + 1) * 0.5 * ancho, (1 - vy * proy[1] / vz - proy[3]) * 0.5 * alto, vz];
    }
    function guardar(n, d, o, capa, tinte) {
      n *= 16; d[n] = o.p[0]; d[n + 1] = o.p[1]; d[n + 2] = o.p[2]; d[n + 3] = o.e; d[n + 4] = o.q[0]; d[n + 5] = o.q[1]; d[n + 6] = o.q[2]; d[n + 7] = o.q[3];
      d[n + 8] = capa; d[n + 9] = o.b; d[n + 10] = o.f || 0; d[n + 11] = o.l; d[n + 12] = tinte[0]; d[n + 13] = tinte[1]; d[n + 14] = tinte[2]; d[n + 15] = o.t;
    }
    function atributos(v, paso_, primero) { // WebGL2 no tiene baseInstance: se mueve el puntero
      var of = primero * paso_; v.a.forEach(function (n, x) { gl.vertexAttribPointer(x + 1, n, gl.FLOAT, false, paso_ * 4, of * 4); of += n; });
    }

    // dos pasadas: el interior opaco escribe profundidad y el borde suave no, para que no deje halos
    function dosPases(n) {
      gl.uniform1f(uP.pase, 0); gl.drawElementsInstanced(gl.TRIANGLES, ind.length, gl.UNSIGNED_SHORT, 0, n);
      gl.uniform1f(uP.pase, 1); gl.depthMask(false); gl.drawElementsInstanced(gl.TRIANGLES, ind.length, gl.UNSIGNED_SHORT, 0, n); gl.depthMask(true);
    }

    function fotograma(s, t, dt) {
      var k = Math.min(3, Math.floor(s)), f = s - k, ca = camara(k), cb = camara(k + 1), fs = suave(f), i, x;
      var L = function (a, b, z) { return mix(a[z], b[z], fs); }, m = [0, 0, 0];
      for (i = 0; i < 3; i++) { ojo[i] = L(ca.o, cb.o, i); m[i] = L(ca.m, cb.m, i); }
      ojo[0] += raton.cx * 0.9; ojo[1] += raton.cy * 0.55;
      mirar(ojo, m);
      var asp = ancho / alto, fy = 1 / Math.tan(0.32), encoge = vert_ ? clamp(asp / 0.462, 0.8, 1.3) : clamp(asp / 1.62, 0.6, 1.06);
      proy = [fy / asp * encoge, fy * encoge, L(ca.d, cb.d, 0), L(ca.d, cb.d, 1)];
      logoGiro = Math.sin(t * 0.45) * 0.42 + raton.cx * 0.25 + (4 - s) * 2.2; euler(qGiro, 0, logoGiro, 0);

      // papeles
      var sigma = 0.75, viento = Math.max(0, 1 - s * 1.6);
      for (i = 0; i < N; i++) {
        var p = papeles[i], e = suave(f * (1 + sigma) - p.retardo * sigma);
        if (e <= 0 || e >= 1) { ESCENAS[e <= 0 ? k : k + 1](p, O, t); }
        else {
          ESCENAS[k](p, A0, t); ESCENAS[k + 1](p, B0, t);
          var ar = Math.sin(Math.PI * e), r = p.r;
          for (x = 0; x < 3; x++) O.p[x] = mix(A0.p[x], B0.p[x], e);
          O.p[0] += ar * (r[0] - 0.5) * 3.4; O.p[1] += ar * ((r[1] - 0.4) * 3.2); O.p[2] += ar * (r[2] - 0.55) * 4;
          interpolar(O.q, A0.q, B0.q, e); euler(q1, ar * (r[3] - 0.5) * 3, ar * (r[4] - 0.5) * 3, 0); por(O.q, O.q, q1);
          O.e = mix(A0.e, B0.e, e); O.b = mix(A0.b, B0.b, e) + ar * (r[5] - 0.5) * 1.6; O.l = mix(A0.l, B0.l, e); O.t = mix(A0.t, B0.t, e);
        }
        // el ratón levanta viento en el tornado
        if (dt > 0) {
          if (viento > 0 && raton.x < 5) {
            var z = proyectar(O.p[0], O.p[1], O.p[2]), ddx = z[0] / alto - raton.x, ddy = z[1] / alto - raton.y, di = Math.exp(-(ddx * ddx + ddy * ddy) * 26) * viento;
            p.vx += (raton.vx * 26 + ddx * 14) * di * dt; p.vy -= (raton.vy * 26 + ddy * 14) * di * dt;
          }
          var roz = Math.exp(-2.2 * dt); p.vx = (p.vx - p.ox * 3 * dt) * roz; p.vy = (p.vy - p.oy * 3 * dt) * roz; p.ox += p.vx * dt * 6; p.oy += p.vy * dt * 6;
        }
        O.p[0] += p.ox; O.p[1] += p.oy; O.f = p.r[3] * 3.1;
        guardar(i, copia, O, p.capa, p.tinte);
        p.prof = V[2] * O.p[0] + V[6] * O.p[1] + V[10] * O.p[2];
      }
      orden.sort(function (a, b) { return a.prof - b.prof; });
      for (i = 0; i < N; i++) { x = orden[i].i * 16; datos.set(copia.subarray(x, x + 16), i * 16); }

      // los tres documentos grandes
      var verClave = s > 1.25 && s < 2.85, cruce = paso(0.22, 0.02, Math.abs(s - 2));
      if (verClave) for (x = 0; x < 3; x++) {
        var e2 = suave(f * 1.35 - x * 0.12 - (k === 1 ? 0.18 : 0)); claves(k, x, A0, t); claves(k + 1, x, B0, t);
        for (i = 0; i < 3; i++) O.p[i] = mix(A0.p[i], B0.p[i], e2);
        if (k === 2) O.p[1] += Math.sin(Math.PI * e2) * 1.5;
        interpolar(O.q, A0.q, B0.q, e2); O.e = mix(A0.e, B0.e, e2); O.b = mix(A0.b, B0.b, e2); O.l = cruce * 0.55; O.t = 0; O.f = 0.4;
        guardar(N + x, datos, O, x, AZUL);
        if (chips[x]) colocar(chips[x], proyectar(O.p[0], O.p[1] - (vert_ ? 0.94 : 0.8) * O.e, O.p[2]), vert_ && x === 0 ? 0 : cruce);
      } else for (x = 0; x < 3; x++) if (chips[x]) colocar(chips[x], null, 0);
      for (x = 3; x < chips.length; x++) { // rótulos del archivo
        var va = paso(0.2, 0.03, Math.abs(s - 3)); colocar(chips[x], va ? proyectar((x - 5) * 1.42, -0.98, 4.9) : null, va);
      }

      /* dibujo */
      gl.viewport(0, 0, lienzo.width, lienzo.height); gl.clear(gl.DEPTH_BUFFER_BIT);
      gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND);
      gl.useProgram(pFondo); gl.uniform4f(uF.foco, L(ca.b, cb.b, 0), L(ca.b, cb.b, 1), L(ca.b, cb.b, 2), L(ca.b, cb.b, 3)); gl.uniform1f(uF.asp, asp);
      gl.bindVertexArray(vNada); gl.drawArrays(gl.TRIANGLES, 0, 3);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL);
      var puerta = paso(0.62, 0.1, Math.abs(s - 1));
      gl.useProgram(pPapel); gl.uniformMatrix4fv(uP.V, false, V); gl.uniform4fv(uP.P, proy); gl.uniform2f(uP.F, L(ca.f, cb.f, 0), L(ca.f, cb.f, 1)); gl.uniform1f(uP.T, t);
      gl.uniform3fv(uP.ojo, ojo); gl.uniform3f(uP.fondo, 0.0011, 0.0035, 0.0075); gl.uniform2f(uP.puerta, 0, puerta); gl.uniform2f(uP.niebla, L(ca.n, cb.n, 0), L(ca.n, cb.n, 1));
      gl.uniform1i(uP.C, 0); gl.uniform1i(uP.M, 1); gl.uniform4f(uP.fila, 0, 0, 0, 0); gl.uniform1f(uP.luz, mix(mix(1, 0.62, cruce), 0.86, paso(0.5, 0, Math.abs(s - 3))));
      gl.bindVertexArray(vPapel.v); gl.bindBuffer(gl.ARRAY_BUFFER, vPapel.b); gl.bufferSubData(gl.ARRAY_BUFFER, 0, datos); atributos(vPapel, 16, 0);
      dosPases(N);
      if (verClave) {
        gl.uniform1i(uP.C, 2); gl.uniform1i(uP.M, 3); gl.uniform1f(uP.luz, 1); gl.uniform4f(uP.fila, 73.4 / (100 * ALTO), 0.036, cruce, 0); atributos(vPapel, 16, N);
        dosPases(3);
      }

      // luces: polvo, haz de lectura y brillo del logo
      var nl = 0, pon = function (x, y, z, a, b, r, g, az, tipo) { luces.set([x, y, z, a, r, g, az, b, tipo], nl * 9); nl++; };
      for (i = 0; i < polvo.length; i++) { var q = polvo[i], br = 0.35 + 0.3 * Math.sin(t * 0.8 + q[4]); pon(q[0] + Math.sin(t * 0.13 + q[4]) * 0.8, ((q[1] + 8 + t * 0.12) % 16) - 8, q[2], q[3], q[3], 0.35 * br, 0.75 * br, br, 0); }
      if (puerta > 0) { var pu = puerta * (0.94 + 0.06 * Math.sin(t * 9)); pon(0, 0, 0.4, 1.5, 5.2, 0.12 * pu, 0.55 * pu, pu, 1); pon(0, 0, -5, 2.4, 7, 0.03 * pu, 0.16 * pu, 0.3 * pu, 1); }
      var bl = paso(3.55, 4, s);
      if (bl > 0) centros.forEach(function (c, x) { var C = Math.cos(logoGiro), S = Math.sin(logoGiro), r = c[3] * 3.1, w = NODOS[x][3], pu = bl * (0.3 + 0.07 * Math.sin(t * 1.5 + x)); pon(c[0] * C + c[2] * S, c[1], -c[0] * S + c[2] * C, r, r, (w ? 0.45 : 0.07) * pu, (w ? 0.6 : 0.5) * pu, (w ? 0.75 : 0.95) * pu, 0); });
      gl.depthMask(false); gl.useProgram(pLuz); gl.uniformMatrix4fv(uL.V, false, V); gl.uniform4fv(uL.P, proy);
      gl.bindVertexArray(vLuz.v); gl.bindBuffer(gl.ARRAY_BUFFER, vLuz.b); gl.bufferSubData(gl.ARRAY_BUFFER, 0, luces);
      gl.drawElementsInstanced(gl.TRIANGLES, 6, gl.UNSIGNED_SHORT, 0, nl); gl.depthMask(true);
      textos(s);
    }
    var copia = new Float32Array(N * 16);
    function colocar(el, z, o) {
      if (!z || o < 0.02) { if (el._v !== 0) { el.style.visibility = 'hidden'; el._v = 0; } return; }
      if (el._v !== 1) { el.style.visibility = 'visible'; el._v = 1; }
      el.style.opacity = o.toFixed(2); el.style.transform = 'translate(' + z[0].toFixed(1) + 'px,' + z[1].toFixed(1) + 'px) translate(-50%,0)';
    }
    function textos(s) {
      if (quieto) return;
      beats.forEach(function (b, n) {
        var d = s - n, o = 1 - paso(0.12, 0.34, Math.abs(d)); if (b._o === o && b._d === d) return; b._o = o; b._d = d;
        b.style.opacity = o.toFixed(3); b.style.visibility = o > 0.01 ? 'visible' : 'hidden'; b.style.transform = 'translateY(' + (-d * 90).toFixed(1) + 'px)';
      });
      if (pista) pista.style.opacity = clamp(1 - s * 6, 0, 1);
    }

    /* --- tamaño, scroll y bucle --- */
    function medir() {
      var w = lienzo.clientWidth, h = lienzo.clientHeight; if (!w || !h) return; ancho = w; alto = h; vert_ = w / h < 0.9;
      var dpr = Math.min(devicePixelRatio || 1, movil ? 2 : 1.5) * escala; w = Math.round(w * dpr); h = Math.round(h * dpr);
      if (lienzo.width !== w || lienzo.height !== h) { lienzo.width = w; lienzo.height = h; }
    }
    function objetivo() {
      var r = sec.getBoundingClientRect(), rec = r.height - innerHeight; if (quieto || rec < 10) return 0;
      var x = clamp(-r.top / rec, 0, 1) * 4.25, n = Math.min(3, Math.floor(x)); // el último cuarto deja el logo quieto
      return Math.min(4, n + clamp((x - n - (n ? 0.2 : 0.04)) / 0.72, 0, 1));
    }
    var s = objetivo(), t = 20, antes = 0, visto = true, pid = 0, lento = 0, cuenta = 0, listo = false;
    function bucle(ahora) {
      pid = 0; if (!visto || document.hidden || !listo) return;
      var dt = antes ? Math.min(0.05, (ahora - antes) / 1000) : 0.016, real = ahora - antes; antes = ahora; t += dt;
      var o = objetivo(); s += (o - s) * (1 - Math.exp(-dt * 7)); if (Math.abs(o - s) < 0.0005) s = o;
      raton.cx += ((raton.x < 5 ? raton.x / (ancho / alto) - 0.5 : 0) - raton.cx) * dt * 3; raton.cy += ((raton.x < 5 ? 0.5 - raton.y : 0) - raton.cy) * dt * 3;
      fotograma(s, t, dt); raton.vx *= 0.8; raton.vy *= 0.8;
      // si el equipo no llega a unos 45 fps, se baja la resolución
      if (real < 200) { lento += real; if (++cuenta === 40) { if (lento / 40 > 22 && escala > 0.5) { escala *= 0.82; medir(); } lento = cuenta = 0; } }
      pid = requestAnimationFrame(bucle);
    }
    function arranca() { if (!pid && listo && !quieto) { antes = 0; pid = requestAnimationFrame(bucle); } }
    new ResizeObserver(function () { medir(); if (quieto && listo) fotograma(0, 20, 0); }).observe(lienzo);
    new IntersectionObserver(function (e) { visto = e[0].isIntersecting; if (visto) arranca(); }).observe(sec);
    document.addEventListener('visibilitychange', arranca);
    if (matchMedia('(hover: hover)').matches) addEventListener('pointermove', function (e) {
      var x = e.clientX / alto, y = e.clientY / alto; if (raton.x < 5) { raton.vx = clamp(raton.vx + x - raton.x, -0.2, 0.2); raton.vy = clamp(raton.vy + y - raton.y, -0.2, 0.2); } raton.x = x; raton.y = y;
    }, { passive: true });
    lienzo.addEventListener('webglcontextlost', function (e) { e.preventDefault(); listo = false; sec.setAttribute('data-3d', 'no'); });

    var cola = DOCS.map(function (d, x) { return function () { tBase.sube(x, d); }; }).concat(CLAVE.map(function (d, x) { return function () { tClave.sube(x, d); }; }), [
      function () { tBase.mips(); tClave.mips(); }, function () { uP = uniformes(pPapel); uL = uniformes(pLuz); uF = uniformes(pFondo); }]);
    function siguiente() {
      if (cola.length) { cola.shift()(); setTimeout(siguiente, 0); return; }
      listo = true; medir(); fotograma(s, t, 0); sec.setAttribute('data-3d', 'si'); arranca();
    }
    // la hoja de Google Fonts llega con la plantilla: se espera a Inter Tight un máximo de 2,5 s
    var intentos = 0;
    (function espera() {
      if (!document.fonts || ++intentos > 17) return siguiente();
      Promise.all([400, 600, 700].map(function (w) { return document.fonts.load(w + ' 20px "Inter Tight"'); })).then(function (x) {
        if (x.every(function (y) { return y.length; })) siguiente(); else setTimeout(espera, 150);
      }, siguiente);
    })();
    // para capturas y pruebas: fija la escena y el reloj
    window.SuxtrPortada.fijar = function (s_, t_) { visto = false; medir(); fotograma(s_, t_, 0); gl.finish(); };
  }
  window.SuxtrPortada = { iniciar: function (sec) { if (sec && !sec._portada) { sec._portada = true; Portada(sec); } } };
})();
