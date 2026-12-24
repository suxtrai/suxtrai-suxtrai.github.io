var __defProp = Object.defineProperty;
var __name = (target, value) => __defProp(target, "name", { value, configurable: true });

// worker.js
var REPO = "suxtrai/suxtrai-suxtrai.github.io";
var RAW = `https://raw.githubusercontent.com/${REPO}/main/_panel/`;
var ORG = "suxtrai";
var SCOPE = "public_repo read:org";
var COOKIE = "panel_sesion";
var DURACION = 30 * 24 * 3600;
var SVELTIA = "https://unpkg.com/@sveltia/cms@5.6.3/dist/sveltia-cms.js";
var worker_default = {
  async fetch(request, env) {
    const url = new URL(request.url);
    const ruta = url.pathname;
    try {
      if (ruta === "/login") return login(url, env);
      if (ruta === "/callback") return callback(request, url, env);
      if (ruta === "/logout") return salir(url);
      const sesion = await leerSesion(request, env);
      if (ruta === "/auth") return sesion ? entregarToken(sesion, url) : redirigir(`/login?next=${encodeURIComponent("/auth")}`);
      if (!sesion) return paginaEntrar(url);
      if (ruta === "/" || ruta === "/index.html") return panel(sesion, env);
      if (ruta === "/editor") return redirigir("/editor/");
      if (ruta === "/editor/") return editor();
      if (ruta === "/editor/config.yml") return deRepo(env.RAW_BASE || RAW, "config.yml", "text/yaml; charset=utf-8");
      return new Response("No encontrado", { status: 404 });
    } catch (e) {
      return new Response("Error en el panel: " + e.message, { status: 500 });
    }
  }
};
async function login(url, env) {
  const next = seguro(url.searchParams.get("next"));
  const estado = crypto.randomUUID();
  const gh2 = new URL("https://github.com/login/oauth/authorize");
  gh2.searchParams.set("client_id", env.GITHUB_CLIENT_ID);
  gh2.searchParams.set("redirect_uri", `${url.origin}/callback`);
  gh2.searchParams.set("scope", SCOPE);
  gh2.searchParams.set("state", estado);
  gh2.searchParams.set("allow_signup", "false");
  const r = redirigir(gh2.toString());
  r.headers.append("Set-Cookie", `panel_estado=${estado}|${encodeURIComponent(next)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=600`);
  return r;
}
__name(login, "login");
async function callback(request, url, env) {
  const [estado, next] = (galleta(request, "panel_estado") || "").split("|");
  if (!estado || estado !== url.searchParams.get("state")) return mensaje("La sesi\xF3n de entrada ha caducado. Vuelve a intentarlo.", 400);
  const resp = await fetch("https://github.com/login/oauth/access_token", {
    method: "POST",
    headers: { Accept: "application/json", "Content-Type": "application/json" },
    body: JSON.stringify({ client_id: env.GITHUB_CLIENT_ID, client_secret: env.GITHUB_CLIENT_SECRET, code: url.searchParams.get("code") })
  });
  const datos = await resp.json();
  if (!datos.access_token) return mensaje("GitHub no ha dado acceso: " + (datos.error_description || datos.error || "error desconocido"), 400);
  const token = datos.access_token;
  const usuario = await gh("https://api.github.com/user", token);
  if (!usuario.login) return mensaje("No se ha podido leer tu usuario de GitHub.", 400);
  if (!await permitido(usuario.login, token, env)) {
    return mensaje(`Tu usuario de GitHub (${usuario.login}) no est\xE1 en el equipo de SuxtrAI. Pide que te a\xF1adan a la organizaci\xF3n \xAB${ORG}\xBB.`, 403);
  }
  const valor = await cifrar({ login: usuario.login, token, exp: Math.floor(Date.now() / 1e3) + DURACION }, env);
  const r = redirigir(seguro(decodeURIComponent(next || "/")));
  r.headers.append("Set-Cookie", `${COOKIE}=${valor}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${DURACION}`);
  r.headers.append("Set-Cookie", "panel_estado=; Path=/; Max-Age=0");
  return r;
}
__name(callback, "callback");
async function permitido(login2, token, env) {
  const lista = (env.PERMITIDOS || "").split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
  if (lista.includes(login2.toLowerCase())) return true;
  const m = await gh(`https://api.github.com/user/memberships/orgs/${ORG}`, token);
  return m.state === "active";
}
__name(permitido, "permitido");
function salir(url) {
  const r = mensaje('Has salido del panel. <a href="/">Volver a entrar</a>', 200);
  r.headers.append("Set-Cookie", `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`);
  return r;
}
__name(salir, "salir");
function entregarToken(sesion, url) {
  const contenido = JSON.stringify({ provider: "github", token: sesion.token });
  const html = `<!DOCTYPE html><meta charset="utf-8"><title>Entrando\u2026</title><p>Entrando en el editor\u2026</p><script>
(() => {
  const msg = ${JSON.stringify("authorization:github:success:" + contenido)};
  window.addEventListener("message", (e) => {
    if (e.origin === ${JSON.stringify(url.origin)} && e.data === "authorizing:github") window.opener.postMessage(msg, e.origin);
  });
  if (window.opener) window.opener.postMessage("authorizing:github", ${JSON.stringify(url.origin)});
})();
<\/script>`;
  return html_(html);
}
__name(entregarToken, "entregarToken");
async function panel(sesion, env) {
  const r = await fetch((env.RAW_BASE || RAW) + "index.html", { cf: { cacheTtl: 60 } });
  if (!r.ok) return mensaje("No se ha podido cargar el panel desde GitHub.", 502);
  let html = await r.text();
  const usuario = `<p class="sesion">Has entrado como <b>${esc(sesion.login)}</b> \xB7 <a href="/logout">Salir</a></p>`;
  const stats = env.UMAMI_SHARE ? `<p><a href="${esc(env.UMAMI_SHARE)}" rel="noopener" target="_blank">Abrir las estad\xEDsticas en otra pesta\xF1a</a></p><iframe src="${esc(env.UMAMI_SHARE)}" title="Estad\xEDsticas de Umami" loading="lazy" style="width:100%;height:1400px;border:1px solid #d6d6d6;background:#fff"></iframe>` : `<div class="callout cuidado"><p class="t">Falta el enlace de Umami</p><p>Hay que guardarlo en el Worker como secreto UMAMI_SHARE (ver panel-worker/README.md).</p></div>`;
  html = html.replace("<!--USUARIO-->", usuario).replace("<!--ESTADISTICAS-->", stats);
  return html_(html);
}
__name(panel, "panel");
function editor() {
  return html_(`<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Editor del blog | SuxtrAI</title>
<link rel="icon" type="image/svg+xml" href="https://suxtrai.es/assets/favicon.svg?v=2">
<link href="config.yml" type="application/yaml" rel="cms-config-url">
</head><body><script src="${SVELTIA}"><\/script></body></html>`);
}
__name(editor, "editor");
async function deRepo(base, nombre, tipo) {
  const r = await fetch(base + nombre, { cf: { cacheTtl: 60 } });
  if (!r.ok) return new Response("No encontrado", { status: 404 });
  return new Response(await r.text(), { headers: { "Content-Type": tipo, "Cache-Control": "no-store" } });
}
__name(deRepo, "deRepo");
function paginaEntrar(url) {
  const next = url.pathname + url.search;
  return html_(`<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Panel del blog | SuxtrAI</title>
<link rel="icon" type="image/svg+xml" href="https://suxtrai.es/assets/favicon.svg?v=2">
<style>body{font-family:system-ui,sans-serif;background:#f4f2ee;color:#14171a;display:grid;place-items:center;min-height:100vh;margin:0}
main{background:#fff;padding:40px;border-radius:14px;max-width:380px;text-align:center;box-shadow:0 2px 20px #0001}
h1{font-size:22px;margin:0 0 8px}p{color:#555;line-height:1.5}
a.btn{display:inline-flex;gap:10px;align-items:center;background:#14171a;color:#fff;text-decoration:none;padding:12px 20px;border-radius:999px;font-weight:600;margin-top:12px}</style></head>
<body><main><img src="https://suxtrai.es/assets/favicon.svg?v=2" alt="" width="48" height="48"><h1>Panel del blog</h1>
<p>Zona privada de SuxtrAI: calendario de art\xEDculos, editor y estad\xEDsticas.</p>
<a class="btn" href="/login?next=${encodeURIComponent(next)}"><svg width="20" height="20" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>Entrar con GitHub</a>
<p style="font-size:13px;margin-top:20px">Solo para el equipo de SuxtrAI.</p></main></body></html>`, 401);
}
__name(paginaEntrar, "paginaEntrar");
function mensaje(texto, status) {
  return html_(`<!DOCTYPE html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Panel del blog</title>
<body style="font-family:system-ui,sans-serif;max-width:520px;margin:15vh auto;padding:0 20px;line-height:1.5"><p>${texto}</p></body>`, status);
}
__name(mensaje, "mensaje");
function html_(cuerpo, status = 200) {
  return new Response(cuerpo, { status, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "same-origin", "X-Frame-Options": "DENY" } });
}
__name(html_, "html_");
function redirigir(destino) {
  return new Response(null, { status: 302, headers: { Location: destino, "Cache-Control": "no-store" } });
}
__name(redirigir, "redirigir");
function seguro(ruta) {
  return ruta && ruta.startsWith("/") && !ruta.startsWith("//") ? ruta : "/";
}
__name(seguro, "seguro");
function galleta(request, nombre) {
  const c = request.headers.get("Cookie") || "";
  const m = c.split(/;\s*/).find((p) => p.startsWith(nombre + "="));
  return m ? m.slice(nombre.length + 1) : null;
}
__name(galleta, "galleta");
function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}
__name(esc, "esc");
async function gh(u, token) {
  const r = await fetch(u, { headers: { Authorization: `Bearer ${token}`, Accept: "application/vnd.github+json", "User-Agent": "suxtrai-panel" } });
  return r.ok ? r.json() : {};
}
__name(gh, "gh");
async function clave(env) {
  const bruto = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(env.SESSION_SECRET));
  return crypto.subtle.importKey("raw", bruto, "AES-GCM", false, ["encrypt", "decrypt"]);
}
__name(clave, "clave");
var b64 = /* @__PURE__ */ __name((buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""), "b64");
var deb64 = /* @__PURE__ */ __name((s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0)), "deb64");
async function cifrar(obj, env) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const datos = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await clave(env), new TextEncoder().encode(JSON.stringify(obj)));
  return b64(iv) + "." + b64(datos);
}
__name(cifrar, "cifrar");
async function leerSesion(request, env) {
  const v = galleta(request, COOKIE);
  if (!v || !env.SESSION_SECRET) return null;
  try {
    const [iv, datos] = v.split(".");
    const claro = await crypto.subtle.decrypt({ name: "AES-GCM", iv: deb64(iv) }, await clave(env), deb64(datos));
    const s = JSON.parse(new TextDecoder().decode(claro));
    return s.exp > Date.now() / 1e3 ? s : null;
  } catch {
    return null;
  }
}
__name(leerSesion, "leerSesion");

