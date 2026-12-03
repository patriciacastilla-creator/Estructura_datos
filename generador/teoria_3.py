"""Teoría 3: bloques 5 (grafos) y 6 (búsqueda y ordenamiento)."""
import math

import dibujos as D
import estructuras as E
from plantilla import (codigo, definicion, figura, hilo, lista, mat, nota, p,
                       profundizar, seccion, tabla)

TITULO = "Teoría 3 · Grafos, búsqueda y ordenamiento"
BAJADA = "Modelar redes y relaciones arbitrarias, y los algoritmos clásicos para encontrar y ordenar datos."

INTRO = """
<div class="bloque-intro">
<p>Los árboles son un caso particular de una estructura más general: el <strong>grafo</strong>, donde cualquier elemento puede relacionarse con cualquier otro.
Esta última página estudia los grafos, sus algoritmos clásicos (recorridos, caminos mínimos, árbol de expansión mínima, orden topológico) y cierra con los
algoritmos de <strong>búsqueda y ordenamiento</strong>, que usan casi todas las estructuras vistas.</p>
<p>La biblioteca ahora es una <em>red de sedes</em>: A = Central, B = Ingeniería, C = Ciencias, D = Humanidades, E = Salud, F = Posgrado; las aristas son rutas de traslado de
libros y sus pesos, los minutos de viaje.</p>
</div>
"""

# Red de sedes (no dirigida, ponderada) usada en varias secciones
RED = [("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5), ("C", "D", 8), ("C", "E", 10),
       ("D", "E", 2), ("D", "F", 6), ("E", "F", 3)]
NODOS = list("ABCDEF")
# Grafo sin pesos para ilustrar BFS frente a DFS
RECORRIDO = [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), ("C", "F"), ("E", "F"), ("D", "G")]


def _pos_hex():
    # disposición manual de la red de sedes (más legible que el círculo)
    return {"A": (40, 100), "B": (130, 30), "C": (130, 170), "D": (260, 30), "E": (260, 170), "F": (350, 100)}


# ============================================================== BLOQUE 5
def _sec_5_1():
    g_nd = D.svg_grafo(NODOS, RED, posiciones=_pos_hex(), titulo="Grafo no dirigido ponderado")
    dirigido = [("A", "C"), ("B", "C"), ("C", "D"), ("C", "E"), ("D", "F"), ("E", "F")]
    g_d = D.svg_grafo(NODOS, dirigido, dirigido=True, titulo="Grafo dirigido acíclico")
    dos_comp = D.svg_grafo(list("ABCDE"), [("A", "B"), ("B", "C"), ("D", "E")], posiciones={"A": (40, 40), "B": (120, 40), "C": (200, 40), "D": (290, 40), "E": (370, 40)},
                           titulo="Grafo con dos componentes")
    return seccion(
        "grafos-def", "5.1 Definiciones fundamentales",
        definicion("Grafo",
                   mat("G = (V, E)") + ": un conjunto " + mat("V") + " de <strong>vértices</strong> (nodos) y un conjunto " + mat("E") + " de <strong>aristas</strong> que relacionan pares de vértices. "
                   "Un árbol es un grafo conexo y sin ciclos."),
        hilo("Cada sede es un vértice; cada ruta de traslado entre dos sedes, una arista con su peso en minutos."),
        figura(g_nd, "Grafo <strong>no dirigido y ponderado</strong>: las aristas no tienen sentido y cada una lleva un peso."),
        tabla(["Concepto", "Definición"], [
            ["No dirigido / dirigido", "Las aristas son pares no ordenados " + mat("{u, v}") + " / pares ordenados " + mat("(u → v)") + " con sentido"],
            ["Ponderado", "Cada arista tiene un peso (distancia, costo, tiempo)"],
            ["Adyacentes / incidencia", "Dos vértices unidos por una arista son adyacentes; la arista es incidente a ambos"],
            ["Grado", "Aristas incidentes a un vértice. En dirigidos: <strong>grado de entrada</strong> y <strong>de salida</strong>"],
            ["Camino / longitud", "Secuencia de vértices consecutivamente adyacentes; longitud = cantidad de aristas (o suma de pesos si es ponderado)"],
            ["Ciclo", "Camino cerrado que no repite aristas ni vértices (salvo el inicial = final)"],
            ["Conexo / componentes", "Conexo si hay camino entre todo par de vértices; si no, se parte en <strong>componentes conexas</strong>"],
            ["Fuertemente conexo", "(dirigido) hay camino en ambos sentidos entre todo par de vértices"],
            ["DAG", "<em>Directed Acyclic Graph</em>: dirigido sin ciclos; modela dependencias"],
            ["Denso / disperso", "Denso: " + mat("|E| ≈ |V|²") + "; disperso: " + mat("|E| ≈ |V|")],
        ]),
        figura(dos_comp, "Grafo no conexo con dos componentes: {A, B, C} y {D, E}."),
        p("<strong>Lema del apretón de manos:</strong> en un grafo no dirigido, la suma de los grados de todos los vértices es " + mat("2|E|") + " (cada arista se cuenta en sus dos extremos). "
          "En uno dirigido, la suma de los grados de entrada es igual a la de salida, e igual a " + mat("|E|") + "."),
        codigo("grafo_def", r'''
aristas = [("A","B",4), ("A","C",2), ("B","C",1), ("B","D",5), ("C","D",8),
           ("C","E",10), ("D","E",2), ("D","F",6), ("E","F",3)]

grado = {}
for u, v, w in aristas:
    grado[u] = grado.get(u, 0) + 1
    grado[v] = grado.get(v, 0) + 1
print("grados:", dict(sorted(grado.items())))
print("suma de grados =", sum(grado.values()), "| 2|E| =", 2 * len(aristas))

def componentes(vertices, aristas):
    ady = {v: [] for v in vertices}
    for u, v, *_ in aristas:
        ady[u].append(v); ady[v].append(u)
    visto, comps = set(), []
    for s in vertices:
        if s in visto:
            continue
        comp, pila = [], [s]
        visto.add(s)
        while pila:
            x = pila.pop()
            comp.append(x)
            for y in ady[x]:
                if y not in visto:
                    visto.add(y); pila.append(y)
        comps.append(sorted(comp))
    return comps

print("componentes (red completa):", componentes("ABCDEF", aristas))
print("componentes (sin las rutas de F):", componentes("ABCDEF", [e for e in aristas if "F" not in e[:2]]))

def tiene_ciclo(vertices, aristas):
    """No dirigido: hay ciclo si DFS encuentra un vecino ya visitado que no es el padre."""
    ady = {v: [] for v in vertices}
    for u, v, *_ in aristas:
        ady[u].append(v); ady[v].append(u)
    visto = set()
    def dfs(u, padre):
        visto.add(u)
        for v in ady[u]:
            if v == padre:
                continue
            if v in visto or dfs(v, u):
                return True
        return False
    return any(dfs(s, None) for s in vertices if s not in visto)

print("¿la red tiene ciclos?", tiene_ciclo("ABCDEF", aristas))
print("¿un camino A-B-C-D?   ", tiene_ciclo("ABCD", [("A","B"), ("B","C"), ("C","D")]))
''', titulo="Grados, componentes conexas y detección de ciclos"),
        figura(g_d, "Grafo <strong>dirigido acíclico (DAG)</strong>: se usa más adelante para el orden topológico."),
    )


