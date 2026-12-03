/* Práctica dinámica: preguntas con datos al azar (plantillas) + banco de preguntas fijas.
   Las respuestas correctas se CALCULAN con ALG (algos.js), verificado contra Python en tests/cruzar_js.py. */
(function () {
  "use strict";
  var ALG = window.ALG;
  var BANCO = window.BANCO || [];

  /* ---------------------------------------------------------------- azar con semilla */
  function mulberry32(a) {
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function Azar(semilla) {
    var r = mulberry32(semilla);
    this.f = r;
    this.ri = function (a, b) { return a + Math.floor(r() * (b - a + 1)); };
    this.pick = function (arr) { return arr[Math.floor(r() * arr.length)]; };
    this.shuffle = function (arr) {
      var b = arr.slice();
      for (var i = b.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = b[i]; b[i] = b[j]; b[j] = t; }
      return b;
    };
    this.sample = function (arr, k) { return this.shuffle(arr).slice(0, k); };
    this.distinct = function (k, a, b) {
      var pool = []; for (var i = a; i <= b; i++) pool.push(i);
      return this.sample(pool, k);
    };
  }

  /* ---------------------------------------------------------------- utilidades de texto */
  var LET = "ABCDEFGH";
  function norm(s) {
    s = String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    s = s.replace(/²/g, "^2").replace(/³/g, "^3").replace(/ⁿ/g, "^n").replace(/\s+/g, "");
    if (/^o\(.*\)$/.test(s)) s = s.slice(2, -1);
    return s;
  }
  function tokens(s) {
    s = String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    s = s.replace(/-+>|→|⟶/g, " ");
    return (s.match(/[a-z0-9_]+/g) || []);
  }
  function mostrarSeq(a) { return a.join(", "); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function lista(a) { return a.join(", "); }
  function aristasTxt(ar, pesos) {
    return ar.map(function (e) { return pesos ? e[0] + "–" + e[1] + " (" + e[2] + ")" : e[0] + "–" + e[1]; }).join(", ");
  }

  /* constructores de respuesta */
  function seq(arr, expl, extra) { return { tipo: "seq", resp: arr.map(String), expl: expl, ayuda: (extra && extra.ayuda) || "Valores separados por comas" }; }
  function num(n, expl, tol) { return { tipo: "num", resp: n, tol: tol || 0, expl: expl, ayuda: "Un número" }; }
  function txt(display, acepta, expl, ayuda) { return { tipo: "texto", resp: display, acepta: acepta, expl: expl, ayuda: ayuda || "Tu respuesta" }; }

  /* ---------------------------------------------------------------- generadores de datos */
  function valoresArbol(R, n) { return R.sample([10,12,15,18,20,22,25,28,30,33,35,38,40,42,45,48,50,55,60,65,70,75,80,85,90], n || 7); }
  function grafoSinPeso(R, nv, extra) {
    var V = LET.slice(0, nv).split(""), ar = [], i, j;
    for (i = 1; i < nv; i++) { var p = R.ri(0, i - 1); ar.push([V[p], V[i]]); }
    var tent = 0;
    while (extra > 0 && tent++ < 60) {
      i = R.ri(0, nv - 1); j = R.ri(0, nv - 1);
      if (i === j) continue;
      var a = V[Math.min(i, j)], b = V[Math.max(i, j)];
      if (ar.some(function (e) { return (e[0] === a && e[1] === b) || (e[0] === b && e[1] === a); })) continue;
      ar.push([a, b]); extra--;
    }
    ar = ar.map(function (e) { return e[0] < e[1] ? e : [e[1], e[0]]; });
    ar.sort(function (x, y) { return x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : x[1] < y[1] ? -1 : x[1] > y[1] ? 1 : 0; });
    return { V: V, E: ar };
  }
  function grafoPesado(R, nv, extra) {
    var g = grafoSinPeso(R, nv, extra);
    g.E = g.E.map(function (e) { return [e[0], e[1], R.ri(1, 9)]; });
    return g;
  }
  function describirArbol(vals) { return "<code>" + vals.join(", ") + "</code>"; }
  function pasosDelCamino(ruta) { return ruta.join(" → "); }

  /* ================================================================ PLANTILLAS
     Cada plantilla: {id, bloque, nivel, tema, gen(R) -> {texto, tipo, resp, expl, ...}} */
  var PLANTILLAS = [];
  function P(id, bloque, nivel, tema, gen) { PLANTILLAS.push({ id: id, bloque: bloque, nivel: nivel, tema: tema, gen: gen }); }

  /* ---------- Bloque 1 */
  P("t1-matriz", 1, 1, "Memoria: matrices", function (R) {
    var f = R.ri(3, 7), c = R.ri(3, 8), i = R.ri(1, f - 1), j = R.ri(1, c - 1);
    var r = ALG.rowMajor(i, j, c);
    return Object.assign({ texto: "Una matriz de <strong>" + f + " filas × " + c + " columnas</strong> se guarda en memoria fila por fila (row-major) y las posiciones empiezan en 0. ¿En qué posición lineal está el elemento <code>M[" + i + "][" + j + "]</code>?" },
      num(r, "Posición = fila · columnas + columna = " + i + " · " + c + " + " + j + " = <strong>" + r + "</strong>. Cada fila anterior ocupa " + c + " lugares."));
  });
  P("t1-bucle-log", 1, 2, "Complejidad: bucles", function (R) {
    var n = R.ri(20, 300), i = 1, cuenta = 0;
    while (i < n) { i *= 2; cuenta++; }
    return Object.assign({ texto: "¿Cuántas veces se ejecuta el cuerpo de este bucle cuando <code>n = " + n + "</code>?<pre><code>i = 1\nmientras i &lt; n:\n    i = i * 2</code></pre>" },
      num(cuenta, "i vale 1, 2, 4, 8… hasta alcanzar o superar " + n + ". Eso ocurre tras <strong>" + cuenta + "</strong> duplicaciones (≈ log₂ n: el bucle es logarítmico)."));
  });
  P("t1-triangular", 1, 2, "Complejidad: bucles anidados", function (R) {
    var n = R.ri(5, 14), c = n * (n - 1) / 2;
    return Object.assign({ texto: "¿Cuántas veces se ejecuta <code>contar += 1</code> si <code>n = " + n + "</code>?<pre><code>para i desde 0 hasta n-1:\n    para j desde 0 hasta i-1:\n        contar += 1</code></pre>" },
      num(c, "Para i = 0,1,…," + (n - 1) + " el bucle interno hace i vueltas: 0+1+…+" + (n - 1) + " = n(n−1)/2 = <strong>" + c + "</strong>. Es O(n²)."));
  });
  P("t1-copias", 1, 2, "Arreglo dinámico", function (R) {
    var n = R.ri(9, 40), cap = 1, tam = 0, copias = 0, ev = [];
    for (var i = 0; i < n; i++) { if (tam === cap) { copias += tam; ev.push(tam); cap *= 2; } tam++; }
    return Object.assign({ texto: "Un arreglo dinámico empieza con capacidad 1 y <strong>duplica</strong> su capacidad cuando se llena (copiando todos sus elementos). Se agregan <strong>" + n + "</strong> elementos de a uno. ¿Cuántos elementos se copian en total durante los redimensionamientos?" },
      num(copias, "Se redimensiona cuando hay " + ev.join(", ") + " elementos: " + ev.join(" + ") + " = <strong>" + copias + "</strong> copias (menos de 2n: por eso agregar es O(1) amortizado)."));
  });
  P("t1-fib", 1, 3, "Recursión: árbol de llamadas", function (R) {
    var n = R.ri(4, 8), c = ALG.fibCalls(n);
    return Object.assign({ texto: "Con <code>fib(0)=0, fib(1)=1, fib(n)=fib(n-1)+fib(n-2)</code> (recursivo, sin memoización), ¿cuántas llamadas a <code>fib</code> se hacen en total al calcular <code>fib(" + n + ")</code>? (contá también la primera)" },
      num(c, "Llamadas(n) = 1 + Llamadas(n−1) + Llamadas(n−2), con Llamadas(0) = Llamadas(1) = 1. Para n = " + n + " son <strong>" + c + "</strong>. Crece como una exponencial."));
  });
  P("t1-mcd", 1, 3, "Recursión: algoritmo de Euclides", function (R) {
    var b = R.ri(3, 40), a = b + R.ri(5, 90), c = ALG.gcdCalls(a, b), pasos = [], x = a, y = b;
    while (y !== 0) { pasos.push("mcd(" + x + ", " + y + ")"); var t = x % y; x = y; y = t; }
    pasos.push("mcd(" + x + ", 0)");
    return Object.assign({ texto: "<code>mcd(a, b) = a</code> si <code>b = 0</code>; en otro caso <code>mcd(b, a mod b)</code>. ¿Cuántas llamadas (contando la inicial) se hacen para <code>mcd(" + a + ", " + b + ")</code>?" },
      num(c, "Cadena de llamadas: " + pasos.join(" → ") + ". Total: <strong>" + c + "</strong>."));
  });

  /* ---------- Bloque 2 */
  function opsPilaCola(R) {
    var ops = [], tam = 0, vals = R.sample([3, 5, 7, 8, 9, 12, 14, 21], 8), k = 0, pops = 0;
    while (ops.length < 9) {
      var quitar = tam > 0 && (R.f() < 0.4 || k >= vals.length);
      if (quitar) { ops.push(["d"]); tam--; pops++; }
      else if (k < vals.length) { ops.push(["i", vals[k++]]); tam++; }
      else break;
    }
    if (pops < 2) return opsPilaCola(R);
    return ops;
  }
  function textoOps(ops, tipo) {
    return ops.map(function (o) { return o[0] === "i" ? (tipo === "pila" ? "apilar(" : "encolar(") + o[1] + ")" : (tipo === "pila" ? "desapilar()" : "desencolar()"); }).join(", ");
  }
  P("t2-pila-sale", 2, 1, "Pilas", function (R) {
    var ops = opsPilaCola(R), r = ALG.simulate(ops, "pila");
    return Object.assign({ texto: "Una pila empieza vacía y se ejecutan, en orden: <code>" + textoOps(ops, "pila") + "</code>. ¿Qué valores devuelven los <strong>desapilar</strong>, en el orden en que ocurren?" },
      seq(r.out, "Cada desapilar saca el último valor que entró y todavía está: salen " + mostrarSeq(r.out) + "."));
  });
  P("t2-cola-sale", 2, 1, "Colas", function (R) {
    var ops = opsPilaCola(R), r = ALG.simulate(ops, "cola");
    return Object.assign({ texto: "Una cola empieza vacía y se ejecutan, en orden: <code>" + textoOps(ops, "cola") + "</code>. ¿Qué valores devuelven los <strong>desencolar</strong>, en el orden en que ocurren?" },
      seq(r.out, "Cada desencolar saca el más antiguo que sigue en la cola: salen " + mostrarSeq(r.out) + "."));
  });
  P("t2-pila-queda", 2, 2, "Pilas", function (R) {
    var ops = opsPilaCola(R), r = ALG.simulate(ops, "pila"), q = r.rest.slice().reverse();
    return Object.assign({ texto: "Una pila empieza vacía y se ejecutan: <code>" + textoOps(ops, "pila") + "</code>. ¿Qué elementos quedan al final? Escribilos <strong>del tope hacia el fondo</strong> (si no queda ninguno escribí <code>vacia</code>)." },
      q.length ? seq(q, "Quedan " + mostrarSeq(q) + " (el primero es el tope).") : txt("vacía", ["vacia", "vacio", "ninguno"], "La pila quedó vacía.", "vacia"));
  });
  P("t2-cola-queda", 2, 2, "Colas", function (R) {
    var ops = opsPilaCola(R), r = ALG.simulate(ops, "cola"), q = r.rest.slice();
    return Object.assign({ texto: "Una cola empieza vacía y se ejecutan: <code>" + textoOps(ops, "cola") + "</code>. ¿Qué elementos quedan al final? Escribilos <strong>del frente hacia el final</strong> (si no queda ninguno escribí <code>vacia</code>)." },
      q.length ? seq(q, "Quedan " + mostrarSeq(q) + " (el primero es el frente).") : txt("vacía", ["vacia", "vacio", "ninguno"], "La cola quedó vacía.", "vacia"));
  });
  P("t2-posfija", 2, 2, "Pilas: notación posfija", function (R) {
    var a = R.ri(2, 9), b = R.ri(2, 9), c = R.ri(2, 9), o1 = R.pick(["+", "-", "*"]), o2 = R.pick(["+", "-", "*"]);
    var tk = R.f() < 0.5 ? [a, b, c, o1, o2] : [a, b, o1, c, o2];
    var tks = tk.map(String), v = ALG.postfix(tks);
    return Object.assign({ texto: "Evaluá la expresión posfija <code>" + tks.join(" ") + "</code> usando una pila. ¿Cuánto da?" },
      num(v, "Se apilan los números; cada operador usa los dos últimos. Resultado: <strong>" + v + "</strong>."));
  });
  P("t2-circular", 2, 3, "Cola circular", function (R) {
    var cap = R.ri(4, 6), s = "", k = R.ri(8, 10);
    for (var i = 0; i < k; i++) s += R.f() < 0.6 ? "e" : "d";
    var r = ALG.circularQueue(cap, s.split(""));
    return Object.assign({ texto: "Cola circular de capacidad <strong>" + cap + "</strong>, vacía, con <code>frente = 0</code>. Operaciones (e = encolar, d = desencolar): <code>" + s.split("").join(" ") + "</code>. Un encolar con la cola llena o un desencolar con la cola vacía se <em>ignora</em>. ¿Cuánto valen, al final, <code>frente</code>, la posición donde se encolaría el <code>próximo</code> elemento y la <code>cantidad</code>? (en ese orden)" },
      seq([r.front, r.next, r.count], "frente = " + r.front + "; cantidad = " + r.count + "; próximo = (frente + cantidad) mod " + cap + " = " + r.next + ".", { ayuda: "frente, próximo, cantidad" }));
  });
  P("t2-permutacion", 2, 3, "Pilas: permutaciones", function (R) {
    var ent = [1, 2, 3, 4, 5], sal;
    if (R.f() < 0.5) {
      var pila = [], k = 0; sal = [];
      while (sal.length < 5) {
        if (pila.length && (R.f() < 0.5 || k >= 5)) sal.push(pila.pop()); else pila.push(ent[k++]);
      }
    } else sal = R.shuffle(ent);
    var ok = ALG.stackPermutation(ent, sal);
    return Object.assign({ texto: "Se apilan en este orden los valores <code>1, 2, 3, 4, 5</code>, y se puede desapilar en cualquier momento. ¿Es posible obtener la salida <code>" + sal.join(", ") + "</code>? Respondé <code>si</code> o <code>no</code>." },
      txt(ok ? "sí" : "no", ok ? ["si"] : ["no"], ok ? "Sí: se puede lograr alternando apilar y desapilar adecuadamente." : "No: en algún momento habría que sacar un valor que quedó tapado por otro que debe salir después.", "si / no"));
  });

  /* ---------- Bloque 3 */
  function ordenInsercion(vals) { return "Se insertan en un ABB vacío, en este orden: " + describirArbol(vals) + "."; }
  P("t3-altura", 3, 1, "Árboles: altura", function (R) {
    var v = valoresArbol(R, 7), t = ALG.bstBuild(v), h = ALG.height(t);
    return Object.assign({ texto: ordenInsercion(v) + " ¿Cuál es la <strong>altura</strong> del árbol? (en aristas; un solo nodo tiene altura 0)" },
      num(h, "La altura es la cantidad de aristas del camino más largo desde la raíz a una hoja: <strong>" + h + "</strong>. La raíz es " + v[0] + "."));
  });
  P("t3-hojas", 3, 1, "Árboles: hojas", function (R) {
    var v = valoresArbol(R, 7), t = ALG.bstBuild(v), h = ALG.leaves(t);
    return Object.assign({ texto: ordenInsercion(v) + " ¿Cuántas <strong>hojas</strong> (nodos sin hijos) tiene el árbol?" },
      num(h.length, "Las hojas son " + h.join(", ") + ": <strong>" + h.length + "</strong>."));
  });
  P("t3-recorrido", 3, 1, "Árboles: recorridos", function (R) {
    var v = valoresArbol(R, 7), t = ALG.bstBuild(v), k = R.pick(["pre", "post"]);
    var r = k === "pre" ? ALG.preorder(t) : ALG.postorder(t);
    return Object.assign({ texto: ordenInsercion(v) + " Escribí el recorrido <strong>" + (k === "pre" ? "preorden (Nodo, Izq, Der)" : "postorden (Izq, Der, Nodo)") + "</strong>." },
      seq(r, (k === "pre" ? "Preorden: primero el nodo, después los subárboles. " : "Postorden: un nodo se anota cuando ya se visitó todo lo que cuelga de él. ") + "Resultado: " + mostrarSeq(r) + "."));
  });
  P("t3-niveles", 3, 2, "Árboles: recorrido por niveles", function (R) {
    var v = valoresArbol(R, 7), t = ALG.bstBuild(v), r = ALG.levelorder(t);
    return Object.assign({ texto: ordenInsercion(v) + " Escribí el recorrido <strong>por niveles</strong> (de arriba hacia abajo, de izquierda a derecha)." },
      seq(r, "Se usa una cola: raíz, luego sus hijos, luego los hijos de estos… Resultado: " + mostrarSeq(r) + "."));
  });
  P("t3-camino", 3, 2, "ABB: búsqueda", function (R) {
    var v = valoresArbol(R, 7), t = ALG.bstBuild(v), x;
    if (R.f() < 0.6) x = R.pick(v); else { do { x = R.ri(10, 90); } while (v.indexOf(x) >= 0); }
    var c = ALG.bstPath(t, x);
    return Object.assign({ texto: ordenInsercion(v) + " Buscás el valor <strong>" + x + "</strong>. ¿Qué nodos se comparan, en orden, desde la raíz?" },
      seq(c.path, "Se baja a la izquierda si el buscado es menor y a la derecha si es mayor: " + pasosDelCamino(c.path) + (c.found ? " (lo encuentra)." : " (llega a un hueco: no está).")));
  });
  P("t3-eliminar", 3, 2, "ABB: eliminación", function (R) {
    var v = valoresArbol(R, 7), t = ALG.bstBuild(v), cand = ALG.preorder(t).filter(function () { return true; });
    var dos = [];
    (function rec(n) { if (!n) return; if (n.l && n.r) dos.push(n.v); rec(n.l); rec(n.r); })(t);
    var x = dos.length ? R.pick(dos) : R.pick(cand);
    var suc = ALG.inorder(t); var i = suc.indexOf(x); var sv = suc[i + 1];
    var t2 = ALG.bstDelete(ALG.clone(t), x, "sucesor"), r = ALG.preorder(t2);
    return Object.assign({ texto: ordenInsercion(v) + " Se <strong>elimina el " + x + "</strong>. Si el nodo tiene dos hijos se lo reemplaza por su <strong>sucesor inorden</strong>. Escribí el recorrido <strong>preorden</strong> del árbol resultante." },
      seq(r, "Antes: preorden " + mostrarSeq(ALG.preorder(t)) + ". " + (dos.indexOf(x) >= 0 ? "El sucesor inorden de " + x + " es " + sv + ": toma su lugar y se elimina de su posición original. " : "") + "Después: " + mostrarSeq(r) + "."));
  });
  P("t3-avl-caso", 3, 2, "AVL: casos de rotación", function (R) {
    var v = R.sample([10, 20, 30, 40, 50, 60], 3).sort(function (a, b) { return a - b; });
    var ord = R.shuffle(v), caso = ALG.avlCaso(ord[0], ord[1], ord[2]);
    var nom = { LL: "rotación simple a la derecha", RR: "rotación simple a la izquierda", LR: "rotación doble izquierda-derecha", RL: "rotación doble derecha-izquierda", ninguno: "no hay desbalance" };
    return Object.assign({ texto: "Se insertan en un AVL vacío los valores <code>" + ord.join(", ") + "</code>. ¿Qué caso de desbalance aparece? Escribí <code>LL</code>, <code>RR</code>, <code>LR</code>, <code>RL</code> o <code>ninguno</code> si no hace falta rotar." },
      txt(caso === "ninguno" ? "ninguno" : caso, [caso], "Resultado: " + nom[caso] + " (" + caso + "). LL/RR se arreglan con una rotación simple; LR/RL con una doble.", "LL, RR, LR, RL o ninguno"));
  });
  P("t3-avl-rot", 3, 3, "AVL: rotaciones", function (R) {
    var v = valoresArbol(R, 7), n = ALG.avlRotaciones(v), log = ALG.avlBuild(v).log;
    return Object.assign({ texto: "Se insertan en un AVL vacío, en este orden: " + describirArbol(v) + ". Contá las rotaciones: una rotación simple cuenta 1 y una doble cuenta 2. ¿Cuántas rotaciones se hacen en total?" },
      num(n, log.length ? "Desbalances: " + log.map(function (e) { return e[0] + " en " + e[1]; }).join("; ") + ". Total: <strong>" + n + "</strong>." : "No hay ningún desbalance: <strong>0</strong> rotaciones."));
  });
  P("t3-avl-altura", 3, 3, "AVL vs ABB: altura", function (R) {
    var v = R.sample([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60], 7).sort(function (a, b) { return a - b; });
    var h = ALG.height(ALG.avlBuild(v).root), hb = ALG.height(ALG.bstBuild(v));
    return Object.assign({ texto: "Se insertan <strong>en orden creciente</strong> los valores " + describirArbol(v) + " en un árbol AVL vacío. ¿Qué altura (en aristas) tiene el AVL final?" },
      num(h, "El AVL se reequilibra y queda casi perfecto: altura <strong>" + h + "</strong>. Un ABB común, con la misma entrada, tendría altura " + hb + "."));
  });
  P("t3-heap-ins", 3, 2, "Heaps: inserción", function (R) {
    var v = R.sample([4, 8, 11, 15, 17, 20, 25, 30, 35, 40], 6), h = [];
    v.forEach(function (x) { h = ALG.heapInsert(h, x, true); });
    return Object.assign({ texto: "Se insertan uno por uno en un <strong>heap de mínimo</strong> vacío (guardado en un arreglo): " + describirArbol(v) + ". Escribí el arreglo final." },
      seq(h, "Cada valor entra al final y «sube» mientras sea menor que su padre. Arreglo final: " + mostrarSeq(h) + "."));
  });
  P("t3-heap-floyd", 3, 3, "Heaps: construcción de Floyd", function (R) {
    var v = R.sample([3, 6, 9, 12, 15, 18, 21, 24, 27, 30], 7), h = ALG.heapBuild(v, false);
    return Object.assign({ texto: "Dado el arreglo <code>" + v.join(", ") + "</code>, construí un <strong>heap de máximo</strong> con el método de Floyd (bajar cada nodo interno, desde el último padre hasta la raíz). Escribí el arreglo resultante." },
      seq(h, "Se hace «bajar» a los nodos internos desde la posición " + ((v.length >> 1) - 1) + " hasta 0. Resultado: " + mostrarSeq(h) + "."));
  });
  P("t3-heap-ext", 3, 3, "Heaps: extracción", function (R) {
    var v = R.sample([3, 6, 9, 12, 15, 18, 21, 24, 27, 30], 7), h = ALG.heapBuild(v, false), e = ALG.heapExtract(h, false);
    return Object.assign({ texto: "El heap de máximo es <code>" + h.join(", ") + "</code>. Se extrae el máximo. Escribí cómo queda el arreglo del heap." },
      seq(e.heap, "Sale " + e.raiz + "; el último elemento pasa a la raíz y «baja» hasta su lugar. Resultado: " + mostrarSeq(e.heap) + "."));
  });
  var PAL = ["casa", "caso", "cama", "cosa", "mesa", "masa", "mano", "mapa", "mar", "mas", "meta", "mono"];
  P("t3-trie-nodos", 3, 2, "Tries: nodos", function (R) {
    var w = R.sample(PAL, 4), n = ALG.trieNodes(w);
    return Object.assign({ texto: "Se insertan las palabras <code>" + w.join(", ") + "</code> en un trie (un nodo por letra, sin contar la raíz vacía). ¿Cuántos nodos tiene?" },
      num(n, "Se cuentan los prefijos distintos de todas las palabras: <strong>" + n + "</strong>. Los prefijos compartidos se guardan una sola vez."));
  });
  P("t3-trie-prefijo", 3, 1, "Tries: prefijos", function (R) {
    var w = R.sample(PAL, 8), pref = R.pick(["ca", "ma", "me", "mo"]), r = ALG.triePrefix(w, pref);
    if (!r.length) return PLANTILLAS.filter(function (p) { return p.id === "t3-trie-prefijo"; })[0].gen(R);
    return Object.assign({ texto: "Un diccionario (trie) contiene: <code>" + w.join(", ") + "</code>. ¿Qué palabras empiezan con el prefijo <strong>" + pref + "</strong>? Escribilas en orden alfabético." },
      seq(r, "Se baja por las letras de «" + pref + "» y se listan las palabras que cuelgan de ese nodo: " + mostrarSeq(r) + "."));
  });
  P("t3-btree", 3, 3, "Árboles B: altura", function (R) {
    var t = R.ri(2, 4), n = R.pick([50, 100, 200, 500, 1000, 5000]), h = ALG.btreeMaxHeight(t, n);
    return Object.assign({ texto: "Un árbol B de grado mínimo <strong>t = " + t + "</strong> guarda <strong>n = " + n + "</strong> claves. ¿Cuál es la <strong>altura máxima</strong> posible (la raíz tiene altura 0)? Recordá que la raíz tiene ≥ 1 clave y los demás nodos ≥ t − 1." },
      num(h, "Con altura h hay al menos 2·t^h − 1 claves. Para t = " + t + " y n = " + n + ", la mayor h con 2·" + t + "^h − 1 ≤ " + n + " es <strong>" + h + "</strong>."));
  });

  /* ---------- Bloque 4 */
  function tablaTxt(t) { return t.map(function (x) { return x === null ? "_" : x; }); }
  P("t4-posicion", 4, 1, "Hash: función hash", function (R) {
    var m = R.pick([5, 7, 9, 10, 11, 13]), k = R.ri(20, 199);
    return Object.assign({ texto: "Con <code>h(k) = k mod " + m + "</code>, ¿en qué posición cae la clave <strong>" + k + "</strong>?" },
      num(k % m, k + " = " + Math.floor(k / m) + " · " + m + " + " + (k % m) + ", el resto es <strong>" + (k % m) + "</strong>."));
  });
  P("t4-alpha", 4, 2, "Hash: factor de carga", function (R) {
    var m = R.pick([4, 5, 8, 10, 20, 25]), n = R.ri(1, 2 * m), a = n / m;
    return Object.assign({ texto: "Una tabla hash tiene <strong>m = " + m + "</strong> posiciones y guarda <strong>n = " + n + "</strong> claves. ¿Cuánto vale el factor de carga α = n/m? (con punto o coma decimal)" },
      num(a, "α = " + n + " / " + m + " = <strong>" + String(a).replace(".", ",") + "</strong>" + (a > 1 ? " (mayor que 1: solo posible con encadenamiento)." : "."), 0.011));
  });
  P("t4-encadenado", 4, 1, "Hash: encadenamiento", function (R) {
    var m = R.pick([5, 6, 7]), ks = R.sample([12, 15, 17, 21, 22, 25, 29, 30, 33, 34, 38, 41, 46], 6);
    var t = ALG.hashChain(m, ks), cand = [];
    t.forEach(function (c, i) { if (c.length) cand.push(i); });
    var b = R.pick(cand);
    return Object.assign({ texto: "Tabla con encadenamiento, <code>m = " + m + "</code>, <code>h(k) = k mod " + m + "</code>. Se insertan en orden: <code>" + ks.join(", ") + "</code>. ¿Qué claves quedan en el cubo <strong>" + b + "</strong>, en el orden de inserción?" },
      seq(t[b], "Las claves con resto " + b + " al dividir por " + m + " son: " + mostrarSeq(t[b]) + "."));
  });
  function tablaAbierta(R, modo, m, k) {
    for (var i = 0; i < 60; i++) {
      var ks = R.sample([12, 15, 17, 21, 22, 25, 29, 30, 33, 34, 38, 41, 46, 52, 57], k);
      var r = ALG.hashOpen(m, ks, modo);
      if (r.probes.every(function (p) { return p !== null; })) return { ks: ks, r: r };
    }
    return tablaAbierta(R, "lineal", m, k);
  }
  P("t4-lineal", 4, 2, "Hash: sondeo lineal", function (R) {
    var m = R.pick([7, 11]), d = tablaAbierta(R, "lineal", m, 5);
    return Object.assign({ texto: "Tabla de tamaño <strong>" + m + "</strong> con sondeo <strong>lineal</strong> (<code>pos = (k mod " + m + " + i) mod " + m + "</code>). Se insertan en orden: <code>" + d.ks.join(", ") + "</code>. Escribí la tabla final (posiciones 0 a " + (m - 1) + ") usando <code>_</code> para las vacías." },
      seq(tablaTxt(d.r.table), "Tabla final: " + mostrarSeq(tablaTxt(d.r.table)) + ". Cada colisión avanza una posición.", { ayuda: "Ej.: _, 15, _, ..." }));
  });
  P("t4-cuadratico", 4, 3, "Hash: sondeo cuadrático", function (R) {
    var m = R.pick([7, 11, 13]), d = tablaAbierta(R, "cuadratico", m, 5);
    return Object.assign({ texto: "Tabla de tamaño <strong>" + m + "</strong> con sondeo <strong>cuadrático</strong> (<code>pos = (k mod " + m + " + i²) mod " + m + "</code>, con i = 0, 1, 2, …). Se insertan en orden: <code>" + d.ks.join(", ") + "</code>. Escribí la tabla final usando <code>_</code> para las vacías." },
      seq(tablaTxt(d.r.table), "Tabla final: " + mostrarSeq(tablaTxt(d.r.table)) + ". Si colisiona se prueba +1, +4, +9, …", { ayuda: "Ej.: _, 15, _, ..." }));
  });
  P("t4-doble", 4, 3, "Hash: doble hashing", function (R) {
    var m = 11, d = tablaAbierta(R, "doble", m, 5), s = d.r.probes.reduce(function (a, b) { return a + b; }, 0);
    return Object.assign({ texto: "Tabla de tamaño <strong>11</strong> con <strong>doble hashing</strong>: <code>h1(k) = k mod 11</code>, <code>h2(k) = 1 + (k mod 10)</code>, <code>pos = (h1 + i·h2) mod 11</code>. Se insertan en orden: <code>" + d.ks.join(", ") + "</code>. ¿Cuántos intentos (sondeos) se hacen en total? (la inserción sin colisión cuenta 1 intento)" },
      num(s, "Intentos por clave: " + d.r.probes.join(" + ") + " = <strong>" + s + "</strong>."));
  });

  /* ---------- Bloque 5 */
  function textoGrafo(g, pesos) { return "Vértices " + g.V.join(", ") + ". Aristas (no dirigidas): <code>" + aristasTxt(g.E, pesos) + "</code>."; }
  P("t5-grado", 5, 1, "Grafos: grado", function (R) {
    var g = grafoSinPeso(R, 6, 3), v = R.pick(g.V), d = g.E.filter(function (e) { return e[0] === v || e[1] === v; }).length;
    return Object.assign({ texto: textoGrafo(g, false) + " ¿Cuál es el <strong>grado</strong> del vértice " + v + "? (cantidad de aristas que lo tocan)" },
      num(d, "Aristas que tocan a " + v + ": " + g.E.filter(function (e) { return e[0] === v || e[1] === v; }).map(function (e) { return e[0] + "–" + e[1]; }).join(", ") + " → <strong>" + d + "</strong>."));
  });
  P("t5-max-aristas", 5, 1, "Grafos: cantidad de aristas", function (R) {
    var n = R.ri(4, 10), dir = R.f() < 0.5, r = dir ? n * (n - 1) : n * (n - 1) / 2;
    return Object.assign({ texto: "¿Cuántas aristas puede tener como máximo un grafo <strong>" + (dir ? "dirigido" : "no dirigido") + "</strong> simple (sin lazos ni aristas repetidas) con <strong>" + n + "</strong> vértices?" },
      num(r, dir ? "Cada vértice puede apuntar a los otros " + (n - 1) + ": n(n−1) = <strong>" + r + "</strong>." : "Cada par de vértices puede unirse una vez: n(n−1)/2 = <strong>" + r + "</strong>."));
  });
  P("t5-bfs", 5, 1, "Grafos: BFS", function (R) {
    var g = grafoSinPeso(R, 6, 2), a = ALG.adj(g.E, false), r = ALG.bfs(a, "A").order;
    return Object.assign({ texto: textoGrafo(g, false) + " Escribí el recorrido <strong>BFS</strong> desde A, visitando los vecinos en orden alfabético." },
      seq(r, "BFS usa una cola y visita por niveles: " + mostrarSeq(r) + "."));
  });
  P("t5-dfs", 5, 2, "Grafos: DFS", function (R) {
    var g = grafoSinPeso(R, 6, 2), a = ALG.adj(g.E, false), r = ALG.dfs(a, "A");
    return Object.assign({ texto: textoGrafo(g, false) + " Escribí el recorrido <strong>DFS</strong> desde A, visitando los vecinos en orden alfabético." },
      seq(r, "DFS baja lo más profundo posible antes de retroceder: " + mostrarSeq(r) + "."));
  });
  P("t5-componentes", 5, 2, "Grafos: conexión", function (R) {
    var V = LET.slice(0, 7).split(""), ar = [], k = R.ri(3, 5), tent = 0;
    while (ar.length < k && tent++ < 60) {
      var i = R.ri(0, 6), j = R.ri(0, 6); if (i === j) continue;
      var a = V[Math.min(i, j)], b = V[Math.max(i, j)];
      if (ar.some(function (e) { return e[0] === a && e[1] === b; })) continue;
      ar.push([a, b]);
    }
    ar.sort(function (x, y) { return x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : x[1] < y[1] ? -1 : 1; });
    var c = ALG.components(V, ar);
    return Object.assign({ texto: "Vértices " + V.join(", ") + ". Aristas (no dirigidas): <code>" + aristasTxt(ar, false) + "</code>. ¿Cuántas <strong>componentes conexas</strong> tiene? (un vértice aislado cuenta como una componente)" },
      num(c, "Se agrupan los vértices que se pueden alcanzar entre sí. Hay <strong>" + c + "</strong> componentes. Con V vértices y E aristas, si no hay ciclos: V − E."));
  });
  P("t5-ciclo", 5, 2, "Grafos: ciclos", function (R) {
    var g = grafoSinPeso(R, 6, R.ri(0, 2));
    var V = g.V, E = g.E.slice(); if (R.f() < 0.4 && E.length > 3) E.pop();
    var c = ALG.hasCycleUndirected(V, E);
    return Object.assign({ texto: "Vértices " + V.join(", ") + ". Aristas (no dirigidas): <code>" + aristasTxt(E, false) + "</code>. ¿El grafo tiene <strong>algún ciclo</strong>? Respondé <code>si</code> o <code>no</code>." },
      txt(c ? "sí" : "no", c ? ["si"] : ["no"], "Un grafo con V vértices, C componentes y más de V − C aristas tiene ciclo. Aquí V = " + V.length + ", aristas = " + E.length + ", componentes = " + ALG.components(V, E) + ". Respuesta: " + (c ? "sí" : "no") + ".", "si / no"));
  });
  P("t5-dijkstra", 5, 2, "Grafos: Dijkstra", function (R) {
    var g = grafoPesado(R, 6, 3), d = ALG.dijkstra(g.V, g.E, "A", false), t = R.pick(["D", "E", "F"]);
    return Object.assign({ texto: textoGrafo(g, true) + " Entre paréntesis está el peso. ¿Cuál es la <strong>distancia mínima</strong> de A a " + t + "?" },
      num(d.dist[t], "Dijkstra desde A da: " + g.V.map(function (v) { return v + "=" + d.dist[v]; }).join(", ") + ". La respuesta es <strong>" + d.dist[t] + "</strong>."));
  });
  P("t5-kruskal", 5, 2, "Grafos: árbol de expansión mínima", function (R) {
    var g = grafoPesado(R, 6, 3), k = ALG.kruskal(g.V, g.E);
    return Object.assign({ texto: textoGrafo(g, true) + " ¿Cuál es el <strong>peso total</strong> de un árbol de expansión mínima?" },
      num(k.total, "Kruskal ordena las aristas por peso y agrega las que no forman ciclo: " + k.edges.map(function (e) { return e[0] + "–" + e[1] + "(" + e[2] + ")"; }).join(", ") + ". Suma: <strong>" + k.total + "</strong>."));
  });
  P("t5-dijkstra-suma", 5, 3, "Grafos: caminos mínimos", function (R) {
    var g = grafoPesado(R, 6, 4), d = ALG.dijkstra(g.V, g.E, "A", false);
    var s = g.V.reduce(function (a, v) { return a + d.dist[v]; }, 0);
    return Object.assign({ texto: textoGrafo(g, true) + " Calculá las distancias mínimas desde A a todos los vértices y <strong>sumalas</strong> (la distancia de A a A es 0)." },
      num(s, "Distancias: " + g.V.map(function (v) { return v + "=" + d.dist[v]; }).join(", ") + ". Suma: <strong>" + s + "</strong>."));
  });
  P("t5-topologico", 5, 3, "Grafos: orden topológico", function (R) {
    var V = LET.slice(0, 6).split(""), perm = R.shuffle(V), ar = [], i, j;
    for (i = 0; i < 6; i++) for (j = i + 1; j < 6; j++) if (R.f() < 0.35) ar.push([perm[i], perm[j]]);
    if (ar.length < 4) return PLANTILLAS.filter(function (p) { return p.id === "t5-topologico"; })[0].gen(R);
    ar.sort(function (x, y) { return x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : x[1] < y[1] ? -1 : 1; });
    var r = ALG.topo(V, ar);
    return Object.assign({ texto: "Grafo dirigido con vértices " + V.join(", ") + " y aristas <code>" + ar.map(function (e) { return e[0] + "→" + e[1]; }).join(", ") + "</code>. Escribí el <strong>orden topológico</strong> que se obtiene con el algoritmo de Kahn eligiendo siempre, entre los disponibles, el vértice de <em>menor letra</em>." },
      seq(r, "Se elige un vértice sin aristas entrantes (el menor), se lo «quita» y se repite: " + mostrarSeq(r) + "."));
  });

  /* ---------- Bloque 6 */
  function arregloOrdenado(R, n) { return R.sample([3, 5, 8, 12, 15, 18, 21, 24, 29, 33, 37, 41, 46, 50, 55, 61, 67, 72, 80, 90], n).sort(function (a, b) { return a - b; }); }
  function arregloAzar(R, n) { return R.sample([3, 5, 8, 12, 15, 18, 21, 24, 29, 33, 37, 41, 46, 50], n); }
  P("t6-binaria-pasos", 6, 2, "Búsqueda binaria", function (R) {
    var a = arregloOrdenado(R, R.ri(9, 15)), x = R.f() < 0.7 ? R.pick(a) : R.ri(1, 95), b = ALG.binarySearch(a, x);
    return Object.assign({ texto: "Arreglo ordenado (posiciones desde 0): <code>" + a.join(", ") + "</code>. Se busca <strong>" + x + "</strong> con búsqueda binaria (<code>mid = (lo + hi) // 2</code>). ¿Qué <strong>posiciones</strong> examina, en orden?" },
      seq(b.steps, "Posiciones examinadas: " + mostrarSeq(b.steps) + (b.index >= 0 ? " (lo encuentra en la posición " + b.index + ")." : " (no está; termina cuando lo > hi).")));
  });
  P("t6-burbuja", 6, 1, "Ordenamiento: burbuja", function (R) {
    var a = arregloAzar(R, 6), r = ALG.bubblePasses(a, 1);
    return Object.assign({ texto: "Arreglo: <code>" + a.join(", ") + "</code>. ¿Cómo queda después de <strong>una pasada</strong> del ordenamiento burbuja (comparando pares adyacentes de izquierda a derecha)?" },
      seq(r, "En cada par, si el de la izquierda es mayor se intercambian: el mayor «sube» hasta el final. Resultado: " + mostrarSeq(r) + "."));
  });
  P("t6-burbuja2", 6, 2, "Ordenamiento: burbuja", function (R) {
    var a = arregloAzar(R, 7), k = R.ri(2, 3), r = ALG.bubblePasses(a, k);
    return Object.assign({ texto: "Arreglo: <code>" + a.join(", ") + "</code>. ¿Cómo queda después de <strong>" + k + " pasadas</strong> del ordenamiento burbuja?" },
      seq(r, "Tras " + k + " pasadas, los " + k + " mayores están al final, en su lugar: " + mostrarSeq(r) + "."));
  });
  P("t6-seleccion", 6, 2, "Ordenamiento: selección", function (R) {
    var a = arregloAzar(R, 7), k = R.ri(2, 3), r = ALG.selectionPasses(a, k);
    return Object.assign({ texto: "Arreglo: <code>" + a.join(", ") + "</code>. ¿Cómo queda después de <strong>" + k + " pasadas</strong> del ordenamiento por selección (se busca el mínimo del resto y se intercambia con la primera posición libre)?" },
      seq(r, "Cada pasada coloca el mínimo restante: " + mostrarSeq(r) + "."));
  });
  P("t6-insercion", 6, 2, "Ordenamiento: inserción", function (R) {
    var a = arregloAzar(R, 7), k = R.ri(2, 4), r = ALG.insertionPasses(a, k);
    return Object.assign({ texto: "Arreglo: <code>" + a.join(", ") + "</code>. En el ordenamiento por inserción, el primer elemento es la parte ordenada y se van insertando los siguientes. ¿Cómo queda el arreglo después de insertar los <strong>" + k + "</strong> primeros elementos que siguen al primero?" },
      seq(r, "La parte ordenada tiene ahora " + (k + 1) + " elementos: " + mostrarSeq(r) + "."));
  });
  P("t6-inversiones", 6, 2, "Ordenamiento: inversiones", function (R) {
    var a = arregloAzar(R, 7), n = ALG.inversions(a);
    return Object.assign({ texto: "Una <strong>inversión</strong> es un par de posiciones <code>i &lt; j</code> con <code>a[i] &gt; a[j]</code>. ¿Cuántas inversiones tiene <code>" + a.join(", ") + "</code>?" },
      num(n, "Se cuentan los pares desordenados: <strong>" + n + "</strong>. La burbuja y la inserción hacen exactamente tantos intercambios como inversiones."));
  });
  P("t6-insercion-comp", 6, 3, "Ordenamiento: costo de inserción", function (R) {
    var a = arregloAzar(R, 7), n = ALG.insertionComparisons(a);
    return Object.assign({ texto: "Ordenás <code>" + a.join(", ") + "</code> con inserción. Cada vez que se compara el elemento a insertar con uno de la parte ordenada cuenta 1 comparación (se detiene al encontrar uno menor o igual, o al llegar al inicio). ¿Cuántas comparaciones se hacen en total?" },
      num(n, "Sumando las comparaciones de cada inserción: <strong>" + n + "</strong> (≥ n − 1 y ≤ n(n−1)/2)."));
  });
  P("t6-lomuto", 6, 3, "Ordenamiento: partición de quicksort", function (R) {
    var a = arregloAzar(R, 7), r = ALG.lomuto(a);
    return Object.assign({ texto: "Partición de Lomuto con <strong>pivote = último elemento</strong> sobre <code>" + a.join(", ") + "</code> (se recorre de izquierda a derecha llevando a la izquierda los elementos ≤ pivote y al final se coloca el pivote). ¿Cómo queda el arreglo?" },
      seq(r.array, "El pivote " + a[a.length - 1] + " queda en la posición " + r.pivot + ", con los menores o iguales a su izquierda: " + mostrarSeq(r.array) + "."));
  });
  P("t6-merge", 6, 3, "Ordenamiento: merge sort", function (R) {
    var a = arregloAzar(R, R.ri(6, 8)), r = ALG.mergeSortComparisons(a);
    return Object.assign({ texto: "Merge sort sobre <code>" + a.join(", ") + "</code> (se divide por la mitad, <code>mitad = n // 2</code>; en cada mezcla cada comparación entre los dos frentes cuenta 1). ¿Cuántas comparaciones se hacen en total?" },
      num(r.comps, "Sumando las comparaciones de todas las mezclas: <strong>" + r.comps + "</strong>."));
  });

  /* ================================================================ SELECCIÓN DE PREGUNTAS */
  var KEY = "ed_banco_usadas_v1";
  function leerUsadas() { try { return JSON.parse(localStorage.getItem(KEY) || "[]"); } catch (e) { return []; } }
  function guardarUsadas(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) { /* sin almacenamiento */ } }

  function nivelesDe(nivelCfg, cant) {
    if (nivelCfg !== 0) return Array.apply(null, Array(cant)).map(function () { return nivelCfg; });
    var a = Math.round(cant / 3), b = Math.round(cant / 3), c = cant - a - b, out = [], i;
    for (i = 0; i < a; i++) out.push(1);
    for (i = 0; i < b; i++) out.push(2);
    for (i = 0; i < c; i++) out.push(3);
    return out;
  }

  function armarPreguntas(cfg, R) {
    var usadas = leerUsadas(), nuevas = [];
    var niveles = nivelesDe(cfg.nivel, cfg.cantidad);
    var usadasEsta = {}, plantillasEsta = {};
    var bloques = cfg.bloque ? [cfg.bloque] : [1, 2, 3, 4, 5, 6];
    var rot = R.shuffle(bloques), ib = 0;
    var contador = 0;
    niveles.forEach(function (nv) {
      var elegida = null, bl, usaPlantilla, poolP, poolB;
      for (var intento = 0; intento < 12 && !elegida; intento++) {
        bl = rot[ib % rot.length]; ib++;
        usaPlantilla = R.f() < 0.55;
        poolP = PLANTILLAS.filter(function (p) { return p.bloque === bl && p.nivel === nv && !plantillasEsta[p.id]; });
        poolB = BANCO.filter(function (q) { return q.bloque === bl && q.nivel === nv && !usadasEsta[q.id] && usadas.indexOf(q.id) < 0; });
        if (usaPlantilla && poolP.length) elegida = { tipoOrigen: "p", p: R.pick(poolP) };
        else if (poolB.length) elegida = { tipoOrigen: "b", q: R.pick(poolB) };
        else if (poolP.length) elegida = { tipoOrigen: "p", p: R.pick(poolP) };
      }
      if (!elegida) { /* relajar el nivel: cualquier pregunta nueva del alcance */
        var pp = PLANTILLAS.filter(function (p) { return bloques.indexOf(p.bloque) >= 0 && !plantillasEsta[p.id]; });
        var bb = BANCO.filter(function (q) { return bloques.indexOf(q.bloque) >= 0 && !usadasEsta[q.id] && usadas.indexOf(q.id) < 0; });
        if (pp.length && (!bb.length || R.f() < 0.5)) elegida = { tipoOrigen: "p", p: R.pick(pp) };
        else if (bb.length) elegida = { tipoOrigen: "b", q: R.pick(bb) };
      }
      if (!elegida) { /* alcance agotado: preguntas ya vistas del banco o plantillas con datos nuevos */
        var bv = BANCO.filter(function (q) { return bloques.indexOf(q.bloque) >= 0 && !usadasEsta[q.id]; });
        var pa = PLANTILLAS.filter(function (p) { return bloques.indexOf(p.bloque) >= 0 && (cfg.nivel === 0 || p.nivel === nv); });
        if (!pa.length) pa = PLANTILLAS.filter(function (p) { return bloques.indexOf(p.bloque) >= 0; });
        if (bv.length && (!pa.length || R.f() < 0.5)) elegida = { tipoOrigen: "b", q: R.pick(bv) };
        else if (pa.length) elegida = { tipoOrigen: "p", p: R.pick(pa), repetida: true };
      }
      if (!elegida) return;
      if (elegida.tipoOrigen === "p") {
        var p = elegida.p; plantillasEsta[p.id] = true;
        var g = p.gen(R);
        contador++;
        nuevas.push(Object.assign({ id: p.id + (elegida.repetida ? "#" + contador : ""), bloque: p.bloque, nivel: p.nivel, tema: p.tema, origen: "azar" }, g));
      } else {
        var q = elegida.q; usadasEsta[q.id] = true;
        nuevas.push(convertirBanco(q, R));
      }
    });
    /* orden: respeta el nivel (progresivo) */
    if (cfg.nivel === 0) nuevas.sort(function (a, b) { return a.nivel - b.nivel; });
    /* recordar preguntas fijas usadas (para que el reintento traiga otras) */
    var recordar = usadas.concat(nuevas.filter(function (x) { return x.origen === "banco"; }).map(function (x) { return x.id; }));
    var total = BANCO.length;
    if (recordar.length > total * 0.8) recordar = nuevas.filter(function (x) { return x.origen === "banco"; }).map(function (x) { return x.id; });
    guardarUsadas(recordar);
    return nuevas;
  }

  function convertirBanco(q, R) {
    var base = { id: q.id, bloque: q.bloque, nivel: q.nivel, tema: q.tema, origen: "banco", texto: q.texto, expl: q.explicacion };
    if (q.formato === "opcion") {
      var idx = R.shuffle(q.opciones.map(function (_, i) { return i; }));
      base.tipo = "opcion";
      base.opciones = idx.map(function (i) { return q.opciones[i]; });
      base.correcta = idx.indexOf(0);
      base.resp = q.opciones[0];
    } else {
      base.tipo = "texto"; base.resp = q.respuesta; base.acepta = q.acepta; base.ayuda = q.ayuda;
    }
    return base;
  }

  /* ================================================================ CORRECCIÓN */
  function corregir(q, entrada) {
    if (entrada === null || entrada === undefined || String(entrada).trim() === "") return false;
    if (q.tipo === "opcion") return Number(entrada) === q.correcta;
    if (q.tipo === "num") {
      var v = parseFloat(String(entrada).replace(",", ".").replace(/[^0-9.\-]/g, ""));
      return !isNaN(v) && Math.abs(v - q.resp) <= (q.tol || 0);
    }
    if (q.tipo === "seq") {
      var a = tokens(entrada), b = q.resp.map(function (x) { return String(x).toLowerCase(); });
      return a.length === b.length && a.every(function (x, i) { return x === b[i]; });
    }
    var n = norm(entrada);
    return q.acepta.some(function (x) { return norm(x) === n; });
  }
  function respuestaCorrectaTxt(q) {
    if (q.tipo === "seq") return mostrarSeq(q.resp);
    if (q.tipo === "num") return String(q.resp).replace(".", ",");
    return String(q.resp);
  }

  /* ================================================================ INTERFAZ */
  var $ = function (id) { return document.getElementById(id); };
  var estado = { cfg: null, preguntas: [] };

  function mostrar(zona) {
    ["config", "zona-preguntas", "zona-resultados"].forEach(function (z) { $(z).hidden = z !== zona; });
  }
  function nuevaSemilla() { return (Date.now() ^ Math.floor(Math.random() * 1e9)) >>> 0; }

  function iniciar() {
    var cfg = { bloque: +$("sel-bloque").value, nivel: +$("sel-nivel").value, cantidad: +$("sel-cant").value };
    estado.cfg = cfg;
    estado.preguntas = armarPreguntas(cfg, new Azar(nuevaSemilla()));
    if (!estado.preguntas.length) { $("msg-config").textContent = "No hay preguntas para esa combinación."; return; }
    dibujarPreguntas();
    mostrar("zona-preguntas");
    window.scrollTo(0, 0);
  }

  function dibujarPreguntas() {
    var cont = $("lista-preguntas"); cont.innerHTML = "";
    estado.preguntas.forEach(function (q, i) {
      var d = document.createElement("div"); d.className = "pregunta"; d.id = "q" + i;
      var h = '<div class="cab"><strong>Pregunta ' + (i + 1) + '</strong><span class="etiqueta nivel' + q.nivel + '">Nivel ' + q.nivel + '</span><span class="etiqueta">Bloque ' + q.bloque + ' · ' + esc(q.tema) + '</span></div>';
      h += '<div class="enunciado" id="enun' + i + '">' + q.texto + '</div>';
      if (q.tipo === "opcion") {
        h += '<fieldset style="border:0;padding:0;margin:0" aria-labelledby="enun' + i + '">';
        q.opciones.forEach(function (o, k) {
          h += '<label style="display:block;margin:.25rem 0"><input type="radio" name="r' + i + '" value="' + k + '"> ' + esc(o) + '</label>';
        });
        h += "</fieldset>";
      } else {
        h += '<input type="text" name="r' + i + '" aria-labelledby="enun' + i + '" placeholder="' + esc(q.ayuda || "") + '" autocomplete="off" spellcheck="false" style="width:100%;max-width:34rem">';
      }
      d.innerHTML = h; cont.appendChild(d);
    });
    actualizarProgreso();
  }
  function leerEntrada(i) {
    var q = estado.preguntas[i], f = $("form-quiz");
    if (q.tipo === "opcion") { var el = f.querySelector('input[name="r' + i + '"]:checked'); return el ? el.value : null; }
    return f.querySelector('input[name="r' + i + '"]').value;
  }
  function actualizarProgreso() {
    var c = 0;
    estado.preguntas.forEach(function (q, i) { var e = leerEntrada(i); if (e !== null && String(e).trim() !== "") c++; });
    $("progreso").textContent = "Respondidas: " + c + " de " + estado.preguntas.length;
    return c;
  }

  function enviar(ev) {
    ev.preventDefault();
    var c = actualizarProgreso(), total = estado.preguntas.length;
    if (c < total && !window.confirm("Te faltan " + (total - c) + " pregunta(s) sin responder. Las vacías cuentan como incorrectas. ¿Corregir igual?")) return;
    estado.preguntas.forEach(function (q, i) {
      q.entrada = leerEntrada(i);
      q.ok = corregir(q, q.entrada);
      q.autoeval = false;
    });
    dibujarResultados();
    mostrar("zona-resultados");
    var z = $("zona-resultados"); z.focus(); window.scrollTo(0, 0);
  }

  function textoRespuestaAlumno(q) {
    if (q.entrada === null || String(q.entrada).trim() === "") return "(sin responder)";
    if (q.tipo === "opcion") return q.opciones[+q.entrada];
    return String(q.entrada);
  }

  function dibujarResultados() {
    var Q = estado.preguntas, ok = Q.filter(function (q) { return q.ok; }).length, tot = Q.length;
    var pct = Math.round(100 * ok / tot);
    $("puntaje").textContent = ok + " / " + tot + "  (" + pct + " %)";
    $("barra-ok").style.width = pct + "%";
    $("texto-nota").textContent = pct >= 90 ? "¡Excelente! Dominás muy bien estos temas." : pct >= 70 ? "Muy bien. Revisá las preguntas incorrectas para afianzar." : pct >= 50 ? "Vas por buen camino. Repasá la teoría de los temas marcados abajo y probá de nuevo." : "Conviene repasar la teoría de los temas marcados abajo antes de reintentar.";
    var fallos = {};
    Q.forEach(function (q) { if (!q.ok) fallos["Bloque " + q.bloque + " · " + q.tema] = 1; });
    var claves = Object.keys(fallos);
    $("temas-fallo").innerHTML = claves.length ? '<strong>Temas para repasar:</strong><div class="temas-fallo">' + claves.map(function (k) { return '<span class="etiqueta nivel3">' + esc(k) + "</span>"; }).join("") + "</div>" : "";
    var cont = $("lista-resultados"); cont.innerHTML = "";
    Q.forEach(function (q, i) {
      var d = document.createElement("div"); d.className = "pregunta resultado-item " + (q.ok ? "ok" : "mal"); d.id = "res" + i;
      var h = '<div class="cab"><strong>Pregunta ' + (i + 1) + " · " + (q.ok ? "Correcta ✓" : "Incorrecta ✗") + '</strong><span class="etiqueta nivel' + q.nivel + '">Nivel ' + q.nivel + '</span><span class="etiqueta">Bloque ' + q.bloque + " · " + esc(q.tema) + "</span></div>";
      h += '<div class="enunciado">' + q.texto + "</div>";
      h += '<div class="respuestas" style="display:grid;gap:.5rem;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">';
      h += '<div class="resp-caja resp-alumno ' + (q.ok ? "ok" : "mal") + '"><span class="t">Tu respuesta</span>' + esc(textoRespuestaAlumno(q)) + "</div>";
      h += '<div class="resp-caja resp-correcta"><span class="t">Respuesta correcta</span>' + esc(respuestaCorrectaTxt(q)) + "</div></div>";
      h += '<div class="explicacion"><strong>Explicación:</strong> ' + q.expl + "</div>";
      if (!q.ok && q.tipo !== "opcion" && q.entrada && String(q.entrada).trim()) {
        h += '<div class="acciones"><button type="button" class="secundario" data-autoeval="' + i + '">Mi respuesta es equivalente (marcar como correcta)</button></div>';
      }
      d.innerHTML = h; cont.appendChild(d);
    });
  }

  function reintentar() {
    estado.preguntas = armarPreguntas(estado.cfg, new Azar(nuevaSemilla()));
    dibujarPreguntas(); mostrar("zona-preguntas"); window.scrollTo(0, 0);
  }

  function init() {
    if (!$("btn-empezar")) return;
    if (!ALG) { $("msg-config").textContent = "No se pudo cargar algos.js"; return; }
    $("btn-empezar").addEventListener("click", iniciar);
    $("form-quiz").addEventListener("submit", enviar);
    $("form-quiz").addEventListener("input", actualizarProgreso);
    $("form-quiz").addEventListener("change", actualizarProgreso);
    $("btn-cancelar").addEventListener("click", function () { mostrar("config"); });
    $("btn-config2").addEventListener("click", function () { mostrar("config"); window.scrollTo(0, 0); });
    $("btn-reintentar").addEventListener("click", reintentar);
    $("lista-resultados").addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-autoeval]"); if (!b) return;
      var i = +b.getAttribute("data-autoeval"); estado.preguntas[i].ok = true; estado.preguntas[i].autoeval = true;
      dibujarResultados();
      var el = $("res" + i); if (el) el.scrollIntoView({ block: "center" });
    });
    $("msg-config").textContent = "Banco: " + BANCO.length + " preguntas fijas y " + PLANTILLAS.length + " plantillas con datos al azar.";
  }

  /* exponer para pruebas en Node */
  var API = { PLANTILLAS: PLANTILLAS, BANCO: BANCO, Azar: Azar, corregir: corregir, armarPreguntas: armarPreguntas, respuestaCorrectaTxt: respuestaCorrectaTxt };
  window.QUIZ = API;
  if (typeof module !== "undefined" && module.exports) module.exports = API;
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
