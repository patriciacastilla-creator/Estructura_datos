"""Teoría 2: bloques 3 (árboles) y 4 (tablas hash y conjuntos)."""
import math

import dibujos as D
import estructuras as E
from plantilla import (codigo, definicion, figura, hilo, lista, mat, nota, p,
                       profundizar, seccion, solo_ib, tabla)

TITULO = "Teoría 2 · Árboles, montículos y tablas hash"
BAJADA = "Estructuras jerárquicas que reducen la búsqueda a O(log n) y tablas que la reducen a O(1) en promedio."

INTRO = """
<div class="bloque-intro">
<p>La Teoría 1 terminó con una limitación: en una lista, una pila o una cola <em>buscar</em> cuesta O(n). Aquí se rompe esa barrera de dos formas:
organizando los datos <strong>jerárquicamente</strong> (árboles) o <strong>calculando dónde están</strong> a partir de la clave (tablas hash).</p>
<p>Seguimos con la biblioteca: el <em>catálogo</em> de libros se vuelve un árbol de búsqueda; el <em>índice por ISBN</em>, una tabla hash;
las <em>reservas urgentes</em>, un montículo; el <em>índice de una base de datos</em>, un árbol B; y el <em>autocompletado</em> del buscador, un trie.</p>
</div>
"""


def rejilla(*figuras):
    return '<div class="rejilla">' + "".join(figuras) + "</div>"


def arbol_desde_arreglo(a):
    """Convierte un arreglo en árbol binario completo (hijos 2i+1 y 2i+2)."""
    nodos = [E.Nodo(v) for v in a]
    for i, n in enumerate(nodos):
        if 2 * i + 1 < len(nodos):
            n.izq = nodos[2 * i + 1]
        if 2 * i + 2 < len(nodos):
            n.der = nodos[2 * i + 2]
    return nodos[0] if nodos else None


ARBOL_BASE = [50, 30, 70, 20, 40, 60, 80, 10, 25, 45]      # el mismo de la actividad de clase


# ============================================================== BLOQUE 3
def _sec_3_1():
    r = E.abb_construir(ARBOL_BASE)
    prof_45 = len(E.abb_buscar(r, 45)[1]) - 1
    jerarquia = ("Biblioteca", [
        ("Ciencias", [("Física", []), ("Química", [])]),
        ("Ingeniería", [("Sistemas", [("Datos", []), ("Redes", [])]), ("Civil", [])]),
        ("Humanidades", []),
    ])
    return seccion(
        "arboles-conceptos", "3.1 Árboles: conceptos generales y recorridos",
        definicion("Árbol",
                   "Estructura <strong>jerárquica</strong> formada por <strong>nodos</strong> y <strong>aristas</strong>, con un nodo distinguido llamado "
                   "<strong>raíz</strong>, tal que todo otro nodo tiene exactamente un <strong>padre</strong> y se llega a él por un único camino desde la raíz. "
                   "Un árbol con <em>n</em> nodos tiene exactamente <em>n − 1</em> aristas y no tiene ciclos."),
        hilo("La clasificación de la biblioteca es un árbol general: la raíz es “Biblioteca”, sus hijos son las grandes áreas y las hojas, las especialidades."),
        figura(D.svg_arbol_general(jerarquia, titulo="Árbol general de la clasificación"), "Árbol general: cada nodo puede tener cualquier cantidad de hijos."),
        p("Terminología, sobre el árbol binario de la figura siguiente (valores 50, 30, 70, 20, 40, 60, 80, 10, 25, 45):"),
        figura(D.svg_arbol(r, titulo="Árbol binario de ejemplo"), "El árbol que usaremos como ejemplo en esta sección."),
        tabla(["Término", "Significado", "En el ejemplo"], [
            ["Raíz", "Único nodo sin padre", str(r.v)],
            ["Hoja", "Nodo sin hijos", ", ".join(map(str, sorted(E.hojas(r))))],
            ["Padre / hijo / hermanos", "Relación directa entre niveles; hermanos comparten padre", "30 es padre de 20 y 40, que son hermanos"],
            ["Ancestros / descendientes", "Nodos en el camino hacia / desde la raíz", "ancestros de 25: 20, 30, 50"],
            ["Grado de un nodo", "Cantidad de hijos", "grado(30) = 2, grado(40) = 1, grado(45) = 0"],
            ["Profundidad (nivel)", "Aristas desde la raíz hasta el nodo", f"profundidad(45) = {prof_45}"],
            ["Altura de un nodo", "Aristas del camino más largo hasta una hoja", f"altura(30) = {E.altura(r.izq)}"],
            ["Altura del árbol", "Altura de la raíz", f"{E.altura(r)}"],
            ["Subárbol", "Un nodo con todos sus descendientes", "subárbol de 70: {70, 60, 80}"],
        ]),
        nota("Hay dos convenciones: contar la altura en <em>aristas</em> (una hoja mide 0 y el árbol vacío −1) o en <em>nodos</em> (una hoja mide 1). "
             "Aquí se usa siempre la de aristas."),
        p("<strong>Recorridos.</strong> Recorrer es visitar cada nodo exactamente una vez. Los tres recorridos en <em>profundidad</em> difieren en <em>cuándo</em> se visita "
          "la raíz respecto de sus dos subárboles, y el recorrido en <em>anchura</em> avanza nivel por nivel con una cola."),
        tabla(["Recorrido", "Regla", "Resultado en el ejemplo"], [
            ["Preorden", "Raíz, izquierdo, derecho", ", ".join(map(str, E.preorden(r)))],
            ["Inorden", "Izquierdo, raíz, derecho", ", ".join(map(str, E.inorden(r)))],
            ["Postorden", "Izquierdo, derecho, raíz", ", ".join(map(str, E.postorden(r)))],
            ["Por niveles (BFS)", "Nivel 0, nivel 1, …", ", ".join(map(str, E.niveles(r)))],
        ]),
        codigo("arbol_recorridos", r'''
from collections import deque

class Nodo:
    def __init__(self, v, izq=None, der=None):
        self.v, self.izq, self.der = v, izq, der

def preorden(n, salida):
    if n:
        salida.append(n.v); preorden(n.izq, salida); preorden(n.der, salida)

def inorden(n, salida):
    if n:
        inorden(n.izq, salida); salida.append(n.v); inorden(n.der, salida)

def postorden(n, salida):
    if n:
        postorden(n.izq, salida); postorden(n.der, salida); salida.append(n.v)

def por_niveles(raiz):
    salida, cola = [], deque([raiz] if raiz else [])
    while cola:
        n = cola.popleft()
        salida.append(n.v)
        if n.izq: cola.append(n.izq)
        if n.der: cola.append(n.der)
    return salida

def inorden_iterativo(raiz):
    """La recursión reemplazada por una pila explícita."""
    salida, pila, act = [], [], raiz
    while pila or act:
        while act:
            pila.append(act)
            act = act.izq
        act = pila.pop()
        salida.append(act.v)
        act = act.der
    return salida

def altura(n):
    return -1 if n is None else 1 + max(altura(n.izq), altura(n.der))

arbol = Nodo(50,
             Nodo(30, Nodo(20, Nodo(10), Nodo(25)), Nodo(40, None, Nodo(45))),
             Nodo(70, Nodo(60), Nodo(80)))
for nombre, f in (("preorden", preorden), ("inorden", inorden), ("postorden", postorden)):
    s = []
    f(arbol, s)
    print(f"{nombre:<10}", s)
print("por niveles", por_niveles(arbol))
print("inorden iterativo:", inorden_iterativo(arbol))
print("altura:", altura(arbol))
''', ib=r'''
procedure inorder(NODE)
   if NODE != null then
      inorder(NODE.left)
      output NODE.data
      inorder(NODE.right)
   end if
end procedure

// Por niveles: se usa una cola
Q.enqueue(ROOT)
loop while NOT Q.isEmpty()
   NODE = Q.dequeue()
   output NODE.data
   if NODE.left != null then Q.enqueue(NODE.left) end if
   if NODE.right != null then Q.enqueue(NODE.right) end if
end loop
''', titulo="Los cuatro recorridos"),
        p("Cada nodo se visita una vez en los cuatro recorridos: costo " + mat("Θ(n)") + ". El espacio extra es " + mat("O(h)") + " (la pila de llamadas) en los recorridos "
          "en profundidad y " + mat("O(ancho)") + " en el de niveles."),
    )