def _sec_5_2():
    g = E.lista_ady(RED)
    return seccion(
        "grafos-repr", "5.2 Representación: matriz y lista de adyacencia",
        p("Hay dos representaciones estándar. Con " + mat("V = |V|") + " vértices y " + mat("E = |E|") + " aristas:"),
        lista(
            "<strong>Matriz de adyacencia:</strong> arreglo " + mat("V × V") + " donde la celda <em>(i, j)</em> guarda el peso de la arista (o 1/0, o ∞ si no existe). "
            "Espacio " + mat("Θ(V²)") + ".",
            "<strong>Lista de adyacencia:</strong> para cada vértice, la lista de sus vecinos (con peso). Espacio " + mat("Θ(V + E)") + ".",
        ),
        tabla(["Operación", "Matriz", "Lista de adyacencia"], [
            ["Espacio", mat("Θ(V²)"), mat("Θ(V + E)")],
            ["¿Existe la arista (u, v)?", mat("O(1)"), mat("O(grado(u))")],
            ["Recorrer los vecinos de u", mat("O(V)"), mat("O(grado(u))")],
            ["Recorrer todo el grafo (BFS/DFS)", mat("O(V²)"), mat("O(V + E)")],
            ["Conviene en", "grafos <strong>densos</strong>, consultas de existencia", "grafos <strong>dispersos</strong> (la mayoría de las redes reales)"],
        ]),
        codigo("grafo_repr", r'''
aristas = [("A","B",4), ("A","C",2), ("B","C",1), ("B","D",5), ("C","D",8),
           ("C","E",10), ("D","E",2), ("D","F",6), ("E","F",3)]
vertices = "ABCDEF"
indice = {v: i for i, v in enumerate(vertices)}
INF = float("inf")

# Matriz de adyacencia
n = len(vertices)
matriz = [[INF] * n for _ in range(n)]
for u, v, w in aristas:
    matriz[indice[u]][indice[v]] = w
    matriz[indice[v]][indice[u]] = w        # no dirigido: simétrica
print("    " + "  ".join(f"{v:>3}" for v in vertices))
for v, fila in zip(vertices, matriz):
    print(f"{v}   " + "  ".join(f"{'-' if x == INF else x:>3}" for x in fila))

# Lista de adyacencia
lista = {v: [] for v in vertices}
for u, v, w in aristas:
    lista[u].append((v, w))
    lista[v].append((u, w))
for v in vertices:
    print(v, "->", lista[v])

print("¿arista C-E?", matriz[indice["C"]][indice["E"]] != INF, "| peso:", matriz[indice["C"]][indice["E"]])
print("celdas de la matriz:", n * n, "| entradas de la lista:", sum(len(x) for x in lista.values()), "(= 2|E|)")
''', ib=r'''
// Matriz de adyacencia M de N x N con pesos; INF si no hay arista
loop I from 0 to N - 1
   loop J from 0 to N - 1
      M[I][J] = INF
   end loop
end loop
// por cada arista (U, V, W)
M[U][V] = W
M[V][U] = W
''', titulo="Las dos representaciones de la red de sedes"),
        nota("En un grafo no dirigido la matriz es simétrica y cada arista aparece dos veces en las listas; en uno dirigido solo aparece en la lista (y en la celda) del origen."),
    )


