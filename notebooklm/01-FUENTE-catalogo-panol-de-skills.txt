# EL PAÑOL DE SKILLS — Catálogo empresarial del repositorio LGP23/SKILLS_PARA_TODOS

> Documento fuente para NotebookLM. Describe, en lenguaje de empresa y sin jerga técnica, qué es el repositorio, qué contiene cada una de sus 53 herramientas y qué puede conseguirse con ellas. Todos los datos (nombres, categorías, número de skills) están verificados contra el registro oficial del repositorio y su validador automático.

---

## 1. QUÉ ES ESTE REPOSITORIO (en 30 segundos)

Imagina un **pañol de herramientas** — como el cuarto de materiales de un taller o de un almacén —, pero para asistentes de inteligencia artificial.

Hoy en día un asistente de IA (ChatGPT, Claude, Gemini y similares) sabe escribir textos, pero cuando tiene que **hacer cosas reales** — publicar una web, auditar la seguridad de un proyecto, preparar una propuesta para un cliente, limpiar un ordenador — comete errores porque improvisa. Una **skill** (habilidad) es un **manual de procedimiento probado**: un documento que le dice al asistente exactamente cómo ejecutar ese trabajo con los estándares de una empresa seria, paso a paso, con controles de calidad.

Este repositorio es la estantería donde viven esos manuales. Cada skill:

- **Resuelve un trabajo concreto** de principio a fin (no da consejos: ejecuta).
- **Pasa un control de calidad automático** antes de ser aceptada (el "validador" del repositorio debe dar 0 errores).
- **Está versionada** como el software profesional: cada mejora deja rastro.
- **Se instala en un proyecto con un solo comando**, y el asistente la usa solo cuando la tarea lo requiere.

**Datos oficiales del repositorio:**

| Dato | Valor |
|---|---|
| Skills disponibles | **53** |
| Categorías (baldas del pañol) | **8** |
| Control de calidad | Validador automático: 53 skills · 0 errores |
| Idioma | Español primero; documentación técnica también en inglés |
| Instalación | `npx skills add LGP23/SKILLS_PARA_TODOS` (en un proyecto) o `-g` (en todo el equipo del ordenador) |

**Cómo se usa, en palabras llanas:** se instala una vez en el proyecto del cliente o del equipo; a partir de ahí, cuando alguien pide "prepara la propuesta", "publica la web" o "audita este repositorio", el asistente reconoce la tarea, abre la skill correspondiente y trabaja con ese procedimiento. No hay que saber programar: se pide en español.

---

## 2. LAS 8 BALDAS DEL PAÑOL (resumen ejecutivo)

| Balda | Skills | Qué cubre | Para quién |
|---|---|---|---|
| **Desarrollo** | 11 | Publicar webs, probar aplicaciones, propuestas comerciales, seguridad de proyecto y de red local, limpieza de equipos, visión artificial para comercios y aprendizaje gobernado del asistente | Cualquier pyme que venda por internet o use ordenadores |
| **GitHub** | 1 | Trucos para analizar y reutilizar proyectos públicos de software | Equipos técnicos y consultores |
| **Herramientas** | 8 | Utilidades puntuales: apps gratuitas que sustituyen software de pago, datos de cripto, descargas, emuladores de Android, conversión de documentos y ejecución de APKs | Pymes con presupuesto ajustado |
| **Marketing** | 10 | El ciclo completo de marketing de una pyme: diagnóstico, marca, plan, campaña, contenido, legal, medición y recreación original de estilos de vídeo | Comercios, clínicas, restaurantes, servicios |
| **Meta** | 4 | El "bibliotecario" del pañol: elige la herramienta correcta, busca nuevas, audita antes de instalar | Quien coordina el trabajo del asistente |
| **Réplica** | 12 | Reproducir una aplicación existente (con código y marca propios) desde el análisis y los datos reales hasta la publicación | Emprendedores y empresas que quieren su propia app |
| **Toolkits** | 1 | Kit externo de agentes y skills de referencia (Everything Claude Code) | Equipos avanzados |
| **TradingView** | 6 | Análisis de gráficos, estrategias de inversión, backtesting, práctica sin riesgo | Inversores, asesores y traders |

**Advertencia honesta de alcance:** las baldas de *Desarrollo*, *Marketing*, *Meta* y *Réplica* sirven a cualquier pyme. Las de *TradingView* y *Herramientas (cripto)* son de nicho financiero. *Toolkits* es material de referencia para equipos técnicos.

---

## 3. DETALLE DE CADA SKILL

Cada ficha responde a cuatro preguntas: **qué resuelve**, **qué hace por ti**, **un ejemplo real** y **qué entregable deja**.

### 3.1 BALDA: DESARROLLO (11 skills) — "El taller"

La balda del trabajo técnico diario de una pyme: publicar su web, comprobar que funciona, protegerla, preparar propuestas que cumplan la ley y — para comercios — montar cámaras inteligentes que cuentan personas.

#### 1. analisis-dependencias
- **Qué resuelve:** las webs y aplicaciones modernas se construyen con "piezas de terceros" (librerías de software). Si una de esas piezas tiene un fallo de seguridad conocido o una licencia problemática, el negocio hereda el problema sin saberlo.
- **Qué hace por ti:** revisa todas las piezas de un proyecto, cruza su versión con bases de datos de vulnerabilidades, detecta licencias incompatibles con el uso comercial y propone actualizaciones seguras.
- **Ejemplo real:** un taller encarga su web nueva; antes de entregarla, se pasa este análisis y se corrige lo que aparezca.
- **Entregable:** informe de riesgos por pieza + lista de actualizaciones recomendadas, ordenadas por urgencia.

