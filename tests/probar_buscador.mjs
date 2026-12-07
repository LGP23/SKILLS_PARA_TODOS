// Prueba de comportamiento del buscador de la web (simulación mínima de DOM).
// Ejecutar:  node tests/probar_buscador.mjs   (desde la raíz del repo)
import { readFileSync } from "node:fs";

const RAIZ = new URL("..", import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, "$1");

function fakeClassList() {
  const set = new Set();
  return {
    toggle(cls, on) { on ? set.add(cls) : set.delete(cls); },
    add(c) { set.add(c); },
    remove(c) { set.delete(c); },
    contains(c) { return set.has(c); },
    get _set() { return set; },
  };
}

function tarjeta(busca, cat, usos) {
  return { dataset: { busca, cat, usos }, classList: fakeClassList() };
}

const tarjetas = [
  tarjeta("propuesta-pyme desarrollo preparar propuestas publicar-una-web", "desarrollo", "preparar-propuestas publicar-una-web"),
  tarjeta("browser-qa desarrollo qa de webs desplegadas probar-que-funciona", "desarrollo", "probar-que-funciona"),
  tarjeta("reelmimic marketing recrea el estilo de un reel hacer-marketing", "marketing", "hacer-marketing"),
  tarjeta("tdd-workflow desarrollo test driven development probar-que-funciona", "desarrollo", "probar-que-funciona"),
];

const chips = [
  { dataset: { filtro: "todas" }, classList: fakeClassList(), listeners: {} },
  { dataset: { filtro: "desarrollo" }, classList: fakeClassList(), listeners: {} },
  { dataset: { filtro: "marketing" }, classList: fakeClassList(), listeners: {} },
];
const objetivos = [
  { dataset: { objetivo: "todos" }, classList: fakeClassList(), listeners: {} },
  { dataset: { objetivo: "probar-que-funciona" }, classList: fakeClassList(), listeners: {} },
  { dataset: { objetivo: "hacer-marketing" }, classList: fakeClassList(), listeners: {} },
];
for (const c of [...chips, ...objetivos]) {
  c.addEventListener = (ev, fn) => { c.listeners[ev] = fn; };
  c.classList.add("activo");
}

const contador = { textContent: "" };
const vacio = { classList: fakeClassList(), listeners: {} };
const entrada = {
  value: "",
  listeners: {},
  addEventListener(ev, fn) { this.listeners[ev] = fn; },
};

globalThis.document = {
  getElementById(id) {
    if (id === "buscar") return entrada;
    if (id === "grid") return { querySelectorAll: () => tarjetas };
    if (id === "contador") return contador;
    if (id === "sin-resultados") return vacio;
    return null;
  },
  querySelectorAll(sel) {
    if (sel === "#chips .chip") return chips;
    if (sel === "#objetivos .objetivo") return objetivos;
    return [];
  },
};

eval(readFileSync(RAIZ + "/web/buscar.js", "utf-8"));

function escribir(texto) { entrada.value = texto; entrada.listeners["input"](); }
function estado() { return tarjetas.map(t => (t.classList._set.has("oculta") ? "0" : "V")).join(""); }
function asertar(nombre, condicion) { console.log((condicion ? "OK  " : "FALLO ") + nombre); if (!condicion) process.exitCode = 1; }

// búsqueda por una palabra
escribir("marketing");
asertar("'marketing' deja solo reelmimic", estado() === "00V0");
// búsqueda por VARIAS palabras en desorden: el fallo original del usuario
escribir("qa web desplegadas");
asertar("'qa web desplegadas' encuentra browser-qa (palabras sueltas)", estado() === "0V00");
// sin resultados -> mensaje visible
escribir("zzz");
asertar("sin resultados oculta todas", estado() === "0000");
asertar("mensaje de sin resultados visible", !vacio.classList._set.has("oculta"));
// limpiar
escribir("");
asertar("caja vacía muestra todas", estado() === "VVVV");
asertar("mensaje de sin resultados oculto", vacio.classList._set.has("oculta"));
// objetivo: probar que funciona
objetivos[1].listeners.click();
asertar("objetivo 'probar que funciona' deja browser-qa y tdd-workflow", estado() === "0V0V");
// combinar objetivo + balda marketing
chips[2].listeners.click();
asertar("objetivo probar + balda marketing = 0", estado() === "0000");
objetivos[0].listeners.click();
asertar("objetivo todas + balda marketing = reelmimic", estado() === "00V0");
chips[0].listeners.click();
asertar("todo limpio = 4", estado() === "VVVV");

console.log(process.exitCode ? "HAY FALLOS" : "TODAS LAS PRUEBAS EN VERDE");