def _sec_5_3():
    g = E.lista_ady([(u, v) for u, v in RECORRIDO])
    bfs_o, dfs_o = E.bfs(g, "A"), E.dfs(g, "A")
    pos = {"A": (40, 100), "B": (140, 40), "C": (140, 160), "D": (240, 20), "E": (240, 80), "F": (240, 160), "G": (340, 20)}
    fig = D.svg_grafo(list("ABCDEFG"), RECORRIDO, posiciones=pos, titulo="Grafo para BFS y DFS")
    return seccion(
        "grafos-recorridos", "5.3 Recorridos: búsqueda en anchura (BFS) y en profundidad (DFS)",
        p("Ambos visitan todos los vértices alcanzables desde un origen, marcando los ya visitados para no repetirse. Difieren en la estructura que usan para decidir <em>qué visitar después</em>:"),
        tabla(["", "BFS (anchura)", "DFS (profundidad)"], [
            ["Estructura", "<strong>Cola</strong> (FIFO)", "<strong>Pila</strong> (LIFO) o recursión"],
            ["Orden", "Por distancia creciente al origen: primero todos los vecinos, luego los vecinos de los vecinos", "Se interna por un camino hasta el final y retrocede (<em>backtracking</em>)"],
            ["Costo", mat("O(V + E)") + " con listas", mat("O(V + E)") + " con listas"],
            ["Sirve para", "Caminos más cortos <em>en cantidad de aristas</em>, niveles", "Detectar ciclos, componentes, orden topológico, laberintos"],
            ["Memoria extra", "ancho del grafo (cola)", "profundidad (pila)"],
        ]),
        figura(fig, "Grafo no ponderado de 7 vértices; el origen es A y los vecinos se visitan en orden alfabético."),
        p(f"Con este grafo y origen A: <strong>BFS</strong> visita {', '.join(bfs_o)}; <strong>DFS</strong> visita {', '.join(dfs_o)}. "
          "BFS recorre el nivel de distancia 1 (B, C), luego el de distancia 2 (D, E, F) y luego G; DFS baja por A→B→D→G hasta el fondo, retrocede y sigue."),
        codigo("grafo_bfs_dfs", r'''
from collections import deque

aristas = [("A","B"), ("A","C"), ("B","D"), ("B","E"), ("C","F"), ("E","F"), ("D","G")]
ady = {}
for u, v in aristas:
    ady.setdefault(u, []).append(v)
    ady.setdefault(v, []).append(u)
for u in ady:
    ady[u].sort()

def bfs(origen):
    visto, orden, cola = {origen}, [], deque([origen])
    distancia = {origen: 0}
    while cola:
        u = cola.popleft()
        orden.append(u)
        for v in ady[u]:
            if v not in visto:
                visto.add(v)
                distancia[v] = distancia[u] + 1      # BFS calcula distancias en aristas
                cola.append(v)
    return orden, distancia

def dfs_recursivo(u, visto=None, orden=None):
    visto = set() if visto is None else visto
    orden = [] if orden is None else orden
    visto.add(u)
    orden.append(u)
    for v in ady[u]:
        if v not in visto:
            dfs_recursivo(v, visto, orden)
    return orden

def dfs_iterativo(origen):
    visto, orden, pila = set(), [], [origen]
    while pila:
        u = pila.pop()
        if u in visto:
            continue
        visto.add(u)
        orden.append(u)
        for v in reversed(ady[u]):                   # reversed: para que salga primero el menor
            if v not in visto:
                pila.append(v)
    return orden

orden, dist = bfs("A")
print("BFS:", orden)
print("distancias desde A:", dist)
print("DFS recursivo:", dfs_recursivo("A"))
print("DFS iterativo:", dfs_iterativo("A"))
''', ib=r'''
Q.enqueue(START)
mark START as visited
loop while NOT Q.isEmpty()
   U = Q.dequeue()
   output U
   loop for each V adjacent to U
      if V is not visited then
         mark V as visited
         Q.enqueue(V)
      end if
   end loop
end loop
''', titulo="BFS con cola y DFS con recursión y con pila"),
        nota("Si en el BFS se marca el vértice al <em>sacarlo</em> de la cola en lugar de al <em>meterlo</em>, el mismo vértice puede encolarse varias veces. "
             "Marcarlo al encolarlo es lo que garantiza el costo " + mat("O(V + E)") + "."),
    )


