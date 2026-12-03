"""
Implementaciones de referencia de estructuras de datos y algoritmos.

Se usan para dos cosas:
  1) calcular las soluciones de la práctica estática (nada se escribe "a mano");
  2) actuar como oráculo: tests/cruzar_js.py compara estas funciones contra las
     versiones en JavaScript que usa la práctica dinámica.
"""
from collections import deque
import heapq


# ============================================================ ÁRBOLES BINARIOS
class Nodo:
    def __init__(self, v):
        self.v = v
        self.izq = None
        self.der = None
        self.h = 1          # altura en nodos (solo AVL)
        self.color = "N"    # solo rojo-negro: 'R' o 'N'
        self.padre = None   # solo rojo-negro


def abb_insertar(raiz, v):
    """Inserta v (ignora duplicados). Devuelve la raíz."""
    if raiz is None:
        return Nodo(v)
    act = raiz
    while True:
        if v == act.v:
            return raiz
        lado = "izq" if v < act.v else "der"
        sig = getattr(act, lado)
        if sig is None:
            setattr(act, lado, Nodo(v))
            return raiz
        act = sig


def abb_construir(valores):
    r = None
    for v in valores:
        r = abb_insertar(r, v)
    return r


def abb_buscar(raiz, v):
    """Devuelve (encontrado, camino de valores comparados)."""
    camino, act = [], raiz
    while act is not None:
        camino.append(act.v)
        if v == act.v:
            return True, camino
        act = act.izq if v < act.v else act.der
    return False, camino


def _minimo(n):
    while n.izq is not None:
        n = n.izq
    return n


def _maximo(n):
    while n.der is not None:
        n = n.der
    return n


def abb_eliminar(raiz, v, modo="sucesor"):
    """Elimina v. Con dos hijos usa sucesor inorden o predecesor inorden."""
    if raiz is None:
        return None
    if v < raiz.v:
        raiz.izq = abb_eliminar(raiz.izq, v, modo)
    elif v > raiz.v:
        raiz.der = abb_eliminar(raiz.der, v, modo)
    else:
        if raiz.izq is None:
            return raiz.der
        if raiz.der is None:
            return raiz.izq
        if modo == "sucesor":
            s = _minimo(raiz.der)
            raiz.v = s.v
            raiz.der = abb_eliminar(raiz.der, s.v, modo)
        else:
            p = _maximo(raiz.izq)
            raiz.v = p.v
            raiz.izq = abb_eliminar(raiz.izq, p.v, modo)
    return raiz


def preorden(n):
    return [] if n is None else [n.v] + preorden(n.izq) + preorden(n.der)


def inorden(n):
    return [] if n is None else inorden(n.izq) + [n.v] + inorden(n.der)


def postorden(n):
    return [] if n is None else postorden(n.izq) + postorden(n.der) + [n.v]


def niveles(n):
    if n is None:
        return []
    res, cola = [], deque([n])
    while cola:
        x = cola.popleft()
        res.append(x.v)
        if x.izq:
            cola.append(x.izq)
        if x.der:
            cola.append(x.der)
    return res


def altura(n):
    """Altura en aristas; el árbol vacío vale -1 y una hoja vale 0."""
    return -1 if n is None else 1 + max(altura(n.izq), altura(n.der))


def hojas(n):
    if n is None:
        return []
    if n.izq is None and n.der is None:
        return [n.v]
    return hojas(n.izq) + hojas(n.der)


def contar(n):
    return 0 if n is None else 1 + contar(n.izq) + contar(n.der)


def es_abb(n, lo=float("-inf"), hi=float("inf")):
    if n is None:
        return True
    return lo < n.v < hi and es_abb(n.izq, lo, n.v) and es_abb(n.der, n.v, hi)


# ------------------------------------------------------------------------ AVL
def _h(n):
    return n.h if n else 0


def _act(n):
    n.h = 1 + max(_h(n.izq), _h(n.der))


def factor(n):
    return _h(n.izq) - _h(n.der)