def _sec_3_2():
    pre, ino = list("ABDHIECFG"), list("HDIBEAFCG")
    nodos = {}

    def rec(pre, ino):
        if not pre:
            return None
        n = E.Nodo(pre[0])
        i = ino.index(pre[0])
        n.izq, n.der = rec(pre[1:1 + i], ino[:i]), rec(pre[1 + i:], ino[i + 1:])
        return n
    t = rec(pre, ino)
    return seccion(
        "arboles-binarios", "3.2 Árboles binarios: propiedades y representación",
        definicion("Árbol binario",
                   "Árbol en el que cada nodo tiene <strong>a lo sumo dos hijos</strong>, distinguidos como <strong>izquierdo</strong> y <strong>derecho</strong>."),
        tabla(["Tipo", "Definición", "Ejemplo"], [
            ["Lleno (estricto)", "Todo nodo tiene 0 o 2 hijos", "una hoja; un nodo con dos hojas"],
            ["Perfecto", "Lleno y con todas las hojas en el mismo nivel", "7 nodos en 3 niveles"],
            ["Completo", "Todos los niveles llenos salvo quizá el último, que se llena de izquierda a derecha", "un montículo"],
            ["Degenerado", "Cada nodo tiene un solo hijo: es una lista disfrazada", "insertar 1, 2, 3, 4 en un ABB"],
        ]),
        p("<strong>Propiedades</strong> (con altura " + mat("h") + " en aristas y " + mat("n") + " nodos):"),
        lista(
            "El nivel " + mat("i") + " tiene a lo sumo " + mat("2ⁱ") + " nodos.",
            "Un árbol de altura " + mat("h") + " tiene a lo sumo " + mat("2ʰ⁺¹ − 1") + " nodos (se alcanza en el perfecto).",
            "Por lo tanto " + mat("h ≥ ⌊log₂ n⌋") + ": no se puede ser más bajo que eso. En el otro extremo, " + mat("h ≤ n − 1") + " (degenerado).",
            "En un árbol binario no vacío, " + mat("hojas = nodos con dos hijos + 1") + ".",
        ),
        p("<strong>Representación.</strong> (1) Con <em>nodos y referencias</em>, flexible para cualquier forma. (2) Con un <em>arreglo</em>: la raíz en la posición 0, "
          "los hijos de " + mat("i") + " en " + mat("2i + 1") + " y " + mat("2i + 2") + ", y el padre en " + mat("(i − 1) // 2") + ". Sin punteros y con buena localidad, "
          "pero solo es económica si el árbol es (casi) completo; en otro caso deja huecos."),
        figura(D.svg_arreglo([50, 30, 70, 20, 40, 60, 80], titulo="Árbol perfecto en arreglo"),
               "Arreglo que representa un árbol perfecto de 7 nodos: los hijos del índice 1 (30) son los índices 3 y 4 (20 y 40)."),
        codigo("arbol_arreglo", r'''
import math
a = [50, 30, 70, 20, 40, 60, 80]
hijo_izq = lambda i: 2 * i + 1
hijo_der = lambda i: 2 * i + 2
padre = lambda i: (i - 1) // 2

i = 1
print(f"nodo {a[i]}: hijos {a[hijo_izq(i)]} y {a[hijo_der(i)]}; padre {a[padre(i)]}")

# Propiedades: un árbol perfecto de altura h tiene 2**(h+1) - 1 nodos y 2**h hojas
for h in range(0, 6):
    n = 2 ** (h + 1) - 1
    print(f"altura {h}: {n:>2} nodos, {2**h:>2} hojas, log2(n) = {math.log2(n):.2f}")
''', titulo="Árbol en un arreglo y propiedades del árbol perfecto"),
        p("<strong>Reconstrucción.</strong> Un recorrido por sí solo no determina el árbol, pero <strong>preorden + inorden</strong> sí: el primer elemento del preorden "
          "es la raíz, y su posición en el inorden separa los elementos del subárbol izquierdo de los del derecho. (Preorden + postorden no alcanzan en general, "
          "porque no distinguen un único hijo izquierdo de un único hijo derecho.)"),
        codigo("arbol_reconstruir", r'''
def reconstruir(pre, ino):
    """Devuelve el árbol como tupla (raíz, izquierdo, derecho) o None."""
    if not pre:
        return None
    raiz = pre[0]
    i = ino.index(raiz)                          # separa izquierdo | raíz | derecho
    return (raiz, reconstruir(pre[1:1 + i], ino[:i]), reconstruir(pre[1 + i:], ino[i + 1:]))

def postorden(t):
    return [] if t is None else postorden(t[1]) + postorden(t[2]) + [t[0]]

pre = list("ABDHIECFG")
ino = list("HDIBEAFCG")
arbol = reconstruir(pre, ino)
print(arbol)
print("postorden resultante:", "".join(postorden(arbol)))
''', titulo="Reconstruir un árbol a partir de preorden e inorden"),
        figura(D.svg_arbol(t, titulo="Árbol reconstruido"),
               "El árbol que resulta de la reconstrucción: es el árbol de letras A–I de la práctica de recorridos."),
    )


