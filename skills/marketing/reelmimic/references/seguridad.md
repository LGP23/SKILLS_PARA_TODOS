# Salvaguardas de instalación (de la auditoría 2026-12-06)

Informe completo: `auditorias/auditoria-reelmimic-2026-12-06.md` en la raíz
del catálogo. Veredicto: **APTO CON LIMITACIONES**, riesgo MEDIO gestionable.

## Antes de instalar

1. Fijar el commit/tag que se va a auditar e instalar (no `main` flotante en clientes).
2. Requisitos por delante: Node 22.18+, Python 3.10+, FFmpeg, Chrome, Claude Code o Codex.
3. Carpeta de destino: del perfil de usuario (`%USERPROFILE%\TOOLS\reelmimic`). Nunca `C:\`,
   rutas de red ni dentro del catálogo de skills (es una app de terceros; la regla del
   catálogo es no versionar material ajeno).

## Al instalar

4. Desactivar telemetría a nivel de usuario (PowerShell):

```powershell
[Environment]::SetEnvironmentVariable('HYPERFRAMES_NO_TELEMETRY','1','User')
[Environment]::SetEnvironmentVariable('DO_NOT_TRACK','1','User')
```

5. Ejecutar `install.bat` (pip + npm install + build + doctor). Revisar la salida.
6. En `app/`: `npm audit` (y `npm audit fix` cuando los fixes sean compatibles con el rango;
   en la auditoría del 2026-12-06 salieron 16 advisories y todos se corrigieron sin saltos).
7. Crear venv de Python dedicado y, tras la primera instalación correcta, documentar
   el conjunto resuelto (ej. `python -m pip freeze` → `requirements-pinned.txt` junto
   a los `requirements.txt` de upstream, sin modificar los ficheros originales).

## Al operar

7. Sin derechos de administrador. La app lanza agentes con permisos amplios
   (`CODEX_SANDBOX=danger-full-access` por defecto; `workspace-write` bloquea el renderer
   de Chrome — decidir con el cliente qué se prefiere perder).
8. Servidor local solo en `127.0.0.1:4318`, sin autenticación: no exponer en red.
9. Referencias de cliente por archivo local o fuentes con licencia; evitar `yt-dlp`
   (YouTube) con material comercial.
10. Secreto local en `~/.reelmimic/secrets.json`; nunca copiarlo ni pegar su contenido.

## Al actualizar

11. Re-auditar el diff entre la versión instalada y la nueva antes de tocar un
    equipo de cliente (la auditoría del catálogo es la base; se repite el barrido).
