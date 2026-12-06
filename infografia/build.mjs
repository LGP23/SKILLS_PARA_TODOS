// build.mjs — "El pañol de skills": infografía del repositorio como máquina real.
// Concepto: el repo es un pañol que presta skills validadas a proyectos pymes.
//   - 8 baldas en fila = 8 categorías, con el número real de skills grabado en cada balda.
//   - El validador (tests/validar_skills.py) es el dial: la aguja solo descansa en 0 errores.
//   - El carro toma una tarjeta-skill de una balda y la deposita en la caja del proyecto pyme.
// Uso: node build.mjs [--audit] [--light]
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

// Ruta del kit Anatomy: se pasa por variable de entorno, NUNCA versionada
// (una ruta personal en el repo cuenta como información sensible).
// [EN] Anatomy kit path comes from an environment variable, never committed.
// PowerShell:  $env:KIT_ANATOMY_DIR = "$HOME\.config\opencode\skills\anatomy"
const RAIZ_KIT = (process.env.KIT_ANATOMY_DIR || "").replace(/[\\/]+$/, "");
if (!RAIZ_KIT) {
  throw new Error("Define KIT_ANATOMY_DIR con la ruta de la skill anatomy (p. ej. <carpeta-usuario>\\.config\\opencode\\skills\\anatomy). Nunca se versiona una ruta personal.");
}
const KIT_DIR = pathToFileURL(RAIZ_KIT + "/kit/");
const k = await import(KIT_DIR + "iso-kit.mjs");
const A = await import(KIT_DIR + "audit.mjs");
const { kitScript } = await import(pathToFileURL(RAIZ_KIT + "/scripts/inline-kit.mjs"));

const { REPO, CATEGORIES, TOTAL, FASES, aguja } = await import(new URL("./modelo.mjs", import.meta.url));

const HERE = dirname(fileURLToPath(import.meta.url));
const theme = process.argv.includes("--light") ? "light" : "dark";

const WIDTH = 980;
const HEIGHT = 480;

// ---------------------------------------------------------------- mundo
const BENCH = { x: -228, y: -72, w: 506, d: 146, r: 8 }; // x -228..278, y -72..74
const BENCH_H = 12, FOOT_H = 5;

const WALL = { x: -212, y: -66, w: 424, d: 10, r: 0 }; // y -66..-56, cara vista y=-56
const WALL_TOP = 78;

const BIN_Y0 = -56, BIN_D = 20, BIN_H = 24, BIN_W = 48, BIN_Z = 16; // baldas: z 16..40, y -56..-36
const CX = [-182, -130, -78, -26, 26, 78, 130, 182];

const RAIL = { x: -210, y: -49, w: 478, d: 6, r: 1, z: 56, h: 4 };
const POSTS = [[-210, -46], [264, -46]];

const HANG_Z = 44;       // tarjeta colgada: z 44..45.6 (por encima de las baldas, que llegan a 40)
const DROP_X = 234;      // punto de descarga sobre la caja
const CRATE = { x: 214, y: -52, w: 40, d: 26, r: 1 }; // y -52..-26
const CRATE_H = 20, CRATE_FLOOR = 1.4;
const CARD_Y = -43.5;    // tarjeta: y CARD_Y..CARD_Y+3 (plano del mástil y=-42)

const TROLLEY = { x: -12, y: -55, w: 24, d: 22, r: 2, z: 60, h: 10 };

const DIAL = [-188, 27];
const DIAL_R = 15, DIAL_Z = 44, DIAL_H = 8, DIAL_TOP = DIAL_Z + DIAL_H;

const KNOB = [168, 30];
const STAMP = [-152, 34];
const LEDGER = { x: -128, y: -6, w: 34, d: 20, r: 0, h: 9 };
const SPARE = { x: 196, y: -24, w: 22, d: 12, r: 1 };

const binXOf = (col) => CX[col];
const pickZOf = () => BIN_Z + 1.2; // la tarjeta reposa sobre el suelo de la balda
const stackZOf = (i) => CRATE_FLOOR + 1.6 * i;

const P = k.fitProjection(
  [
    ...k.boxCorners(BENCH, -BENCH_H - FOOT_H, 0),
    [WALL.x, WALL.y, WALL_TOP], [WALL.x + WALL.w, WALL.y + WALL.d, WALL_TOP],
    [RAIL.x, -46, RAIL.z + RAIL.h], [RAIL.x + RAIL.w, -46, RAIL.z + RAIL.h],
    [DROP_X, -55, TROLLEY.z + TROLLEY.h + 3],
  ],
  WIDTH, HEIGHT, { pad: 28, azimuth: 45 },
);

const at = (point) => k.iso(point, P);
const S = (paths, style) => k.solidSvg(paths, style);
const L = (d, style) => k.lineSvg(d, style);
const D = (points, style) => k.dotsSvg(points, style);

// ---------------------------------------------------------------- auditoría
const R = A.recorder(P, {});