def _sec_3_3():
    r = E.abb_construir(ARBOL_BASE)
    r2 = E.abb_eliminar(E.abb_construir(ARBOL_BASE), 30, "sucesor")
    return seccion(
        "abb", "3.3 Árboles Binarios de Búsqueda (ABB / BST)",
        definicion("ABB",
                   "Árbol binario donde, para <strong>cada</strong> nodo <em>x</em>, todos los valores del subárbol izquierdo son <strong>menores</strong> que <em>x</em> y "
                   "todos los del derecho son <strong>mayores</strong>. La regla es sobre <em>todos los descendientes</em>, no solo los hijos directos."),
        figura(D.svg_arbol(r, titulo="ABB de ejemplo"), "ABB obtenido insertando 50, 30, 70, 20, 40, 60, 80, 10, 25, 45 en ese orden."),
        hilo("El catálogo ordenado por código de libro: buscar un código es bajar por el árbol comparando, descartando una mitad en cada paso."),
        p("<strong>Búsqueda.</strong> Comparar con el nodo actual; si es igual, listo; si es menor, ir a la izquierda; si es mayor, a la derecha. "
          "<strong>Inserción.</strong> Buscar el valor; el primer lugar vacío donde llegue la búsqueda es la posición del nuevo nodo (siempre como hoja). "
          "<strong>Eliminación</strong> (tres casos):"),
        lista(
            "<strong>Hoja:</strong> se quita.",
            "<strong>Un hijo:</strong> el hijo ocupa el lugar del nodo eliminado.",
            "<strong>Dos hijos:</strong> se reemplaza el valor por su <strong>sucesor inorden</strong> (mínimo del subárbol derecho) o su "
            "<strong>predecesor inorden</strong> (máximo del izquierdo), y luego se elimina ese nodo (que tiene a lo sumo un hijo).",
            ordenada=False),
        figura(D.svg_arbol(r2, titulo="ABB tras eliminar el 30"),
               "Resultado de eliminar el 30 (dos hijos) usando el sucesor inorden, que es el 40: el 40 sube a ocupar su lugar."),
        codigo("abb_clase", r'''
class Nodo:
    def __init__(self, v):
        self.v, self.izq, self.der = v, None, None

class ABB:
    def __init__(self):
        self.raiz = None

    def insertar(self, v):
        self.raiz = self._insertar(self.raiz, v)

    def _insertar(self, n, v):
        if n is None:
            return Nodo(v)
        if v < n.v:
            n.izq = self._insertar(n.izq, v)
        elif v > n.v:
            n.der = self._insertar(n.der, v)      # los duplicados se ignoran
        return n

    def buscar(self, v):
        """Devuelve (encontrado, valores comparados)."""
        camino, n = [], self.raiz
        while n is not None:
            camino.append(n.v)
            if v == n.v:
                return True, camino
            n = n.izq if v < n.v else n.der
        return False, camino

    def eliminar(self, v):
        self.raiz = self._eliminar(self.raiz, v)

    def _eliminar(self, n, v):
        if n is None:
            return None
        if v < n.v:
            n.izq = self._eliminar(n.izq, v)
        elif v > n.v:
            n.der = self._eliminar(n.der, v)
        else:
            if n.izq is None:                     # hoja o solo hijo derecho
                return n.der
            if n.der is None:                     # solo hijo izquierdo
                return n.izq
            s = n.der                             # dos hijos: sucesor inorden
            while s.izq is not None:
                s = s.izq
            n.v = s.v
            n.der = self._eliminar(n.der, s.v)
        return n

    def inorden(self):
        def rec(n):
            return [] if n is None else rec(n.izq) + [n.v] + rec(n.der)
        return rec(self.raiz)

    def altura(self):
        def rec(n):
            return -1 if n is None else 1 + max(rec(n.izq), rec(n.der))
        return rec(self.raiz)

t = ABB()
for v in (50, 30, 70, 20, 40, 60, 80, 10, 25, 45):
    t.insertar(v)
print("inorden:", t.inorden(), "| altura:", t.altura())
print("buscar 45 ->", t.buscar(45))
print("buscar 55 ->", t.buscar(55))
t.eliminar(30)
print("tras eliminar 30:", t.inorden())

# El peor caso: insertar datos ya ordenados degenera en una lista
d = ABB()
for v in range(1, 9):
    d.insertar(v)
print("insertando 1..8 en orden -> altura", d.altura(), "(n - 1 = 7)")
''', ib=r'''
function insert(NODE, X)
   if NODE == null then
      return new Node(X)
   else if X < NODE.data then
      NODE.left = insert(NODE.left, X)
   else if X > NODE.data then
      NODE.right = insert(NODE.right, X)
   end if
   return NODE
end function

function search(NODE, X)
   loop while NODE != null AND NODE.data != X
      if X < NODE.data then
         NODE = NODE.left
      else
         NODE = NODE.right
      end if
   end loop
   return NODE != null
end function
''', titulo="Un ABB completo con búsqueda, inserción y eliminación"),
        p("<strong>Costos.</strong> Las tres operaciones recorren un camino desde la raíz: cuestan " + mat("O(h)") + ". Con datos en orden aleatorio la altura esperada es " + mat("O(log n)") + "; "
          "con datos ordenados, " + mat("O(n)") + ". Esa fragilidad motiva los árboles balanceados de las dos secciones siguientes."),
        p("<strong>Propiedad clave.</strong> El recorrido <em>inorden</em> de un ABB produce los valores <strong>ordenados</strong>. Eso permite comprobar si un árbol es ABB, "
          "pero cuidado: comparar cada nodo solo con sus hijos <em>no</em> alcanza."),
        codigo("abb_validar", r'''
class Nodo:
    def __init__(self, v, izq=None, der=None):
        self.v, self.izq, self.der = v, izq, der

def parece_abb(n):
    """INCORRECTO: solo compara cada nodo con sus hijos directos."""
    if n is None:
        return True
    if n.izq and n.izq.v >= n.v: return False
    if n.der and n.der.v <= n.v: return False
    return parece_abb(n.izq) and parece_abb(n.der)

def es_abb(n, minimo=float("-inf"), maximo=float("inf")):
    """CORRECTO: cada nodo debe estar dentro del intervalo que le imponen TODOS sus ancestros."""
    if n is None:
        return True
    if not (minimo < n.v < maximo):
        return False
    return es_abb(n.izq, minimo, n.v) and es_abb(n.der, n.v, maximo)

# 65 está a la derecha de 30 (65 > 30), pero dentro del subárbol izquierdo de 50 (65 > 50)
trampa = Nodo(50, Nodo(30, None, Nodo(65)), Nodo(70))
print("parece_abb:", parece_abb(trampa), "| es_abb:", es_abb(trampa))
''', titulo="La trampa clásica: validar un ABB"),
    )