#### 2. despliegue-web
- **Qué resuelve:** publicar una web en internet no es arrastrar una carpeta: hay hosting, dominio, DNS, certificado de seguridad (candado), y hay que poder volver atrás si algo falla.
- **Qué hace por ti:** publica la web del cliente (sitio estático en Cloudflare Pages o aplicación Node en Vercel), conecta el dominio, configura el candado SSL, verifica después de publicar y deja preparado un plan de vuelta atrás.
- **Ejemplo real:** una clínica estrena web y quiere su dominio propio funcionando el lunes por la mañana.
- **Entregable:** web en producción + comprobación post-publicación + procedimiento de rollback documentado.

#### 3. informe-seguridad-cliente
- **Qué resuelve:** los informes técnicos de seguridad no los entiende el dueño de una pyme. Y si no los entiende, no actúa.
- **Qué hace por ti:** convierte una auditoría técnica en un informe comercial claro: qué riesgo hay, qué significa para el negocio, qué se recomienda y cuál es el siguiente paso, sin alarmismo y sin jerga.
- **Ejemplo real:** tras auditar los repositorios de un cliente, se le entrega un documento de 3 páginas que puede leer y decidir.
- **Entregable:** informe en lenguaje llano con riesgos priorizados y recomendación de siguiente paso.

#### 4. limpieza-equipos-cliente
- **Qué resuelve:** los ordenadores nuevos vienen cargados de programas preinstalados que ralentizan el equipo; con los años se acumulan restos de instalaciones y desinstalaciones.
- **Qué hace por ti:** limpia el equipo con una herramienta de código abierto reconocida, siguiendo un procedimiento seguro de la asociación: qué se puede quitar, qué no, y cómo dejar constancia de lo hecho.
- **Ejemplo real:** una gestoría recibe cinco portátiles nuevos y quiere entregarlos limpios y rápidos a sus empleados.
- **Entregable:** equipo limpio + registro de cambios + copia de seguridad previa.

#### 5. pine-script
- **Qué resuelve:** crear indicadores o estrategias personalizadas en TradingView requiere programar en un lenguaje específico (Pine Script) y depurar errores.
- **Qué hace por ti:** escribe el código, lo compila en la plataforma, lee los errores, los corrige y guarda el análisis resultante.
- **Ejemplo real:** un asesor quiere un indicador propio que avise cuando se cumplen tres condiciones de su método.
- **Entregable:** indicador o estrategia funcionando en TradingView + registro de versiones.

#### 6. playwright-web-testing
- **Qué resuelve:** una web puede fallar justo en el paso donde el cliente compra. Probar a mano cada flujo, en cada cambio, es lento y se olvida.
- **Qué hace por ti:** automatiza pruebas de navegador como un usuario real: rellena formularios, recorre flujos de compra o reserva, detecta fallos, hace capturas y graba sesiones de lo ocurrido.
- **Ejemplo real:** una tienda online online cambia el diseño del carrito; antes de publicar, las pruebas recorren la compra completa y avisan si algo se rompió.
- **Entregable:** batería de pruebas automáticas + informe de resultados + evidencias visuales.

#### 7. propuesta-pyme
- **Qué resuelve:** una propuesta comercial seria debe incluir las obligaciones legales que afectan al cliente (protección de datos, comunicaciones comerciales, accesibilidad, normativa europea de IA), y esas normas cambian.
- **Qué hace por ti:** prepara la propuesta completa — de la primera reunión al documento firmable — con el mapa de obligaciones legales **verificado en vivo** en fuentes oficiales: LSSI, RGPD/LOPDGDD, Reglamento Europeo de IA, NIS2, Esquema Nacional de Seguridad y Kit Digital.
- **Ejemplo real:** un restaurante pide presupuesto para web, reservas y redes; la propuesta llega con sus obligaciones legales explicadas y firmables.
- **Entregable:** propuesta comercial con alcance, precio, calendario, obligaciones legales y condiciones.

#### 8. security-audit
- **Qué resuelve:** conectar una automatización de inversión a sistemas reales sin revisarla es un riesgo (accesos, datos, dinero).
- **Qué hace por ti:** auditoría de seguridad de **solo lectura** sobre integraciones de TradingView: revisa el código y la configuración, no modifica nada, y verifica que el resultado es limpio antes de conectar.
- **Ejemplo real:** antes de que la estrategia de un cliente envíe avisos automáticos, se comprueba que no expone datos ni permisos de más.
- **Entregable:** veredicto de seguridad (apto / no apto) con hallazgos y correcciones.

#### 9. vision-pymes
- **Qué resuelve:** muchos comercios quieren saber cuánta gente entra, cuánto espera o qué zonas usa, pero las soluciones comerciales son caras y opacas.
- **Qué hace por ti:** diseña un servicio de visión por computador con software abierto: contador de clientes, ocupación por zonas, tiempo de cola, plazas de aparcamiento. Incluye receta técnica mínima, requisitos de hardware honestos y checklist legal de cámaras (RGPD y protección de datos).
- **Ejemplo real:** una cafetería quiere medir afluencia por franjas horarias sin instalar un sistema cerrado de marca.
- **Entregable:** diseño del servicio + lista de material + plan legal + guion de puesta en marcha.