// ---------------------------------------------------------------- piezas
function base() {
  const out = [];
  for (const [x, y] of k.corners(BENCH, 22)) {
    out.push(S(k.cylinder(x, y, 7, -BENCH_H - FOOT_H, 1.6, P, 28), { tone: "lo" }));
    out.push(S(k.cylinder(x, y, 5.4, -BENCH_H - FOOT_H + 1.6, FOOT_H - 1.6, P, 28), { tone: "mid" }));
  }
  out.push(S(k.slabOf(BENCH, -BENCH_H, BENCH_H, P, 8, 1.6), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(BENCH, 5), 0, P), { tone: "lo" }));
  const screws = k.corners(BENCH, 10);
  out.push(L(screws.map(([x, y]) => k.ring(x, y, 2.2, 0, P, 16)).join(""), { tone: "lo" }));
  out.push(D(screws.map(([x, y]) => at([x, y, 0])), { size: 0.5 }));

  // regla frontal (las 46 skills, un tick por skill approximately)
  const strip = { x: 34, y: 59, w: 106, d: 7, r: 1 };
  out.push(S(k.slabOf(strip, 0, 0.6, P, 3), { tone: "lo", crease: "none" }));
  const ticks = k.topTicks(strip.x + 4, strip.x + strip.w - 4, 4, 5, strip.y + 0.8, 0.6, [2, 3.6], P);
  out.push(L(ticks.minor, { tone: "lo" }), L(ticks.major, { tone: "mid" }));
  out.push(D([at([strip.x + 2, strip.y + 3.5, 0.6]), at([strip.x + strip.w - 2, strip.y + 3.5, 0.6])], { size: 0.45 }));

  // placa grabada del repo
  const plate = { x: -104, y: 59, w: 120, d: 10, r: 2 };
  out.push(S(k.slabOf(plate, 0, 1.4, P, 4), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(plate, 1.6), 1.4, P, 4), { tone: "lo" }));
  out.push(k.faceTextSvg(k.topMatrix([-44, 64], 1.4, P, "x"), "SKILLS_PARA_TODOS", { size: 3.4, tone: "hi", anchor: "middle" }));
  out.push(L(k.lineOnTop([-98, 61.4], [-52, 61.4], 1.4, P), { tone: "lo" }));
  out.push(L(k.lineOnTop([-98, 66.6], [-52, 66.6], 1.4, P), { tone: "lo" }));

  const shapes = [
    R.solid(A.slab(BENCH, -BENCH_H, BENCH_H, { name: "mesa.tablero", ground: true })),
    ...k.corners(BENCH, 22).flatMap(([x, y]) => [
      R.solid(A.cylinder(x, y, 7, -BENCH_H - FOOT_H, 1.6, { name: "mesa.pie" })),
      R.solid(A.cylinder(x, y, 5.4, -BENCH_H - FOOT_H + 1.6, FOOT_H - 1.6, { name: "mesa.pie" })),
    ]),
    R.solid(A.slab(strip, 0, 0.6, { name: "mesa.regla" })),
    R.solid(A.slab(plate, 0, 1.4, { name: "mesa.placa" })),
  ];
  R.put({ name: "mesa", at: [0, 0, -6], svg: out.join(""), shapes });
}

function pared() {
  const out = [];
  out.push(S(k.slabOf(WALL, 0, WALL_TOP, P, 8, 1), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(WALL, 3), WALL_TOP, P, 8), { tone: "faint" }));
  const dots = [];
  for (let x = -204; x <= 204; x += 12) for (let z = 10; z <= 70; z += 12) dots.push([x, -55.9, z]);
  out.push(D(k.pointsAt(dots, P), { size: 0.35, tone: "lo" }));
  const shapes = [R.solid(A.slab(WALL, 0, WALL_TOP, { name: "pared.tablero" }))];
  R.put({ name: "pared", at: [0, -61, 40], svg: out.join(""), shapes });
}

function paredPlaca() {
  // placa grabada sobre las baldas + dos tarjetas de muestra colgadas
  const out = [];
  const plate = { x: -104, y: -55.9, w: 120, d: 1.2, r: 0 };
  out.push(S(k.slabOf(plate, 46, 30, P, 4), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(plate, 1), 76, P, 4), { tone: "lo" }));
  out.push(k.faceTextSvg(k.sideMatrix([-44, -54.6], 70, P, "left"), "SKILLS_PARA_TODOS", { size: 4.2, tone: "hi", anchor: "middle" }));
  out.push(k.faceTextSvg(k.sideMatrix([-44, -54.6], 63, P, "left"), `${TOTAL} SKILLS · 8 BALDAS`, { size: 2.4, tone: "mid", anchor: "middle" }));
  const reglas = [];
  for (const z of [75, 47]) for (let x = -98; x <= 10; x += 5) reglas.push([x, -54.6, z]);
  out.push(D(k.pointsAt(reglas, P), { size: 0.45, tone: "lo" }));

  const card = (hx, lines) => {
    out.push(S(k.slabOf({ x: hx - 1.5, y: -55.9, w: 3, d: 1.2, r: 0 }, 70, 4, P, 2), { tone: "mid" }));
    out.push(S(k.slabOf({ x: hx - 10, y: -55.9, w: 20, d: 1.2, r: 0 }, 48, 22, P, 2), { tone: "hi", crease: "lo" }));
    const dots = [];
    for (const z of lines) for (let x = hx - 6; x <= hx + 6; x += 2.4) dots.push([x, -54.6, z]);
    out.push(D(k.pointsAt(dots, P), { size: 0.4, tone: "lo" }));
  };
  card(64, [64, 60]);
  card(150, [64, 60]);

  const shapes = [
    R.solid(A.slab(plate, 46, 30, { name: "pared.placa" })),
    R.solid(A.slab({ x: 54, y: -55.9, w: 20, d: 1.2, r: 0 }, 48, 22, { name: "pared.tarjeta" })),
    R.solid(A.slab({ x: 140, y: -55.9, w: 20, d: 1.2, r: 0 }, 48, 22, { name: "pared.tarjeta" })),
    R.solid(A.slab({ x: 62.5, y: -55.9, w: 3, d: 1.2, r: 0 }, 70, 4, { name: "pared.colgador" })),
    R.solid(A.slab({ x: 148.5, y: -55.9, w: 3, d: 1.2, r: 0 }, 70, 4, { name: "pared.colgador" })),
  ];
  R.put({ name: "pared.placa", at: [-44, -55, 60], svg: out.join(""), shapes });
}