def _sec_3_4():
    log = []
    r = E.avl_construir([10, 20, 30, 40, 50, 25], log)
    casos = []
    for nombre, seq in (("LL (simple a la derecha)", [30, 20, 10]), ("RR (simple a la izquierda)", [10, 20, 30]),
                        ("LR (doble)", [30, 10, 20]), ("RL (doble)", [10, 30, 20])):
        antes = E.abb_construir(seq)
        despues = E.avl_construir(seq)
        casos.append(
            f'<div><strong>{nombre}</strong>' + figura(D.svg_arbol(antes, titulo=f"antes: {nombre}"), "antes") +
            figura(D.svg_arbol(despues, titulo=f"después: {nombre}"), "después") + "</div>")
    traza = ", ".join(f"inserción que provoca {c} en el nodo {v}" for c, v in log)
    return seccion(
        "avl", "3.4 Árboles AVL",
        definicion("Árbol AVL",
                   "ABB que mantiene, en <strong>cada</strong> nodo, el <strong>factor de balance</strong> " + mat("fb = altura(izq) − altura(der)") +
                   " dentro de " + mat("{−1, 0, +1}") + ". Si una inserción o eliminación rompe esa condición, se restaura con <strong>rotaciones</strong>."),
        p("Un AVL con <em>n</em> nodos tiene altura " + mat("h ≤ 1,44 · log₂(n + 2)") + ": la búsqueda, la inserción y la eliminación son " + mat("O(log n)") + " "
          "<strong>en el peor caso</strong>, no solo en promedio."),
        p("<strong>Los cuatro casos de desbalance</strong> (el nodo desbalanceado es la raíz de cada mini-árbol; se muestra el estado antes y después de rebalancear):"),
        rejilla(*casos),
        tabla(["Caso", "Dónde se inserta", "Corrección"], [
            ["LL", "En el subárbol izquierdo del hijo izquierdo", "Una rotación simple a la derecha"],
            ["RR", "En el subárbol derecho del hijo derecho", "Una rotación simple a la izquierda"],
            ["LR", "En el subárbol derecho del hijo izquierdo", "Rotación izquierda del hijo, luego derecha del nodo"],
            ["RL", "En el subárbol izquierdo del hijo derecho", "Rotación derecha del hijo, luego izquierda del nodo"],
        ]),
        p("Una rotación solo reordena un número constante de referencias: " + mat("O(1)") + ", y conserva el orden inorden, de modo que el árbol sigue siendo un ABB."),
        codigo("avl_clase", r'''
class NodoAVL:
    def __init__(self, v):
        self.v, self.izq, self.der, self.h = v, None, None, 1

def h(n): return n.h if n else 0
def actualizar(n): n.h = 1 + max(h(n.izq), h(n.der))
def balance(n): return h(n.izq) - h(n.der)

def rot_der(y):
    x = y.izq
    y.izq, x.der = x.der, y
    actualizar(y); actualizar(x)
    return x

def rot_izq(x):
    y = x.der
    x.der, y.izq = y.izq, x
    actualizar(x); actualizar(y)
    return y

def insertar(n, v):
    if n is None:
        return NodoAVL(v)
    if v < n.v:
        n.izq = insertar(n.izq, v)
    elif v > n.v:
        n.der = insertar(n.der, v)
    else:
        return n
    actualizar(n)
    b = balance(n)
    if b > 1 and v < n.izq.v:                       # LL
        return rot_der(n)
    if b < -1 and v > n.der.v:                      # RR
        return rot_izq(n)
    if b > 1 and v > n.izq.v:                       # LR
        n.izq = rot_izq(n.izq)
        return rot_der(n)
    if b < -1 and v < n.der.v:                      # RL
        n.der = rot_der(n.der)
        return rot_izq(n)
    return n

def preorden(n):
    return [] if n is None else [n.v] + preorden(n.izq) + preorden(n.der)

raiz = None
for v in (10, 20, 30, 40, 50, 25):
    raiz = insertar(raiz, v)
    print(f"insertar {v:>2} -> preorden {preorden(raiz)}  (altura en nodos: {h(raiz)})")

# Comparación con el ABB simple al insertar 1..127 en orden
def insertar_abb(n, v):                  # ABB sin rebalancear (reutiliza NodoAVL)
    if n is None:
        return NodoAVL(v)
    if v < n.v:
        n.izq = insertar_abb(n.izq, v)
    else:
        n.der = insertar_abb(n.der, v)
    return n

def altura(n):
    return -1 if n is None else 1 + max(altura(n.izq), altura(n.der))

avl, simple = None, None
for v in range(1, 128):
    avl = insertar(avl, v)
    simple = insertar_abb(simple, v)
print("1..127 insertados en orden -> altura AVL:", altura(avl), "| altura ABB simple:", altura(simple))
''', ib=r'''
function rotateRight(Y)
   X = Y.left
   Y.left = X.right
   X.right = Y
   updateHeight(Y)
   updateHeight(X)
   return X
end function

// Tras insertar y actualizar alturas:
B = height(NODE.left) - height(NODE.right)
if B > 1 then
   if height(NODE.left.left) >= height(NODE.left.right) then
      NODE = rotateRight(NODE)                  // caso LL
   else
      NODE.left = rotateLeft(NODE.left)         // caso LR
      NODE = rotateRight(NODE)
   end if
end if
''', titulo="Inserción en un AVL con las cuatro rotaciones"),
        p("La secuencia 10, 20, 30, 40, 50, 25 genera estas correcciones: " + traza + ". El resultado final es:"),
        figura(D.svg_arbol(r, titulo="AVL final", etiqueta_extra=lambda n: f"fb={E.factor(n)}"),
               "AVL tras insertar 10, 20, 30, 40, 50, 25 (junto a cada nodo, su factor de balance)."),
        profundizar("por qué la altura es logarítmica", p(
            "Sea " + mat("N(h)") + " el mínimo de nodos de un AVL de altura " + mat("h") + ". El árbol más “flaco” tiene un subárbol de altura " + mat("h−1") + " y otro de altura " + mat("h−2") + ": "
            + mat("N(h) = 1 + N(h−1) + N(h−2)") + ", una recurrencia como la de Fibonacci, que crece como " + mat("φʰ") + " con " + mat("φ ≈ 1,618") + ". "
            "Despejando, " + mat("h ≈ 1,44·log₂ n") + ".")),
    )


def _sec_3_5():
    valores = [10, 20, 30, 15, 25, 5, 1]
    t = E.rn_construir(valores)
    return seccion(
        "rojinegro", "3.5 Árboles Rojo-Negro",
        definicion("Árbol Rojo-Negro",
                   "ABB cuyos nodos tienen un color, rojo o negro, que cumple cinco propiedades: "
                   "(1) cada nodo es rojo o negro; (2) la <strong>raíz es negra</strong>; (3) las hojas vacías (nil) son negras; "
                   "(4) un <strong>nodo rojo no tiene hijos rojos</strong>; (5) todos los caminos de un nodo a sus hojas descendientes contienen la "
                   "<strong>misma cantidad de nodos negros</strong> (altura negra)."),
        p("De (4) y (5) se deduce que el camino más largo no puede superar el doble del más corto, y por eso " + mat("h ≤ 2·log₂(n + 1)") + ". "
          "Está menos rígidamente balanceado que un AVL, pero hace <strong>menos rotaciones</strong> al modificar."),
        figura(D.svg_arbol(t.raiz, titulo="Árbol rojo-negro", colores=True),
               "Árbol rojo-negro obtenido insertando 10, 20, 30, 15, 25, 5, 1 (rojo y negro como en las propiedades)."),
        p("<strong>Inserción.</strong> El nodo nuevo se inserta como en un ABB y se pinta de <strong>rojo</strong> (así no cambia la altura negra). Si su padre también es rojo se viola (4), y "
          "se mira al <em>tío</em> del nodo:"),
        lista(
            "<strong>Tío rojo:</strong> se recolorean padre y tío a negro y el abuelo a rojo; el problema sube al abuelo.",
            "<strong>Tío negro, nodo “por dentro” (zig-zag):</strong> una rotación lo convierte en el caso siguiente.",
            "<strong>Tío negro, nodo “por fuera” (línea recta):</strong> una rotación sobre el abuelo y se intercambian los colores de padre y abuelo. Termina.",
        ),
        p("Al final la raíz se pinta de negro. Una inserción hace como máximo dos rotaciones, aunque puede recolorear hasta la raíz."),
        codigo("rn_clase", r'''
class Nodo:
    def __init__(self, v):
        self.v, self.color = v, "R"
        self.izq = self.der = self.padre = None

class ArbolRN:
    def __init__(self):
        self.raiz = None

    def _rot_izq(self, x):
        y = x.der
        x.der = y.izq
        if y.izq: y.izq.padre = x
        y.padre = x.padre
        if x.padre is None: self.raiz = y
        elif x is x.padre.izq: x.padre.izq = y
        else: x.padre.der = y
        y.izq, x.padre = x, y

    def _rot_der(self, x):
        y = x.izq
        x.izq = y.der
        if y.der: y.der.padre = x
        y.padre = x.padre
        if x.padre is None: self.raiz = y
        elif x is x.padre.der: x.padre.der = y
        else: x.padre.izq = y
        y.der, x.padre = x, y

    def insertar(self, v):
        z, padre, act = Nodo(v), None, self.raiz
        while act:
            padre = act
            if v == act.v: return
            act = act.izq if v < act.v else act.der
        z.padre = padre
        if padre is None: self.raiz = z
        elif v < padre.v: padre.izq = z
        else: padre.der = z
        self._reparar(z)

    def _reparar(self, z):
        while z.padre and z.padre.color == "R":
            abuelo = z.padre.padre
            lado_izq = z.padre is abuelo.izq
            tio = abuelo.der if lado_izq else abuelo.izq
            if tio and tio.color == "R":              # caso 1: recolorear
                z.padre.color = tio.color = "N"
                abuelo.color = "R"
                z = abuelo
            else:
                if lado_izq and z is z.padre.der:     # caso 2: zig-zag -> línea
                    z = z.padre; self._rot_izq(z)
                elif not lado_izq and z is z.padre.izq:
                    z = z.padre; self._rot_der(z)
                z.padre.color = "N"                   # caso 3: línea recta
                z.padre.padre.color = "R"
                if lado_izq: self._rot_der(z.padre.padre)
                else:        self._rot_izq(z.padre.padre)
        self.raiz.color = "N"

def inorden(n):
    return [] if n is None else inorden(n.izq) + [(n.v, n.color)] + inorden(n.der)

def altura_negra(n):
    """Comprueba (4) y (5); devuelve la altura negra o lanza AssertionError."""
    if n is None:
        return 1
    if n.color == "R":
        assert all(h is None or h.color == "N" for h in (n.izq, n.der)), "dos rojos seguidos"
    a, b = altura_negra(n.izq), altura_negra(n.der)
    assert a == b, "alturas negras distintas"
    return a + (n.color == "N")

t = ArbolRN()
for v in (10, 20, 30, 15, 25, 5, 1):
    t.insertar(v)
    altura_negra(t.raiz)                       # se verifica tras cada inserción
    assert t.raiz.color == "N"
print("raíz:", t.raiz.v, t.raiz.color)
print("inorden con colores:", inorden(t.raiz))
print("altura negra:", altura_negra(t.raiz))
''', titulo="Inserción en un árbol rojo-negro, con verificación de las propiedades"),
        tabla(["", "AVL", "Rojo-Negro"], [
            ["Altura máxima", mat("1,44·log₂ n"), mat("2·log₂ n")],
            ["Búsqueda", "algo más rápida (más bajo)", "algo más lenta"],
            ["Rotaciones por inserción", "hasta 1 (simple o doble)", "hasta 2"],
            ["Rotaciones por eliminación", mat("O(log n)"), "hasta 3"],
            ["Dónde se usa", "índices en memoria con muchas lecturas", "<code>TreeMap</code>/<code>TreeSet</code> de Java, <code>std::map</code> de C++, planificador de Linux"],
        ]),
    )


