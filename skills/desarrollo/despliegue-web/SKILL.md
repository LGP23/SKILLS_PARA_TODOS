---
name: despliegue-web
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Despliega y opera webs de clientes pymes — estático (Cloudflare Pages) o Node
       (Vercel/wrangler) — con dominio, DNS y SSL, verificación post-despliegue y
       rollback seguro. Usar cuando el usuario quiera publicar, actualizar o poner
       en producción una web, conectar un dominio o arreglar un despliegue roto.
       Disparadores: desplegar web, publicar web, conectar dominio, DNS y SSL,
       despliegue roto, rollback.
  [EN] Deploys and operates SME client websites (static or Node): domain, DNS, SSL,
       post-deploy verification and safe rollback. Triggers: deploy website, domain.
---

# Despliegue Web para clientes

Publicar y mantener la web de una pyme sin sustos: detecta el tipo de proyecto, valida antes de subir, despliega, verifica en vivo y sabe deshacer.

## Cuándo usar

- "Publica la web", "pon esto en producción", "actualiza la web del cliente"
- "Conecta el dominio", "el HTTPS no funciona", "el deploy está roto"

## Flujo

1. **Detectar el tipo de proyecto**: HTML estático / Vite → Cloudflare Pages; Next.js/SSR → Vercel o Cloudflare Workers (`wrangler.toml` presente → wrangler); bot/servicio → servidor propio.
2. **Pre-flight local**: build limpio, enlaces internos sin 404, imágenes optimizadas, `meta`/OG tags, sin secrets en el código (buscar `api_key`, `token`, `password`).
3. **Deploy**:
   - Cloudflare Pages: `npx wrangler pages deploy dist --project-name <proyecto>`
   - Vercel: `npx vercel --prod`
   - Git-conectado: push a `main` dispara el deploy automático.
4. **Dominio y SSL**: registrar o apuntar DNS (CNAME/A), esperar propagación, verificar certificado HTTPS y redirección www → dominio.
5. **Verificación post-deploy**: usar la skill `browser-qa` (ECC) con el navegador — consola sin errores, formularios, móvil y veredicto SHIP / DO-NOT-SHIP.
6. **Rollback si algo falla**: Cloudflare Pages conserva despliegues previos — `wrangler pages deployment list` + rollback; en git, `git revert` + push.

## Reglas

- Nunca desplegar a producción sin confirmación explícita del usuario.
- Nunca tocar DNS de un dominio en producción sin confirmación doble (es lo más difícil de deshacer).
- Los secrets van en variables de entorno del panel (Cloudflare/Vercel), jamás en el repo.
- Tras cada deploy: verificación en vivo obligatoria antes de avisar al cliente.
- Dejar siempre el despliegue anterior accesible (rollback en minutos, no en horas).