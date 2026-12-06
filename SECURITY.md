# Política de seguridad / Security Policy

## Qué es este repo y por qué importa

`SKILLS_PARA_TODOS` es el catálogo central de skills de la asociación. Su
contenido se **instala y se ejecuta** en las máquinas de clientes y compañeros
mediante `npx skills add LGP23/SKILLS_PARA_TODOS`. Por eso el repo es superficie
de ataque de tipo *supply chain*: quién controle lo que se publica aquí,
controla instrucciones que los agentes de IA ejecutan. [EN] Central skills
catalog; its content is installed and executed on client machines via
`npx skills add`. Treat the repo as a supply-chain attack surface.

## Qué protegemos

1. **Sin información sensible:** credenciales, tokens, datos de clientes,
   capturas de entornos reales o rutas personales. Definición única en
   `tests/patrones_sensibles.json`, aplicada por hook local, CI y escáner web.
2. **Sin contenido envenenado:** ninguna PR externa se fusiona sin revisión
   humana; todo repo de terceros pasa por la skill `auditoria-repo-github`.
3. **Integridad del pipeline:** `main` protegida, push directo y force-push
   prohibidos, 2FA obligatoria en cuentas con acceso de escritura.

## Cómo reportar una vulnerabilidad

Escribe a **suscripciones@galiciabot.org** con:

- Descripción del problema y cómo reproducirlo.
- Enlace al commit, skill o pipeline afectado.

Responderemos en un máximo de **7 días**. Si el hallazgo implica una credencial
expuesta, la rotamos de inmediato antes de cualquier cambio público.
Por favor, no abras una issue pública con detalles de una vulnerabilidad.
[EN] Report vulnerabilities to suscripciones@galiciabot.org (details above);
we respond within 7 days. Please do not open public issues for vulnerabilities.

## Protocolo de fuga interna

Si se publica algo sensible por error: rotar la credencial → quitar el dato →
evaluar reescritura del histórico → registrar el incidente. Detalle en
[GOBERNANZA.md](GOBERNANZA.md), sección "Seguridad del repo".