def _sec_5_4():
    return seccion(
        "grafos-caminos", "5.4 Caminos más cortos: Dijkstra, Bellman-Ford y Floyd-Warshall",
        p("En un grafo ponderado, el <strong>camino más corto</strong> minimiza la suma de pesos, no la cantidad de aristas. En la red de sedes, ir de A a B por el "
          "camino directo cuesta 4 min, pero A→C→B cuesta 2 + 1 = 3 min."),
        figura(D.svg_grafo(NODOS, RED, posiciones=_pos_hex(), titulo="Red de sedes"), "Red de sedes con tiempos de traslado en minutos."),
        tabla(["Algoritmo", "Resuelve", "Pesos negativos", "Costo", "Técnica"], [
            ["Dijkstra", "Un origen a todos", "<strong>No</strong>", mat("O((V + E) log V)") + " con montículo", "Voraz: fija siempre el vértice no fijado más cercano"],
            ["Bellman-Ford", "Un origen a todos", "Sí; detecta ciclos negativos", mat("O(V · E)"), "Relaja todas las aristas " + mat("V − 1") + " veces"],
            ["Floyd-Warshall", "Todos los pares", "Sí (sin ciclos negativos)", mat("O(V³)"), "Programación dinámica"],
        ]),
        p("<strong>Relajar</strong> una arista " + mat("(u, v, w)") + " es preguntarse: ¿pasar por " + mat("u") + " mejora la mejor distancia conocida a " + mat("v") + "? "
          "Es decir, si " + mat("dist[u] + w < dist[v]") + " se actualiza " + mat("dist[v]") + ". Los tres algoritmos se basan en relajaciones."),
        codigo("grafo_dijkstra", r'''
import heapq

aristas = [("A","B",4), ("A","C",2), ("B","C",1), ("B","D",5), ("C","D",8),
           ("C","E",10), ("D","E",2), ("D","F",6), ("E","F",3)]
ady = {}
for u, v, w in aristas:
    ady.setdefault(u, []).append((v, w))
    ady.setdefault(v, []).append((u, w))

def dijkstra(origen):
    dist = {u: float("inf") for u in ady}
    previo = {origen: None}
    dist[origen] = 0
    pq = [(0, origen)]                                   # montículo de (distancia, vértice)
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:                                  # entrada vieja: ya hay algo mejor
            continue
        for v, w in ady[u]:
            if d + w < dist[v]:                          # relajación
                dist[v] = d + w
                previo[v] = u
                heapq.heappush(pq, (dist[v], v))
    return dist, previo

def camino(previo, destino):
    ruta = []
    while destino is not None:
        ruta.append(destino)
        destino = previo[destino]
    return ruta[::-1]

dist, previo = dijkstra("A")
print("distancias desde A:", dict(sorted(dist.items())))
for destino in "BDF":
    print(f"A -> {destino}: {camino(previo, destino)} costo {dist[destino]}")
''', ib=r'''
loop for each V in VERTICES
   DIST[V] = INF
end loop
DIST[START] = 0
PQ.add(START, 0)
loop while NOT PQ.isEmpty()
   U = PQ.removeMin()
   loop for each (V, W) adjacent to U
      if DIST[U] + W < DIST[V] then
         DIST[V] = DIST[U] + W
         PQ.add(V, DIST[V])
      end if
   end loop
end loop
''', titulo="Dijkstra con cola de prioridad"),
        p("<strong>Por qué Dijkstra exige pesos no negativos.</strong> Su razonamiento es: “el vértice con menor distancia provisoria ya no puede mejorar, porque cualquier otro camino hacia él pasaría por vértices más lejanos y los pesos solo suman”. "
          "Con una arista negativa esa premisa falla. Ejemplo dirigido: A→B (1), B→D (1), A→C (2), C→B (−5). El mejor camino a D es A→C→B→D con costo −2."),
        codigo("grafo_bellman", r'''
def dijkstra_clasico(vertices, aristas, origen):
    """Versión clásica: cada vértice se 'cierra' al sacarlo y no se vuelve a tocar."""
    import heapq
    ady = {v: [] for v in vertices}
    for u, v, w in aristas:
        ady[u].append((v, w))
    dist = {v: float("inf") for v in vertices}
    dist[origen], cerrado, pq = 0, set(), [(0, origen)]
    while pq:
        d, u = heapq.heappop(pq)
        if u in cerrado:
            continue
        cerrado.add(u)
        for v, w in ady[u]:
            if v not in cerrado and d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist

def bellman_ford(vertices, aristas, origen):
    dist = {v: float("inf") for v in vertices}
    dist[origen] = 0
    for _ in range(len(vertices) - 1):                  # V-1 pasadas relajando TODAS las aristas
        for u, v, w in aristas:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    ciclo_negativo = any(dist[u] + w < dist[v] for u, v, w in aristas)   # una pasada más
    return dist, ciclo_negativo

V = "ABCD"
aristas = [("A","B",1), ("B","D",1), ("A","C",2), ("C","B",-5)]
print("Dijkstra clásico:", dijkstra_clasico(V, aristas, "A"))
print("Bellman-Ford:    ", bellman_ford(V, aristas, "A"))

# Un ciclo negativo B->C->D->B (-3 + 2 - 2 = -3): no existe camino mínimo
con_ciclo = [("A","B",4), ("A","C",5), ("B","C",-3), ("C","D",2), ("D","B",-2)]
print("con ciclo negativo:", bellman_ford(V, con_ciclo, "A")[1])
''', titulo="Dijkstra falla con pesos negativos; Bellman-Ford no"),
        p("<strong>Floyd-Warshall</strong> calcula la distancia entre <em>todos</em> los pares con programación dinámica. Sea " + mat("d_k[i][j]") + " la mejor distancia de " + mat("i") + " a " + mat("j") + " "
          "usando solo los primeros " + mat("k") + " vértices como intermedios: " + mat("d_k[i][j] = min(d_{k−1}[i][j], d_{k−1}[i][k] + d_{k−1}[k][j])") + ": o bien no pasa por el vértice " + mat("k") + ", o sí."),
        codigo("grafo_floyd", r'''
INF = float("inf")
V = "ABCD"
aristas = [("A","B",4), ("A","C",5), ("B","C",-3), ("C","D",2), ("B","D",6), ("D","A",1)]

d = {u: {v: (0 if u == v else INF) for v in V} for u in V}
for u, v, w in aristas:
    d[u][v] = w

for k in V:                          # k: vértice intermedio permitido
    for i in V:
        for j in V:
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]

print("    " + "".join(f"{v:>5}" for v in V))
for i in V:
    print(f"{i}   " + "".join(f"{'inf' if d[i][j] == INF else d[i][j]:>5}" for j in V))
''', ib=r'''
loop K from 0 to N - 1
   loop I from 0 to N - 1
      loop J from 0 to N - 1
         if D[I][K] + D[K][J] < D[I][J] then
            D[I][J] = D[I][K] + D[K][J]
         end if
      end loop
   end loop
end loop
''', titulo="Floyd-Warshall: todos los pares"),
    )