function baldas() {
  CATEGORIES.forEach((cat, i) => {
    const cx = CX[i], bz = BIN_Z;
    const back = { x: cx - 24, y: -56, w: BIN_W, d: 2, r: 0.6 };
    const floor = { x: cx - 24, y: -56, w: BIN_W, d: BIN_D, r: 0.6 };
    const sideL = { x: cx - 24, y: -54, w: 1.6, d: BIN_D - 2, r: 0 };
    const sideR = { x: cx + 22.4, y: -54, w: 1.6, d: BIN_D - 2, r: 0 };
    const plate = { x: cx - 7, y: -54, w: 14, d: 8, r: 1 };
    const tag = { x: cx - 11, y: -55.9, w: 22, d: 0.8, r: 0 };
    const out = [
      S(k.slabOf(back, bz + 1.2, BIN_H - 1.2, P, 4), { tone: "mid" }),
      S(k.slabOf(floor, bz, 1.2, P, 4), { tone: "mid" }),
      S(k.slabOf(sideL, bz + 1.2, BIN_H - 1.2, P, 2), { tone: "mid" }),
      S(k.slabOf(sideR, bz + 1.2, BIN_H - 1.2, P, 2), { tone: "mid" }),
      S(k.slabOf(plate, bz + 1.2, 3.2, P, 3), { tone: "hi", crease: "lo" }),
      L(k.planOutline(k.insetPlan(plate, 1.2), bz + 4.4, P, 3), { tone: "lo" }),
      k.faceTextSvg(k.topMatrix([cx, -50], bz + 4.4, P, "x"), String(cat.n), { size: 3.4, tone: "hi", anchor: "middle" }),
      S(k.slabOf(tag, bz - 3.8, 3.6, P, 2), { tone: "mid" }),
      k.faceTextSvg(k.sideMatrix([cx, -55.0], bz - 2, P, "left"), cat.tag, { size: 2.2, tone: "mid", anchor: "middle" }),
    ];
    const shapes = [
      R.solid(A.slab(back, bz + 1.2, BIN_H - 1.2, { name: `balda.${cat.name}.fondo` })),
      R.solid(A.slab(floor, bz, 1.2, { name: `balda.${cat.name}.suelo` })),
      R.solid(A.slab(sideL, bz + 1.2, BIN_H - 1.2, { name: `balda.${cat.name}.ladoIzq` })),
      R.solid(A.slab(sideR, bz + 1.2, BIN_H - 1.2, { name: `balda.${cat.name}.ladoDer` })),
      R.solid(A.slab(plate, bz + 1.2, 3.2, { name: `balda.${cat.name}.numeron` })),
      R.solid(A.slab(tag, bz - 3.8, 3.6, { name: `balda.${cat.name}.etiqueta` })),
    ];
    R.put({ name: `balda.${cat.name}`, at: [cx, -46, bz + 13], svg: out.join(""), shapes });
  });
}

function carril() {
  const out = [];
  for (const [x, y] of POSTS) {
    out.push(S(k.cylinder(x, y, 4, 0, RAIL.z, P, 28), { tone: "mid", crease: "none" }));
    out.push(L(k.sideArc(x, y, 4, 8, P, 16), { tone: "faint" }));
  }
  out.push(S(k.slabOf({ x: RAIL.x, y: RAIL.y, w: RAIL.w, d: RAIL.d, r: RAIL.r }, RAIL.z, RAIL.h, P, 4, 0.5), { tone: "mid" }));
  const ticks = k.topTicks(RAIL.x + 8, RAIL.x + RAIL.w - 8, 12, 5, RAIL.y + 0.8, RAIL.z + RAIL.h, [1, 2], P);
  out.push(L(ticks.minor, { tone: "lo" }), L(ticks.major, { tone: "mid" }));
  const shapes = POSTS.map(([x, y]) => R.solid(A.cylinder(x, y, 4, 0, RAIL.z, { name: "carril.poste" })))
    .concat([R.solid(A.slab({ x: RAIL.x, y: RAIL.y, w: RAIL.w, d: RAIL.d, r: RAIL.r }, RAIL.z, RAIL.h, { name: "carril.viga" }))]);
  R.put({ name: "carril", at: [20, -46, 58], svg: out.join(""), shapes });
}

