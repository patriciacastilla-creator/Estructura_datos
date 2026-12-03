"""
Compara las funciones de docs/assets/algos.js con las implementaciones de referencia de
generador/estructuras.py sobre miles de entradas al azar. Requiere Node.
Uso:  python3 -I tests/cruzar_js.py
"""
import json, os, random, subprocess, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "generador"))
import estructuras as E

random.seed(12345)
N = 1500
casos = []   # (nombre, entrada JSON, esperado)


def add(nombre, entrada, esperado):
    casos.append({"f": nombre, "in": entrada, "out": esperado})

V = list("ABCDEF")
for _ in range(N):
    vals = random.sample(range(1, 100), random.randint(1, 12))
    t = E.abb_construir(vals)
    add("tree", vals, {"pre": E.preorden(t), "in": E.inorden(t), "post": E.postorden(t), "niv": E.niveles(t),
                       "h": E.altura(t), "hojas": E.hojas(t), "n": E.contar(t)})
    x = random.choice(vals + [random.randint(1, 99)])
    ok = E.abb_buscar(t, x)
    camino, act = [], E.abb_construir(vals)
    while act is not None:
        camino.append(act.v)
        if act.v == x: break
        act = act.izq if x < act.v else act.der
    add("path", [vals, x], camino)
    for modo in ("sucesor", "predecesor"):
        y = random.choice(vals)
        t2 = E.abb_eliminar(E.abb_construir(vals), y, modo)
        add("del", [vals, y, modo], E.preorden(t2))
    lg = []
    r = E.avl_construir(vals, lg)
    rot = sum(1 if c in ("LL", "RR") else 2 for c, _ in lg)
    add("avl", vals, {"rot": rot, "h": E.altura(r), "pre": E.preorden(r)})
    # heap
    a = random.sample(range(1, 60), random.randint(1, 10))
    for menor in (True, False):
        h = []
        for v in a: h = E.heap_insertar(h, v, menor)
        add("heapins", [a, menor], h)
        add("heapbuild", [a, menor], E.heap_construir(list(a), menor))
        hh = E.heap_construir(list(a), menor)
        e = E.heap_extraer(list(hh), menor)
        add("heapext", [hh, menor], {"raiz": e[0], "heap": e[1]})
    # hash
    m = random.choice([7, 11, 13])
    ks = random.sample(range(10, 100), random.randint(1, 8))
    for modo in ("lineal", "cuadratico", "doble"):
        tb, pr = E.hash_abierto(m, ks, modo)
        add("hashopen", [m, ks, modo], {"t": tb, "p": pr})
    add("hashchain", [m, ks], E.hash_encadenado(m, ks))
    # grafos
    n = random.randint(3, 7); vs = list("ABCDEFG")[:n]
    aristas = set()
    for _ in range(random.randint(1, 12)):
        u, v = random.sample(vs, 2)
        aristas.add(tuple(sorted((u, v))))
    ar = sorted(aristas); arw = [(u, v, random.randint(1, 9)) for u, v in ar]
    g = E.lista_ady(ar)
    for v in vs: g.setdefault(v, [])
    s = random.choice(vs)
    add("bfs", [ar, vs, s], E.bfs(g, s))
    add("dfs", [ar, vs, s], E.dfs(g, s))
    add("comp", [ar, vs], len(E.componentes(g)))
    add("ciclo", [ar, vs], len(ar) > len(vs) - len(E.componentes(g)))
    gw = E.lista_ady(arw)
    for v in vs: gw.setdefault(v, [])
    d = E.dijkstra(gw, s)
    add("dijk", [arw, vs, s], {k: (None if d[k] == float("inf") else d[k]) for k in sorted(d)})
    add("kruskal", [arw, vs], E.kruskal(vs, arw)[0])
    perm = random.sample(vs, len(vs)); dag = []
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if random.random() < .35: dag.append((perm[i], perm[j]))
    add("topo", [dag, sorted(vs)], E.topologico(dag, sorted(vs)))
    # busqueda / orden
    a = [random.randint(1, 50) for _ in range(random.randint(2, 12))]
    s_ = sorted(set(a)); x = random.choice(s_ + [random.randint(0, 60)])
    idx, pasos = E.busqueda_binaria(s_, x)
    add("bin", [s_, x], {"i": idx, "p": pasos})
    k = random.randint(1, 5)
    add("burb", [a, k], E.burbuja_pasadas(a, k))
    add("sel", [a, k], E.seleccion_pasadas(a, k))
    add("ins", [a, k], E.insercion_pasadas(a, k))
    add("inv", a, E.inversiones(a))
    add("inscomp", a, E.comparaciones_insercion(a))
    arr, p = E.particion_lomuto(a)
    add("lomuto", a, {"a": arr, "p": p})
    add("merge", a, E.merge_sort_trazas(a)[1])
    # varios
    nn = random.randint(1, 60)
    add("copias", nn, E.copias_arreglo_dinamico(nn))
    add("fibcalls", random.randint(0, 12), None)
    c = [random.choice("ed") for _ in range(random.randint(1, 14))]
    cap = random.randint(2, 7)
    add("circ", [cap, c], list(E.cola_circular_indices(cap, "".join(c))))
    ops = []; tam = 0
    for _ in range(random.randint(3, 12)):
        if tam and random.random() < .4: ops.append(["d"]); tam -= 1
        else: ops.append(["i", random.randint(1, 30)]); tam += 1
    for tipo in ("pila", "cola"):
        eops = [("i", o[1]) if o[0] == "i" else ("s",) for o in ops]
        sal, rest = E.simular_pila_cola(eops, tipo)
        add("sim", [ops, tipo], {"out": sal, "rest": rest})
    pal = random.sample(["casa", "caso", "cama", "cosa", "mesa", "masa", "mano", "mapa", "mar", "mas", "meta", "mono"], random.randint(1, 6))
    add("trie", pal, E.trie_nodos(E.trie_construir(pal)))
    pr = random.choice(["ca", "ma", "me", "mo"])
    add("triepref", [pal, pr], E.trie_prefijo(pal, pr))

