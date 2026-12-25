# Panel privado del blog

`suxtrai.es/panel` redirige a este Worker: `https://suxtrai-panel.suxtrai-es.workers.dev`.
Solo entran los miembros de la organización **suxtrai** de GitHub (o los usuarios de `PERMITIDOS`).

```
socio ──► Worker suxtrai-panel ──► «Entrar con GitHub» (OAuth) ──► ¿miembro de suxtrai? ──► sesión 30 días
              ├─ /            calendario + estadísticas (contenido generado por build.py en _panel/)
              ├─ /editor/     Sveltia CMS; «Iniciar sesión con GitHub» usa la misma sesión (/auth)
              └─ /logout      salir
```

- `_panel/` lo genera `scripts/build.py`. GitHub Pages no publica carpetas que empiezan por `_`,
  así que el panel solo se ve a través del Worker. El repo es público: el código y los artículos
  programados se pueden leer en GitHub; lo que queda detrás del login es el panel y las estadísticas.
- El enlace de Umami no está en el repo: es el secreto `UMAMI_SHARE` del Worker.
- Coste: 0 € (plan gratuito de Workers, 100.000 peticiones/día).

## Montarlo (una vez)

1. **Aplicación OAuth en GitHub** (la crea un propietario de la organización):
   GitHub › organización suxtrai › Settings › Developer settings › OAuth Apps › New OAuth App.
   - Application name: `Panel SuxtrAI`
   - Homepage URL: `https://suxtrai-panel.suxtrai-es.workers.dev`
   - Authorization callback URL: `https://suxtrai-panel.suxtrai-es.workers.dev/callback`
   Copia el **Client ID** en `wrangler.toml` (`GITHUB_CLIENT_ID`) y genera un **Client secret**.
2. **Desplegar** (con un token de Cloudflare «Edit Cloudflare Workers» en `CLOUDFLARE_API_TOKEN`):
   ```
   cd panel-worker
   npx wrangler deploy
   npx wrangler secret put GITHUB_CLIENT_SECRET   # el Client secret del paso 1
   npx wrangler secret put SESSION_SECRET         # cualquier texto largo y aleatorio
   npx wrangler secret put UMAMI_SHARE            # enlace para compartir de Umami
   ```
   Los secretos también se pueden poner en Cloudflare › Workers › suxtrai-panel › Settings › Variables and Secrets.
3. Los socios necesitan una cuenta de GitHub y estar en la organización suxtrai
   (si alguien no puede estar, añade su usuario a `PERMITIDOS`).

Cambiar `SESSION_SECRET` cierra la sesión de todos.
