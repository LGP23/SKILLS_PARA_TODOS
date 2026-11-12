---
name: analisis-dependencias
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Analiza las dependencias de un proyecto: vulnerabilidades conocidas, licencias
       problemáticas y actualizaciones seguras. Antes de instalar, actualizar, desplegar
       o entregar a un cliente. Disparadores: analizar dependencias, vulnerabilidades
       npm/pip, licencias de un proyecto, actualizar dependencias.
  [EN] Analyzes project dependencies: known vulnerabilities, risky licenses and safe
       upgrades. Triggers: analyze dependencies, npm/pip vulnerabilities, project licenses.
---

# Análisis de dependencias

## Cuándo usarme
Úsame cuando el usuario quiera revisar un proyecto antes de instalarlo,
actualizarlo, desplegarlo o entregarlo a un cliente.

## Procedimiento
1. Detecta el gestor de dependencias:
   - Node.js: package.json y package-lock.json
   - Python: requirements.txt, pyproject.toml, poetry.lock
   - PHP: composer.json y composer.lock
   - Java: pom.xml o build.gradle
   - Go: go.mod y go.sum
2. Enumera dependencias directas y, si es posible, transitivas.
3. Identifica versiones obsoletas, vulnerabilidades conocidas y licencias restrictivas.
4. Propón actualizaciones priorizadas por riesgo.
5. No actualices ni instales paquetes sin confirmación.

## Salida
Devuelve una tabla con:
- Dependencia
- Versión actual
- Versión recomendada
- Gravedad
- Riesgo o licencia
- Acción recomendada

Termina con un plan de actualización seguro y reversible.
