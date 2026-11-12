---
name: vision-pymes
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Diseña servicios de visión por computador para pymes con el stack abierto
       (supervision + YOLO) — contador de clientes, ocupación por zonas, tiempo de
       cola, aparcamiento — con receta mínima, requisitos de hardware honestos y
       checklist legal RGPD/AEPD. Usar cuando una pyme pregunte por contar personas,
       medir aforo o cualquier idea con cámaras. Disparadores: contar personas,
       aforo, cámaras, visión por computador, detección.
  [EN] Designs computer-vision services for SMEs with the open stack (supervision +
       YOLO) plus an honest hardware recipe and GDPR checklist. Triggers: people counting.
---

# Visión por computador para pymes

Convertir "¿se puede contar cuánta gente entra a mi tienda?" en un servicio real con stack abierto y legalidad clara.

## Catálogo de servicios vendibles

1. **Contador de entradas/salidas** (línea virtual en la puerta): aforo en vivo, horas punta, conversión ventana→tienda.
2. **Ocupación por zonas / mapa de calor**: qué zonas de la tienda funcionan, tiempo de permanencia (dwell time).
3. **Tiempo de espera en cola**: medición y alertas.
4. **Aparcamiento**: plazas libres/ocupadas (hoteles, polideportivos, concesionarios).
5. **Tráfico de vehículos**: acceso a polígonos, comunidades, control de plazas.

**Nunca vender**: reconocimiento facial, identificación de personas, seguimiento individual. Prohibido o legalmente pantanoso — y innecesario para todos los casos anteriores.

## Stack (100% abierto y local)

- [`supervision`](https://github.com/roboflow/supervision) (MIT, Roboflow): conteo por líneas/zonas, tracking, anotación, model-agnostic.
- Modelo detector: **ojo con la licencia** — `ultralytics` YOLO es **AGPL-3.0** (exige liberar el código si ofreces el servicio comercialmente, o pagar licencia enterprise). Alternativas Apache-2.0: **YOLOX, RT-DETRv2, D-FINE** — supervision las envuelve igual.
- OpenCV para vídeo (cámara IP vía RTSP o USB).

## Receta mínima (contador de línea)

```python
import supervision as sv
from ultralytics import YOLO  # o tu detector Apache-2.0

model = YOLO("yolo11n.pt")
line = sv.LineZone(start=sv.Point(0, 540), end=sv.Point(1920, 540))
# por cada frame del stream:
#   detections = sv.Detections.from_ultralytics(model(frame)[0])
#   line.trigger(detections)  # line.in_count / line.out_count
```

`pip install supervision` **solo dentro del proyecto cliente** — nunca global.

## Hardware honesto

- Raspberry Pi 5 + modelo nano: ~5-10 FPS, suficiente para conteo en puerta.
- Mini-PC con GPU básica: tiempo real sin despeinarse.
- Cualquier cámara IP con RTSP sirve; no hace falta "cámara IA".

## Checklist legal RGPD/AEPD (España) — ANTES de tocar código

1. **Cartel visible** en la entrada: videovigilancia + identidad del responsable.
2. **Finalidad limitada**: contar y medir en anónimo. Si el sistema puede identificar a una persona, se sale de esta skill.
3. **Sin biometría**: nada de reconocimiento facial ni identificación por características.
4. **Sin audio**.
5. **Diseño por defecto anónimo**: procesar en local y guardar solo métricas agregadas (números), idealmente sin grabar vídeo.
6. No enfocar vía pública ni ventanas de terceros.
7. Si hay duda sobre identificación posible: EIPD (evaluación de impacto) y asesoría legal antes de instalar.
8. Contrato de encargo/instalación por escrito con el cliente.

## Reglas

- **Base legal y cartel primero; código después.**
- Piloto de 2 semanas siempre: validar la precisión del conteo contra recuento manual antes de facturar.
- Nunca prometer exactitud perfecta (oclusiones, gente que se cruza, iluminación): comunicar margen de error.
- Entregar solo métricas agregadas — el vídeo nunca sale del local del cliente.