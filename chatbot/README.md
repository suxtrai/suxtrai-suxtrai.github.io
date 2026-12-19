# Chatbot de suxtrai.es

El chat de la portada responde con IA a través de un Cloudflare Worker gratuito.
La web (GitHub Pages) es estática y no puede guardar claves, así que el Worker hace de intermediario:
recibe la conversación, añade el conocimiento de SuxtrAI y llama al modelo.

```
navegador ──► Worker suxtrai-chat (Cloudflare, gratis) ──► Workers AI: gemma-4-26b (gratis)
                                                       └─► Groq: gpt-oss-120b (opcional, gratis)
si todo falla ──► la web usa las respuestas fijas (KB en index.html)
```

## Coste: 0 €

| Pieza | Límite gratuito | Uso del chatbot |
|---|---|---|
| Cloudflare Workers | 100.000 peticiones/día | 1 por mensaje |
| Workers AI | 10.000 neuronas/día | ~18-25 por mensaje → unos 400-500 mensajes/día |
| Groq (respaldo opcional) | ~100 peticiones/día en gpt-oss-120b | solo si Workers AI falla |

Si se acaba el cupo diario, el Worker responde 503 y la web vuelve a las respuestas fijas: nunca se cobra nada
(el plan gratuito de Cloudflare no tiene tarjeta).

## Desplegarlo (una vez, ~10 min)

1. Crea una cuenta gratis en https://dash.cloudflare.com/sign-up con contact@suxtrai.es.
2. En tu ordenador, con Node.js instalado:
   ```
   cd chatbot
   npx wrangler login      # abre el navegador para autorizar
   npx wrangler deploy
   ```
   Al terminar muestra la URL, del estilo `https://suxtrai-chat.<subdominio>.workers.dev`.
   Desplegado el 19/12/2026 en `https://suxtrai-chat.suxtrai-es.workers.dev` (cuenta de Cloudflare de contact@suxtrai.es).
   Si falla por el bloque `[[ratelimits]]`, bórralo de `wrangler.toml` y repite.
3. Pon esa URL en `index.html`, en `const CHAT_API = "";`, y publica.

### Respaldo con Groq (opcional)
1. Crea una clave en https://console.groq.com/keys
2. `npx wrangler secret put GROQ_API_KEY` y pégala.
3. Añade Groq a la lista de proveedores de `scripts/build.py` (página de privacidad) y regenera.

## Cambiar lo que sabe el bot
Edita `CONOCIMIENTO` e `INSTRUCCIONES` en `worker.js` y vuelve a hacer `npx wrangler deploy`.
Para cambiar de modelo, edita `MODELO` en `wrangler.toml` (lista en https://developers.cloudflare.com/workers-ai/models/).

## Seguridad
- Solo acepta peticiones desde suxtrai.es (y localhost:8000 para pruebas).
- 10 mensajes por minuto por IP, 800 caracteres por mensaje, últimos 10 mensajes de historial.
- El navegador no puede cambiar las instrucciones: los mensajes "system" que lleguen se descartan.
- Las conversaciones no se guardan.
