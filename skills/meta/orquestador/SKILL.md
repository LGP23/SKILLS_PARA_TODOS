---
name: orquestador
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Puerta de entrada del repositorio: lee la intención del usuario, consulta
       registry.json y elige el pipeline (cadena de skills) que corresponde. Usar
       cuando el usuario pida un proceso completo de principio a fin ("quiero una web
       para mi negocio", "clona esta app"), pregunte qué skills usar para una tarea
       grande, o mencione pipeline/orquestación. Cuándo NO usarla: tareas de una sola
       skill — se activa directamente esa skill sin pasar por el router.
       Disparadores: pipeline, orquestar skills, cadena de trabajo, proceso completo,
       principio a fin, ¿qué skills uso para esto?.
  [EN] Entry-point router: reads user intent, checks registry.json and picks the right
       skill pipeline. Triggers: pipeline, orchestrate, end-to-end process. Not for single-skill tasks.
---

# Orquestador — la puerta de entrada del repositorio

[ES] Este repositorio no guarda skills sueltas: guarda **rutas completas**. Tu trabajo
es traducir una petición de negocio en la ruta correcta, no decidir tú mismo paso a paso.

## Cómo funciona (3 pasos, en este orden)

1. **Clasifica la intención.** ¿Qué quiere el usuario en términos de resultado final?
2. **Consulta sus pipelines** (`pipelines/*.json`, dentro de esta misma carpeta):
   cada uno tiene `disparadores` y una cadena de eslabones con entradas y salidas.
3. **Activa el primer eslabón no completado** del pipeline elegido. Nunca salte
   pasos ni repita pasos ya hechos: los eslabones ya completados dejan su salida
   escrita en el proyecto.

## Pipelines disponibles

| Pipeline | Se activa con | Eslabones |
|---|---|---|
| `negocio-pyme` | atender a un cliente pyme de principio a fin | propuesta → dependencias → despliegue → auditoría → informe cliente → (visión) |
| `clonado-app` | clonar o reconstruir una app existente | recon → architect → design → build → backend → test → diff → entrepreneur → brand → launch → deploy |
| `marketing-universo` | el marketing de una pyme de principio a fin | diagnóstico → marca → psicología → plan → contenido → campaña → voz → legal → medición |

## Tabla de decisión rápida

| El usuario dice… | Pipeline | Primer paso |
|---|---|---|
| "Necesito una web/automatización para mi negocio" | negocio-pyme | propuesta-pyme |
| "Quiero marketing para mi negocio" / "arrancar el marketing" | marketing-universo | diagnostico-marketing |
| "Audita esto antes de entregárselo al cliente" | negocio-pyme (paso 4-5) | security-audit |
| "Quiero mi versión de [app]" / "clona esto" | clonado-app | replica-recon |
| "Lanzar una campaña / promoción" | marketing-universo (paso 6) | campania-pyme |
| "¿Qué tal va el marketing del mes?" | marketing-universo (paso 9) | medicion-ciclo |
| "¿Qué skills uso para X grande?" | el que encaje | el primer eslabón pendiente |
| Tarea concreta y pequeña | (ninguno) | la skill directa, sin router |

## Reglas de eficiencia (obligatorias)

- **No leas el cuerpo de una skill** salvo que sea el eslabón que vas a ejecutar.
- **No repitas pasos:** si la salida de un eslabón ya existe en el proyecto
  (p. ej. `replica/recon-map.md`), ese paso está hecho — continúa con el siguiente.
- **Un pipeline, una conversación:** no mezcles eslabones de dos pipelines en
  la misma sesión si no lo pide el usuario.
- **Nada se ejecuta sin haber cargado la skill del eslabón** — el pipeline dice
  el orden; la skill manda en cómo se hace su paso.

## Cuándo NO activar ningún pipeline

- El usuario pregunta algo, explora o pide una skill puntual → actúa directo.
- El usuario pide dos cosas concretas y pequeñas → hazlas, sin ceremonia.

El router existe para procesos largos, no para todo.
