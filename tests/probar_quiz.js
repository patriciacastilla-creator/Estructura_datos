// Prueba las plantillas y el armado de preguntas de docs/assets/quiz.js en Node (sin navegador).
const path = require("path"), fs = require("fs"), vm = require("vm");
const base = path.join(__dirname, "..", "docs", "assets");
const store = {};
const win = { localStorage: { getItem: k => store[k] ?? null, setItem: (k, v) => { store[k] = v; } } };
win.window = win; win.globalThis = win;
win.document = { readyState: "complete", getElementById: () => null, addEventListener() {} };
win.localStorage = win.localStorage;
win.navigator = {};
const ctx = vm.createContext(Object.assign(win, { console, Math, JSON, Object, Array, String, Number, parseFloat, isNaN, Set, Date, Infinity }));
for (const f of ["algos.js", "banco.js", "quiz.js"]) vm.runInContext(fs.readFileSync(path.join(base, f), "utf8"), ctx, { filename: f });
const Q = ctx.window.QUIZ;
let errores = 0, total = 0;
const bad = m => { errores++; if (errores < 15) console.log("ERROR:", m); };

// 1) cada plantilla, muchas semillas: no falla, respuesta propia es correcta, una respuesta absurda es incorrecta
for (const p of Q.PLANTILLAS) {
  for (let s = 1; s <= 400; s++) {
    total++;
    let q;
    try { q = Object.assign({ id: p.id }, p.gen(new Q.Azar(s * 7919))); } catch (e) { bad(p.id + " seed " + s + " lanzó " + e.message); continue; }
    if (/undefined|NaN|\[object/.test(q.texto + q.expl)) bad(p.id + " seed " + s + " texto con undefined/NaN: " + q.texto.slice(0, 120));
    let entrada;
    if (q.tipo === "seq") entrada = q.resp.join(", ");
    else if (q.tipo === "num") entrada = String(q.resp).replace(".", ",");
    else entrada = q.resp;
    if (!Q.corregir(q, entrada)) bad(p.id + " seed " + s + " su propia respuesta '" + entrada + "' no corrige como correcta");
    if (q.tipo !== "texto" && Q.corregir(q, "zzz")) bad(p.id + " acepta basura");
    if (q.tipo === "seq" && q.resp.length === 0) bad(p.id + " seq vacía");
  }
}
// 2) el banco fijo: la correcta se acepta, una incorrecta no
for (const b of Q.BANCO) {
  total++;
  if (b.formato === "texto") {
    const q = { tipo: "texto", acepta: b.acepta };
    for (const a of b.acepta) if (!Q.corregir(q, a)) bad(b.id + " no acepta '" + a + "'");
    if (Q.corregir(q, "xyz123")) bad(b.id + " acepta basura");
  } else if (b.opciones.length < 2) bad(b.id + " opciones");
}
// 3) armado: todas las configuraciones, sin repetir plantilla/banco dentro de un intento; reintento trae otras
for (const bloque of [0, 1, 2, 3, 4, 5, 6]) for (const nivel of [0, 1, 2, 3]) for (const cantidad of [10, 15, 20]) {
  for (const k of Object.keys(store)) delete store[k];
  const a = Q.armarPreguntas({ bloque, nivel, cantidad }, new Q.Azar(bloque * 100 + nivel * 10 + cantidad));
  total++;
  if (a.length !== cantidad && !(nivel && a.length > 0)) bad(`config ${bloque}/${nivel}/${cantidad} dio ${a.length}`);
  const ids = a.map(x => x.id);
  if (new Set(ids).size !== ids.length) bad(`config ${bloque}/${nivel}/${cantidad} repite ids`);
  if (bloque && a.some(x => x.bloque !== bloque)) bad(`config ${bloque}/${nivel}/${cantidad} trae otro bloque`);
  if (nivel === 0) { const niv = a.map(x => x.nivel); if (niv.join() !== niv.slice().sort().join()) bad("progresivo desordenado"); }
  const b = Q.armarPreguntas({ bloque, nivel, cantidad }, new Q.Azar(999 + bloque));
  const fijas1 = new Set(a.filter(x => x.origen === "banco").map(x => x.id));
  const rep = b.filter(x => x.origen === "banco" && fijas1.has(x.id)).length;
  if (rep > 0 && bloque) { /* con pocas fijas por bloque puede repetirse solo si se agotó el banco */
    const disp = Q.BANCO.filter(q => q.bloque === bloque && (nivel === 0 || q.nivel === nivel)).length;
    if (disp >= 2 * fijas1.size) bad(`reintento ${bloque}/${nivel}/${cantidad} repitió ${rep} fijas habiendo ${disp}`);
  }
}
const porBloque = {}; Q.BANCO.forEach(q => { const k = q.bloque + "-n" + q.nivel; porBloque[k] = (porBloque[k] || 0) + 1; });
const porPl = {}; Q.PLANTILLAS.forEach(q => { const k = q.bloque + "-n" + q.nivel; porPl[k] = (porPl[k] || 0) + 1; });
console.log("banco fijo por bloque-nivel:", JSON.stringify(porBloque));
console.log("plantillas por bloque-nivel:", JSON.stringify(porPl));
console.log(`pruebas: ${total}, errores: ${errores}`);
process.exit(errores ? 1 : 0);