function caja() {
  const out = [];
  const floor = { x: CRATE.x, y: CRATE.y, w: CRATE.w, d: CRATE.d, r: 1 };
  const back = { x: CRATE.x, y: CRATE.y, w: CRATE.w, d: 2, r: 1 };
  const left = { x: CRATE.x, y: CRATE.y + 2, w: 2, d: CRATE.d - 2, r: 1 };
  const right = { x: CRATE.x + CRATE.w - 2, y: CRATE.y + 2, w: 2, d: CRATE.d - 2, r: 1 };
  out.push(S(k.slabOf(floor, 0, CRATE_FLOOR, P, 4), { tone: "mid" }));
  out.push(S(k.slabOf(back, CRATE_FLOOR, CRATE_H - CRATE_FLOOR, P, 4), { tone: "mid" }));
  out.push(S(k.slabOf(left, CRATE_FLOOR, CRATE_H - CRATE_FLOOR, P, 2), { tone: "mid" }));
  out.push(S(k.slabOf(right, CRATE_FLOOR, CRATE_H - CRATE_FLOOR, P, 2), { tone: "mid" }));
  out.push(k.faceTextSvg(k.sideMatrix([256.2, -39], 12, P), "PYME", { size: 2.8, tone: "hi", anchor: "middle" }));
  out.push(`<g data-part="stack"></g>`);
  const shapes = [
    R.solid(A.slab(floor, 0, CRATE_FLOOR, { name: "caja.suelo" })),
    R.solid(A.slab(back, CRATE_FLOOR, CRATE_H - CRATE_FLOOR, { name: "caja.fondo" })),
    R.solid(A.slab(left, CRATE_FLOOR, CRATE_H - CRATE_FLOOR, { name: "caja.ladoIzq" })),
    R.solid(A.slab(right, CRATE_FLOOR, CRATE_H - CRATE_FLOOR, { name: "caja.ladoDer" })),
  ];
  R.put({ name: "caja", at: [234, -39, 10], svg: out.join(""), shapes });
}

function registro() {
  const out = [];
  out.push(S(k.slabOf(LEDGER, 0, LEDGER.h, P, 4), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(LEDGER, 2), LEDGER.h, P, 4), { tone: "faint" }));
  for (const y of [-3, 3, 9]) {
    const card = { x: LEDGER.x + 4, y, w: 26, d: 2, r: 0.8 };
    out.push(S(k.slabOf(card, LEDGER.h, 6, P, 2), { tone: "hi", crease: "lo" }));
  }
  out.push(k.faceTextSvg(k.sideMatrix([LEDGER.x + 2, LEDGER.y + LEDGER.d + 0.1], 4, P, "left"), "REGISTRO", { size: 2.2, tone: "mid", anchor: "start" }));
  const shapes = [
    R.solid(A.slab(LEDGER, 0, LEDGER.h, { name: "registro.caja" })),
    ...[-3, 3, 9].map((y) => R.solid(A.slab({ x: LEDGER.x + 4, y, w: 26, d: 2, r: 0.8 }, LEDGER.h, 6, { name: "registro.ficha" }))),
  ];
  R.put({ name: "registro", at: [-111, 4, 7], svg: out.join(""), shapes });
}

function reservas() {
  const out = [];
  const a = { ...SPARE };
  const b = { x: SPARE.x + 3, y: SPARE.y + 3, w: 16, d: 9, r: 1 };
  out.push(S(k.slabOf(a, 0, 0.8, P, 3), { tone: "hi", crease: "lo" }));
  out.push(L(k.planOutline(k.insetPlan(a, 2), 0.8, P, 3), { tone: "lo" }));
  out.push(S(k.slabOf(b, 0.8, 0.8, P, 3), { tone: "hi", crease: "lo" }));
  out.push(L(k.planOutline(k.insetPlan(b, 2), 1.6, P, 3), { tone: "lo" }));
  const shapes = [
    R.solid(A.slab(a, 0, 0.8, { name: "reservas.tarjeta" })),
    R.solid(A.slab(b, 0.8, 0.8, { name: "reservas.tarjeta" })),
  ];
  R.put({ name: "reservas", at: [207, -18, 1], svg: out.join(""), shapes });
}

