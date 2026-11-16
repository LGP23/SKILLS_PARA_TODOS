# Guía Voicebox — instalación y motores (verificar en la primera instalación real)

> ⚠️ Esta ficha es de **pendiente de probar**: los requisitos y nombres de motores
> deben confirmarse contra el repo oficial antes de instalar en un cliente.
> [EN] Voicebox install guide — to be verified against the official repo on first real install.

## Qué es

- Repo oficial: https://github.com/jamiepine/voicebox (auditar primero con
  `auditoria-repo-github`; preferir el instalador oficial del propio repo).
- Estudio de voz open source y local: clona voces, genera TTS con varios motores,
  dictado en cualquier app, alternativas gratuitas a ElevenLabs sin nube.

## Requisitos (confirmar en el README del repo al instalar)

- Equipo del cliente: GPU recomendada para motores de clonado; algunos motores
  corren en CPU con menos calidad. Anotar en la ficha del cliente qué motor se usó.
- Disco: los modelos pesan (GB por motor) — confirmar tamaño antes de instalar.
- Windows del cliente: seguir el instalador/binario oficial, no builds de terceros.

## Motores (según la documentación del proyecto — verificar nombres reales)

La app agrupa varios motores TTS/clonado detrás de una misma interfaz. Al instalar:
1. Probar primero el motor que el repo recomienda por defecto.
2. Probar el motor de clonado con la voz del titular (consentimiento documentado).
3. Comparar 2 motores con el mismo guion y decidir por calidad/velocidad en el hardware real.

## Flujo en un cliente

1. Auditar repo + instalar + anotar versión exacta en esta ficha (y actualizar estado a "probado el <fecha>").
2. Grabar material de la voz del titular: 2-5 min con buena señal, consentimiento firmado/registrado (quién, cuándo, para qué).
3. Crear la voz en la app, nombrarla con la marca (ej. "voz-<marca>").
4. Generar la locución del guion aprobado (el guion se aprueba antes, con `marketing/marca.md`).
5. Revisar de oído con el cliente, exportar a la carpeta de la pieza/campaña.

## Reglas

- Solo voces propias o con consentimiento documentado — jamás de terceros.
- El audio no sale del PC (esa es la promesa de privacidad): verificar que ningún
  motor apunta a servicios de nube durante la configuración.
- Tras la primera instalación real: actualizar esta guía con lo aprendido (versión PARCHE de la skill).
