/* Algoritmos puros usados por la práctica dinámica para CALCULAR las respuestas correctas.
   Cada función tiene su equivalente en generador/estructuras.py; tests/cruzar_js.py compara ambas
   implementaciones sobre miles de casos aleatorios. */
(function (root) {
  "use strict";
  const ALG = {};

  /* ---------------------------------------------------------- ÁRBOLES BINARIOS */
  ALG.bstInsert = function (raiz, v) {
    const nuevo = { v: v, l: null, r: null };
    if (raiz === null) return nuevo;
    let act = raiz;
    for (;;) {
      if (v === act.v) return raiz;
      if (v < act.v) { if (act.l === null) { act.l = nuevo; return raiz; } act = act.l; }
      else { if (act.r === null) { act.r = nuevo; return raiz; } act = act.r; }
    }
  };
  ALG.bstBuild = function (vals) {
    let r = null;
    for (const v of vals) r = ALG.bstInsert(r, v);
    return r;
  };
  ALG.preorder = n => n === null ? [] : [n.v].concat(ALG.preorder(n.l), ALG.preorder(n.r));
  ALG.inorder = n => n === null ? [] : ALG.inorder(n.l).concat([n.v], ALG.inorder(n.r));
  ALG.postorder = n => n === null ? [] : ALG.postorder(n.l).concat(ALG.postorder(n.r), [n.v]);
  ALG.levelorder = function (n) {
    if (n === null) return [];
    const res = [], cola = [n];
    while (cola.length) {
      const x = cola.shift();
      res.push(x.v);
      if (x.l) cola.push(x.l);
      if (x.r) cola.push(x.r);
    }
    return res;
  };
  ALG.height = n => n === null ? -1 : 1 + Math.max(ALG.height(n.l), ALG.height(n.r));
  ALG.leaves = n => n === null ? [] : (n.l === null && n.r === null ? [n.v] : ALG.leaves(n.l).concat(ALG.leaves(n.r)));
  ALG.count = n => n === null ? 0 : 1 + ALG.count(n.l) + ALG.count(n.r);
  ALG.bstPath = function (raiz, v) {
    const path = [];
    let act = raiz;
    while (act !== null) {
      path.push(act.v);
      if (v === act.v) return { found: true, path: path };
      act = v < act.v ? act.l : act.r;
    }
    return { found: false, path: path };
  };
  function minNode(n) { while (n.l !== null) n = n.l; return n; }
  function maxNode(n) { while (n.r !== null) n = n.r; return n; }
  ALG.bstDelete = function (n, v, modo) {
    if (n === null) return null;
    if (v < n.v) n.l = ALG.bstDelete(n.l, v, modo);
    else if (v > n.v) n.r = ALG.bstDelete(n.r, v, modo);
    else {
      if (n.l === null) return n.r;
      if (n.r === null) return n.l;
      if (modo === "sucesor") { const s = minNode(n.r); n.v = s.v; n.r = ALG.bstDelete(n.r, s.v, modo); }
      else { const p = maxNode(n.l); n.v = p.v; n.l = ALG.bstDelete(n.l, p.v, modo); }
    }
    return n;
  };
  ALG.isBst = function (n, lo, hi) {
    if (lo === undefined) lo = -Infinity;
    if (hi === undefined) hi = Infinity;
    if (n === null) return true;
    return lo < n.v && n.v < hi && ALG.isBst(n.l, lo, n.v) && ALG.isBst(n.r, n.v, hi);
  };
  ALG.clone = n => n === null ? null : { v: n.v, l: ALG.clone(n.l), r: ALG.clone(n.r) };

  /* ------------------------------------------------------------------- AVL */
  const hh = n => n ? n.h : 0;
  const act = n => { n.h = 1 + Math.max(hh(n.l), hh(n.r)); };
  function rotDer(y) { const x = y.l; y.l = x.r; x.r = y; act(y); act(x); return x; }
  function rotIzq(x) { const y = x.r; x.r = y.l; y.l = x; act(x); act(y); return y; }
  function avlIns(n, v, log) {
    if (n === null) return { v: v, l: null, r: null, h: 1 };
    if (v < n.v) n.l = avlIns(n.l, v, log);
    else if (v > n.v) n.r = avlIns(n.r, v, log);
    else return n;
    act(n);
    const fb = hh(n.l) - hh(n.r);
    if (fb > 1) {
      if (v < n.l.v) { log.push(["LL", n.v]); return rotDer(n); }
      log.push(["LR", n.v]); n.l = rotIzq(n.l); return rotDer(n);
    }
    if (fb < -1) {
      if (v > n.r.v) { log.push(["RR", n.v]); return rotIzq(n); }
      log.push(["RL", n.v]); n.r = rotDer(n.r); return rotIzq(n);
    }
    return n;
  }
  ALG.avlBuild = function (vals) {
    let r = null; const log = [];
    for (const v of vals) r = avlIns(r, v, log);
    return { root: r, log: log };
  };
  /* Rotaciones totales (una simple = 1, una doble = 2) */
  ALG.avlRotaciones = function (vals) {
    const log = ALG.avlBuild(vals).log;
    return log.reduce((s, e) => s + (e[0] === "LL" || e[0] === "RR" ? 1 : 2), 0);
  };
  ALG.balanceFactor = n => ALG.height(n.l) - ALG.height(n.r);
  /* Caso de desbalance al insertar a, b, c en un árbol vacío */
  ALG.avlCaso = function (a, b, c) {
    const log = ALG.avlBuild([a, b, c]).log;
    return log.length ? log[0][0] : "ninguno";
  };

  /* ------------------------------------------------------------------ HEAP */
  function subir(a, i, menor) {
    while (i > 0) {
      const p = (i - 1) >> 1;
      if (menor ? a[i] < a[p] : a[i] > a[p]) { const t = a[i]; a[i] = a[p]; a[p] = t; i = p; } else break;
    }
  }
  function bajar(a, i, n, menor) {
    for (;;) {
      let m = i;
      const h = 2 * i + 1;
      for (const c of [h, h + 1]) if (c < n && (menor ? a[c] < a[m] : a[c] > a[m])) m = c;
      if (m === i) return;
      const t = a[i]; a[i] = a[m]; a[m] = t; i = m;
    }
  }
  ALG.heapInsert = function (a, v, menor) { const b = a.slice(); b.push(v); subir(b, b.length - 1, menor); return b; };
  ALG.heapExtract = function (a, menor) {
    const b = a.slice(); const raiz = b[0]; const ult = b.pop();
    if (b.length) { b[0] = ult; bajar(b, 0, b.length, menor); }
    return { raiz: raiz, heap: b };
  };
  ALG.heapBuild = function (a, menor) {
    const b = a.slice();
    for (let i = (b.length >> 1) - 1; i >= 0; i--) bajar(b, i, b.length, menor);
    return b;
  };
  ALG.heapSortSteps = function (a) { /* arreglo tras construir el max-heap y hacer k extracciones: devuelve estados */
    const b = ALG.heapBuild(a, false); const estados = [b.slice()];
    for (let fin = b.length - 1; fin > 0; fin--) {
      const t = b[0]; b[0] = b[fin]; b[fin] = t; bajar(b, 0, fin, false); estados.push(b.slice());
    }
    return estados;
  };

  /* ------------------------------------------------------------------ HASH */
  ALG.hashOpen = function (m, keys, modo) {
    const tabla = new Array(m).fill(null); const sondeos = [];
    for (const k of keys) {
      const h = k % m, h2 = 1 + (k % (m - 1)); let colocado = false;
      for (let i = 0; i < m; i++) {
        let pos;
        if (modo === "lineal") pos = (h + i) % m;
        else if (modo === "cuadratico") pos = (h + i * i) % m;
        else pos = (h + i * h2) % m;
        if (tabla[pos] === null) { tabla[pos] = k; sondeos.push(i + 1); colocado = true; break; }
      }
      if (!colocado) sondeos.push(null);
    }
    return { table: tabla, probes: sondeos };
  };
  ALG.hashChain = function (m, keys) {
    const t = []; for (let i = 0; i < m; i++) t.push([]);
    for (const k of keys) t[k % m].push(k);
    return t;
  };

  /* ---------------------------------------------------------------- GRAFOS */
  ALG.adj = function (edges, dirigido) {
    const g = {};
    for (const e of edges) {
      const u = e[0], v = e[1], w = e.length > 2 ? e[2] : 1;
      if (!(u in g)) g[u] = []; if (!(v in g)) g[v] = [];
      g[u].push([v, w]);
      if (!dirigido) g[v].push([u, w]);
    }
    for (const u in g) g[u].sort((a, b) => a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : a[1] - b[1]);
    return g;
  };
  ALG.bfs = function (g, s) {
    const visto = new Set([s]), orden = [], cola = [s], dist = {}; dist[s] = 0;
    while (cola.length) {
      const u = cola.shift(); orden.push(u);
      for (const [v] of g[u]) if (!visto.has(v)) { visto.add(v); dist[v] = dist[u] + 1; cola.push(v); }
    }
    return { order: orden, dist: dist };
  };
  ALG.dfs = function (g, s) {
    const visto = new Set(), orden = [];
    (function rec(u) { visto.add(u); orden.push(u); for (const [v] of g[u]) if (!visto.has(v)) rec(v); })(s);
    return orden;
  };
  ALG.components = function (vertices, edges) {
    const g = ALG.adj(edges, false); for (const v of vertices) if (!(v in g)) g[v] = [];
    const visto = new Set(); let c = 0;
    for (const v of vertices.slice().sort()) {
      if (visto.has(v)) continue; c++;
      for (const x of ALG.dfs(g, v)) visto.add(x);
    }
    return c;
  };
  ALG.hasCycleUndirected = function (vertices, edges) {
    return edges.length > vertices.length - ALG.components(vertices, edges);
  };
  ALG.dijkstra = function (vertices, edges, s, dirigido) {
    const g = ALG.adj(edges, dirigido); for (const v of vertices) if (!(v in g)) g[v] = [];
    const dist = {}, cerrado = new Set(), orden = [];
    for (const v of vertices) dist[v] = Infinity; dist[s] = 0;
    for (;;) {
      let mejor = null;
      for (const v of vertices.slice().sort()) {
        if (cerrado.has(v) || dist[v] === Infinity) continue;
        if (mejor === null || dist[v] < dist[mejor]) mejor = v;
      }
      if (mejor === null) break;
      cerrado.add(mejor); orden.push(mejor);
      for (const [v, w] of g[mejor]) if (dist[mejor] + w < dist[v]) dist[v] = dist[mejor] + w;
    }
    return { dist: dist, order: orden };
  };
  function ufFind(p, x) { while (p[x] !== x) { p[x] = p[p[x]]; x = p[x]; } return x; }
  ALG.kruskal = function (vertices, edges) {
    const p = {}; for (const v of vertices) p[v] = v;
    const orden = edges.slice().sort((a, b) => a[2] - b[2] || (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0) || (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0));
    let total = 0; const elegidas = [];
    for (const [u, v, w] of orden) {
      const ru = ufFind(p, u), rv = ufFind(p, v);
      if (ru !== rv) { p[rv] = ru; total += w; elegidas.push([u, v, w]); }
    }
    return { total: total, edges: elegidas };
  };
  ALG.topo = function (vertices, edges) {
    const g = {}, grado = {};
    for (const v of vertices) { g[v] = []; grado[v] = 0; }
    for (const [u, v] of edges) { g[u].push(v); grado[v]++; }
    const cand = vertices.filter(v => grado[v] === 0).sort(); const orden = [];
    while (cand.length) {
      cand.sort(); const u = cand.shift(); orden.push(u);
      for (const v of g[u]) { grado[v]--; if (grado[v] === 0) cand.push(v); }
    }
    return orden.length === vertices.length ? orden : null;
  };

  /* ------------------------------------------------ BÚSQUEDA / ORDENAMIENTO */
  ALG.binarySearch = function (a, x) {
    let lo = 0, hi = a.length - 1; const pasos = [];
    while (lo <= hi) {
      const mid = Math.floor((lo + hi) / 2); pasos.push(mid);
      if (a[mid] === x) return { index: mid, steps: pasos };
      if (a[mid] < x) lo = mid + 1; else hi = mid - 1;
    }
    return { index: -1, steps: pasos };
  };
  ALG.bubblePasses = function (a, k) {
    const b = a.slice();
    for (let p = 0; p < Math.min(k, b.length - 1); p++)
      for (let j = 0; j < b.length - 1 - p; j++) if (b[j] > b[j + 1]) { const t = b[j]; b[j] = b[j + 1]; b[j + 1] = t; }
    return b;
  };
  ALG.selectionPasses = function (a, k) {
    const b = a.slice();
    for (let i = 0; i < Math.min(k, b.length - 1); i++) {
      let m = i; for (let j = i + 1; j < b.length; j++) if (b[j] < b[m]) m = j;
      const t = b[i]; b[i] = b[m]; b[m] = t;
    }
    return b;
  };
  ALG.insertionPasses = function (a, k) {
    const b = a.slice();
    for (let i = 1; i < Math.min(k + 1, b.length); i++) {
      const x = b[i]; let j = i - 1;
      while (j >= 0 && b[j] > x) { b[j + 1] = b[j]; j--; }
      b[j + 1] = x;
    }
    return b;
  };
  ALG.inversions = function (a) { let c = 0; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] > a[j]) c++; return c; };
  ALG.insertionComparisons = function (a) {
    const b = a.slice(); let c = 0;
    for (let i = 1; i < b.length; i++) {
      const x = b[i]; let j = i - 1;
      while (j >= 0) { c++; if (b[j] > x) { b[j + 1] = b[j]; j--; } else break; }
      b[j + 1] = x;
    }
    return c;
  };
  ALG.lomuto = function (a) {
    const b = a.slice(); const piv = b[b.length - 1]; let i = -1;
    for (let j = 0; j < b.length - 1; j++) if (b[j] <= piv) { i++; const t = b[i]; b[i] = b[j]; b[j] = t; }
    const t = b[i + 1]; b[i + 1] = b[b.length - 1]; b[b.length - 1] = t;
    return { array: b, pivot: i + 1 };
  };
  ALG.mergeSortComparisons = function (a) {
    if (a.length <= 1) return { sorted: a.slice(), comps: 0 };
    const m = a.length >> 1;
    const L = ALG.mergeSortComparisons(a.slice(0, m)), R = ALG.mergeSortComparisons(a.slice(m));
    const res = []; let i = 0, j = 0, c = 0;
    while (i < L.sorted.length && j < R.sorted.length) { c++; if (L.sorted[i] <= R.sorted[j]) res.push(L.sorted[i++]); else res.push(R.sorted[j++]); }
    while (i < L.sorted.length) res.push(L.sorted[i++]);
    while (j < R.sorted.length) res.push(R.sorted[j++]);
    return { sorted: res, comps: L.comps + R.comps + c };
  };

  /* ----------------------------------------------------------------- VARIOS */
  ALG.dynamicArrayCopies = function (n) {
    let cap = 1, tam = 0, copias = 0;
    for (let i = 0; i < n; i++) { if (tam === cap) { copias += tam; cap *= 2; } tam++; }
    return copias;
  };
  ALG.fibCalls = n => n < 2 ? 1 : 1 + ALG.fibCalls(n - 1) + ALG.fibCalls(n - 2);
  ALG.fib = function (n) { let a = 0, b = 1; for (let i = 0; i < n; i++) { const t = a + b; a = b; b = t; } return a; };
  ALG.gcdCalls = function (a, b) { return b === 0 ? 1 : 1 + ALG.gcdCalls(b, a % b); };
  ALG.simulate = function (ops, tipo) {
    const est = [], sal = [];
    for (const op of ops) {
      if (op[0] === "i") est.push(op[1]);
      else sal.push(tipo === "pila" ? est.pop() : est.shift());
    }
    return { out: sal, rest: est };
  };
  ALG.postfix = function (tokens) {
    const p = [];
    for (const t of tokens) {
      if (["+", "-", "*"].includes(t)) { const b = p.pop(), a = p.pop(); p.push(t === "+" ? a + b : t === "-" ? a - b : a * b); }
      else p.push(parseInt(t, 10));
    }
    return p[0];
  };
  ALG.circularQueue = function (cap, ops) {
    let frente = 0, cant = 0;
    for (const op of ops) {
      if (op === "e" && cant < cap) cant++;
      else if (op === "d" && cant > 0) { frente = (frente + 1) % cap; cant--; }
    }
    return { front: frente, next: (frente + cant) % cap, count: cant };
  };
  /* ¿Se puede obtener `salida` apilando 1..n en orden y desapilando en algún momento? */
  ALG.stackPermutation = function (entrada, salida) {
    const pila = []; let i = 0;
    for (const x of salida) {
      while ((pila.length === 0 || pila[pila.length - 1] !== x) && i < entrada.length) pila.push(entrada[i++]);
      if (pila.length === 0 || pila[pila.length - 1] !== x) return false;
      pila.pop();
    }
    return true;
  };
  ALG.trieNodes = function (palabras) {
    const prefijos = new Set();
    for (const p of palabras) for (let i = 1; i <= p.length; i++) prefijos.add(p.slice(0, i));
    return prefijos.size;
  };
  ALG.triePrefix = function (palabras, pref) { return Array.from(new Set(palabras)).filter(p => p.startsWith(pref)).sort(); };
  ALG.btreeMaxHeight = function (t, n) { let h = 0; while (2 * Math.pow(t, h + 1) <= n + 1) h++; return h; };
  ALG.rowMajor = (i, j, cols) => i * cols + j;
  ALG.masterCase = function (a, b, d) {
    const bd = Math.pow(b, d);
    if (a < bd) return d === 0 ? "1" : (d === 1 ? "n" : "n^" + d);
    if (a === bd) return d === 0 ? "log n" : (d === 1 ? "n log n" : "n^" + d + " log n");
    const e = Math.round(Math.log(a) / Math.log(b));
    return e === 1 ? "n" : "n^" + e;
  };

  if (typeof module !== "undefined" && module.exports) module.exports = ALG;
  root.ALG = ALG;
})(typeof window !== "undefined" ? window : globalThis);