def _sec_5_5():
    total, elegidas = E.kruskal(NODOS, RED)
    sel = [(u, v) for u, v, _ in elegidas]
    return seccion(
        "grafos-mst", "5.5 Árbol de expansión mínima: Kruskal y Prim",
        definicion("Árbol de expansión mínima (MST)",
                   "Dado un grafo no dirigido, ponderado y conexo, es un subconjunto de aristas que conecta <strong>todos</strong> los vértices, <strong>sin ciclos</strong> "
                   "(por lo tanto " + mat("V − 1") + " aristas) y con <strong>peso total mínimo</strong>."),
        hilo("Se quiere habilitar traslados entre todas las sedes construyendo la menor cantidad de minutos de rutas: es un MST."),
        figura(D.svg_grafo(NODOS, RED, posiciones=_pos_hex(), resaltar=sel, titulo="MST de la red de sedes"),
               f"En rojo, el árbol de expansión mínima de la red de sedes: {len(elegidas)} aristas, peso total {total}."),
        p("<strong>Propiedad del corte.</strong> Para cualquier partición de los vértices en dos grupos, la arista más liviana que cruza entre ellos pertenece a algún MST. "
          "Los dos algoritmos son voraces y se apoyan en ella:"),
        lista(
            "<strong>Kruskal:</strong> ordena las aristas por peso y las agrega de menor a mayor <em>siempre que no formen un ciclo</em> con las ya elegidas. "
            "Para detectar ciclos usa una estructura <strong>Union-Find</strong> (conjuntos disjuntos). Costo " + mat("O(E log E)") + ", dominado por el ordenamiento.",
            "<strong>Prim:</strong> parte de un vértice y hace crecer un único árbol, agregando en cada paso la arista más liviana que lo conecta con un vértice nuevo. "
            "Con un montículo cuesta " + mat("O(E log V)") + ".",
        ),
        p("<strong>Union-Find</strong> mantiene una partición en conjuntos con dos operaciones: <code>buscar(x)</code> (representante del conjunto) y <code>unir(a, b)</code>. "
          "Con <em>compresión de caminos</em> y <em>unión por rango</em> cada operación cuesta " + mat("O(α(n))") + ", donde " + mat("α") + " (inversa de Ackermann) es menor que 5 para cualquier <em>n</em> imaginable."),
        codigo("grafo_mst", r'''
import heapq

class UnionFind:
    def __init__(self, elementos):
        self.padre = {x: x for x in elementos}
        self.rango = {x: 0 for x in elementos}

    def buscar(self, x):
        while self.padre[x] != x:
            self.padre[x] = self.padre[self.padre[x]]     # compresión de caminos
            x = self.padre[x]
        return x

    def unir(self, a, b):
        ra, rb = self.buscar(a), self.buscar(b)
        if ra == rb:
            return False                                  # ya estaban conectados: formaría un ciclo
        if self.rango[ra] < self.rango[rb]:
            ra, rb = rb, ra
        self.padre[rb] = ra                               # el de menor rango cuelga del mayor
        if self.rango[ra] == self.rango[rb]:
            self.rango[ra] += 1
        return True

def kruskal(vertices, aristas):
    uf, elegidas, total = UnionFind(vertices), [], 0
    for u, v, w in sorted(aristas, key=lambda e: (e[2], e[0], e[1])):
        if uf.unir(u, v):
            elegidas.append((u, v, w))
            total += w
    return total, elegidas

def prim(vertices, aristas, origen):
    ady = {v: [] for v in vertices}
    for u, v, w in aristas:
        ady[u].append((v, w)); ady[v].append((u, w))
    visto, total, elegidas = {origen}, 0, []
    pq = [(w, origen, v) for v, w in ady[origen]]
    heapq.heapify(pq)
    while pq:
        w, u, v = heapq.heappop(pq)
        if v in visto:
            continue
        visto.add(v)
        total += w
        elegidas.append((u, v, w))
        for x, wx in ady[v]:
            if x not in visto:
                heapq.heappush(pq, (wx, v, x))
    return total, elegidas

aristas = [("A","B",4), ("A","C",2), ("B","C",1), ("B","D",5), ("C","D",8),
           ("C","E",10), ("D","E",2), ("D","F",6), ("E","F",3)]
tk, ek = kruskal("ABCDEF", aristas)
tp, ep = prim("ABCDEF", aristas, "A")
print("Kruskal:", ek, "-> peso", tk)
print("Prim:   ", ep, "-> peso", tp)
assert tk == tp                                           # el peso mínimo es único aunque el árbol pudiera no serlo
''', ib=r'''
sort EDGES by weight, ascending
TOTAL = 0
loop for each (U, V, W) in EDGES
   if find(U) != find(V) then
      union(U, V)
      TOTAL = TOTAL + W
      output (U, V)
   end if
end loop
''', titulo="Union-Find, Kruskal y Prim sobre la red de sedes"),
        nota("El <em>peso</em> mínimo es único, pero el <em>árbol</em> puede no serlo si hay aristas de igual peso. Cuando todos los pesos son distintos, el MST es único."),
    )


def _sec_5_6():
    aristas = [("A", "C"), ("B", "C"), ("C", "D"), ("C", "E"), ("D", "F"), ("E", "F")]
    return seccion(
        "grafos-topo", "5.6 Orden topológico",
        definicion("Orden topológico",
                   "Ordenamiento lineal de los vértices de un grafo <strong>dirigido acíclico</strong> tal que, para toda arista " + mat("u → v") + ", " + mat("u") + " aparece <em>antes</em> que " + mat("v") + ". "
                   "Existe si y solo si el grafo no tiene ciclos; puede haber varios."),
        hilo("El plan de estudios: A = Programación I, B = Matemática Discreta, C = Estructuras de Datos (requiere A y B), D = Algoritmos y E = Bases de Datos (requieren C), F = Proyecto Final (requiere D y E). "
             "Un orden topológico es un orden válido de cursado."),
        figura(D.svg_grafo(NODOS, aristas, dirigido=True, titulo="Correlatividades"), "Cada flecha va del requisito a la materia que lo necesita."),
        p("<strong>Algoritmo de Kahn.</strong> Se calcula el grado de entrada de cada vértice. Los de grado 0 (sin prerrequisitos pendientes) pasan a una cola; "
          "al sacar uno, se lo agrega al resultado y se descuenta 1 al grado de sus sucesores, encolando los que llegan a 0. Si al final quedaron vértices sin colocar, "
          "hay un <strong>ciclo</strong>. Costo " + mat("O(V + E)") + ". (La alternativa es un DFS que agrega cada vértice al terminar de explorarlo y luego invierte la lista.)"),
        codigo("grafo_topo", r'''
import heapq

def orden_topologico(vertices, aristas):
    """Kahn; entre candidatos toma la etiqueta menor. Devuelve la lista o None si hay ciclo."""
    ady = {v: [] for v in vertices}
    grado_entrada = {v: 0 for v in vertices}
    for u, v in aristas:
        ady[u].append(v)
        grado_entrada[v] += 1
    listos = [v for v in vertices if grado_entrada[v] == 0]
    heapq.heapify(listos)
    orden = []
    while listos:
        u = heapq.heappop(listos)
        orden.append(u)
        for v in ady[u]:
            grado_entrada[v] -= 1
            if grado_entrada[v] == 0:
                heapq.heappush(listos, v)
    return orden if len(orden) == len(vertices) else None

plan = [("A","C"), ("B","C"), ("C","D"), ("C","E"), ("D","F"), ("E","F")]
print("orden de cursado:", orden_topologico("ABCDEF", plan))

# Si se agrega una correlatividad F -> C se forma el ciclo C -> D -> F -> C
print("con F -> C:", orden_topologico("ABCDEF", plan + [("F", "C")]))
''', ib=r'''
loop for each V in VERTICES
   if INDEGREE[V] == 0 then Q.enqueue(V) end if
end loop
loop while NOT Q.isEmpty()
   U = Q.dequeue()
   output U
   loop for each V adjacent to U
      INDEGREE[V] = INDEGREE[V] - 1
      if INDEGREE[V] == 0 then Q.enqueue(V) end if
   end loop
end loop
''', titulo="Algoritmo de Kahn y detección de ciclos"),
    )