function validador() {
  const [x, y] = DIAL;
  const base = { x: -206, y: 14, w: 36, d: 26, r: 2 };
  const out = [];
  out.push(S(k.slabOf(base, 0, 5, P, 4), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(base, 2), 5, P, 4), { tone: "lo" }));
  out.push(k.faceTextSvg(k.sideMatrix([base.x + 2, base.y + base.d + 0.1], 2.5, P, "left"), "VALIDADOR", { size: 2.2, tone: "mid", anchor: "start" }));
  out.push(S(k.cylinder(x, y, 3, 5, DIAL_Z - 5, P, 20), { tone: "mid", crease: "none" }));
  out.push(L(k.sideArc(x, y, 3, 12, P, 12), { tone: "faint" }));
  out.push(S(k.cylinder(x, y, DIAL_R, DIAL_Z, DIAL_H, P, 64, 0.8), { tone: "hi", crease: "lo" }));
  out.push(L(k.knurl(x, y, DIAL_R, DIAL_TOP - 3.4, DIAL_TOP, 84, P, 0.3), { tone: "lo" }));
  out.push(L(k.ring(x, y, DIAL_R - 2.2, DIAL_TOP, P, 64), { tone: "lo" }));
  const ticks = k.radialTicks(x, y, DIAL_R - 3, 50, 5, DIAL_TOP, [1.3, 2.8], P);
  out.push(L(ticks.minor, { tone: "lo" }), L(ticks.major, { tone: "mid" }));
  out.push(L(k.lineOnTop([x, y - 4], [x, y - (DIAL_R - 2)], DIAL_TOP + 0.1, P), { tone: "hi" }));
  out.push(k.faceTextSvg(k.topMatrix([x, y - 9.5], DIAL_TOP + 0.1, P, "x"), "0", { size: 2, tone: "hi", anchor: "middle" }));
  const shapes = [
    R.solid(A.slab(base, 0, 5, { name: "validador.base" })),
    R.solid(A.cylinder(x, y, 3, 5, DIAL_Z - 5, { name: "validador.perna" })),
    R.solid(A.cylinder(x, y, DIAL_R, DIAL_Z, DIAL_H, { name: "validador.cuerpo" })),
  ];
  R.put({ name: "validador", at: [x, y, DIAL_TOP], svg: out.join(""), shapes });
}

function sello() {
  const [x, y] = STAMP;
  const out = [];
  out.push(S(k.cylinder(x, y, 5, 0, 2, P, 28), { tone: "mid" }));
  out.push(S(k.cylinder(x, y, 2.5, 2, 8, P, 20), { tone: "mid", crease: "none" }));
  out.push(S(k.cylinder(x, y, 3.5, 10, 4, P, 24), { tone: "hi" }));
  out.push(L(k.knurl(x, y, 3.5, 10, 14, 24, P), { tone: "lo" }));
  out.push(D([at([x, y, 14])], { size: 0.5, tone: "hi" }));
  const shapes = [
    R.solid(A.cylinder(x, y, 5, 0, 2, { name: "sello.base" })),
    R.solid(A.cylinder(x, y, 2.5, 2, 8, { name: "sello.perna" })),
    R.solid(A.cylinder(x, y, 3.5, 10, 4, { name: "sello.tirador" })),
  ];
  R.put({ name: "sello", at: [x, y, 7], svg: out.join(""), shapes });
}

function perilla() {
  const [x, y] = KNOB;
  const out = [];
  out.push(S(k.cylinder(x, y, 6.5, 0, 5, P, 32), { tone: "mid" }));
  out.push(L(k.knurl(x, y, 6.5, 0, 5, 36, P), { tone: "lo" }));
  out.push(L(k.lineOnTop([x - 4, y], [x + 4, y], 5, P), { tone: "hi" }));
  out.push(k.faceTextSvg(k.topMatrix([x, y - 2.2], 5, P, "x"), "PEDIR", { size: 2, tone: "hi", anchor: "middle" }));
  out.push(D([at([x, y, 5])], { size: 0.5 }));
  const shapes = [R.solid(A.cylinder(x, y, 6.5, 0, 5, { name: "perilla" }))];
  R.put({ name: "perilla", at: [x, y, 3], svg: out.join(""), shapes });
}

function leds() {
  const marks = CATEGORIES.map((c, i) =>
    D(k.pointsAt([[binXOf(i) + 15, -55.0, BIN_Z - 2]], P), { size: i === 5 ? 1.1 : 0.7, tone: i === 5 ? "hi" : "lo" }));
  const shapes = CATEGORIES.map((c, i) =>
    R.solid(A.ball([binXOf(i) + 15, -55.0, BIN_Z - 2], 1, { name: `led.${c.name}` })));
  R.put({ name: "leds", at: [0, -55, 14], svg: `<g data-part="leds">${marks.join("")}</g>`, shapes });
}

// piezas móviles (registradas en su pose de reposo: tarjeta dentro de la balda replica)
const SEL0 = 5;
const restX = binXOf(SEL0);
const restZ = pickZOf();

function trolleySvg() {
  const out = [];
  out.push(S(k.slabOf(TROLLEY, TROLLEY.z, TROLLEY.h, P, 4), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(TROLLEY, 2), TROLLEY.z + TROLLEY.h, P, 4), { tone: "faint" }));
  out.push(S(k.cylinder(0, -46, 2.4, TROLLEY.z + TROLLEY.h, 3, P, 20), { tone: "mid" }));
  out.push(L(k.knurl(0, -46, 2.4, TROLLEY.z + TROLLEY.h, TROLLEY.z + TROLLEY.h + 3, 18, P), { tone: "lo" }));
  out.push(D([at([-8, -52, TROLLEY.z + TROLLEY.h]), at([8, -52, TROLLEY.z + TROLLEY.h])], { size: 0.45 }));
  return out.join("");
}