// ../../../home/user/wr/node_modules/wrangler/templates/middleware/middleware-ensure-req-body-drained.ts
var drainBody = /* @__PURE__ */ __name(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } finally {
    try {
      if (request.body !== null && !request.bodyUsed) {
        const reader = request.body.getReader();
        while (!(await reader.read()).done) {
        }
      }
    } catch (e) {
      console.error("Failed to drain the unused request body.", e);
    }
  }
}, "drainBody");
var middleware_ensure_req_body_drained_default = drainBody;

// ../../../home/user/wr/node_modules/wrangler/templates/middleware/middleware-miniflare3-json-error.ts
function reduceError(e) {
  return {
    name: e?.name,
    message: e?.message ?? String(e),
    stack: e?.stack,
    cause: e?.cause === void 0 ? void 0 : reduceError(e.cause)
  };
}
__name(reduceError, "reduceError");
var jsonError = /* @__PURE__ */ __name(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } catch (e) {
    const error = reduceError(e);
    const body = JSON.stringify(error);
    const headers = {
      "Content-Type": "application/json",
      "MF-Experimental-Error-Stack": "true"
    };
    const encoded = encodeURIComponent(body);
    if (encoded.length <= 8192) {
      headers["MF-Experimental-Error-Stack-Payload"] = encoded;
    }
    return new Response(body, { status: 500, headers });
  }
}, "jsonError");
var middleware_miniflare3_json_error_default = jsonError;