# ============================================================== BLOQUE 6
def _sec_6_1():
    n = 10 ** 6
    return seccion(
        "busqueda", "6.1 Búsqueda lineal y búsqueda binaria",
        p("La <strong>búsqueda lineal</strong> examina los elementos uno por uno hasta encontrar el buscado: " + mat("O(n)") + ", funciona con cualquier colección y no exige orden. "
          "La <strong>búsqueda binaria</strong> exige un arreglo <strong>ordenado</strong> con acceso directo por índice: compara con el elemento del medio y descarta la mitad que no puede contenerlo."),
        p(f"Cada comparación reduce el espacio de búsqueda a la mitad, de modo que se necesitan a lo sumo " + mat("⌊log₂ n⌋ + 1") + f" comparaciones: para <em>n</em> = 1.000.000 son {math.floor(math.log2(n)) + 1}, frente a un millón de la búsqueda lineal."),
        hilo("El catálogo de libros ordenado por código es un arreglo ordenado: encontrar un libro entre un millón lleva a lo sumo 20 comparaciones."),
        codigo("busqueda_binaria", r'''
def busqueda_binaria(a, x):
    """Devuelve (índice o -1, lista de posiciones examinadas). Precondición: a está ordenado."""
    lo, hi, pasos = 0, len(a) - 1, []
    while lo <= hi:                         # invariante: si x está, está en a[lo..hi]
        medio = (lo + hi) // 2
        pasos.append(medio)
        if a[medio] == x:
            return medio, pasos
        if a[medio] < x:
            lo = medio + 1                  # descarta la mitad izquierda
        else:
            hi = medio - 1                  # descarta la mitad derecha
    return -1, pasos

a = [3, 8, 12, 17, 21, 26, 33, 40, 47, 52, 60]
print("buscar 33:", busqueda_binaria(a, 33))
print("buscar 3: ", busqueda_binaria(a, 3))
print("buscar 50:", busqueda_binaria(a, 50))

import math
for n in (10, 1000, 1_000_000):
    peor = math.floor(math.log2(n)) + 1
    print(f"n = {n:>9}: a lo sumo {peor} comparaciones")

from bisect import bisect_left
i = bisect_left(a, 33)
print("bisect_left (biblioteca estándar):", i, a[i] == 33)
''', ib=r'''
LOW = 0
HIGH = N - 1
FOUND = -1
loop while LOW <= HIGH AND FOUND == -1
   MID = (LOW + HIGH) div 2
   if A[MID] == X then
      FOUND = MID
   else if A[MID] < X then
      LOW = MID + 1
   else
      HIGH = MID - 1
   end if
end loop
output FOUND
''', titulo="Búsqueda binaria con su traza"),
        nota("Dos errores clásicos: usar la búsqueda binaria sobre datos <em>sin ordenar</em> (el resultado es incorrecto sin avisar) y escribir mal los límites "
             "(<code>lo &lt;= hi</code>, <code>medio ± 1</code>), lo que produce bucles infinitos. En lenguajes con enteros de ancho fijo, calcular el medio como <code>lo + (hi - lo) // 2</code> evita el desborde de <code>lo + hi</code>."),
    )


def _traza_burbuja():
    a = [5, 2, 9, 1, 7]
    filas = []
    for k in range(0, len(a)):
        filas.append([f"{k}", " ".join(map(str, E.burbuja_pasadas(a, k))),
                      " ".join(map(str, E.seleccion_pasadas(a, k))), " ".join(map(str, E.insercion_pasadas(a, k)))])
    return tabla(["Pasada", "Burbuja", "Selección", "Inserción"], filas)


def _sec_6_2():
    return seccion(
        "orden-elemental", "6.2 Ordenamiento elemental: burbuja, selección e inserción",
        p("Los tres son sencillos, no usan memoria extra y cuestan " + mat("O(n²)") + " en el caso general; sirven para entender las ideas y para arreglos pequeños."),
        lista(
            "<strong>Burbuja:</strong> recorre el arreglo intercambiando vecinos desordenados; tras cada pasada el mayor restante “flota” hasta su lugar al final.",
            "<strong>Selección:</strong> en cada paso elige el mínimo del tramo sin ordenar y lo coloca al comienzo. Hace a lo sumo " + mat("n − 1") + " intercambios.",
            "<strong>Inserción:</strong> mantiene un prefijo ordenado e inserta cada nuevo elemento en su lugar desplazando los mayores. Es muy rápido si los datos ya están casi ordenados.",
        ),
        p("Estado del arreglo <code>[5, 2, 9, 1, 7]</code> tras cada pasada (para inserción, tras insertar el elemento siguiente al prefijo ordenado):"),
        _traza_burbuja(),
        codigo("orden_elemental", r'''
def burbuja(a):
    a = list(a)
    comp = camb = 0
    for pasada in range(len(a) - 1):
        for j in range(len(a) - 1 - pasada):
            comp += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                camb += 1
    return a, comp, camb

def seleccion(a):
    a = list(a)
    comp = camb = 0
    for i in range(len(a) - 1):
        m = i
        for j in range(i + 1, len(a)):
            comp += 1
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
            camb += 1
    return a, comp, camb

def insercion(a):
    a = list(a)
    comp = camb = 0
    for i in range(1, len(a)):
        x, j = a[i], i - 1
        while j >= 0:
            comp += 1
            if a[j] > x:
                a[j + 1] = a[j]               # desplaza
                camb += 1
                j -= 1
            else:
                break
        a[j + 1] = x
    return a, comp, camb

entradas = {
    "ordenado    ": list(range(1, 11)),
    "inverso     ": list(range(10, 0, -1)),
    "mezclado    ": [5, 2, 9, 1, 7, 3, 10, 4, 8, 6],
}
print("entrada       algoritmo   comparaciones  intercambios/desplazamientos")
for nombre, datos in entradas.items():
    for f in (burbuja, seleccion, insercion):
        res, comp, camb = f(datos)
        assert res == sorted(datos)
        print(f"{nombre}  {f.__name__:<10}  {comp:>8}  {camb:>14}")
''', ib=r'''
loop PASS from 0 to N - 2
   loop J from 0 to N - 2 - PASS
      if A[J] > A[J + 1] then
         TEMP = A[J]
         A[J] = A[J + 1]
         A[J + 1] = TEMP
      end if
   end loop
end loop
''', titulo="Los tres algoritmos con contadores"),
        tabla(["", "Burbuja", "Selección", "Inserción"], [
            ["Mejor caso", mat("O(n)") + " con corte anticipado; " + mat("O(n²)") + " sin él", mat("O(n²)"), mat("O(n)") + " (ya ordenado)"],
            ["Caso medio / peor", mat("O(n²)"), mat("O(n²)"), mat("O(n²)")],
            ["Intercambios", "hasta " + mat("n(n−1)/2"), "a lo sumo " + mat("n − 1"), "desplazamientos = inversiones"],
            ["Estable", "sí", "no (en su versión habitual)", "sí"],
            ["Espacio extra", mat("O(1)"), mat("O(1)"), mat("O(1)")],
        ]),
        definicion("Estabilidad", "Un ordenamiento es <strong>estable</strong> si los elementos con clave igual conservan su orden relativo original. Importa al ordenar por varios criterios sucesivos "
                                   "(por ejemplo, primero por título y luego por autor: el segundo orden debe respetar el primero)."),
        profundizar("inversiones: lo que realmente mide el burbuja y la inserción", p(
            "Una <em>inversión</em> es un par " + mat("i < j") + " con " + mat("a[i] > a[j]") + ". Cada intercambio de vecinos del burbuja elimina exactamente una inversión, y cada desplazamiento de la inserción también; "
            "por eso ambos hacen tantas operaciones como inversiones tenga el arreglo: 0 si está ordenado, " + mat("n(n−1)/2") + " si está al revés. "
            "Esto explica que la inserción sea " + mat("O(n)") + " en datos casi ordenados.")),
    )


