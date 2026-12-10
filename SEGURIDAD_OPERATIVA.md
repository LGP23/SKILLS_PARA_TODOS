# Seguridad operativa — trabajar en paralelo sin grietas

> El plan de operación para que varias sesiones de agente y varias personas
> trabajen de forma independiente sobre la misma infraestructura sin filtrar
> nada. Escrito el 2026-12-10 tras el incidente real: un hook de pre-commit
> bloqueó un secreto de Firebase de un cliente que iba a entrar al repo
> público arrastrado por un `git add -A`. [EN] Operational security playbook
> for parallel agent/human work on the shared infrastructure.

## 1. Las tres zonas — cada dato vive donde debe

| Zona | Dónde vive | Qué vive ahí | Regla |
|---|---|---|---|
| **PÚBLICA** | Repo `SKILLS_PARA_TODOS` + la web | Fichas, pipelines, auditorías redactadas y sin secretos, código propio | Sale solo vía PR revisado (rama → CI → fusión) |
| **INTERNA** | `Documents\INTERNO\` (en la carpeta de usuario de cada máquina; fuera de todo árbol git) | Espacios piloto, auditorías con datos reales de clientes, credenciales de trabajo, borradores con datos | **Nunca dentro de un árbol git. Nunca en el repo.** |
| **CLIENTE** | Equipos y repos de cada cliente | Sus credenciales, sus datos, sus despliegues | Solo al cliente, con su consentimiento |

**Regla de oro:** si un fichero contiene un secreto real de cliente, no puede
estar físicamente dentro de ninguna carpeta git — ni siquiera ignorado por
`.gitignore`. La separación es geográfica, no disciplinaria.

## 2. Las 10 reglas de sesión (agentes y humanos)

1. **Trabaja solo en tus rutas asignadas.** Una sesión no toca los ficheros de otra.
2. **Nunca `git add -A` ni `git add .`** — añade siempre rutas explícitas de tu trabajo.
3. **Los datos de cliente se crean en la zona INTERNA**, nunca dentro de un árbol git.
4. **Versiona en el mismo turno** lo que produces (regla 8 del arsenal) — nada queda sin commit.
5. Antes de commitear: `git status` y la pregunta "¿todo esto es mío?".
6. Los secretos que una auditoría documenta se **redactan por defecto** (`SECRE_****`); el valor completo solo en la zona interna.
7. Un secreto de cliente detectado = **tarea de rotación para el cliente el mismo día** + registro en el log de incidentes.
8. **Nadie hace push directo a `main`**: rama → PR → CI en verde → fusión.
9. Antes de aceptar trabajo ajeno sin commitear: validar que el validador y el escáner pasan.
10. Duda de seguridad = parar y preguntar. Cinco minutos de pregunta valen más que una fuga.

## 3. Ciclo de vida de un secreto

| Fase | Qué hacer | Dónde queda |
|---|---|---|
| **Aparición** | Se detecta en una auditoría/integración | La auditoría lo documenta REDACTADO (`SECRE_****` + qué es) |
| **Valor completo** | Solo si es imprescindible para el trabajo | Zona INTERNA (fuera de git) |
| **Rotación** | Tarea inmediata para el dueño del secreto (cliente) | Log de incidentes de la asociación |
| **Registro** | Fechas, alcance, quién lo gestionó | Log de incidentes |
| **Verificación** | Confirmar que el rotado invalida el antiguo | En la siguiente revisión mensual |

## 4. Capas técnicas — qué atrapa cada una

| Capa | Atrapa | Estado |
|---|---|---|
| **Hook pre-commit** (`.githooks/`) + escáner con rutas prohibidas | Secretos con valor, rutas personales, carpetas prohibidas (`pilotos/`, zona interna) | Activo — probado en real |
| **CI: escáner propio + gitleaks** | Lo que pase el hook desde otro equipo | Activo en cada push/PR |
| **Auditoría histórica semanal** | Lo que se coló en el pasado | Lunes (CI) |
| **Push Protection + Secret Scanning de GitHub** | Tokens conocidos (GH, AWS, Stripe…) | ⚠️ Verificar activado en Settings → Code security |
| **Branch protection** | Push directo, force-push, borrado de `main` | Activo |
| **2FA con passkey (clave única)** | Robo de contraseña de la cuenta | Activo |
| **Deploy con reintento** | Fallos intermitentes de Pages | Activo |

## 5. Sesiones paralelas — protocolo de convivencia

- Cada sesión crea **su rama con prefijo de ámbito** (`fichas/…`, `web/…`, `docs/…`, `pilotos/…` — esta última solo para referencias sin datos).
- Una sesión **no commitea el trabajo sin commitear de otra**: lo deja donde está y
  lo avisa (o lo publica si es seguro, verificando validador + escáner primero).
- El trabajo huérfano se detecta con `git status --short` al empezar cada sesión.
- Las carpetas de pilotos/espacios internos se crean **directamente en la zona
  interna**, no en el árbol del repo.

## 6. Protocolo de fuga

Si pese a todo se publica algo sensible (ya escrito en GOBERNANZA.md):
1. **Rotar** la credencial inmediatamente — borrar el fichero no basta.
2. Quitar el dato del árbol.
3. Evaluar reescritura del histórico (`git filter-repo` + force-push coordinado).
4. Registrar el incidente: fecha, alcance, origen, acciones.

## 7. Revisión mensual de 10 minutos (drill)

- [ ] CI de seguridad de los lunes en verde (gitleaks + escáner histórico)
- [ ] Colaboradores con acceso: solo los que deben
- [ ] Push Protection y Secret Scanning: activados en Settings
- [ ] La zona interna sigue fuera de todo árbol git
- [ ] `git ls-files` sin ficheros con nombres de secreto/credencial
- [ ] Claves de APIs propias: rotadas si tienen más de 90 días
- [ ] Los espacios piloto abiertos: ¿alguno ya se puede archivar?

## 8. Lo que este plan no cubre (honestidad)

- Compromiso total del equipo (malware en el PC): la mitigación es passkey, backups y el hook local — no es infalible.
- Colaborador legítimo pero malicioso: mitigado por revisión de PR, mínimo privilegio y auditoría — riesgo residual asumido.
- Cambios unilaterales de terceros (p. ej. Oracle recortó su capa gratuita en 2026): vigilancia y plan B, no garantía.
- Errores de configuración de servicios externos: la revisión mensual es la red.