function pickSvg() {
  const out = [];
  const card = { x: -8, y: CARD_Y, w: 16, d: 3, r: 0.8 };
  out.push(S(k.slabOf(card, 0, 1.6, P, 3), { tone: "hi", lit: true }));
  out.push(L(k.planOutline(k.insetPlan(card, 2), 1.6, P, 3), { tone: "lo" }));
  out.push(L(k.lineOnTop([-4, CARD_Y + 0.9], [4, CARD_Y + 0.9], 1.6, P), { tone: "lo" }));
  out.push(S(k.cylinder(-4, -42, 0.7, 1.6, 10, P, 12), { tone: "mid", crease: "none" }));
  out.push(S(k.cylinder(4, -42, 0.7, 1.6, 10, P, 12), { tone: "mid", crease: "none" }));
  return out.join("");
}

R.put({
  name: "carro", at: [restX, -46, TROLLEY.z + TROLLEY.h / 2],
  svg: `<g data-part="carro" transform="${k.translateAlong(P, [restX, 0, 0])}">${trolleySvg()}</g>`,
  shapes: [
    R.solid(A.slab({ ...TROLLEY, x: restX - 12 }, TROLLEY.z, TROLLEY.h, { name: "carro.cuerpo" })),
    R.solid(A.cylinder(restX, -46, 2.4, TROLLEY.z + TROLLEY.h, 3, { name: "carro.tirador" })),
  ],
});
R.put({
  name: "tarjeta", at: [restX, -42, restZ + 1],
  svg: `<g data-part="tarjeta" transform="${k.translateAlong(P, [restX, 0, restZ])}">${pickSvg()}</g>`,
  shapes: [
    R.solid(A.slab({ x: restX - 8, y: CARD_Y, w: 16, d: 3, r: 0.8 }, restZ, 1.6, { name: "tarjeta" })),
    R.solid(A.cylinder(restX - 4, -42, 0.7, restZ + 1.6, 10, { name: "tarjeta.pinzas" })),
    R.solid(A.cylinder(restX + 4, -42, 0.7, restZ + 1.6, 10, { name: "tarjeta.pinzas" })),
    R.solid(A.cylinder(restX, -42, 1.1, restZ + 11.6, TROLLEY.z - (restZ + 11.6), { name: "tarjeta.mastil" })),
  ],
});

// ---------------------------------------------------------------- mástil y aguja (se redibujan por fotograma)
const mastSvgAt = (x, zBottom) =>
  S(k.cylinder(x, -42, 1.1, zBottom, Math.max(0, TROLLEY.z - zBottom), P, 12), { tone: "mid", crease: "none" });

const needleAt = (a) => {
  const [x, y] = DIAL;
  return k.lineOnTop(
    [x - Math.sin(a) * 2.6, y + Math.cos(a) * 2.6],
    [x + Math.sin(a) * (DIAL_R - 4), y - Math.cos(a) * (DIAL_R - 4)],
    DIAL_TOP + 0.2, P);
};

// ---------------------------------------------------------------- orden y marcas de interacción
base(); pared(); paredPlaca(); baldas(); carril(); caja(); registro(); reservas(); validador(); sello(); perilla(); leds();

A.settle(R, P);
R.items.sort((a, b) => a.key - b.key);
A.auditOrExit(R, P);

const halo = `<path class="iso-halo" d="${k.haloOf(k.insetPlan(BENCH, 6), -BENCH_H, 0.1, P)}" style="filter:blur(6px)"/>`;

const binHit = (i) => {
  const cx = CX[i], bz = BIN_Z;
  const pts = [
    [cx - 26, -58, bz], [cx + 26, -36, bz], [cx - 26, -36, bz + BIN_H + 4], [cx + 26, -58, bz + BIN_H + 4],
  ].map((p) => k.iso(p, P));
  const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
  return `<rect data-hit="bin" data-bin="${i}" x="${Math.round(Math.min(...xs) - 2)}" y="${Math.round(Math.min(...ys) - 2)}" width="${Math.round(Math.max(...xs) - Math.min(...xs) + 4)}" height="${Math.round(Math.max(...ys) - Math.min(...ys) + 4)}" fill="transparent" style="cursor:pointer"/>`;
};
const knobHit = () => {
  const [sx, sy] = k.iso([KNOB[0], KNOB[1], 5], P);
  return `<rect data-hit="knob" x="${Math.round(sx - 16)}" y="${Math.round(sy - 26)}" width="32" height="30" fill="transparent" style="cursor:pointer"/>`;
};

const body = [
  halo,
  R.items.map((item) => item.svg).join(""),
  `<g data-part="mast"></g>`,
  `<path data-part="needle" class="iso-line" data-tone="lit" data-free="start" d="${needleAt(0)}" style="stroke-width:1.1"/>`,
  ...CATEGORIES.map((c, i) => binHit(i)),
  knobHit(),
].join("");