def _sec_6_3():
    return seccion(
        "orden-eficiente", "6.3 Ordenamiento eficiente: merge sort, quicksort y heapsort",
        p("Rompen la barrera cuadrática usando <em>divide y conquista</em> o una estructura auxiliar, y llegan a " + mat("O(n log n)") + "."),
        lista(
            "<strong>Merge sort:</strong> divide el arreglo en dos mitades, ordena cada una recursivamente y las <em>mezcla</em> en una pasada. Recurrencia " + mat("T(n) = 2T(n/2) + O(n)") + " → " + mat("Θ(n log n)") + " <em>siempre</em>. "
            "Es estable y usa " + mat("O(n)") + " de memoria extra.",
            "<strong>Quicksort:</strong> elige un <em>pivote</em>, <em>particiona</em> dejando los menores a su izquierda y los mayores a su derecha (el pivote queda en su posición final) y ordena recursivamente ambos lados. "
            "Promedio " + mat("O(n log n)") + ", in situ. Con mala suerte (pivote siempre el mínimo o el máximo, por ejemplo al tomar el último elemento de un arreglo ya ordenado) cae a " + mat("O(n²)") + ".",
            "<strong>Heapsort:</strong> construye un max-heap y extrae el máximo repetidamente (ver el montículo en la Teoría 2). " + mat("O(n log n)") + " garantizado, in situ, pero no estable.",
        ),
        codigo("orden_eficiente", r'''
def merge_sort(a):
    """Devuelve (lista ordenada, comparaciones realizadas)."""
    if len(a) <= 1:
        return list(a), 0
    m = len(a) // 2
    izq, ci = merge_sort(a[:m])
    der, cd = merge_sort(a[m:])
    res, i, j, c = [], 0, 0, 0
    while i < len(izq) and j < len(der):
        c += 1
        if izq[i] <= der[j]:                  # <= mantiene la estabilidad
            res.append(izq[i]); i += 1
        else:
            res.append(der[j]); j += 1
    res += izq[i:] + der[j:]
    return res, ci + cd + c

def quicksort(a, pivote="ultimo"):
    """Quicksort in situ con partición de Lomuto. Devuelve (lista, comparaciones)."""
    a, cuenta = list(a), [0]

    def particionar(lo, hi):
        if pivote == "mediana3":              # mediana de primero, medio y último
            medio = (lo + hi) // 2
            tres = sorted([(a[lo], lo), (a[medio], medio), (a[hi], hi)])
            p = tres[1][1]
            a[p], a[hi] = a[hi], a[p]
        piv, i = a[hi], lo - 1
        for j in range(lo, hi):
            cuenta[0] += 1
            if a[j] <= piv:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[hi] = a[hi], a[i + 1]
        return i + 1

    def rec(lo, hi):
        if lo < hi:
            p = particionar(lo, hi)
            rec(lo, p - 1)
            rec(p + 1, hi)
    rec(0, len(a) - 1)
    return a, cuenta[0]

n = 64
casos = {
    "ordenado": list(range(n)),
    "inverso":  list(range(n, 0, -1)),
    "mezclado": [(i * 37) % n for i in range(n)],      # permutación fija
}
print(f"n = {n}   merge sort | quicksort (pivote último) | quicksort (mediana de 3)")
for nombre, datos in casos.items():
    ms, cm = merge_sort(datos)
    q1, c1 = quicksort(datos, "ultimo")
    q2, c2 = quicksort(datos, "mediana3")
    assert ms == q1 == q2 == sorted(datos)
    print(f"{nombre:<9} {cm:>10}  {c1:>26}  {c2:>24}")
print("n(n-1)/2 =", n * (n - 1) // 2, "| n*log2(n) =", n * 6)
''', ib=r'''
procedure quicksort(A, LOW, HIGH)
   if LOW < HIGH then
      P = partition(A, LOW, HIGH)
      quicksort(A, LOW, P - 1)
      quicksort(A, P + 1, HIGH)
   end if
end procedure
''', titulo="Merge sort y quicksort: contar comparaciones"),
        nota("Con el pivote en el último elemento, un arreglo <em>ordenado</em> es el peor caso de quicksort (cerca de " + mat("n²/2") + " comparaciones), mientras que el merge sort no cambia. "
             "Tomar la mediana de tres o un pivote aleatorio evita ese caso en la práctica."),
        p("<strong>¿Se puede ordenar más rápido que n log n?</strong> No con algoritmos que solo <em>comparan</em> elementos. Un algoritmo así equivale a un árbol de decisión binario cuyas hojas son las "
          + mat("n!") + " permutaciones posibles; un árbol binario con " + mat("n!") + " hojas tiene altura al menos " + mat("log₂(n!) = Θ(n log n)") + ". "
          "Para superarlo hay que no comparar: el <em>ordenamiento por conteo</em> y el <em>radix sort</em> aprovechan que las claves son enteros acotados y logran " + mat("O(n + k)") + "."),
        tabla(["Algoritmo", "Mejor", "Medio", "Peor", "Espacio extra", "Estable"], [
            ["Burbuja", mat("O(n)"), mat("O(n²)"), mat("O(n²)"), mat("O(1)"), "sí"],
            ["Selección", mat("O(n²)"), mat("O(n²)"), mat("O(n²)"), mat("O(1)"), "no"],
            ["Inserción", mat("O(n)"), mat("O(n²)"), mat("O(n²)"), mat("O(1)"), "sí"],
            ["Merge sort", mat("O(n log n)"), mat("O(n log n)"), mat("O(n log n)"), mat("O(n)"), "sí"],
            ["Quicksort", mat("O(n log n)"), mat("O(n log n)"), mat("O(n²)"), mat("O(log n)") + " (pila)", "no"],
            ["Heapsort", mat("O(n log n)"), mat("O(n log n)"), mat("O(n log n)"), mat("O(1)"), "no"],
        ]),
        p("En la práctica, el <code>sorted()</code> de Python usa <em>Timsort</em>, un híbrido de merge sort e inserción que explota los tramos ya ordenados: estable, " + mat("O(n log n)") + " en el peor caso y " + mat("O(n)") + " si los datos ya están ordenados."),
    )


