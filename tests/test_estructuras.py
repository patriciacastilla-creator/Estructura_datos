"""Tests de las implementaciones de referencia (contra definiciones y la biblioteca estándar)."""
import heapq
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "generador"))
import estructuras as E

random.seed(12345)


def valores(n, hi=99):
    return random.sample(range(1, hi + 1), n)


def test_abb():
    for _ in range(300):
        vs = valores(random.randint(1, 15))
        r = E.abb_construir(vs)
        assert E.es_abb(r)
        assert E.inorden(r) == sorted(vs)
        assert sorted(E.preorden(r)) == sorted(vs) == sorted(E.postorden(r)) == sorted(E.niveles(r))
        # reconstruir desde preorden da el mismo árbol
        assert E.preorden(E.abb_construir(E.preorden(r))) == E.preorden(r)
        x = random.choice(vs)
        for modo in ("sucesor", "predecesor"):
            r2 = E.abb_eliminar(E.abb_construir(vs), x, modo)
            assert E.es_abb(r2)
            assert E.inorden(r2) == sorted(set(vs) - {x})
        ok, camino = E.abb_buscar(r, x)
        assert ok and camino[-1] == x
        ok, camino = E.abb_buscar(r, 1000)
        assert not ok


def test_avl():
    for _ in range(300):
        vs = valores(random.randint(1, 30))
        r = E.avl_construir(vs)
        assert E.es_abb(r) and E.es_avl(r)
        assert E.inorden(r) == sorted(vs)
        n = len(vs)
        # una cota clásica: altura (en aristas) <= 1.44 log2(n+2)
        import math
        assert E.altura(r) <= 1.4405 * math.log2(n + 2)


def test_rn():
    for _ in range(300):
        vs = valores(random.randint(1, 40))
        t = E.rn_construir(vs)
        assert E.es_abb(t.raiz)
        E.rn_valido(t.raiz)
        assert E.inorden(t.raiz) == sorted(vs)


def test_heap():
    for _ in range(300):
        vs = [random.randint(1, 99) for _ in range(random.randint(1, 20))]
        for menor in (True, False):
            a = []
            for v in vs:
                a = E.heap_insertar(a, v, menor)
                assert E.es_heap(a, menor)
            b = E.heap_construir(vs, menor)
            assert E.es_heap(b, menor) and sorted(b) == sorted(vs)
        a = E.heap_construir(vs)
        sacados = []
        while a:
            m, a = E.heap_extraer(a)
            sacados.append(m)
            assert E.es_heap(a)
        assert sacados == sorted(vs)
        assert E.heap_sort(vs) == sorted(vs)


