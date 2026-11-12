# Muestra audiovisual — "ver antes de firmar"

Una propuesta que MUESTRA vende mejor que una que describe. Dos muestras, siempre en este orden:

## 1. Mockup de portada (SIEMPRE, obligatorio)

Un diseño HTML de la página principal del cliente (con `design-taste-frontend` como criterio: paleta de marca del brief `brand-identity`, tipografía serif/display según el sector, producto protagonista, una sola acción clara).

Pipeline (todo local, sin dependencias nuevas):

```bash
# 1) escribir mockup_home.html (HTML+CSS autocontenido, sin dependencias externas)
# 2) capturar a PNG con el Chrome del cliente:
chrome.exe --headless --disable-gpu --hide-scrollbars \
  --screenshot="mockup_<cliente>.png" --window-size=1600,1080 "file:///<ruta>/mockup_home.html"
# 3) empotrar el PNG en la propuesta (sección 3.5 "Así quedaría") y re-renderizar el PDF
```

Reglas del mockup:
- Marcarlo claramente como **"Mockup preliminar — cambiable al gusto antes del desarrollo"**.
- Colores/textos del brief de marca; si aún no hay brief, genérico digno (nunca lorem ipsum ni "Su texto aquí" cutre).
- Reutilizable: el mockup evoluciona a la home real — no se tira.

## 2. Vídeo de presentación (opcional — si el cliente/presupuesto lo pide)

- **Opción rápida** (5 min, cualquier máquina): Ken Burns con ffmpeg sobre el mockup — zoom suave 8-12 s, 1600×1080, H.264:
  ```bash
  ffmpeg -y -loop 1 -i mockup.png \
    -vf "scale=1920:1296,zoompan=z='min(zoom+0.0012,1.35)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1600x1080:fps=30" \
    -t 10 -c:v libx264 -pix_fmt yuv420p -movflags +faststart presentacion.mp4
  ```
- **Opción cinematográfica**: skill `huashu-motion` (instalada) — film de lanzamiento con lenguajes visuales (kinetic-type, hand-drawn, liquid-glass…), música compuesta, escena a escena con revisión por fotograma. Requiere Node 22+, Chrome y ffmpeg (todos presentes al instalar esta skill).
- En ambos casos: **el vídeo se enseña al cliente en la reunión y él se queda con el fichero** para reutilizarlo en el lanzamiento.
- Etiquetado: si el vídeo contiene imágenes generadas con IA, identificarlas (AI Act art. 50).

## Cuándo mostrar qué

| Momento | Muestra |
|---|---|
| Primera reunión / envío de propuesta | Mockup empotrado en el PDF |
| Reunión de cierre | Mockup + vídeo en vivo (10-30 s) |
| Lanzamiento del proyecto | El vídeo final de huashu-motion reutilizado por el cliente |