def _sec_6_4():
    return seccion(
        "mapa", "6.4 Cierre: cómo elegir una estructura",
        p("Resumen de costos de las estructuras estudiadas, con <em>n</em> elementos:"),
        tabla(["Estructura", "Acceso por posición", "Buscar valor", "Insertar", "Eliminar", "Notas"], [
            ["Arreglo", mat("O(1)"), mat("O(n)") + " (" + mat("O(log n)") + " si ordenado)", mat("O(n)") + " (final: " + mat("O(1)") + " amort.)", mat("O(n)"), "memoria contigua"],
            ["Lista enlazada", mat("O(n)"), mat("O(n)"), mat("O(1)") + " (con el nodo / al inicio)", mat("O(1)") + " (con el nodo)", "sin desplazar elementos"],
            ["Pila / cola", "—", mat("O(n)"), mat("O(1)"), mat("O(1)") + " (en su extremo)", "LIFO / FIFO"],
            ["ABB (sin balancear)", "—", mat("O(h)") + ", hasta " + mat("O(n)"), mat("O(h)"), mat("O(h)"), "recorrido inorden ordenado"],
            ["AVL / Rojo-Negro", "—", mat("O(log n)"), mat("O(log n)"), mat("O(log n)"), "garantizado; orden y rangos"],
            ["Montículo", "—", mat("O(n)"), mat("O(log n)"), mat("O(log n)") + " (solo la raíz)", "mínimo/máximo en " + mat("O(1)")],
            ["Tabla hash", "—", mat("O(1)") + " medio", mat("O(1)") + " medio", mat("O(1)") + " medio", "sin orden"],
            ["Árbol B / B+", "—", mat("O(log n)"), mat("O(log n)"), mat("O(log n)"), "pocos accesos a disco"],
            ["Trie", "—", mat("O(L)"), mat("O(L)"), mat("O(L)"), "prefijos; " + mat("L") + " = longitud de la clave"],
        ]),
        p("<strong>Preguntas que ayudan a decidir:</strong>"),
        lista(
            "¿Se busca por <em>clave exacta</em> y no importa el orden? → <strong>tabla hash</strong>.",
            "¿Hace falta recorrer en orden, hallar el siguiente o consultar <em>rangos</em>? → <strong>árbol balanceado</strong> (o una lista ordenada si casi no hay modificaciones).",
            "¿Siempre interesa el menor o el mayor, con inserciones continuas? → <strong>montículo</strong>.",
            "¿El orden de atención es de llegada o inverso? → <strong>cola</strong> o <strong>pila</strong>.",
            "¿Los datos viven en disco o son enormes? → <strong>árbol B+</strong>.",
            "¿Se consultan prefijos de cadenas? → <strong>trie</strong>.",
            "¿Hay relaciones arbitrarias entre elementos (redes, dependencias, rutas)? → <strong>grafo</strong>, con lista de adyacencia si es disperso.",
            "¿Se accede por posición y apenas se inserta en el medio? → <strong>arreglo</strong>.",
        ),
        hilo("La biblioteca usó <em>cada</em> estructura del curso: un arreglo ordenado para el catálogo (búsqueda binaria), un árbol AVL para el índice en memoria, un árbol B+ para el índice en disco, "
             "una tabla hash para el ISBN, un trie para el autocompletado, una cola para el mostrador, una pila para deshacer, un montículo para las reservas urgentes y un grafo para la red de sedes. "
             "Ninguna estructura es la mejor: cada una gana en algo y pierde en algo."),
        nota("Ahora practicá: la <a href=\"practica-dinamica.html\">práctica dinámica</a> genera preguntas nuevas en cada intento y la <a href=\"practica-estatica.html\">práctica estática</a> trae "
             "ejercicios graduales con solución desarrollada."),
    )


BLOQUES = [
    (5, "Estructuras no lineales: grafos", [_sec_5_1(), _sec_5_2(), _sec_5_3(), _sec_5_4(), _sec_5_5(), _sec_5_6()]),
    (6, "Algoritmos asociados: búsqueda y ordenamiento", [_sec_6_1(), _sec_6_2(), _sec_6_3(), _sec_6_4()]),
]