# fib calls en python
for c in casos:
    if c["f"] == "fibcalls": c["out"] = E.llamadas_fib(c["in"])

JS = r'''
const ALG = require(process.argv[2]);
const casos = JSON.parse(require("fs").readFileSync(process.argv[3], "utf8"));
const fallos = {}; let n = 0;
const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
function rep(f, e, o, i){ fallos[f] = fallos[f] || []; if (fallos[f].length < 3) fallos[f].push({in: i, esperado: e, obtuvo: o}); }
for (const c of casos) {
  let got, i = c.in; n++;
  switch (c.f) {
    case "tree": { const t = ALG.bstBuild(i); got = {pre: ALG.preorder(t), in: ALG.inorder(t), post: ALG.postorder(t), niv: ALG.levelorder(t), h: ALG.height(t), hojas: ALG.leaves(t), n: ALG.count(t)}; break; }
    case "path": got = ALG.bstPath(ALG.bstBuild(i[0]), i[1]).path; break;
    case "del": got = ALG.preorder(ALG.bstDelete(ALG.bstBuild(i[0]), i[1], i[2])); break;
    case "avl": { const r = ALG.avlBuild(i); got = {rot: ALG.avlRotaciones(i), h: ALG.height(r.root), pre: ALG.preorder(r.root)}; break; }
    case "heapins": { let h = []; for (const v of i[0]) h = ALG.heapInsert(h, v, i[1]); got = h; break; }
    case "heapbuild": got = ALG.heapBuild(i[0], i[1]); break;
    case "heapext": { const e = ALG.heapExtract(i[0], i[1]); got = {raiz: e.raiz, heap: e.heap}; break; }
    case "hashopen": { const r = ALG.hashOpen(i[0], i[1], i[2]); got = {t: r.table, p: r.probes}; break; }
    case "hashchain": got = ALG.hashChain(i[0], i[1]); break;
    case "bfs": { const g = ALG.adj(i[0], false); i[1].forEach(v => { if (!(v in g)) g[v] = []; }); got = ALG.bfs(g, i[2]).order; break; }
    case "dfs": { const g = ALG.adj(i[0], false); i[1].forEach(v => { if (!(v in g)) g[v] = []; }); got = ALG.dfs(g, i[2]); break; }
    case "comp": got = ALG.components(i[1], i[0]); break;
    case "ciclo": got = ALG.hasCycleUndirected(i[1], i[0]); break;
    case "dijk": { const r = ALG.dijkstra(i[1], i[0], i[2], false); got = {}; for (const k of Object.keys(r.dist).sort()) got[k] = r.dist[k] === Infinity ? null : r.dist[k]; break; }
    case "kruskal": got = ALG.kruskal(i[1], i[0]).total; break;
    case "topo": got = ALG.topo(i[1], i[0]); break;
    case "bin": { const r = ALG.binarySearch(i[0], i[1]); got = {i: r.index, p: r.steps}; break; }
    case "burb": got = ALG.bubblePasses(i[0], i[1]); break;
    case "sel": got = ALG.selectionPasses(i[0], i[1]); break;
    case "ins": got = ALG.insertionPasses(i[0], i[1]); break;
    case "inv": got = ALG.inversions(i); break;
    case "inscomp": got = ALG.insertionComparisons(i); break;
    case "lomuto": { const r = ALG.lomuto(i); got = {a: r.array, p: r.pivot}; break; }
    case "merge": got = ALG.mergeSortComparisons(i).comps; break;
    case "copias": got = ALG.dynamicArrayCopies(i); break;
    case "fibcalls": got = ALG.fibCalls(i); break;
    case "circ": { const r = ALG.circularQueue(i[0], i[1]); got = [r.front, r.next, r.count]; break; }
    case "sim": { const r = ALG.simulate(i[0], i[1]); got = {out: r.out, rest: r.rest}; break; }
    case "trie": got = ALG.trieNodes(i); break;
    case "triepref": got = ALG.triePrefix(i[0], i[1]); break;
    default: throw new Error("caso desconocido " + c.f);
  }
  if (!eq(got, c.out)) rep(c.f, c.out, got, c.in);
}
console.log(JSON.stringify({n, fallos}));
'''

tmp = os.path.join(RAIZ, "tests", "_casos.json")
js = os.path.join(RAIZ, "tests", "_cruce.js")
json.dump(casos, open(tmp, "w"))
open(js, "w").write(JS)
try:
    r = subprocess.run(["node", js, os.path.join(RAIZ, "docs", "assets", "algos.js"), tmp], capture_output=True, text=True)
finally:
    os.remove(tmp); os.remove(js)
if r.returncode:
    print(r.stderr); sys.exit(1)
res = json.loads(r.stdout)
print(f"casos comparados: {res['n']}")
if res["fallos"]:
    for f, l in res["fallos"].items():
        print("FALLA", f); [print("  ", x) for x in l]
    sys.exit(1)
print("OK: JS y Python coinciden en todos los casos")