#### 10. auditoria-red-wiretap
- **Qué resuelve:** la red interna del cliente (wifi, ordenadores, impresoras) es invisible: nadie sabe exactamente qué hay conectado ni si el cortafuegos cubre de verdad.
- **Qué hace por ti:** audita la red local con un monitor de código abierto (Wiretap): instalación verificada con huella criptográfica (SHA-256), lectura del panel y su puntuación de seguridad, y señales de qué corregir primero.
- **Ejemplo real:** una gestoría quiere comprobar que el wifi de visitantes está separado del de facturación antes de cualquier incidente.
- **Entregable:** panel de red instalado + puntuación de seguridad + lista de mejoras priorizadas.

#### 11. aprendizaje-vibewise
- **Qué resuelve:** los asistentes de IA tienden a improvisar diseño y código sin parar a aprender cómo trabaja cada proyecto.
- **Qué hace por ti:** activa un modo de aprendizaje gobernado en el asistente: presenta puntos de control de diseño ANTES de escribir código y guarda notas de aprendizaje dentro del proyecto, para que cada encargo deje aprendido el estilo y las decisiones.
- **Ejemplo real:** la web de un cliente debe seguir su estilo propio; el asistente enseña el diseño para aprobación antes de construir nada.
- **Entregable:** proyecto con aprendizaje acumulado y puntos de control activos.

---

### 3.2 BALDA: GITHUB (1 skill) — "La lupa sobre el código público"

#### 1. url-tricks
- **Qué resuelve:** en GitHub hay millones de proyectos públicos útiles, pero leerlos o entenderlos lleva horas.
- **Qué hace por ti:** cambia el dominio de la dirección de cualquier proyecto público para obtener al instante: un **diagrama de arquitectura** (gitdiagram), el **proyecto entero convertido en texto** para que una IA lo lea (gitingest), un **prompt para reconstruirlo desde cero** (gitreverse) y un **conector** para que el asistente consulte el proyecto (gitmcp).
- **Ejemplo real:** un consultor encuentra una herramienta prometedora y en dos minutos ve su arquitectura y la pasa a texto para evaluarla.
- **Entregable:** diagrama, texto completo o prompt del proyecto, listos para analizar.

---

### 3.3 BALDA: HERRAMIENTAS (8 skills) — "La caja de utilidades"

Ocho fichas de herramientas externas de código abierto, con instrucciones de instalación y uso, para resolver necesidades puntuales sin pagar licencias.

#### 1. apps-libres-pyme
- **Qué resuelve:** una pyme paga cada mes por hoja de cálculo, documentos, presentaciones, correo o CRM en la nube.
- **Qué hace por ti:** catálogo de unas 40 aplicaciones web de código abierto, con licencia libre, que sustituyen esos servicios de pago: hojas de cálculo tipo Excel, documentos tipo Word, presentaciones tipo PowerPoint, CRM tipo Salesforce y más, alojables en servidor propio.
- **Ejemplo real:** una asesoría quiere dejar de pagar cinco suscripciones y montar su propia suite interna.
- **Entregable:** lista comparativa de apps + recomendación según el caso.

#### 2. datos-cripto
- **Qué resuelve:** consultar precios, históricos y tendencias de criptomonedas con datos fiables y sin pasarse del límite gratuito de las APIs.
- **Qué hace por ti:** consultas controladas con presupuesto: precios, velas (OHLC), mercado y tendencias de CoinGecko (plan gratuito con tope local de 9.000 llamadas al mes) más datos de liquidez, comisiones y rendimientos en cadena.
- **Ejemplo real:** un asesor prepara un informe trimestral del mercado cripto para su cliente.
- **Entregable:** conjunto de datos y resumen del mercado con consumo controlado.

#### 3. descarga-multi-host
- **Qué resuelve:** bajar decenas o cientos de archivos alojados en servicios de descarga, uno a uno, es inviable.
- **Qué hace por ti:** descarga masiva y asíncrona desde múltiples servicios, con interfaz de terminal, reanudación y control de errores.
- **Ejemplo real:** un equipo recupera un archivo histórico de materiales repartido en cien enlaces.
- **Entregable:** descarga completa organizada en carpetas.

#### 4. descarga-redes-sociales
- **Qué resuelve:** guardar vídeos, audios, fotos o GIFs propios o autorizados de redes sociales para reutilizarlos (con derechos en regla).
- **Qué hace por ti:** descarga desde YouTube, TikTok, X/Twitter, Instagram, Reddit, SoundCloud y plataformas similares con una herramienta de código abierto.
- **Ejemplo real:** una marca recupera sus propios vídeos de campaña para montar un resumen anual.
- **Entregable:** archivos descargados y organizados, listos para edición.

#### 5. analisis-trading-multiagente
- **Qué resuelve:** una decisión de inversión mirada desde un solo ángulo es frágil.
- **Qué hace por ti:** ficha de instalación de un framework abierto que simula una **mesa de trading**: varios agentes de IA (analista fundamental, técnico, de sentimiento) debaten y producen una recomendación razonada.
- **Ejemplo real:** un asesor contrasta su tesis sobre una acción con el debate de varios analistas automáticos.
- **Entregable:** informe de debate con posturas enfrentadas y conclusión.

#### 6. apkstart
- **Qué resuelve:** probar una app de Android en el PC exige instalar emuladores pesados o herramientas incómodas.
- **Qué hace por ti:** ficha de ApkStart: doble clic en un APK y la aplicación corre en una ventana independiente del PC, con su icono, sin abrir ningún entorno de desarrollo.
- **Ejemplo real:** comprobar en el PC del taller la app de reservas antes de enviarla al cliente.
- **Entregable:** apps de Android ejecutándose en el PC con un doble clic.