def _sec_3_6():
    datos = [20, 15, 8, 10, 5, 7, 6, 2, 9, 1]
    por_inserciones = []
    for v in datos:
        por_inserciones = E.heap_insertar(por_inserciones, v)
    floyd = E.heap_construir(datos)
    return seccion(
        "heaps", "3.6 Montículos (heaps) y heapsort",
        definicion("Montículo",
                   "Árbol binario <strong>completo</strong> con la propiedad de montículo: en un <strong>min-heap</strong> cada nodo es menor o igual que sus hijos (la raíz es el mínimo); "
                   "en un <strong>max-heap</strong>, mayor o igual (la raíz es el máximo). No es un ABB: no ordena a izquierda y derecha, solo respecto de los hijos."),
        p("Al ser un árbol completo se guarda en un <strong>arreglo</strong> sin punteros: hijos de " + mat("i") + " en " + mat("2i+1") + " y " + mat("2i+2") + "."),
        figura(D.svg_arbol(arbol_desde_arreglo(floyd), titulo="Min-heap"), "Min-heap de 10 elementos (el árbol y el arreglo son la misma información)."),
        figura(D.svg_arreglo(floyd, titulo="Min-heap como arreglo"), f"Su representación en arreglo: {floyd}."),
        tabla(["Operación", "Cómo", "Costo"], [
            ["Consultar el mínimo", "leer la posición 0", mat("O(1)")],
            ["Insertar", "agregar al final y <strong>subir</strong> (sift-up) mientras sea menor que su padre", mat("O(log n)")],
            ["Extraer el mínimo", "llevar el último a la raíz y <strong>bajar</strong> (sift-down) intercambiando con el menor hijo", mat("O(log n)")],
            ["Construir desde <em>n</em> datos", "algoritmo de Floyd: bajar desde el último padre hasta la raíz", mat("O(n)")],
            ["Heapsort", "construir max-heap y extraer el máximo <em>n</em> veces al final del arreglo", mat("O(n log n)") + ", in situ"],
        ]),
        hilo("Las reservas con prioridad: siempre sale primero la más urgente, y llegan reservas nuevas todo el tiempo. Una cola de prioridad con montículo hace cada paso en O(log n)."),
        codigo("heap_clase", r'''
class MinHeap:
    def __init__(self):
        self.a = []

    def insertar(self, x):
        self.a.append(x)
        i = len(self.a) - 1
        while i > 0 and self.a[i] < self.a[(i - 1) // 2]:        # subir
            self.a[i], self.a[(i - 1) // 2] = self.a[(i - 1) // 2], self.a[i]
            i = (i - 1) // 2

    def extraer_min(self):
        raiz, ultimo = self.a[0], self.a.pop()
        if self.a:
            self.a[0] = ultimo
            _bajar(self.a, 0, len(self.a))
        return raiz

def _bajar(a, i, n, menor=True):
    while True:
        m = i
        for c in (2 * i + 1, 2 * i + 2):
            if c < n and ((a[c] < a[m]) if menor else (a[c] > a[m])):
                m = c
        if m == i:
            return
        a[i], a[m] = a[m], a[i]
        i = m

def construir(datos):
    """Floyd: O(n). Se baja cada nodo interno, del último padre a la raíz."""
    a = list(datos)
    for i in range(len(a) // 2 - 1, -1, -1):
        _bajar(a, i, len(a))
    return a

def heapsort(datos):
    a = list(datos)
    for i in range(len(a) // 2 - 1, -1, -1):                      # 1) max-heap
        _bajar(a, i, len(a), menor=False)
    for fin in range(len(a) - 1, 0, -1):                          # 2) llevar el máximo al final
        a[0], a[fin] = a[fin], a[0]
        _bajar(a, 0, fin, menor=False)
    return a

datos = [20, 15, 8, 10, 5, 7, 6, 2, 9, 1]
h = MinHeap()
for x in datos:
    h.insertar(x)
print("por inserciones sucesivas:", h.a)
print("por construcción (Floyd): ", construir(datos))
print("extracciones sucesivas:   ", [h.extraer_min() for _ in range(len(datos))])
print("heapsort:", heapsort(datos))
assert heapsort(datos) == sorted(datos)
''', ib=r'''
// Subir el elemento en la posición I (min-heap)
loop while I > 0 AND H[I] < H[(I - 1) div 2]
   TEMP = H[I]
   H[I] = H[(I - 1) div 2]
   H[(I - 1) div 2] = TEMP
   I = (I - 1) div 2
end loop
''', titulo="Montículo mínimo, construcción de Floyd y heapsort"),
        p("Fíjese que las dos formas de armar el montículo producen arreglos <em>distintos</em> pero ambos válidos: el montículo no es único. "
          "Además, construir con <em>n</em> inserciones cuesta " + mat("O(n log n)") + " y con Floyd " + mat("O(n)") + "."),
        profundizar("por qué construir con Floyd es O(n) y no O(n log n)", p(
            "Un nodo a altura " + mat("k") + " puede bajar a lo sumo " + mat("k") + " niveles, y hay a lo sumo " + mat("n / 2ᵏ⁺¹") + " nodos a altura " + mat("k") + ". "
            "El trabajo total es " + mat("Σ k · n/2ᵏ⁺¹ ≤ n · Σ k/2ᵏ = 2n") + ". La mayoría de los nodos están cerca de las hojas y casi no se mueven.")),
        codigo("heap_heapq", r'''
import heapq

datos = [20, 15, 8, 10, 5, 7, 6, 2, 9, 1]
heapq.heapify(datos)                                 # min-heap in situ, O(n)
print("heapify:", datos)
print("los 3 menores:", heapq.nsmallest(3, datos))
heapq.heappush(datos, 0)
print("mínimo:", heapq.heappop(datos))
# max-heap: se niegan los valores
maxh = [-x for x in (20, 15, 8)]
heapq.heapify(maxh)
print("máximo:", -heapq.heappop(maxh))
''', titulo="La biblioteca estándar de Python"),
    )