def _rot_der(y):
    x = y.izq
    y.izq, x.der = x.der, y
    _act(y)
    _act(x)
    return x


def _rot_izq(x):
    y = x.der
    x.der, y.izq = y.izq, x
    _act(x)
    _act(y)
    return y


def avl_insertar(n, v, log=None):
    """Inserta en un AVL. log recibe (caso, valor del nodo desbalanceado)."""
    if n is None:
        return Nodo(v)
    if v < n.v:
        n.izq = avl_insertar(n.izq, v, log)
    elif v > n.v:
        n.der = avl_insertar(n.der, v, log)
    else:
        return n
    _act(n)
    fb = factor(n)
    if fb > 1:
        if v < n.izq.v:
            if log is not None:
                log.append(("LL", n.v))
            return _rot_der(n)
        if log is not None:
            log.append(("LR", n.v))
        n.izq = _rot_izq(n.izq)
        return _rot_der(n)
    if fb < -1:
        if v > n.der.v:
            if log is not None:
                log.append(("RR", n.v))
            return _rot_izq(n)
        if log is not None:
            log.append(("RL", n.v))
        n.der = _rot_der(n.der)
        return _rot_izq(n)
    return n


def avl_construir(valores, log=None):
    r = None
    for v in valores:
        r = avl_insertar(r, v, log)
    return r


def es_avl(n):
    if n is None:
        return True
    return abs(altura(n.izq) - altura(n.der)) <= 1 and es_avl(n.izq) and es_avl(n.der)


# ----------------------------------------------------------------- ROJO-NEGRO
class ArbolRN:
    def __init__(self):
        self.raiz = None
        self.casos = []     # registro de operaciones (recoloreo / rotaciones)

    def _rot_izq(self, x):
        y = x.der
        x.der = y.izq
        if y.izq:
            y.izq.padre = x
        y.padre = x.padre
        if x.padre is None:
            self.raiz = y
        elif x is x.padre.izq:
            x.padre.izq = y
        else:
            x.padre.der = y
        y.izq = x
        x.padre = y

    def _rot_der(self, x):
        y = x.izq
        x.izq = y.der
        if y.der:
            y.der.padre = x
        y.padre = x.padre
        if x.padre is None:
            self.raiz = y
        elif x is x.padre.der:
            x.padre.der = y
        else:
            x.padre.izq = y
        y.der = x
        x.padre = y

    def insertar(self, v):
        z = Nodo(v)
        z.color = "R"
        padre, act = None, self.raiz
        while act is not None:
            padre = act
            if v == act.v:
                return
            act = act.izq if v < act.v else act.der
        z.padre = padre
        if padre is None:
            self.raiz = z
        elif v < padre.v:
            padre.izq = z
        else:
            padre.der = z
        self._reparar(z)

    def _reparar(self, z):
        while z.padre is not None and z.padre.color == "R":
            ab = z.padre.padre
            if z.padre is ab.izq:
                tio = ab.der
                if tio is not None and tio.color == "R":
                    z.padre.color = tio.color = "N"
                    ab.color = "R"
                    self.casos.append(("recolorear", ab.v))
                    z = ab
                else:
                    if z is z.padre.der:
                        z = z.padre
                        self._rot_izq(z)
                        self.casos.append(("rot_izq", z.v))
                    z.padre.color = "N"
                    z.padre.padre.color = "R"
                    self._rot_der(z.padre.padre)
                    self.casos.append(("rot_der", z.padre.v))
            else:
                tio = ab.izq
                if tio is not None and tio.color == "R":
                    z.padre.color = tio.color = "N"
                    ab.color = "R"
                    self.casos.append(("recolorear", ab.v))
                    z = ab
                else:
                    if z is z.padre.izq:
                        z = z.padre
                        self._rot_der(z)
                        self.casos.append(("rot_der", z.v))
                    z.padre.color = "N"
                    z.padre.padre.color = "R"
                    self._rot_izq(z.padre.padre)
                    self.casos.append(("rot_izq", z.padre.v))
        self.raiz.color = "N"


