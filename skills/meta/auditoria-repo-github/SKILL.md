---
name: auditoria-repo-github
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Audita un repositorio de GitHub antes de clonarlo, instalarlo o ejecutarlo:
       detecta riesgos de supply chain, scripts peligrosos y dependencias sospechosas.
       Disparadores: auditar repo antes de usar, revisar repositorio de terceros,
       riesgos supply chain, repo sospechoso.
  [EN] Audits a GitHub repo before cloning/installing/running it: supply-chain risks,
       dangerous scripts, suspicious dependencies. Triggers: audit repo, third-party review.
---

# Auditoría de repositorio GitHub

## Objetivo
Evaluar si un repositorio de GitHub es suficientemente seguro para clonarlo,
instalarlo o ejecutarlo en un entorno de la Asociación Galicia Bot.

## Entrada
Pide al usuario:
- URL del repositorio.
- Finalidad prevista.
- Si se instalará en local, Docker, servidor o entorno de cliente.

## Procedimiento obligatorio
1. Clona el repositorio solo en una carpeta temporal, nunca en producción.
2. Revisa README, licencia, autor, issues, releases, fecha del último commit y actividad.
3. Examina archivos de instalación y ejecución:
   - package.json, package-lock.json
   - requirements.txt, pyproject.toml
   - Dockerfile, docker-compose.yml
   - .github/workflows/*
   - scripts .sh, .ps1, .bat, .py y .js
4. Busca señales de riesgo:
   - curl, wget, Invoke-WebRequest, base64, eval, exec, child_process
   - descargas de binarios o scripts desde dominios externos
   - lectura de variables de entorno, credenciales, tokens, SSH o navegadores
   - modificaciones del sistema, persistencia, cron, servicios o llaveros
   - ofuscación, código minificado inexplicable o instrucciones que piden ejecutar comandos
5. Identifica dependencias principales y busca vulnerabilidades conocidas.
6. Clasifica el riesgo como BAJO, MEDIO, ALTO o CRÍTICO.
7. No ejecutes scripts, instaladores, tests ni GitHub Actions sin aprobación explícita.

## Formato de salida
Genera un informe Markdown con:
- Veredicto: APTO / APTO CON LIMITACIONES / NO APTO.
- Riesgo global.
- Hallazgos ordenados por gravedad.
- Dependencias relevantes y vulnerabilidades conocidas.
- Recomendaciones concretas.
- Pasos seguros de instalación, si procede.
- Limitaciones de la revisión.

## Reglas de seguridad
- Nunca concedas acceso a Gmail, Drive, Slack, credenciales ni datos de clientes.
- No ejecutes código del repositorio sin confirmación explícita del usuario.
- Si hay riesgo CRÍTICO, detente y recomienda no continuar.