// .wrangler/tmp/bundle-jq80e3/middleware-insertion-facade.js
var __INTERNAL_WRANGLER_MIDDLEWARE__ = [
  middleware_ensure_req_body_drained_default,
  middleware_miniflare3_json_error_default
];
var middleware_insertion_facade_default = worker_default;

// ../../../home/user/wr/node_modules/wrangler/templates/middleware/common.ts
var __facade_middleware__ = [];
function __facade_register__(...args) {
  __facade_middleware__.push(...args.flat());
}
__name(__facade_register__, "__facade_register__");
function __facade_invokeChain__(request, env, ctx, dispatch, middlewareChain) {
  const [head, ...tail] = middlewareChain;
  const middlewareCtx = {
    dispatch,
    next(newRequest, newEnv) {
      return __facade_invokeChain__(newRequest, newEnv, ctx, dispatch, tail);
    }
  };
  return head(request, env, ctx, middlewareCtx);
}
__name(__facade_invokeChain__, "__facade_invokeChain__");
function __facade_invoke__(request, env, ctx, dispatch, finalMiddleware) {
  return __facade_invokeChain__(request, env, ctx, dispatch, [
    ...__facade_middleware__,
    finalMiddleware
  ]);
}
__name(__facade_invoke__, "__facade_invoke__");