def _sec_3_7():
    b = E.ArbolB(2)
    for k in [10, 20, 5, 6, 12, 30, 7, 17]:
        b.insertar(k)
    n_claves = 10 ** 9
    t = 128
    h_max = math.log((n_claves + 1) / 2, t)
    h_txt = f"{h_max:.2f}".replace(".", ",")
    return seccion(
        "arbolb", "3.7 Árboles B y B+",
        p("Un ABB, aunque balanceado, tiene altura " + mat("log₂ n") + ": para mil millones de claves son unos 30 niveles, y si cada nodo vive en el disco cada nivel es una lectura lenta. "
          "La solución es un árbol de <strong>muchos hijos por nodo</strong>, para que sea bajísimo y cada nodo llene un bloque de disco."),
        definicion("Árbol B de grado mínimo t",
                   "Árbol de búsqueda multicamino balanceado donde: todas las hojas están a la <strong>misma profundidad</strong>; cada nodo tiene a lo sumo " + mat("2t − 1") +
                   " claves (y por tanto " + mat("2t") + " hijos); todo nodo salvo la raíz tiene al menos " + mat("t − 1") + " claves; las claves de un nodo están ordenadas y las "
                   "<em>k</em>+1 ramas separan los intervalos entre ellas."),
        p("La altura cumple " + mat("h ≤ log_t((n + 1) / 2)") + ". Con " + mat(f"t = {t}") + " (nodos de unas 255 claves) y " + mat("n = 10⁹") + " claves, "
          f"<strong>h ≤ {h_txt}</strong>: se encuentra cualquier clave con a lo sumo {math.floor(h_max) + 1} lecturas de disco."),
        p("<strong>Inserción.</strong> Se baja hasta una hoja; si está llena (" + mat("2t − 1") + " claves) se <strong>parte</strong> en dos y la clave del medio sube al padre. "
          "Para no tener que volver hacia arriba, se parten de antemano los nodos llenos que se encuentran en el camino. El árbol crece solo cuando se parte la raíz, "
          "por eso <em>todas las hojas siguen al mismo nivel</em>."),
        figura(D.svg_btree(b.por_niveles(), titulo="Árbol B con t = 2"),
               "Árbol B de grado mínimo 2 (cada nodo tiene entre 1 y 3 claves) tras insertar 10, 20, 5, 6, 12, 30, 7, 17."),
        codigo("btree_clase", r'''
class NodoB:
    def __init__(self, hoja=True):
        self.claves, self.hijos, self.hoja = [], [], hoja

class ArbolB:
    def __init__(self, t):
        self.t, self.raiz = t, NodoB()

    def _partir(self, padre, i):
        """Parte el hijo lleno padre.hijos[i]: su clave del medio sube al padre."""
        t, y = self.t, padre.hijos[i]
        z = NodoB(y.hoja)
        medio = y.claves[t - 1]
        z.claves, y.claves = y.claves[t:], y.claves[:t - 1]
        if not y.hoja:
            z.hijos, y.hijos = y.hijos[t:], y.hijos[:t]
        padre.hijos.insert(i + 1, z)
        padre.claves.insert(i, medio)

    def insertar(self, k):
        r = self.raiz
        if len(r.claves) == 2 * self.t - 1:                 # raíz llena: el árbol crece en altura
            s = NodoB(hoja=False)
            s.hijos = [r]
            self.raiz = s
            self._partir(s, 0)
        self._insertar_no_lleno(self.raiz, k)

    def _insertar_no_lleno(self, x, k):
        if k in x.claves:
            return
        if x.hoja:
            x.claves.append(k)
            x.claves.sort()
            return
        i = sum(1 for c in x.claves if c < k)               # hijo por el que se desciende
        if len(x.hijos[i].claves) == 2 * self.t - 1:
            self._partir(x, i)
            if k == x.claves[i]:
                return
            if k > x.claves[i]:
                i += 1
        self._insertar_no_lleno(x.hijos[i], k)

    def niveles(self):
        res, nivel = [], [self.raiz]
        while nivel:
            res.append([n.claves for n in nivel])
            nivel = [h for n in nivel for h in n.hijos]
        return res

b = ArbolB(t=2)
for k in (10, 20, 5, 6, 12, 30, 7, 17):
    b.insertar(k)
    print(f"insertar {k:>2} ->", b.niveles())
''', titulo="Inserción en un árbol B (con partición de nodos llenos)"),
        p("<strong>Árbol B+.</strong> Variante que guarda los <em>datos solo en las hojas</em>; los nodos internos contienen únicamente claves-guía. Las hojas están "
          "<strong>enlazadas en orden</strong> como una lista. Consecuencias: los nodos internos caben más claves (menor altura todavía), y las <strong>consultas por rango</strong> "
          "(“todos los libros con código entre 200 y 400”) se resuelven bajando <em>una vez</em> hasta la primera hoja y luego recorriendo las hojas enlazadas. Es la estructura "
          "típica de los índices de las bases de datos relacionales y de muchos sistemas de archivos."),
        codigo("bmas_rango", r'''
# Las hojas de un B+ son bloques ordenados y enlazados; aquí se modelan como una lista de bloques.
hojas = [[2, 5, 8], [11, 14, 17], [20, 23, 29], [31, 35, 40]]
guias = [11, 20, 31]                       # claves-guía de los nodos internos (primera clave de cada hoja salvo la 1ª)

def hoja_de(k):
    i = 0
    while i < len(guias) and k >= guias[i]:        # descenso por las guías
        i += 1
    return i

def consulta_rango(a, b):
    i, res, leidas = hoja_de(a), [], 1
    while i < len(hojas):
        for k in hojas[i]:
            if k > b:
                return res, leidas
            if k >= a:
                res.append(k)
        i += 1
        leidas += 1                                # se sigue por el enlace a la hoja siguiente
    return res, leidas

print("claves en [14, 31]:", consulta_rango(14, 31))
''', titulo="Consulta por rango en un B+"),
    )


