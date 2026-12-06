// modelo.mjs — el modelo puro del pañol de skills.
// Todos los números salen del repositorio real (registry.json, 2026-12-06).

export const REPO = "LGP23/SKILLS_PARA_TODOS";
export const VALIDADOR = "tests/validar_skills.py"; // exigencia: 0 errores

// 8 categorías, 53 skills (conteo real de registry.json)
export const CATEGORIES = [
  { name: "desarrollo", tag: "DES", n: 11, col: 0, row: 0 },
  { name: "github", tag: "GIT", n: 1, col: 1, row: 0 },
  { name: "herramientas", tag: "HERR", n: 8, col: 0, row: 1 },
  { name: "marketing", tag: "MKT", n: 10, col: 1, row: 1 },
  { name: "meta", tag: "META", n: 4, col: 0, row: 2 },
  { name: "replica", tag: "REPL", n: 12, col: 1, row: 2, lit: true },
  { name: "toolkits", tag: "TOOL", n: 1, col: 0, row: 3 },
  { name: "tradingview", tag: "TV", n: 6, col: 1, row: 3 },
];

export const TOTAL = CATEGORIES.reduce((s, c) => s + c.n, 0); // 53

// Fases del préstamo (segundos): buscar → levantar → llevar → soltar → reposo
export const FASES = [
  { name: "buscar", dur: 1.0 },
  { name: "levantar", dur: 0.55 },
  { name: "llevar", dur: 1.05 },
  { name: "soltar", dur: 0.65 },
  { name: "reposo", dur: 0.9 },
];

// La aguja del validador siempre vuelve a 0 errores (esa es la regla del repo)
export const aguja = { kick: 14, rigidez: 170, amortiguacion: 15 };