#### 7. emulador-android-pc
- **Qué resuelve:** hay que elegir con qué emulador probar apps de Android y muchos cargan anuncios o envían datos.
- **Qué hace por ti:** ficha comparada de emuladores con recomendación principal de código abierto (Androidbox) y la auditoría de seguridad de las opciones.
- **Ejemplo real:** decidir con confianza con qué herramienta probar las apps en el PC del equipo.
- **Entregable:** decisión documentada + pasos de instalación verificados.

#### 8. markitdown
- **Qué resuelve:** los clientes envían documentos en formatos cerrados (PDF, Word, Excel, PowerPoint) que el asistente no puede leer directamente.
- **Qué hace por ti:** convierte esos documentos a texto limpio con la herramienta oficial de Microsoft, sin perder tablas ni datos, para que el asistente trabaje con ellos.
- **Ejemplo real:** la gestoría manda su contrato y su normativa; el asistente los lee completos al preparar la propuesta.
- **Entregable:** documentos del cliente en texto limpio, listos para cualquier trabajo.

---

### 3.4 BALDA: MARKETING (10 skills) — "El universo marketing"

Esta balda es una **cadena de montaje completa**: cada skill es un eslabón y, encadenadas, llevan a una pyme desde "no sé por dónde empezar" hasta "mido resultados cada mes". El orden natural es: diagnóstico → marca → plan → campaña → contenido → control legal → medición.

#### 1. diagnostico-marketing (v0.2.0 — la más madura)
- **Qué resuelve:** la mayoría de pymes hace marketing a ciegas: publica sin saber a quién, compite sin saber contra quién y no sabe qué vende de verdad.
- **Qué hace por ti:** auditoría de 360°: negocio, competencia, presencia digital y posicionamiento, con **puntuación por ejes** y prioridades ordenadas. Es la puerta de entrada del universo marketing (incluye cuestionario guiado).
- **Ejemplo real:** una peluquería descubre que su problema no es Instagram: es que no tiene oferta diferenciada.
- **Entregable:** informe de diagnóstico puntuado + prioridades de actuación.

#### 2. marca-pyme
- **Qué resuelve:** sin marca clara, todo el marketing se vuelve genérico y caro.
- **Qué hace por ti:** construye el kit de marca completo en un **documento vivo**: fundamentos (misión, valores, promesa), nombres verificados (que no estén registrados), voz de marca (cómo habla), identidad visual y brief de logo para diseñador.
- **Ejemplo real:** un obrador artesano pasa de "panadería Pepe" a una marca con relato y voz propia.
- **Entregable:** manual de marca en documento editable + brief de logo.

#### 3. plan-marketing-pyme
- **Qué resuelve:** sin plan, el marketing es una suma de acciones sueltas y el presupuesto se dispersa.
- **Qué hace por ti:** plan estratégico **semestral**: objetivos medibles, buyer persona (cliente ideal descrito), canales elegidos según dónde está ese cliente, presupuesto realista y calendario.
- **Ejemplo real:** una clínica dental planifica seis meses con presupuesto de 600 €/mes y sabe qué esperar de cada canal.
- **Entregable:** plan semestral con objetivos, canales, presupuesto y calendario.

#### 4. campania-pyme
- **Qué resuelve:** lanzar una campaña sin oferta clara, público definido ni control legal es quemar dinero.
- **Qué hace por ti:** lleva la campaña del brief al lanzamiento y al seguimiento: objetivo único, oferta, audiencia, creatividades, presupuesto de anuncios y **control legal previo** (RGPD, LSSI).
- **Ejemplo real:** un gimnasio lanza "enero gratis" con anuncios segmentados por barrio y control de datos.
- **Entregable:** campaña lista para lanzar + plan de seguimiento.

#### 5. contenido-pyme
- **Qué resuelve:** publicar sin sistema acaba en semanas de silencio o en contenido que no suena a la marca.
- **Qué hace por ti:** monta la **operación de contenido**: banco de ideas, producción respetando la voz de marca, ritmo de calendario y **flujo de aprobación humana** antes de publicar.
- **Ejemplo real:** una tienda de plantas publica tres piezas por semana sin improvisar cada día.
- **Entregable:** calendario editorial + piezas redactadas + circuito de aprobación.

#### 6. legal-marketing
- **Qué resuelve:** el marketing tiene obligaciones legales que se multan: datos personales, correos comerciales, publicidad en redes, marcas registradas.
- **Qué hace por ti:** control legal español: RGPD/LOPDGDD (datos, imágenes, consentimientos), LSSI (email comercial y baja), Ley 13/2022 (etiquetado de publicidad y patrocinios en redes) y comprobación de marca registrada.
- **Ejemplo real:** una influencer-empresa revisa que sus colaboraciones estén etiquetadas correctamente antes de publicar.
- **Entregable:** checklist legal por pieza + correcciones necesarias.

#### 7. medicion-ciclo
- **Qué resuelve:** sin medición, el marketing no mejora: se repite lo que no funciona.
- **Qué hace por ti:** cierra el ciclo: mide los indicadores del plan contra la realidad (objetivos, canales, campañas, redes), produce el **informe mensual** con qué funcionó y qué no, y realimenta el plan.
- **Ejemplo real:** tras tres meses, una tienda descubre que el canal que creía secundario es el que más vende.
- **Entregable:** informe mensual + ajustes concretos del plan.