def test_hash():
    for _ in range(300):
        m = random.choice([7, 11, 13])
        k = random.randint(1, m // 2)
        claves = random.sample(range(1, 200), k)
        for modo in ("lineal", "cuadratico", "doble"):
            tabla, sond = E.hash_abierto(m, claves, modo)
            assert None not in sond, (m, claves, modo)
            assert sorted(x for x in tabla if x is not None) == sorted(claves)
            for c in claves:
                assert E.hash_buscar_abierto(tabla, c, modo) >= 1
        enc = E.hash_encadenado(m, claves)
        assert sum(len(x) for x in enc) == len(claves)


def grafo_aleatorio(n, p, ponderado=True, dirigido=False):
    nodos = [chr(65 + i) for i in range(n)]
    aristas = []
    for u, v in itertools.combinations(nodos, 2):
        if random.random() < p:
            aristas.append((u, v, random.randint(1, 9)))
    return nodos, aristas


def test_grafos():
    for _ in range(200):
        nodos, aristas = grafo_aleatorio(random.randint(2, 8), 0.5)
        g = E.lista_ady(aristas)
        for u in nodos:
            g.setdefault(u, [])
        s = nodos[0]
        comp = set(E.dfs(g, s))
        assert set(E.bfs(g, s)) == comp
        # Dijkstra vs Bellman-Ford vs Floyd en grafo no dirigido
        dirig = aristas + [(v, u, w) for u, v, w in aristas]
        d1 = E.dijkstra(g, s)
        d2, neg = E.bellman_ford(nodos, dirig, s)
        d3 = E.floyd_warshall(nodos, dirig)[s]
        assert not neg
        assert d1 == d2 == d3
        # MST: Kruskal y Prim coinciden en peso sobre la componente de s
        sub = [e for e in aristas if e[0] in comp and e[1] in comp]
        if len(comp) > 1:
            pk, _ = E.kruskal(sorted(comp), sub)
            pp, _ = E.prim(g, s)
            assert pk == pp


def test_topologico():
    for _ in range(200):
        n = random.randint(3, 8)
        nodos = [chr(65 + i) for i in range(n)]
        perm = nodos[:]
        random.shuffle(perm)
        aristas = [(perm[i], perm[j]) for i in range(n) for j in range(i + 1, n) if random.random() < 0.4]
        orden = E.topologico(aristas, nodos)
        assert orden is not None
        pos = {u: i for i, u in enumerate(orden)}
        assert all(pos[u] < pos[v] for u, v in aristas)
    assert E.topologico([("A", "B"), ("B", "A")], ["A", "B"]) is None


def test_ordenamiento():
    for _ in range(300):
        a = [random.randint(1, 50) for _ in range(random.randint(2, 10))]
        assert E.burbuja_pasadas(a, len(a)) == sorted(a)
        assert E.seleccion_pasadas(a, len(a)) == sorted(a)
        assert E.insercion_pasadas(a, len(a)) == sorted(a)
        assert E.merge_sort_trazas(a)[0] == sorted(a)
        p, i = E.particion_lomuto(a)
        assert all(x <= p[i] for x in p[:i]) and all(x > p[i] for x in p[i + 1:])
        assert sorted(p) == sorted(a)
        s = sorted(set(a))
        x = random.choice(s + [1000])
        idx, pasos = E.busqueda_binaria(s, x)
        assert (idx == -1) == (x not in s)
        # el burbuja hace exactamente `inversiones` intercambios
        b, cambios = list(a), 0
        for p_ in range(len(b) - 1):
            for j in range(len(b) - 1 - p_):
                if b[j] > b[j + 1]:
                    b[j], b[j + 1] = b[j + 1], b[j]
                    cambios += 1
        assert cambios == E.inversiones(a)


def test_trie_btree():
    pals = ["casa", "cosa", "caso", "cama", "camino", "mesa", "me"]
    assert E.trie_nodos(E.trie_construir(pals)) == len({p[:i] for p in pals for i in range(1, len(p) + 1)})
    for t in (2, 3):
        for _ in range(200):
            vs = valores(random.randint(1, 40))
            b = E.ArbolB(t)
            for v in vs:
                b.insertar(v)
                b.valido()
            plano = [k for nivel in b.por_niveles() for nodo in nivel for k in nodo]
            assert sorted(plano) == sorted(vs)


def test_misc():
    assert E.copias_arreglo_dinamico(8) == 1 + 2 + 4
    assert E.llamadas_fib(5) == 15
    assert E.fib(10) == 55
    assert E.iteraciones_logaritmico(16) == 4
    assert E.iteraciones_anidado_triangular(5) == 10
    assert E.posfija_evaluar("3 4 + 2 *".split()) == 14
    # 3 encoladas, 2 desencoladas (frente=2, 1 elemento), 2 encoladas más: 3 elementos
    # y la próxima posición libre es (2 + 3) mod 5 = 0
    assert E.cola_circular_indices(5, "eeeddee") == (2, 0, 3)
    assert E.simular_pila_cola([("i", 1), ("i", 2), ("s",), ("i", 3), ("s",)], "pila") == ([2, 3], [1])


if __name__ == "__main__":
    for nombre, f in list(globals().items()):
        if nombre.startswith("test_"):
            f()
            print("ok", nombre)