def _sec_3_8():
    palabras = ["casa", "caso", "cama", "camino", "mesa", "me"]
    trie = E.trie_construir(palabras)

    def a_tupla(d, etiqueta):
        hijos = [a_tupla(h, ch + ("*" if "$" in h else "")) for ch, h in sorted(d.items()) if ch != "$"]
        return (etiqueta, hijos)
    return seccion(
        "tries", "3.8 Tries (árboles de prefijos)",
        definicion("Trie",
                   "Árbol donde cada <strong>arista representa un carácter</strong> y cada camino desde la raíz deletrea un prefijo. Los nodos que marcan el fin de una palabra "
                   "se señalan aparte. Las palabras que comparten prefijo comparten camino."),
        figura(D.svg_arbol_general(a_tupla(trie, "·"), titulo="Trie de seis palabras"),
               "Trie con casa, caso, cama, camino, mesa y me (un asterisco marca el fin de una palabra)."),
        hilo("El buscador del catálogo que sugiere títulos mientras se escribe: dado un prefijo, hay que listar rápido todos los títulos que empiezan igual."),
        p("Buscar, insertar o comprobar un prefijo cuesta " + mat("O(L)") + ", con " + mat("L") + " la longitud de la cadena, <strong>sin depender de cuántas palabras hay almacenadas</strong>. "
          "Una tabla hash también busca palabras enteras en " + mat("O(L)") + " (hay que leer la cadena para calcular el hash), pero <em>no</em> puede responder “¿qué palabras empiezan con <em>cam</em>?” sin recorrerlas todas. "
          "El costo del trie es el espacio: potencialmente un nodo por carácter, y los hijos de cada nodo ocupan memoria."),
        codigo("trie_clase", r'''
class Trie:
    def __init__(self):
        self.raiz = {}

    def insertar(self, palabra):
        nodo = self.raiz
        for ch in palabra:
            nodo = nodo.setdefault(ch, {})
        nodo["$"] = True                               # marca de fin de palabra

    def _nodo(self, prefijo):
        nodo = self.raiz
        for ch in prefijo:
            if ch not in nodo:
                return None
            nodo = nodo[ch]
        return nodo

    def buscar(self, palabra):
        n = self._nodo(palabra)
        return n is not None and "$" in n

    def empieza_con(self, prefijo):
        return self._nodo(prefijo) is not None

    def autocompletar(self, prefijo):
        res = []
        def rec(nodo, acumulado):
            if "$" in nodo:
                res.append(acumulado)
            for ch in sorted(k for k in nodo if k != "$"):
                rec(nodo[ch], acumulado + ch)
        inicio = self._nodo(prefijo)
        if inicio is not None:
            rec(inicio, prefijo)
        return res

t = Trie()
for p in ("casa", "caso", "cama", "camino", "mesa", "me"):
    t.insertar(p)
print("buscar 'cama':", t.buscar("cama"), "| buscar 'cam':", t.buscar("cam"), "| empieza_con 'cam':", t.empieza_con("cam"))
print("autocompletar 'cam':", t.autocompletar("cam"))
print("autocompletar 'me':", t.autocompletar("me"))
print("autocompletar 'xyz':", t.autocompletar("xyz"))
''', ib=r'''
NODE = ROOT
loop for each C in WORD
   if NODE.child[C] == null then
      NODE.child[C] = new TrieNode()
   end if
   NODE = NODE.child[C]
end loop
NODE.isWord = true
''', titulo="Un trie con búsqueda de prefijos y autocompletado"),
    )


# ============================================================== BLOQUE 4
def _sec_4_1():
    return seccion(
        "hash", "4.1 Tablas hash: funciones de dispersión y factor de carga",
        definicion("Tabla hash",
                   "Estructura que guarda pares clave–valor en un arreglo de <em>m</em> posiciones (cubetas). Una <strong>función hash</strong> " + mat("h(k)") +
                   " convierte la clave en un índice " + mat("0 ≤ h(k) < m") + " y el elemento se guarda (o se busca) directamente ahí, en tiempo " + mat("O(1)") + " en promedio."),
        hilo("El índice por ISBN: a partir del número de un libro se calcula directamente en qué cubeta está, sin recorrer el catálogo."),
        p("<strong>Una buena función hash</strong> es rápida, <em>determinista</em> (misma clave, mismo índice) y reparte las claves de manera <em>uniforme</em>. Dos claves distintas que dan el mismo índice "
          "producen una <strong>colisión</strong>; son inevitables (principio del palomar: hay más claves posibles que posiciones)."),
        tabla(["Método", "Fórmula", "Comentario"], [
            ["División", mat("h(k) = k mod m"), "Elegir " + mat("m") + " primo y lejos de potencias de 2"],
            ["Multiplicación", mat("h(k) = ⌊m · (k·A mod 1)⌋") + ", " + mat("A ≈ 0,618"), "Poco sensible a la elección de " + mat("m")],
            ["Cadenas (polinómico)", mat("h(s) = (Σ s[i]·bⁿ⁻¹⁻ⁱ) mod m"), "Se evalúa con la regla de Horner en " + mat("O(L)")],
        ]),
        definicion("Factor de carga",
                   mat("α = n / m") + " (elementos almacenados sobre posiciones). Mide qué tan llena está la tabla; controla la probabilidad de colisión y el costo esperado."),
        codigo("hash_funciones", r'''
def hash_division(k, m):
    return k % m

def hash_multiplicacion(k, m, A=0.6180339887):
    return int(m * ((k * A) % 1))

def hash_cadena(s, m, base=31):
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % m            # regla de Horner
    return h

m = 11
isbn = [9780132, 9780262, 9780134, 9781492, 9780201]
print("división:       ", [hash_division(k, m) for k in isbn])
print("multiplicación: ", [hash_multiplicacion(k, m) for k in isbn])
print("cadenas:        ", {s: hash_cadena(s, 101) for s in ("datos", "grafo", "arbol", "pila")})

# Reparto: 1000 claves consecutivas en 16 cubetas (m potencia de 2) frente a m primo
from collections import Counter
for m in (16, 17):
    c = Counter(hash_division(k * 8, m) for k in range(1000))      # claves múltiplos de 8
    print(f"m = {m:>2}: cubetas usadas = {len(c):>2}, máximo por cubeta = {max(c.values())}")
''', titulo="Tres funciones hash y por qué importa el módulo"),
        nota("Con " + mat("m = 16") + " y claves múltiplos de 8, solo se usan 2 cubetas: todo el reparto cae donde el módulo no “mezcla”. Con " + mat("m = 17") + " (primo) se usan las 17. "
             "Esa es la razón por la que se recomienda un módulo primo."),
        p("<strong>Rehash.</strong> Si " + mat("α") + " crece demasiado, las colisiones dominan. Entonces se reserva una tabla mayor (típicamente el doble) y se <em>reinsertan</em> todas las claves, porque "
          "el índice depende de " + mat("m") + ". Es un " + mat("O(n)") + " ocasional que, como en los arreglos dinámicos, se amortiza a " + mat("O(1)") + " por inserción."),
    )