// ---------------------------------------------------------------- página viva
const needleFn = needleAt.toString().replace("k.lineOnTop", "lineOnTop");

const svgBody = k.figureSvg({
  width: WIDTH,
  height: HEIGHT,
  label:
    "El pañol de skills: una pared con ocho baldas —una por categoría del repositorio—, un carro que viaja sobre un carril elevado, un dial validador y una caja PYME que recibe la tarjeta. Pulsa una balda y la tarjeta correspondiente viaja del pañol a la caja.",
  body,
});

const live = `
const P = ${JSON.stringify(P)};
const CATS = ${JSON.stringify(CATEGORIES)};
const FASES = ${JSON.stringify(FASES)};
const KICK = ${aguja.kick}, K = ${aguja.rigidez}, C = ${aguja.amortiguacion};
const CX = ${JSON.stringify(CX)};
const HANG = ${HANG_Z}, DROP_X = ${DROP_X}, FLOOR = ${CRATE_FLOOR};
const TROLLEY_Z = ${TROLLEY.z}, CARD_Y = ${CARD_Y};
const PICK_Z = ${BIN_Z + 1.2};
const binXOf = (col) => CX[col];
const stackZOf = (i) => FLOOR + 1.6 * i;
const DIAL = ${JSON.stringify(DIAL)}, DIAL_R = ${DIAL_R}, DIAL_TOP = ${DIAL_TOP};
const needleAt = ${needleFn};

const stage = document.querySelector(".iso-stage");
const svg = stage.querySelector("svg");
const carro = svg.querySelector('[data-part="carro"]');
const tarjeta = svg.querySelector('[data-part="tarjeta"]');
const mast = svg.querySelector('[data-part="mast"]');
const needle = svg.querySelector('[data-part="needle"]');
const stackEl = svg.querySelector('[data-part="stack"]');
const ledsEl = svg.querySelector('[data-part="leds"]');
const readout = document.querySelector("[data-readout]");
const still = matchMedia("(prefers-reduced-motion: reduce)");

let sel = ${SEL0}, deposits = 0, stackN = 0;
let phase = 4, tPhase = 0, deposited = false;
let cardX = binXOf(sel), cardZ = PICK_Z;
let tX = cardX, tZ = cardZ, visible = false, frame = 0, last = 0, touring = !still.matches, idleTimer = 0;
let aguja = { a: 0, v: 0 };

function updateReadout() {
  const c = CATS[sel];
  const text = c.name + " · " + c.n + " skills · prestadas: " + deposits;
  if (readout.textContent !== text) readout.textContent = text;
  stage.setAttribute("aria-valuetext", text);
}
function drawLeds() {
  ledsEl.innerHTML = CATS.map((c, i) =>
    dotsSvg(pointsAt([[binXOf(i), -55.4, ${BIN_Z + BIN_H + 3}]], P), { size: i === sel ? 1.6 : 0.7, tone: i === sel ? "hi" : "lo", pulse: i === sel })
  ).join("");
}
function drawStack() {
  const parts = [];
  const n = Math.min(stackN, 4);
  for (let i = 0; i < n; i++) {
    const plan = { x: 218, y: -48, w: 32, d: 20, r: 1 };
    const z = stackZOf(i);
    parts.push(solidSvg(slabOf(plan, z, 1.4, P, 4, 0.4), { tone: "hi", crease: "lo" }));
    parts.push(lineSvg(planOutline(insetPlan(plan, 2), z + 1.4, P, 4), { tone: "lo" }));
  }
  stackEl.innerHTML = parts.join("");
}
function drawMast() {
  if (tarjeta.style.display === "none") { mast.innerHTML = ""; return; }
  const top = cardZ + 11.6;
  mast.innerHTML = solidSvg(cylinder(cardX, -42, 1.1, top, Math.max(0, TROLLEY_Z - top), P, 12), { tone: "mid", crease: "none" });
}
function draw() {
  carro.setAttribute("transform", translateAlong(P, [cardX, 0, 0]));
  tarjeta.setAttribute("transform", translateAlong(P, [cardX, 0, cardZ]));
  drawMast();
  needle.setAttribute("d", needleAt(aguja.a));
}
function deposit() {
  deposited = true;
  stackN += 1; deposits += 1;
  drawStack();
  tarjeta.style.display = "none";
  aguja.v += KICK;
  updateReadout();
}
function dispatch(i) {
  sel = i; updateReadout(); drawLeds();
  phase = 0; tPhase = 0; deposited = false;
  tX = binXOf(sel); tZ = PICK_Z;
  if (still.matches) {
    cardX = DROP_X; cardZ = stackZOf(stackN); draw();
    deposit(); phase = 4; tPhase = 0;
  } else {
    tarjeta.style.display = "";
  }
}
function select(i) { if (i !== sel) { sel = i; updateReadout(); drawLeds(); } }
function poke() {
  touring = false;
  clearTimeout(idleTimer);
  idleTimer = setTimeout(() => { touring = !still.matches; run(); }, 5200);
}

function tick(now) {
  const dt = last ? Math.min((now - last) / 1000, 1 / 30) : 1 / 60;
  last = now;
  const f = FASES[phase];
  tPhase += dt;
  if (f.name === "buscar") { tX = binXOf(sel); tZ = PICK_Z; if (tPhase >= f.dur) { phase = 1; tPhase = 0; } }
  else if (f.name === "levantar") { tZ = HANG; if (tPhase >= f.dur) { phase = 2; tPhase = 0; } }
  else if (f.name === "llevar") { tX = DROP_X; if (tPhase >= f.dur) { phase = 3; tPhase = 0; } }
  else if (f.name === "soltar") {
    tZ = stackZOf(stackN);
    if (!deposited && Math.abs(tX - cardX) < 1 && Math.abs(tZ - cardZ) < 1) deposit();
    if (tPhase >= f.dur && deposited) { phase = 4; tPhase = 0; }
  }
  else if (f.name === "reposo") {
    if (tPhase >= f.dur && touring) dispatch((sel + 1) % CATS.length);
  }
  cardX += (tX - cardX) * (1 - Math.exp(-dt / 0.22));
  cardZ += (tZ - cardZ) * (1 - Math.exp(-dt / 0.26));
  if (Math.abs(tX - cardX) < 0.02) cardX = tX;
  if (Math.abs(tZ - cardZ) < 0.02) cardZ = tZ;
  aguja.v += ((0 - aguja.a) * K - aguja.v * C) * dt;
  aguja.a += aguja.v * dt;
  if (Math.abs(aguja.a) < 0.004 && Math.abs(aguja.v) < 0.004) { aguja.a = 0; aguja.v = 0; }
  draw();
  const quiet = phase === 4 && cardX === tX && cardZ === tZ && aguja.v === 0;
  frame = visible && !quiet ? requestAnimationFrame(tick) : 0;
}
const run = () => { if (!frame && visible) { last = 0; frame = requestAnimationFrame(tick); } };

svg.querySelectorAll('[data-hit="bin"]').forEach((el) => {
  const i = +el.dataset.bin;
  el.addEventListener("pointerenter", () => { select(i); poke(); });
  el.addEventListener("click", () => { select(i); poke(); dispatch(i); });
});
svg.querySelector('[data-hit="knob"]').addEventListener("click", () => { poke(); dispatch(sel); });
stage.addEventListener("keydown", (event) => {
  let to = null;
  if (event.key === "ArrowRight" || event.key === "ArrowUp") to = (sel + CATS.length - 1) % CATS.length;
  if (event.key === "ArrowLeft" || event.key === "ArrowDown") to = (sel + 1) % CATS.length;
  if (event.key === "Home") to = 0;
  if (event.key === "End") to = CATS.length - 1;
  if (event.key === "Enter" || event.key === " ") to = sel;
  if (to === null) return;
  event.preventDefault();
  select(to); poke();
  if (event.key === "Enter" || event.key === " ") dispatch(to);
});
new IntersectionObserver((entries) => {
  visible = entries[entries.length - 1].isIntersecting;
  if (visible) run();
}, { rootMargin: "120px 0px" }).observe(stage);
if (still.matches) touring = false;
updateReadout(); drawLeds(); drawStack(); draw();
setTimeout(() => { if (touring) dispatch(sel); }, 1400);
`;

