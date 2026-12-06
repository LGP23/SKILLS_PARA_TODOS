---
name: markitdown
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Referencia de Microsoft MarkItDown: conversor de archivos y documentos de
       oficina a Markdown para que el agente pueda leerlos. Convierte PDF, Word
       (docx), Excel (xlsx), PowerPoint (pptx), HTML, CSV, JSON, XML, EPUB, ZIP,
       imágenes y audio a texto limpio. Cuándo usarla: el cliente manda un PDF,
       factura, contrato, presupuesto, catálogo o web que hay que procesar;
       alimentar propuesta-pyme con documentos del cliente; convertir HTML a
       Markdown. Cuándo NO usarla: extraer imágenes de alta fidelidad de un PDF
       (usar herramienta específica), editar el PDF original, o documentos con
       DRM protegidos.
  [EN] Reference for Microsoft MarkItDown: converter for files and office documents
       to Markdown so agents can read them (PDF, Word, Excel, PowerPoint, HTML,
       CSV, images, audio). Triggers: convert PDF to markdown, read a client
       document, extract text from Word/Excel, docx to markdown. Not for editing
       PDFs or DRM-protected files.
---

# MarkItDown — documentos a Markdown

[ES] Herramienta open source de **Microsoft** (MIT, Python, 200k⭐) que convierte
casi cualquier archivo de oficina a **Markdown**: el formato que los agentes
leemos de verdad. Es el puente entre los documentos del cliente (PDF, Word,
Excel…) y nuestras skills que consumen Markdown.

## Auditoría de seguridad (2026-12-06)

Veredicto: **APTO** · Riesgo global: **BAJO** (repo `microsoft/markitdown`,
MIT, 200.076⭐, 15k forks, último push 2026-12-03). Organización Microsoft,
comunidad enorme, sin señales de riesgo.

## Cuándo usarla

- El cliente manda un **PDF, factura, contrato o presupuesto** que hay que procesar.
- Hay que **leer un Word/Excel/PPT** para alimentar una propuesta o informe.
- **Convertir una web a Markdown** (HTML → MD) para análisis (competencia, etc.).
- Cualquier caso donde un archivo no sea legible para el agente.

## Cuándo NO usarla

- **Editar** el documento original (MarkItDown es solo lectura/conversión).
- Extraer gráficas o imágenes en alta fidelidad del PDF (mejor herramienta específica).
- Documentos con DRM/protección de contraseña (no los desbloquea).

## Instalación y uso

```bash
# Instalar (Python 3.10+); la variante [all] añade extras: imágenes, audio, etc.
pip install "markitdown[all]"
# o con uv (más rápido):
uv tool install "markitdown[all]"

# Convertir un archivo → Markdown en stdout
markitdown factura.pdf
markitdown contrato.docx
markitdown presupuesto.xlsx
markitdown presentacion.pptx
markitdown https://www.ejemplo.com/pagina-web   # también URLs directas

# Guardar a archivo
markitdown factura.pdf -o factura.md

# Piped desde stdin (útil en pipelines)
cat documento.pdf | markitdown > documento.md
```

### Como servidor MCP (integración directa con OpenCode)

```bash
pip install "markitdown-mcp"
markitdown-mcp   # servidor stdio: conectar en opencode.json y usar desde cualquier skill
```

## Notas de uso

- Conversiones de PDFs complejos (tablas anidadas, gráficas) pierden diseño — es
  ingesta general, no OCR de precisión; si la conversión sale pobre, avisar al usuario.
- Imágenes: la descripción vía LLM requiere configurar credenciales; sin ellas,
  devuelve metadatos básicos.
- Audio: transcripción con extras (`[all]`), requiere modelo disponible.
- **Paso 1 (opcional) del pipeline negocio-pyme**: si el cliente entrega documentos,
  convertirlos primero a Markdown y guardarlos en el proyecto del cliente antes de
  los pasos siguientes.

## Referencias

- Repositorio: https://github.com/microsoft/markitdown
- Documentación: https://microsoft.github.io/markitdown/
- Paquete PyPI: https://pypi.org/project/markitdown/
- Servidor MCP: https://pypi.org/project/markitdown-mcp/
- Licencia MIT · 200.076⭐ · 15.254 forks · auditoría 2026-12-06

## Estado

- Fecha guardado: 2026-12-06 · Pendiente de probar en local
- Al probarla con éxito: `estado: estable`, versión 1.0.0