#### 8. psicologia-marketing
- **Qué resuelve:** la mayoría de contenidos no se ve porque no capta la atención ni le dice al algoritmo que merece difusión.
- **Qué hace por ti:** aplica psicología del marketing a cualquier pieza: por qué la gente presta atención (ciencia de ganchos, sesgos, principios de influencia de Cialdini) y por qué los algoritmos la muestran (señales de retención e interacción).
- **Ejemplo real:** se reescribe el primer segundo de un vídeo para duplicar la retención.
- **Entregable:** pieza revisada con justificación psicológica de cada cambio.

#### 9. voz-marca-local
- **Qué resuelve:** las locuciones con voz artificial de las plataformas suenan a robot y cuestan por uso.
- **Qué hace por ti:** ficha de una herramienta de voz **100% local** (en el ordenador del cliente) que clona la voz propia y genera locuciones para reels, vídeos y presentaciones, sin enviar datos fuera.
- **Ejemplo real:** el dueño de un restaurante pone su propia voz en los vídeos sin grabar cada frase.
- **Entregable:** locuciones de audio con la voz de la marca, generadas en local.

#### 10. reelmimic
- **Qué resuelve:** recrear el estilo de un vídeo de referencia (ritmo de montaje, planos, transiciones, color) sin copiar absolutamente nada del original.
- **Qué hace por ti:** analiza el reel de referencia y produce una animación 2D o motion graphics ORIGINAL con la app local ReelMimic, guiada por agentes y con auditoría de seguridad previa de la herramienta.
- **Ejemplo real:** una cafetería quiere vídeos con el ritmo de la cuenta que le gusta, pero con su marca y su contenido.
- **Entregable:** vídeos originales con el estilo aprendido + informes de montaje.

---

### 3.5 BALDA: META (4 skills) — "El bibliotecario y el guardia de seguridad"

Estas cuatro skills no hacen el trabajo: **deciden quién lo hace y comprueban que sea seguro**. Son las que permiten que el resto del pañol funcione sin que nadie tenga que conocerlo a fondo.

#### 1. orquestador
- **Qué resuelve:** un cliente no debería tener que saber qué skill usar para "quiero lanzar mi negocio en internet".
- **Qué hace por ti:** es la puerta de entrada: lee la intención, consulta el catálogo oficial y elige la **cadena de skills** (pipeline) que corresponde, sin que el usuario nombre ninguna herramienta.
- **Ejemplo real:** alguien escribe "quiero montar la web y el marketing de mi clínica"; el orquestador activa el pipeline completo.
- **Entregable:** plan de trabajo con las skills elegidas y su orden.

#### 2. finding-skills
- **Qué resuelve:** el catálogo propio son 53 skills; el ecosistema mundial tiene cientos de miles. Encontrar la mejor para una tarea es un trabajo en sí.
- **Qué hace por ti:** busca en el directorio mundial de skills (más de 700.000, con contadores de instalaciones), en GitHub y en el catálogo local; propone un **top 3**, audita el repositorio antes de instalar y solo instala con aprobación humana.
- **Ejemplo real:** se necesita una skill para facturación electrónica española; aparece, se audita y se instala con permiso.
- **Entregable:** propuesta razonada de 2-3 skills + auditoría de seguridad de cada una.

#### 3. auditoria-repo-github
- **Qué resuelve:** instalar software de un repositorio desconocido es la vía habitual de entrada de malware en empresas.
- **Qué hace por ti:** audita un repositorio **antes** de clonarlo o ejecutarlo: riesgos de cadena de suministro, scripts peligrosos y dependencias sospechosas.
- **Ejemplo real:** antes de probar una herramienta encontrada en internet, se pasa la auditoría y se decide con criterio.
- **Entregable:** veredicto de riesgo (bajo/medio/alto) con motivos.

#### 4. revision-automatizacion
- **Qué resuelve:** automatizar procesos que tocan datos de clientes sin revisión puede acabar en una fuga de datos o en una acción irreversible.
- **Qué hace por ti:** revisa flujos de automatización, scripts, APIs, integraciones y agentes de IA antes de conectarlos a sistemas reales, comprobando **seguridad, trazabilidad y reversibilidad**.
- **Ejemplo real:** una automatización que envía presupuestos por correo se revisa antes de encenderla.
- **Entregable:** informe de revisión con semáforo por criterio y condiciones para activar.

---

### 3.6 BALDA: RÉPLICA (12 skills) — "La fábrica de aplicaciones"

Esta balda permite a una pyme **tener su propia versión de una aplicación que ya funciona en el mercado** (por ejemplo, una app de reservas, de reparto o de gestión), construida desde cero con **código y marca propios** — el procedimiento prohíbe copiar código, textos y activos del original. Es una cadena de 12 pasos, del análisis al lanzamiento.

#### 1. replica-recon — el reconocimiento
- **Qué resuelve:** antes de construir, hay que saber exactamente qué hace la aplicación original.
- **Qué hace por ti:** ingeniería inversa a partir de páginas públicas, capturas, fichas de tiendas de apps, documentación de ayuda y la cuenta propia del cliente: inventario de pantallas, flujos de usuario, lista de componentes, modelo de datos inferido y **matriz de funcionalidades**.
- **Entregable:** mapa completo de la aplicación con prioridades.