def rn_construir(valores):
    t = ArbolRN()
    for v in valores:
        t.insertar(v)
    return t


def rn_valido(raiz):
    """Comprueba las 5 propiedades. Devuelve la altura negra o lanza AssertionError."""
    assert raiz is None or raiz.color == "N", "la raíz debe ser negra"

    def rec(n):
        if n is None:
            return 1
        if n.color == "R":
            for h in (n.izq, n.der):
                assert h is None or h.color == "N", "dos rojos seguidos"
        a, b = rec(n.izq), rec(n.der)
        assert a == b, "alturas negras distintas"
        return a + (1 if n.color == "N" else 0)
    return rec(raiz)


# ------------------------------------------------------------------------ HEAP
def _subir(a, i, menor):
    while i > 0:
        p = (i - 1) // 2
        if (a[i] < a[p]) if menor else (a[i] > a[p]):
            a[i], a[p] = a[p], a[i]
            i = p
        else:
            break


def _bajar(a, i, n, menor):
    while True:
        h, m = 2 * i + 1, i
        for c in (h, h + 1):
            if c < n and ((a[c] < a[m]) if menor else (a[c] > a[m])):
                m = c
        if m == i:
            return
        a[i], a[m] = a[m], a[i]
        i = m


def heap_insertar(a, v, menor=True):
    a = list(a) + [v]
    _subir(a, len(a) - 1, menor)
    return a


def heap_extraer(a, menor=True):
    """Devuelve (raíz extraída, heap resultante)."""
    a = list(a)
    raiz = a[0]
    ultimo = a.pop()
    if a:
        a[0] = ultimo
        _bajar(a, 0, len(a), menor)
    return raiz, a


