---
name: unsplash-asset-images
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de referencia de la skill externa unsplash-asset-images (origen: comunidad):
  selección de imágenes de alta calidad de Unsplash para recursos de producto/diseño
  (avatares, retratos, fondos grandes de web, wallpapers abstractos) con URLs reales
  e instrucciones para producir las resoluciones y proporciones correctas (1:1, 4:5,
  3:4, 16:9, 9:16). Usar al necesitar fotografía de stock buena y legal para una web
  de cliente. Disparadores: imágenes para la web, foto de stock, avatares, fondo de
  cabecera.
  [EN] Reference sheet for the external unsplash-asset-images skill (community): pick
  high-quality Unsplash images with real URLs and the right resolutions/aspects.
  Triggers: web images, stock photo.
---

# unsplash-asset-images — fotografía de stock con criterio (referencia externa)

## Cómo invocarla

- Dilo: "busca una buena imagen para la cabecera de la web", "necesito avatares para
  los testimonios", "dame la foto en 16:9 y en 9:16 sin perder calidad".
- EN: "find a header image", "avatars for the testimonials".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\unsplash-asset-images`).

## Qué resuelve

Imágenes de Unsplash seleccionadas y con URLs directas por proporción y resolución —
fotos legales, bonitas y en el formato exacto que pide cada sección de la web, sin
pesar más de la cuenta (con `despliegue-web` para optimizarlas al publicar).

## Cuándo usar y cuándo no

- Usar: cuando el cliente no tiene fotos propias (o son malas) y la web necesita
  imagery de calidad.
- No usar: como sustituto de las fotos REALES del negocio del cliente — una
  peluquería con fotos de stock pierde autenticidad; stock para decorar, fotos del
  cliente para vender.

## Qué entrega

URLs directas por proporción + guía de resolución y peso.

## Origen y licencia

- Origen: comunidad. Licencia: verificar antes de redistribuir. Ficha de
  SKILLS_PARA_TODOS. Auditoría: pendiente.