#### 2. replica-entrepreneur — la investigación de mercado
- **Qué resuelve:** copiar una app sin saber qué odian sus usuarios es repetir sus errores.
- **Qué hace por ti:** lee **reseñas reales y verificables** (App Store, Google Play, G2, Capterra, Trustpilot, Reddit, Hacker News, tableros de peticiones), ordena quejas, carencias y lo no resuelto, y lo convierte en plan de mejora y **ángulo de posicionamiento**.
- **Entregable:** informe de quejas con citas literales enlazadas + plan de mejora + posicionamiento.

#### 3. replica-architect — los planos
- **Qué resuelve:** elegir tecnología por moda es la forma más cara de fracasar.
- **Qué hace por ti:** planifica el stack (tecnología "aburrida" y gestionada), el esquema de base de datos y la API; convierte el modelo de datos en SQL real con índices y reglas de acceso; ordena la construcción por flujos, con una primera rebanada vertical funcional.
- **Entregable:** arquitectura + base de datos + lista de rutas + plan de construcción.

#### 4. replica-design — el sistema de diseño
- **Qué resuelve:** una app sin sistema visual se vuelve incoherente pantalla a pantalla.
- **Qué hace por ti:** define roles de color, escala tipográfica, espaciado, radios, sombras y cada componente con todos sus estados, como **tokens de diseño** más especificaciones, con activos originales (no los del original) y control de contraste accesible.
- **Entregable:** sistema de diseño documentado + componentes especificados.

#### 5. replica-build — la construcción
- **Qué resuelve:** construir una app es donde se pierde el tiempo si no hay orden.
- **Qué hace por ti:** construye pantalla a pantalla: primero el esqueleto, después el flujo principal completo (corte vertical), luego cada pantalla con todos sus estados. **Escribe cada línea nueva**: nunca reutiliza el código del original.
- **Entregable:** aplicación funcionando con las pantallas y estados acordados.

#### 6. replica-backend — el motor invisible
- **Qué resuelve:** sin backend no hay usuarios, pagos ni datos seguros.
- **Qué hace por ti:** construye autenticación, migraciones de base de datos y reglas de acceso, **pagos con Stripe**, correo, tareas en segundo plano e integraciones de terceros solo por APIs oficiales, con checklist de seguridad.
- **Entregable:** backend en funcionamiento + checklist de seguridad cumplida.

#### 7. replica-brand — la identidad propia
- **Qué resuelve:** un clon sin rebranding es una copia; con rebranding, es un producto nuevo.
- **Qué hace por ti:** propone nombres con **comprobaciones reales** (marca registrada, dominio, tiendas de apps, usuarios en redes), nueva paleta con control de contraste, brief de logo, guía de voz y un **barrido** que detecta cualquier resto del original en el código.
- **Entregable:** marca nueva completa + informe de barrido limpio.

#### 8. replica-test — el control de calidad
- **Qué resuelve:** una app que falla en el flujo de pago no se recupera.
- **Qué hace por ti:** genera el plan de pruebas desde los flujos (caminos felices y casos límite), escribe pruebas automáticas de navegador donde se puede, recorre a mano lo que no, y reporta bugs con severidad, pasos y evidencias.
- **Entregable:** informe de pruebas + lista de bugs priorizada + evidencias.

#### 9. replica-diff — la comparación con el original
- **Qué resuelve:** "¿está terminada?" es una pregunta que necesita respuesta medible.
- **Qué hace por ti:** puntuación de **paridad de funcionalidades** ponderada (imprescindible / debería / podría) con la lista de lo que falta en orden de construcción, más una comparación visual de pantallas que **ignora el color** (para no penalizar el rebranding).
- **Entregable:** porcentaje de paridad + lista de faltantes + diff visual.

#### 10. replica-launch — el lanzamiento comercial
- **Qué resuelve:** una app sin lanzamiento es un proyecto, no un negocio.
- **Qué hace por ti:** escribe la landing page sobre el ángulo de posicionamiento, fija el precio comparando con el original y con las quejas de sus usuarios, y redacta las fichas de App Store y Google Play **cumpliendo sus límites y reglas anti-copia**.
- **Entregable:** landing + estrategia de precios + fichas de tienda listas.

#### 11. replica-deploy — la publicación
- **Qué resuelve:** pasar de "funciona en mi ordenador" a "funciona para clientes reales" tiene decenas de detalles.
- **Qué hace por ti:** publica en dominio propio con puerta de preflight (pruebas en verde, paridad mínima, rebranding limpio, páginas legales arriba), base de datos y variables de producción, DNS y correo, Stripe en modo real, redirecciones de acceso, monitorización y compilaciones móviles para TestFlight y Play.
- **Entregable:** aplicación publicada, monitorizada y entregable.

#### 12. replica-recon-datos — los datos reales
- **Qué resuelve:** el reconocimiento inicial mira pantallas públicas; los datos que la app mueve por dentro solo se ven de verdad observando el tráfico real.
- **Qué hace por ti:** tras el mapa de replica-recon, captura el tráfico de red real del objetivo y verifica el modelo de datos, para que la copia tenga la misma columna vertebral que el original.
- **Ejemplo real:** la app de reservas del competidor guarda las reservas de un modo que solo se descubre viendo cómo viajan los datos.
- **Entregable:** modelo de datos verificado + capturas de tráfico documentadas.

---

### 3.7 BALDA: TOOLKITS (1 skill) — "La biblioteca de referencia"