def _sec_4_2():
    claves = [26, 39, 13, 7, 20, 33]
    m = 13
    figs = {}
    for modo in ("lineal", "cuadratico", "doble"):
        tabla_, _ = E.hash_abierto(m, claves, modo)
        figs[modo] = D.svg_tabla_hash(tabla_, titulo=f"Tabla con sondeo {modo}")
    enc = E.hash_encadenado(m, claves)
    alfas = [0.5, 0.7, 0.8, 0.9, 0.99]
    filas = []
    for a in alfas:
        filas.append([f"{a:.2f}", f"{1 + a:.2f}", f"{1 / (1 - a):.1f}", f"{0.5 * (1 + 1 / (1 - a) ** 2):.1f}"])
    return seccion(
        "colisiones", "4.2 Resolución de colisiones",
        p("<strong>Encadenamiento separado (separate chaining).</strong> Cada cubeta guarda una lista con todas las claves que caen ahí. Insertar es " + mat("O(1)") + "; buscar recorre la cadena. "
          "Con hash uniforme la longitud media de una cadena es " + mat("α") + ", así que una búsqueda cuesta " + mat("Θ(1 + α)") + ". Admite " + mat("α > 1") + "."),
        p("<strong>Direccionamiento abierto (open addressing).</strong> Todo se guarda en el propio arreglo; ante una colisión se prueba una <em>secuencia de sondeo</em> de posiciones hasta hallar un hueco:"),
        tabla(["Sondeo", "Posición del intento <em>i</em>", "Característica"], [
            ["Lineal", mat("(h(k) + i) mod m"), "Simple y amigable con la caché, pero forma <strong>agrupamientos primarios</strong> (rachas largas de celdas ocupadas)"],
            ["Cuadrático", mat("(h(k) + i²) mod m"), "Evita el agrupamiento primario; aparece el <strong>secundario</strong> (mismos intentos para claves con igual " + mat("h") + "). Con " + mat("m") + " primo y " + mat("α < 0,5") + " siempre encuentra hueco"],
            ["Doble hashing", mat("(h₁(k) + i·h₂(k)) mod m"), "El paso depende de la clave (por ejemplo " + mat("h₂(k) = 1 + k mod (m−1)") + "); la distribución se acerca a la ideal"],
        ]),
        p(f"Las claves {', '.join(map(str, claves))} se insertan en una tabla de <strong>m = {m}</strong> posiciones con " + mat("h(k) = k mod 13") + f" (las tres primeras caen en la posición 0 y las tres últimas en la 7: colisiones a propósito):"),
        rejilla(
            figura(figs["lineal"], "Sondeo lineal"),
            figura(figs["cuadratico"], "Sondeo cuadrático"),
            figura(figs["doble"], "Doble hashing"),
            figura(D.svg_tabla_hash(enc, titulo="Encadenamiento separado"), "Encadenamiento"),
        ),
        codigo("hash_abierto", r'''
ELIMINADO = object()          # marca ("lápida") de una celda borrada

class TablaAbierta:
    def __init__(self, m, modo="lineal"):
        self.m, self.modo, self.t = m, modo, [None] * m

    def _sondeo(self, k):
        h = k % self.m
        h2 = 1 + k % (self.m - 1)
        for i in range(self.m):
            if self.modo == "lineal":
                yield (h + i) % self.m
            elif self.modo == "cuadratico":
                yield (h + i * i) % self.m
            else:
                yield (h + i * h2) % self.m

    def insertar(self, k):
        for pos in self._sondeo(k):
            if self.t[pos] is None or self.t[pos] is ELIMINADO:
                self.t[pos] = k
                return pos
        raise OverflowError("tabla llena")

    def buscar(self, k):
        """Devuelve (posición o None, intentos)."""
        intentos = 0
        for pos in self._sondeo(k):
            intentos += 1
            if self.t[pos] is None:                 # hueco vacío: no puede estar más adelante
                return None, intentos
            if self.t[pos] == k:
                return pos, intentos
        return None, intentos

    def eliminar(self, k):
        pos, _ = self.buscar(k)
        if pos is not None:
            self.t[pos] = ELIMINADO                 # NO se deja vacío: cortaría la cadena de sondeo
        return pos is not None

claves = [26, 39, 13, 7, 20, 33]
for modo in ("lineal", "cuadratico", "doble"):
    T = TablaAbierta(13, modo)
    pos = [T.insertar(k) for k in claves]
    print(f"{modo:<11} posiciones: {pos}")

T = TablaAbierta(13, "lineal")
for k in claves:
    T.insertar(k)
print("buscar 13 antes de borrar 39:", T.buscar(13))
T.eliminar(39)
print("buscar 13 tras borrar 39 (con lápida):", T.buscar(13))
T.t[T.t.index(ELIMINADO)] = None                    # simulamos el ERROR: dejar vacía la celda
print("buscar 13 si se hubiera dejado vacía:  ", T.buscar(13), "<- ¡no lo encuentra!")
''', titulo="Direccionamiento abierto con los tres sondeos y borrado con lápidas"),
        p("<strong>Costo esperado según el factor de carga</strong> (hash uniforme; número de posiciones examinadas en una búsqueda <em>fallida</em>):"),
        tabla(["α", "Encadenamiento (1 + α)", "Doble hashing, 1/(1−α)", "Sondeo lineal, ½(1 + 1/(1−α)²)"], filas),
        nota("Con sondeo lineal, a " + mat("α = 0,9") + " una búsqueda fallida examina en promedio unas 50 celdas; por eso las tablas de direccionamiento abierto se redimensionan "
             "mucho antes de llenarse (típicamente entre " + mat("α = 0,5") + " y " + mat("0,75") + ")."),
    )


def _sec_4_3():
    return seccion(
        "conjuntos", "4.3 Conjuntos y diccionarios (sets y maps)",
        definicion("Conjunto (set)", "TDA de elementos <strong>sin repetir</strong>: <code>agregar</code>, <code>quitar</code>, <code>contiene</code>, y operaciones entre conjuntos (unión, intersección, diferencia)."),
        definicion("Diccionario (map)", "TDA de pares <strong>clave → valor</strong> con claves únicas: <code>poner</code>, <code>obtener</code>, <code>quitar</code>, <code>contiene_clave</code>. "
                                         "Un conjunto es un diccionario sin valores."),
        p("Son TDA: la <em>interfaz</em> está fija; la <em>implementación</em> admite dos grandes familias con propiedades distintas:"),
        tabla(["", "Sobre tabla hash", "Sobre árbol balanceado (AVL / rojo-negro)"], [
            ["Operaciones básicas", mat("O(1)") + " promedio, " + mat("O(n)") + " peor caso", mat("O(log n)") + " <strong>garantizado</strong>"],
            ["Recorrer en orden de claves", "no (orden arbitrario)", "sí, con el recorrido inorden"],
            ["Mínimo, máximo, “el siguiente mayor”", mat("O(n)"), mat("O(log n)")],
            ["Consultas por rango", "no", "sí"],
            ["Requisito sobre las claves", "ser <em>hashables</em> (igualdad coherente con el hash)", "tener un <em>orden total</em> (comparables)"],
            ["Ejemplos", "<code>dict</code>/<code>set</code> de Python, <code>HashMap</code> de Java", "<code>TreeMap</code> de Java, <code>std::map</code> de C++"],
        ]),
        hilo("Contar cuántas veces se prestó cada libro (diccionario por hash) frente a listar los préstamos de los libros con código entre 200 y 400 (necesita orden: árbol o lista ordenada)."),
        codigo("sets_maps", r'''
from bisect import bisect_left, bisect_right

# Conjuntos: sobre hash, sin repetidos
leyeron_a = {"Ana", "Luis", "Marta"}
leyeron_b = {"Luis", "Marta", "Pablo"}
print("unión:        ", sorted(leyeron_a | leyeron_b))
print("intersección: ", sorted(leyeron_a & leyeron_b))
print("diferencia:   ", sorted(leyeron_a - leyeron_b))

# Diccionario: contar préstamos por libro
prestamos = ["L204", "L115", "L204", "L350", "L204", "L115"]
cuenta = {}
for libro in prestamos:
    cuenta[libro] = cuenta.get(libro, 0) + 1
print("préstamos por libro:", cuenta)

# Mapa ordenado simulado con una lista ordenada + búsqueda binaria: permite consultas por rango
codigos = sorted(cuenta)                                   # claves ordenadas
desde, hasta = "L200", "L400"
i, j = bisect_left(codigos, desde), bisect_right(codigos, hasta)
print(f"libros entre {desde} y {hasta}:", codigos[i:j])
''', titulo="Sets, maps y por qué a veces hace falta el orden"),
        nota("Python no incluye un árbol balanceado en la biblioteca estándar: para un mapa ordenado se usa una lista ordenada con <code>bisect</code> (inserción " + mat("O(n)") + ") "
             "o paquetes como <code>sortedcontainers</code>. Java y C++ sí lo incluyen (<code>TreeMap</code>, <code>std::map</code>)."),
    )


BLOQUES = [
    (3, "Estructuras no lineales: árboles", [_sec_3_1(), _sec_3_2(), _sec_3_3(), _sec_3_4(), _sec_3_5(), _sec_3_6(), _sec_3_7(), _sec_3_8()]),
    (4, "Tablas hash y conjuntos", [_sec_4_1(), _sec_4_2(), _sec_4_3()]),
]