def heap_construir(a, menor=True):
    """Construcción de Floyd, de abajo hacia arriba, O(n)."""
    a = list(a)
    for i in range(len(a) // 2 - 1, -1, -1):
        _bajar(a, i, len(a), menor)
    return a


def heap_sort(a):
    a = heap_construir(a, menor=False)
    for fin in range(len(a) - 1, 0, -1):
        a[0], a[fin] = a[fin], a[0]
        _bajar(a, 0, fin, False)
    return a


def es_heap(a, menor=True):
    for i in range(1, len(a)):
        p = (i - 1) // 2
        if (a[i] < a[p]) if menor else (a[i] > a[p]):
            return False
    return True


# ------------------------------------------------------------------------ HASH
def hash_abierto(m, claves, modo="lineal"):
    """
    Direccionamiento abierto con h(k) = k mod m.
      lineal:     (h + i) mod m
      cuadratico: (h + i^2) mod m
      doble:      (h + i*h2) mod m, h2(k) = 1 + (k mod (m-1))
    Devuelve (tabla, sondeos por clave). Una clave no insertable da None en sondeos.
    """
    tabla = [None] * m
    sondeos = []
    for k in claves:
        h = k % m
        h2 = 1 + (k % (m - 1)) if modo == "doble" else 1
        colocado = False
        for i in range(m):
            if modo == "lineal":
                pos = (h + i) % m
            elif modo == "cuadratico":
                pos = (h + i * i) % m
            else:
                pos = (h + i * h2) % m
            if tabla[pos] is None:
                tabla[pos] = k
                sondeos.append(i + 1)
                colocado = True
                break
        if not colocado:
            sondeos.append(None)
    return tabla, sondeos


def hash_encadenado(m, claves):
    tabla = [[] for _ in range(m)]
    for k in claves:
        tabla[k % m].append(k)
    return tabla


def hash_buscar_abierto(tabla, k, modo="lineal"):
    """Número de posiciones examinadas hasta encontrar k o un hueco vacío."""
    m = len(tabla)
    h = k % m
    h2 = 1 + (k % (m - 1)) if modo == "doble" else 1
    for i in range(m):
        if modo == "lineal":
            pos = (h + i) % m
        elif modo == "cuadratico":
            pos = (h + i * i) % m
        else:
            pos = (h + i * h2) % m
        if tabla[pos] is None or tabla[pos] == k:
            return i + 1
    return m


# ---------------------------------------------------------------------- GRAFOS
def lista_ady(aristas, dirigido=False):
    """aristas: lista de (u, v) o (u, v, peso). Vecinos ordenados por etiqueta."""
    g = {}
    for e in aristas:
        u, v = e[0], e[1]
        w = e[2] if len(e) > 2 else 1
        g.setdefault(u, [])
        g.setdefault(v, [])
        g[u].append((v, w))
        if not dirigido:
            g[v].append((u, w))
    for u in g:
        g[u].sort()
    return g


def bfs(g, s):
    visto, orden, cola = {s}, [], deque([s])
    while cola:
        u = cola.popleft()
        orden.append(u)
        for v, _ in g[u]:
            if v not in visto:
                visto.add(v)
                cola.append(v)
    return orden


def dfs(g, s):
    visto, orden = set(), []

    def rec(u):
        visto.add(u)
        orden.append(u)
        for v, _ in g[u]:
            if v not in visto:
                rec(v)
    rec(s)
    return orden


def componentes(g):
    visto, comps = set(), []
    for u in sorted(g):
        if u not in visto:
            comp = dfs(g, u)
            visto.update(comp)
            comps.append(sorted(comp))
    return comps


def dijkstra(g, s):
    dist = {u: float("inf") for u in g}
    dist[s] = 0
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in g[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist


def bellman_ford(nodos, aristas, s):
    """aristas dirigidas (u, v, w). Devuelve (dist, hay_ciclo_negativo)."""
    dist = {u: float("inf") for u in nodos}
    dist[s] = 0
    for _ in range(len(nodos) - 1):
        for u, v, w in aristas:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    neg = any(dist[u] + w < dist[v] for u, v, w in aristas)
    return dist, neg


def floyd_warshall(nodos, aristas):
    inf = float("inf")
    d = {u: {v: (0 if u == v else inf) for v in nodos} for u in nodos}
    for u, v, w in aristas:
        d[u][v] = min(d[u][v], w)
    for k in nodos:
        for i in nodos:
            for j in nodos:
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d


class UnionFind:
    def __init__(self, elementos):
        self.p = {x: x for x in elementos}
        self.r = {x: 0 for x in elementos}

    def buscar(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def unir(self, a, b):
        ra, rb = self.buscar(a), self.buscar(b)
        if ra == rb:
            return False
        if self.r[ra] < self.r[rb]:
            ra, rb = rb, ra
        self.p[rb] = ra
        if self.r[ra] == self.r[rb]:
            self.r[ra] += 1
        return True


def kruskal(nodos, aristas):
    """Devuelve (peso total, aristas elegidas en orden). Desempate: (w, u, v)."""
    uf, elegidas, total = UnionFind(nodos), [], 0
    for u, v, w in sorted(aristas, key=lambda e: (e[2], e[0], e[1])):
        if uf.unir(u, v):
            elegidas.append((u, v, w))
            total += w
    return total, elegidas


def prim(g, s):
    """Devuelve (peso total, aristas elegidas en orden de incorporación)."""
    visto, total, elegidas = {s}, 0, []
    pq = [(w, s, v) for v, w in g[s]]
    heapq.heapify(pq)
    while pq:
        w, u, v = heapq.heappop(pq)
        if v in visto:
            continue
        visto.add(v)
        total += w
        elegidas.append((u, v, w))
        for x, wx in g[v]:
            if x not in visto:
                heapq.heappush(pq, (wx, v, x))
    return total, elegidas


def topologico(aristas, nodos):
    """Algoritmo de Kahn; entre varios candidatos toma la etiqueta menor.
    Devuelve la lista, o None si hay ciclo."""
    g = {u: [] for u in nodos}
    grado = {u: 0 for u in nodos}
    for u, v in aristas:
        g[u].append(v)
        grado[v] += 1
    cand = [u for u in nodos if grado[u] == 0]
    heapq.heapify(cand)
    orden = []
    while cand:
        u = heapq.heappop(cand)
        orden.append(u)
        for v in g[u]:
            grado[v] -= 1
            if grado[v] == 0:
                heapq.heappush(cand, v)
    return orden if len(orden) == len(nodos) else None


# ------------------------------------------------------ BÚSQUEDA / ORDENAMIENTO
def busqueda_binaria(a, x):
    """Devuelve (índice o -1, lista de índices del medio examinados)."""
    lo, hi, pasos = 0, len(a) - 1, []
    while lo <= hi:
        mid = (lo + hi) // 2
        pasos.append(mid)
        if a[mid] == x:
            return mid, pasos
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, pasos


def burbuja_pasadas(a, k):
    """Lista tras k pasadas del burbuja clásico (sin cortar antes)."""
    a = list(a)
    for p in range(min(k, len(a) - 1)):
        for j in range(len(a) - 1 - p):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def seleccion_pasadas(a, k):
    a = list(a)
    for i in range(min(k, len(a) - 1)):
        m = min(range(i, len(a)), key=lambda j: (a[j], j))
        a[i], a[m] = a[m], a[i]
    return a


def insercion_pasadas(a, k):
    """Lista tras insertar los primeros k elementos siguientes al primero."""
    a = list(a)
    for i in range(1, min(k + 1, len(a))):
        x, j = a[i], i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


def inversiones(a):
    return sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])


def comparaciones_insercion(a):
    a, c = list(a), 0
    for i in range(1, len(a)):
        x, j = a[i], i - 1
        while j >= 0:
            c += 1
            if a[j] > x:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = x
    return c


def particion_lomuto(a):
    """Partición con pivote = último elemento. Devuelve (lista, índice del pivote)."""
    a = list(a)
    piv, i = a[-1], -1
    for j in range(len(a) - 1):
        if a[j] <= piv:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[-1] = a[-1], a[i + 1]
    return a, i + 1


def merge_sort_trazas(a):
    """Devuelve (lista ordenada, cantidad de comparaciones al mezclar)."""
    if len(a) <= 1:
        return list(a), 0
    m = len(a) // 2
    izq, ci = merge_sort_trazas(a[:m])
    der, cd = merge_sort_trazas(a[m:])
    res, i, j, c = [], 0, 0, 0
    while i < len(izq) and j < len(der):
        c += 1
        if izq[i] <= der[j]:
            res.append(izq[i]); i += 1
        else:
            res.append(der[j]); j += 1
    res += izq[i:] + der[j:]
    return res, ci + cd + c


# ------------------------------------------------------------------------ TRIE
def trie_construir(palabras):
    raiz = {}
    for p in palabras:
        nodo = raiz
        for ch in p:
            nodo = nodo.setdefault(ch, {})
        nodo["$"] = True
    return raiz


def trie_nodos(raiz):
    """Cantidad de nodos sin contar la raíz ni las marcas de fin."""
    return sum(1 + trie_nodos(h) for ch, h in raiz.items() if ch != "$")


def trie_prefijo(palabras, pref):
    return sorted(p for p in set(palabras) if p.startswith(pref))


# --------------------------------------------------------------------- ÁRBOL B
class NodoB:
    def __init__(self, hoja=True):
        self.claves = []
        self.hijos = []
        self.hoja = hoja


class ArbolB:
    """Árbol B de grado mínimo t (cada nodo guarda entre t-1 y 2t-1 claves)."""

    def __init__(self, t):
        self.t = t
        self.raiz = NodoB()

    def _partir(self, padre, i):
        t = self.t
        y = padre.hijos[i]
        z = NodoB(y.hoja)
        medio = y.claves[t - 1]
        z.claves = y.claves[t:]
        y.claves = y.claves[:t - 1]
        if not y.hoja:
            z.hijos = y.hijos[t:]
            y.hijos = y.hijos[:t]
        padre.hijos.insert(i + 1, z)
        padre.claves.insert(i, medio)

    def insertar(self, k):
        t = self.t
        r = self.raiz
        if len(r.claves) == 2 * t - 1:
            s = NodoB(False)
            s.hijos = [r]
            self.raiz = s
            self._partir(s, 0)
        self._ins_no_lleno(self.raiz, k)

    def _ins_no_lleno(self, x, k):
        if k in x.claves:
            return
        i = len(x.claves) - 1
        if x.hoja:
            x.claves.append(k)
            x.claves.sort()
            return
        while i >= 0 and k < x.claves[i]:
            i -= 1
        i += 1
        if len(x.hijos[i].claves) == 2 * self.t - 1:
            self._partir(x, i)
            if k == x.claves[i]:
                return
            if k > x.claves[i]:
                i += 1
        self._ins_no_lleno(x.hijos[i], k)

    def por_niveles(self):
        res, nivel = [], [self.raiz]
        while nivel:
            res.append([list(n.claves) for n in nivel])
            nivel = [h for n in nivel for h in n.hijos]
        return res

    def valido(self):
        t, profs = self.t, set()

        def rec(n, prof, es_raiz):
            assert n.claves == sorted(n.claves)
            assert len(n.claves) <= 2 * t - 1
            if not es_raiz:
                assert len(n.claves) >= t - 1
            if n.hoja:
                profs.add(prof)
                return
            assert len(n.hijos) == len(n.claves) + 1
            for h in n.hijos:
                rec(h, prof + 1, False)
        rec(self.raiz, 0, True)
        assert len(profs) == 1, "todas las hojas deben estar a la misma profundidad"
        return True


# ------------------------------------------------------------- COMPLEJIDAD ETC.
def copias_arreglo_dinamico(n, cap_inicial=1):
    """Elementos copiados en total al agregar n elementos duplicando la capacidad."""
    cap, tam, copias = cap_inicial, 0, 0
    for _ in range(n):
        if tam == cap:
            copias += tam
            cap *= 2
        tam += 1
    return copias


def llamadas_fib(n):
    """Cantidad de llamadas de la versión recursiva ingenua de fib (fib(0)=0, fib(1)=1)."""
    if n < 2:
        return 1
    return 1 + llamadas_fib(n - 1) + llamadas_fib(n - 2)


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def iteraciones_anidado_triangular(n):
    """for i in range(n): for j in range(i): -> iteraciones del cuerpo."""
    return sum(i for i in range(n))


def iteraciones_logaritmico(n):
    """i = 1; while i < n: i *= 2  -> iteraciones."""
    i, c = 1, 0
    while i < n:
        i *= 2
        c += 1
    return c


def simular_pila_cola(ops, tipo):
    """ops: lista de ('i', x) o ('s',). Devuelve (lista de salidas, contenido final)."""
    estructura, salidas = deque(), []
    for op in ops:
        if op[0] == "i":
            estructura.append(op[1])
        else:
            if estructura:
                salidas.append(estructura.pop() if tipo == "pila" else estructura.popleft())
            else:
                salidas.append(None)
    return salidas, list(estructura)


def posfija_evaluar(tokens):
    pila = []
    for t in tokens:
        if t in "+-*/":
            b, a = pila.pop(), pila.pop()
            pila.append({"+": a + b, "-": a - b, "*": a * b, "/": a // b}[t])
        else:
            pila.append(int(t))
    return pila[0]


def cola_circular_indices(cap, ops):
    """Cola circular con 'frente' y 'cantidad'. ops: 'e' (enqueue) o 'd' (dequeue).
    Devuelve (frente, final_siguiente, cantidad)."""
    frente, cant = 0, 0
    for op in ops:
        if op == "e" and cant < cap:
            cant += 1
        elif op == "d" and cant > 0:
            frente = (frente + 1) % cap
            cant -= 1
    return frente, (frente + cant) % cap, cant