#### 1. ecc (Everything Claude Code)
- **Qué resuelve:** los equipos que ya trabajan con agentes de IA necesitan más que skills sueltas: necesitan un equipo completo con roles.
- **Qué hace por ti:** ficha del kit **Everything Claude Code** (licencia MIT): 63 agentes especializados y 249 skills para Claude Code (12 agentes y unas 37 skills en OpenCode), más una herramienta de seguridad (AgentShield) que hace pruebas de intrusión sobre la propia configuración del equipo.
- **Ejemplo real:** un equipo técnico monta un "departamento de IA" con arquitecto, revisor de código y auditor de seguridad trabajando en cadena.
- **Entregable:** kit instalado + equipo de agentes configurado.

---

### 3.8 BALDA: TRADINGVIEW (6 skills) — "La mesa de análisis"

Seis skills para trabajar sobre la plataforma de gráficos TradingView, desde la conexión hasta el informe de resultados. Dirigidas a inversores, asesores y traders; no son para una pyme comercial genérica.

#### 1. mcp-connect
- **Qué resuelve:** conectar el asistente con la aplicación real de gráficos para que pueda *leer* lo que hay en pantalla.
- **Qué hace por ti:** establece y verifica la conexión: lectura de gráfico, cotizaciones, velas históricas, indicadores personalizados (líneas, etiquetas, tablas), control del gráfico y capturas.
- **Entregable:** conexión verificada + prueba de lectura del gráfico.

#### 2. chart-analysis
- **Qué resuelve:** analizar un gráfico a mano es lento y difícil de documentar.
- **Qué hace por ti:** análisis técnico completo: configura símbolo y marco temporal, añade indicadores, navega a fechas clave, anota niveles, captura y redacta el informe.
- **Entregable:** informe técnico ilustrado del gráfico.

#### 3. multi-symbol-scan
- **Qué resuelve:** revisar una lista de 50 valores uno por uno no es viable.
- **Qué hace por ti:** escanea varios símbolos a la vez buscando configuraciones, patrones o rendimiento de estrategias.
- **Entregable:** tabla comparativa de candidatos con criterios de filtro.

#### 4. pinescript-trading-bot
- **Qué resuelve:** escribir estrategias sin errores ni "repintado" (señales que cambian después) es difícil.
- **Qué hace por ti:** especialista en Pine Script v6: indicadores, estrategias, alertas, backtesting, gestión de riesgo y **detección de repintado**.
- **Entregable:** script validado + informe de comportamiento histórico.

#### 5. replay-practice
- **Qué resuelve:** practicar con dinero real para aprender es caro.
- **Qué hace por ti:** modo repetición de TradingView: inicia la reproducción, avanza barra a barra, ejecuta operaciones simuladas y revisa resultados sin riesgo.
- **Entregable:** sesión de práctica grabada + métricas de decisiones.

#### 6. strategy-report
- **Qué resuelve:** un backtest sin informe no dice nada útil.
- **Qué hace por ti:** genera el informe completo de una estrategia: métricas, análisis operación a operación, curva de capital y recomendaciones accionables.
- **Entregable:** informe de rendimiento con recomendaciones.

---

## 4. LAS CADENAS (PIPELINES): CÓMO SE ENCAJAN

Una skill resuelve un trabajo; un **pipeline** resuelve un proyecto entero. El orquestador elige la cadena según lo que pida el cliente.

### Pipeline "Universo Marketing" (una pyme, de cero a resultados)
1. **Diagnóstico** — dónde está el negocio y qué priorizar.
2. **Marca** — quién es y cómo habla.
3. **Plan** — objetivos, cliente ideal, canales, presupuesto.
4. **Campaña** — oferta y anuncios con control legal.
5. **Contenido** — calendario y piezas con aprobación humana.
6. **Legal** — revisión de cada pieza.
7. **Medición** — informe mensual que realimenta el plan.

### Pipeline "Réplica" (una app propia, de la idea al lanzamiento)
Reconocimiento → Datos reales → Investigación de mercado → Arquitectura → Diseño → Construcción → Backend → Rebranding → Pruebas → Comparación → Lanzamiento → Publicación.

### Pipeline "Propuesta y entrega" (un proyecto técnico para un cliente)
Documentos del cliente convertidos a texto (MarkItDown, opcional) → Propuesta legalmente correcta → despliegue de la web → pruebas automáticas → auditoría de seguridad → informe en lenguaje llano.

**Regla de oro:** el cliente no necesita saber qué skill se usa. Pide el resultado en español; el sistema elige el camino.

---

## 5. QUÉ PUEDE PEDIR CADA TIPO DE PYME (ejemplos por sector)

| Sector | Petición típica | Skills que se activan |
|---|---|---|
| **Restaurante / bar** | "Quiero web con reservas, redes y saber qué funciona" | propuesta-pyme → despliegue-web → diagnóstico-marketing → plan → contenido → medición |
| **Clínica / dental** | "Necesito captar pacientes sin saltarme la ley" | diagnóstico → marca → campaña → legal-marketing → medición |
| **Tienda / comercio** | "Quiero contar cuánta gente entra y medir el escaparate" | vision-pymes → diagnóstico → contenido → medición |
| **Gestoría / asesoría** | "Mi web es lenta y me da miedo lo de protección de datos" | analisis-dependencias → despliegue-web → legal-marketing → informe-seguridad-cliente |
| **Taller / servicio técnico** | "Quiero una app para que mis clientes pidan cita" | replica-recon → architect → build → backend → test → deploy |
| **Academia / formación** | "Quiero mis cursos con mi marca" | apps-libres-pyme → replica-* → despliegue-web |
| **Emprendedor** | "He visto una app que funciona; quiero la mía" | replica completa (12 pasos) |
| **Inversor / asesor financiero** | "Analiza este valor y pruébame la estrategia" | chart-analysis → strategy-report → replay-practice |
| **Cualquier pyme** | "No sé qué herramientas de IA me convienen" | orquestador → finding-skills → auditoria-repo-github |

