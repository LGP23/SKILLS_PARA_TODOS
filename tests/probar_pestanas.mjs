// Prueba de comportamiento de pestanas.js (simulación mínima de DOM).
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const RAIZ = join(dirname(fileURLToPath(import.meta.url)), "..");

function fakeClassList() {
  const set = new Set();
  return {
    toggle(cls, on) { on ? set.add(cls) : set.delete(cls); },
    add(c) { set.add(c); },
    contains(c) { return set.has(c); },
    get _set() { return set; },
  };
}

const nombres = ["clonado-app", "marketing-universo", "negocio-pyme", "rutina-trading"];
const botones = nombres.map((n, i) => {
  const cl = fakeClassList();
  if (i === 0) cl.add("activo");
  return { dataset: { panel: "pipeline-" + n }, classList: cl, listeners: {} };
});
const paneles = nombres.map((n, i) => {
  const cl = fakeClassList();
  if (i !== 0) cl.add("oculto");
  return { dataset: { panel: "pipeline-" + n }, classList: cl };
});
for (const b of botones) b.addEventListener = (ev, fn) => { b.listeners[ev] = fn; };

const ids = Object.fromEntries(paneles.map(p => [p.dataset.panel, p]));
globalThis.document = {
  getElementById(id) {
    if (id === "pestanas-pipelines") return { querySelectorAll: () => botones };
    return ids[id] || null;
  },
};

eval(readFileSync(RAIZ + "/web/pestanas.js", "utf-8"));

function estado() {
  return botones.map(b => (b.classList._set.has("activo") ? "A" : "-")).join("")
    + " / " + paneles.map(p => (p.classList._set.has("oculto") ? "0" : "V")).join("");
}
function asertar(nombre, condicion) { console.log((condicion ? "OK  " : "FALLO ") + nombre); if (!condicion) process.exitCode = 1; }

asertar("inicio: primer botón activo y solo su panel visible", estado() === "A--- / V000");
botones[2].listeners.click();
asertar("clic en rutina-trading: botón activo y solo su panel visible", estado() === "--A- / 00V0");
botones[0].listeners.click();
asertar("vuelta al primero", estado() === "A--- / V000");
console.log(process.exitCode ? "HAY FALLOS" : "TODAS LAS PRUEBAS EN VERDE");
