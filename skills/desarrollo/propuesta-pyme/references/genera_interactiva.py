# -*- coding: utf-8 -*-
"""
Generador de Propuesta HTML Interactiva — un solo fichero autocontenido.
Uso: python genera_interactiva.py <propuesta.md> --video <mp4> --marca '#c8862a,#7a4a12,#faf5ec'
La propuesta lleva: navegación lateral, vídeo y mockup empotrados en base64,
mapa legal en acordeón y botón Imprimir/Guardar PDF.
"""
import base64, re, sys, mistune

def build(md_path, video_path=None, marca=("#c8862a", "#7a4a12", "#faf5ec"), titulo="Propuesta"):
    with open(md_path, encoding="utf-8") as f:
        md = f.read()
    html_body = mistune.html(md)

    secciones = re.findall(r"<h2[^>]*>(.*?)</h2>", html_body)
    ids = [f"s{i}" for i in range(len(secciones))]
    i = 0
    def renum(m):
        global_i = 0
    # asignar ids a los h2
    for sid in ids:
        html_body = html_body.replace("<h2>", f'<h2 id="{sid}">', 1)
        if html_body.count(f'<h2 id="{sid}"') == 0:
            break

    # navegación robusta: scroll suave por JS (funciona también en iframes con sandbox)
    nav = "".join(
        f'<a href="#{sid}" onclick="var el=document.getElementById(\'{sid}\');if(el){{el.scrollIntoView({{behavior:\'smooth\'}});}}return false;">{re.sub(r"<[^>]+>", "", h)}</a>'
        for sid, h in zip(ids, secciones)
    )

    video_tag = ""
    if video_path:
        b64 = base64.b64encode(open(video_path, "rb").read()).decode()
        vtt = base64.b64encode("WEBVTT\n\n1\n00:00:00.000 --> 00:00:10.000\nPresentación de la propuesta web de la panadería: su escaparate digital con pedidos online.\n".encode()).decode()
        video_tag = (f'<video controls playsinline src="data:video/mp4;base64,{b64}">'
                     f'<track kind="subtitles" srclang="es" label="Español" src="data:text/vtt;base64,{vtt}" default></video>'
                     '<p class="pie-media">▶ Presentación de la propuesta (10 s) — reutilizable para el lanzamiento.</p>')

    # mapa legal (sección 7) en acordeón
    m = re.search(r"(<h2[^>]*>7\..*?)(<h2)", html_body, re.S)
    if m:
        bloque = m.group(1)
        html_body = html_body.replace(bloque, bloque.replace("</table>", "</table><details><summary>Desplegar el detalle normativo completo</summary><div class='acordeon'>", 1) + "</div></details>", 1) if "</table>" in bloque else bloque

    # vídeo empotrado: justo después de la sección "Así quedaría" (antes de la siguiente h2)
    if video_tag:
        html_body = html_body.replace('<h2 id="s4">', video_tag + '<h2 id="s4">', 1)

    c1, c2, c3 = marca
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: Arial, sans-serif; color: #3d2c1e; background: {c3}; }}
:focus-visible {{ outline: 3px solid {c1}; outline-offset: 2px; }}
nav.lateral {{ position: fixed; top: 0; left: 0; width: 210px; height: 100%; background: {c2}; padding: 24px 14px; overflow-y: auto; }}
nav.lateral a {{ display: block; color: #f3e5c8; text-decoration: none; font-size: 13px; padding: 10px; border-radius: 6px; margin-bottom: 2px; min-height: 44px; }}
nav.lateral a:hover {{ background: rgba(255,255,255,.12); }}
@media (max-width: 640px) {{
  nav.lateral {{ position: static; width: 100%; height: auto; display: flex; overflow-x: auto; padding: 10px; }}
  nav.lateral a {{ white-space: nowrap; min-height: 40px; }}
  main {{ margin-left: 0; padding: 24px 18px; }}
}}
main {{ margin-left: 210px; padding: 40px 44px; max-width: 900px; }}
main section, main h2 {{ scroll-margin-top: 24px; }}
h2 {{ scroll-margin-top: 24px; }}
h1 {{ font-family: Georgia, serif; color: {c2}; }}
h2 {{ font-family: Georgia, serif; color: {c1}; border-bottom: 2px solid {c1}33; padding-bottom: 6px; margin-top: 44px; }}
img {{ max-width: 100%; border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,.14); }}
video {{ width: 100%; max-width: 640px; border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,.18); display: block; margin: 14px 0 4px; }}
details {{ background: #fff; border-radius: 10px; padding: 12px 16px; box-shadow: 0 4px 14px rgba(0,0,0,.08); }}
summary {{ cursor: pointer; font-weight: bold; color: {c2}; }}
table {{ border-collapse: collapse; width: 100%; font-size: 13px; }}
th, td {{ border: 1px solid #d8c9b4; padding: 7px 9px; text-align: left; }}
th {{ background: {c1}22; }}
blockquote {{ background: #fff; border-left: 4px solid {c1}; padding: 10px 16px; border-radius: 8px; }}
.firma {{ background: #fff; border: 2px dashed {c1}; border-radius: 12px; padding: 18px 22px; margin-top: 30px; }}
.botones {{ position: fixed; bottom: 18px; right: 18px; z-index: 9; }}
.botones button {{ background: {c1}; color: #fff; border: 0; padding: 12px 20px; border-radius: 24px; font-size: 14px; cursor: pointer; box-shadow: 0 6px 18px rgba(0,0,0,.25); }}
.pie-media {{ font-size: 12px; color: #6b5842; }}
@media print {{ nav.lateral, .botones {{ display: none; }} main {{ margin: 0 auto; }} details {{ display: block; }} }}
</style></head><body>
<nav class="lateral">{nav}</nav>
<main>{html_body.replace('<th>', '<th scope="col">')}</main>
<div class="botones"><button aria-label="Imprimir la propuesta o guardarla como PDF" onclick="try{{window.print()}}catch(e){{alert('En esta vista previa la impresión está bloqueada. Abrid el fichero con doble clic en vuestro navegador y pulsad el botón de nuevo.');}}">🖨 Imprimir / Guardar PDF</button></div>
</body></html>"""

if __name__ == "__main__":
    md = sys.argv[1]
    vid = None
    if "--video" in sys.argv:
        vid = sys.argv[sys.argv.index("--video") + 1]
    out = md.replace(".md", "_interactiva.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(build(md, vid, titulo="Propuesta — Panadería Begoña"))
    print("OK:", out)