---

## 6. GARANTÍAS Y FORMA DE TRABAJO

1. **Control de calidad automático:** el validador del repositorio revisa todas las skills y exige 0 errores antes de aceptar cambios. Actualmente: 53 skills, 0 errores.
2. **Versionado profesional:** cada skill lleva versión (0.1.0, 0.2.0…). Los cambios que rompen suben la versión mayor; las capacidades nuevas, la menor; los arreglos, la de parche.
3. **Trazabilidad:** cada skill documenta cuándo debe usarse y qué entrega. Todo queda por escrito.
4. **Auditoría antes de instalar:** ninguna herramienta externa entra sin pasar revisión de seguridad.
5. **Aprobación humana:** los procesos sensibles (publicar, instalar, conectar datos de clientes) incluyen un paso de confirmación de una persona.
6. **Español primero:** la documentación y las salidas están pensadas para pymes españolas, con su normativa (RGPD, LSSI, NIS2, Kit Digital).
7. **Honestidad de alcance:** todas las skills están en versión 0.x (mejora continua). El repositorio declara qué está probado y qué es experimental.

---

## 7. GLOSARIO EN LENGUAJE LLANO

- **Skill (habilidad):** manual de procedimiento que enseña a un asistente de IA a ejecutar un trabajo concreto con calidad de empresa.
- **Agente de IA:** programa que, además de conversar, ejecuta acciones (crear archivos, publicar, consultar datos) siguiendo instrucciones.
- **Repositorio:** carpeta pública y versionada donde vive el proyecto; aquí, el pañol con las 53 skills.
- **Validador:** programa que comprueba automáticamente que cada skill cumple el formato y las reglas. Debe dar 0 errores.
- **Pipeline (cadena):** varias skills encadenadas para resolver un proyecto completo.
- **RGPD / LOPDGDD:** normativa europea y española de protección de datos personales.
- **LSSI:** ley española de servicios de la sociedad de la información (web, correo comercial, cookies).
- **NIS2:** directiva europea de ciberseguridad para empresas y sectores críticos.
- **Reglamento Europeo de IA (AI Act):** norma europea que clasifica los sistemas de IA por riesgo y obliga según el caso.
- **ENS:** Esquema Nacional de Seguridad (norma española para sistemas de las administraciones y proveedores).
- **Kit Digital:** programa de ayudas europeas para digitalizar pymes.
- **DNS / SSL:** sistema que traduce el nombre de la web a su servidor (DNS) y el candado que cifra la conexión (SSL).
- **API:** "enchufe" técnico que permite a dos programas intercambiar datos.
- **Open source (código abierto):** software cuyo código es público y puede usarse y modificarse según su licencia.
- **SaaS:** software por suscripción que se usa en la nube (no se instala).
- **Backtesting:** probar una estrategia de inversión con datos históricos, sin arriesgar dinero.
- **Pine Script:** lenguaje de programación propio de TradingView para indicadores y estrategias.
- **Supply chain (cadena de suministro de software):** todas las piezas de terceros que usa un proyecto; si una está comprometida, todo el proyecto lo está.
- **MCP:** protocolo abierto que permite a un asistente conectarse a aplicaciones (por ejemplo, TradingView).
- **Buyer persona:** descripción del cliente ideal, con sus problemas y motivaciones.

---

## 8. PREGUNTAS FRECUENTES

**¿Necesito saber programar?** No. Se pide en español; las skills ejecutan y los informes llegan en lenguaje llano.

**¿Dónde se instala?** En el proyecto del cliente o del equipo, con un comando. También puede instalarse de forma global en el ordenador.

**¿Es gratis?** Las skills del repositorio son de uso libre para la asociación y sus clientes. Las herramientas externas que algunas skills recomiendan tienen sus propias licencias (la mayoría, código abierto).

**¿Puedo fiarme de una skill de fuera?** Solo se instala tras auditarla con las skills "meta" y con aprobación humana.

**¿Qué pasa si una skill falla?** Todo está versionado: se puede volver a la versión anterior y el validador impide publicar cambios rotos.

**¿Sirve para cualquier sector?** Las baldas de marketing, desarrollo, réplica y meta sirven a cualquier pyme. Trading es específico del sector financiero.

**¿Los datos de mi empresa salen de mi ordenador?** Muchas herramientas recomendadas funcionan en local (por ejemplo, la voz). Las que usan servicios en la nube se indican en su ficha.

**¿Cuánto tarda un proyecto?** Depende del alcance: una propuesta, horas; una web, días; una aplicación completa, semanas. Cada pipeline entrega por etapas.

**¿Quién revisa lo que produce la IA?** Siempre hay una persona en los pasos sensibles. La IA propone y ejecuta; la empresa aprueba.

**¿Esto sustituye a mi agencia?** No: la complementa. Sustituye trabajo repetitivo y documentación; las decisiones estratégicas siguen siendo humanas.

---

## 9. CÓMO CONTARLO EN UNA FRASE

> **"Un pañol de 53 herramientas probadas que convierten a un asistente de IA en un equipo de trabajo completo para una pyme: marketing, web, aplicaciones, seguridad y medición, con control de calidad automático y en español."**

---

*Fin del documento fuente. Los datos de conteo, categorías y nombres proceden del registro oficial del repositorio y están verificados por su validador automático (53 skills · 0 errores · CI verde).*