// .wrangler/tmp/bundle-jq80e3/middleware-loader.entry.ts
var __Facade_ScheduledController__ = class ___Facade_ScheduledController__ {
  constructor(scheduledTime, cron, noRetry) {
    this.scheduledTime = scheduledTime;
    this.cron = cron;
    this.#noRetry = noRetry;
  }
  scheduledTime;
  cron;
  static {
    __name(this, "__Facade_ScheduledController__");
  }
  #noRetry;
  noRetry() {
    if (!(this instanceof ___Facade_ScheduledController__)) {
      throw new TypeError("Illegal invocation");
    }
    this.#noRetry();
  }
};
function wrapExportedHandler(worker) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__ === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__.length === 0) {
    return worker;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__) {
    __facade_register__(middleware);
  }
  const fetchDispatcher = /* @__PURE__ */ __name(function(request, env, ctx) {
    if (worker.fetch === void 0) {
      throw new Error("Handler does not export a fetch() function.");
    }
    return worker.fetch(request, env, ctx);
  }, "fetchDispatcher");
  return {
    ...worker,
    fetch(request, env, ctx) {
      const dispatcher = /* @__PURE__ */ __name(function(type, init) {
        if (type === "scheduled" && worker.scheduled !== void 0) {
          const controller = new __Facade_ScheduledController__(
            Date.now(),
            init.cron ?? "",
            () => {
            }
          );
          return worker.scheduled(controller, env, ctx);
        }
      }, "dispatcher");
      return __facade_invoke__(request, env, ctx, dispatcher, fetchDispatcher);
    }
  };
}
__name(wrapExportedHandler, "wrapExportedHandler");
function wrapWorkerEntrypoint(klass) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__ === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__.length === 0) {
    return klass;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__) {
    __facade_register__(middleware);
  }
  return class extends klass {
    #fetchDispatcher = /* @__PURE__ */ __name((request, env, ctx) => {
      this.env = env;
      this.ctx = ctx;
      if (super.fetch === void 0) {
        throw new Error("Entrypoint class does not define a fetch() function.");
      }
      return super.fetch(request);
    }, "#fetchDispatcher");
    #dispatcher = /* @__PURE__ */ __name((type, init) => {
      if (type === "scheduled" && super.scheduled !== void 0) {
        const controller = new __Facade_ScheduledController__(
          Date.now(),
          init.cron ?? "",
          () => {
          }
        );
        return super.scheduled(controller);
      }
    }, "#dispatcher");
    fetch(request) {
      return __facade_invoke__(
        request,
        this.env,
        this.ctx,
        this.#dispatcher,
        this.#fetchDispatcher
      );
    }
  };
}
__name(wrapWorkerEntrypoint, "wrapWorkerEntrypoint");
var WRAPPED_ENTRY;
if (typeof middleware_insertion_facade_default === "object") {
  WRAPPED_ENTRY = wrapExportedHandler(middleware_insertion_facade_default);
} else if (typeof middleware_insertion_facade_default === "function") {
  WRAPPED_ENTRY = wrapWorkerEntrypoint(middleware_insertion_facade_default);
}
var middleware_loader_entry_default = WRAPPED_ENTRY;
export {
  __INTERNAL_WRANGLER_MIDDLEWARE__,
  middleware_loader_entry_default as default
};
//# sourceMappingURL=worker.js.map