// ---------------------------------------------------------------- página
const iniciales = CATEGORIES[SEL0];
const body2 = k.plateHtml({
  fig: "Fig 1",
  title: "El pañol de skills",
  hint: "Pulsa una balda · ←/→ elige · Enter envía",
  readout: `${iniciales.name} · ${iniciales.n} skills · prestadas: 0`,
  keys: [
    { mark: "lit", label: "La tarjeta-skill en tránsito: una skill viajando del pañol al proyecto" },
    { mark: "raised", label: `Las 8 baldas de categorías con su número real de skills (${TOTAL} en total)` },
  ],
  caption:
    `El repositorio es un pañol de skills para agentes de código. Las ${TOTAL} herramientas esperan en 8 baldas por categoría — desarrollo 9, herramientas 5, marketing 9, meta 4, replica 11, toolkits 1, tradingview 6, github 1 — y cada balda lleva su número grabado en una placa. Antes de prestar, el validador (python tests/validar_skills.py) revisa la tarjeta y su aguja solo descansa en 0 errores: es la exigencia del repo. Un proyecto pyme pide la suya con \`npx skills add ${REPO}\` y la caja se la queda.`,
  body: `<div class="iso-stage" tabindex="0" role="group" aria-label="Pañol de skills: pulsa una balda para pedir una skill; flechas para elegir, Enter para enviar" aria-valuemin="1" aria-valuemax="8" aria-valuenow="${SEL0 + 1}">${svgBody}</div>`,
});

const file = join(HERE, theme === "light" ? "panol-skills-light.html" : "panol-skills.html");
writeFileSync(file, k.pageHtml({ title: "El pañol de skills", theme, body: body2, script: kitScript() + live }));
console.log("wrote", file);
