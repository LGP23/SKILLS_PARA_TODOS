# Ladybird — navegador web de código abierto (nota guardada)

> Guardada el 2026-12-08 a petición del usuario, "para más adelante".
> [EN] Saved 2026-12-08 at user request, "for later".

## Qué es

- Navegador web multiplataforma escrito **desde cero**: no usa Blink (Chrome),
  WebKit (Safari) ni Gecko (Firefox). Único motor nuevo independiente en años.
- Repositorio: https://github.com/LadybirdBrowser/ladybird
- Web: https://ladybird.org
- Licencia: **BSD 2-Clause** (código 100% abierto).
- Lenguajes: principalmente **C++** (con Rust entrando desde 2026).
- Motores heredados de SerenityOS: **LibWeb** (HTML/CSS) y **LibJS** (JavaScript).

## Historia

- Julio 2022: nace como visor HTML de prueba dentro de **SerenityOS**,
  el sistema operativo hobby de **Andreas Kling** (ex Apple Safari, Nokia/WebKit, KHTML).
- Junio 2024: se independiza como navegador y nace la **Ladybird Browser
  Initiative**, fundación 501(c)(3) sin ánimo de lucro, creada por Kling y
  **Chris Wanstrath** (cofundador de GitHub).
- Financiación: solo donaciones (1 M$ inicial de Wanstrath; patrocinadores
  Shopify, Cloudflare, FUTO…). Sin dinero de publicidad ni de Google — su
  argumento principal de venta.

## Estado a diciembre de 2026

- Alpha prometida para 2026; a abril de 2026 superaban **2 millones de
  subtests aprobados** en Web Platform Tests y ~97,8 % en el conformance
  test262 de JavaScript.
- Febrero 2026: port de parser JS y generador de bytecode de C++ a **Rust**
  (~25 000 líneas, con ayuda de IA tipo Claude Code/Codex). En julio de 2026
  el código Rust ya superaba al del motor JS.
- Junio 2026 (**polémico**): dejan de aceptar **pull requests públicos**;
  solo los maintainers pueden enviar código. Razones declaradas: ruido de
  contribuciones generadas con IA de baja calidad y seguridad previa a la
  alpha. El código sigue abierto, pero el modelo de contribución ya no.
  Generó debate con su comunidad de 1 200+ contribuidores históricos.

## Detalles técnicos

- Plataformas: **Linux, macOS, BSD y Windows vía WSL** (Linux la más
  testeada). No hay soporte nativo oficial para Windows.
- Depende de **Qt** para GUI y redes; el resto de la pila es propia.
- Compilación: exige C++ moderno y las librerías Lagom de SerenityOS;
  requiere bastante máquina.
