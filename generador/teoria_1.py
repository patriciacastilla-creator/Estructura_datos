"""Teoría 1: bloques 1 (fundamentos y análisis) y 2 (estructuras lineales)."""
import math

import dibujos as D
import estructuras as E
from plantilla import (codigo, definicion, figura, hilo, lista, mat, nota, p,
                       profundizar, seccion, solo_ib, tabla)

TITULO = "Teoría 1 · Fundamentos y estructuras lineales"
BAJADA = "De la idea de estructura de datos al análisis de algoritmos, y de allí a arreglos, listas, pilas y colas."

INTRO = f"""
<div class="bloque-intro">
<p><strong>Cómo leer este material.</strong> Las tres páginas de teoría van de lo general a lo particular:
esta página fija las <em>ideas base</em> (qué es una estructura de datos, cómo se mide un algoritmo) y estudia las
estructuras <em>lineales</em>; la Teoría 2 pasa a las no lineales jerárquicas (árboles) y a las tablas hash; la Teoría 3 cierra con grafos,
búsqueda y ordenamiento.</p>
<p><strong>Un mismo hilo.</strong> Todos los ejemplos pertenecen a una <em>biblioteca universitaria</em>: catálogo, fila de préstamos,
historial de consultas, red de bibliotecas, orden de lectura de materias. Verás los mismos datos reaparecer con estructuras distintas, para que la
comparación sea concreta.</p>
<p><strong>Dos notaciones.</strong> Cada algoritmo importante aparece en <strong>Python</strong> (código que se ejecutó de verdad al generar esta página;
la salida mostrada es la real) y en <strong>pseudocódigo estilo IB</strong> (<code>loop</code>, <code>if … then … end if</code>, <code>output</code>).</p>
</div>
"""


# ============================================================== BLOQUE 1
def _tabla_crecimiento():
    ns = [10, 100, 1000, 10 ** 6]
    filas = []
    for etiqueta, f in [
        ("1", lambda n: "1"),
        ("log₂ n", lambda n: f"{math.log2(n):.1f}"),
        ("n", lambda n: f"{n:,}".replace(",", ".")),
        ("n log₂ n", lambda n: f"{n * math.log2(n):,.0f}".replace(",", ".")),
        ("n²", lambda n: f"{n ** 2:,}".replace(",", ".")),
        ("2ⁿ", lambda n: f"{2 ** n:,}".replace(",", ".") if n <= 10 else (f"≈ {2 ** n:.1e}" if n <= 1000 else "inabarcable")),
    ]:
        filas.append([etiqueta] + [f(n) for n in ns])
    return tabla(["Función"] + [f"n = {n:,}".replace(",", ".") for n in ns], filas)


def _sec_1_1():
    return seccion(
        "estructuras-datos", "1.1 ¿Qué es una estructura de datos?",
        p("Un programa es, en esencia, <strong>datos + algoritmos</strong>. Una <strong>estructura de datos</strong> es una forma concreta de "
          "organizar datos en memoria para que ciertas operaciones (buscar, insertar, borrar, recorrer) sean eficientes. No existe una estructura "
          "“mejor” en general: cada una acelera unas operaciones y encarece otras. Elegir bien es el centro de la materia."),
        hilo("La biblioteca necesita <em>buscar</em> un libro por título, <em>atender</em> a los socios en orden de llegada, "
             "<em>deshacer</em> la última consulta y <em>planificar</em> una ruta entre sedes. Son cuatro problemas distintos: "
             "arreglos/árboles/hash, una cola, una pila y un grafo, respectivamente."),
        definicion("Clasificación general",
                   "<strong>Lineales</strong> (cada elemento tiene un único sucesor: arreglos, listas, pilas, colas) y "
                   "<strong>no lineales</strong> (un elemento se relaciona con varios: árboles, grafos). Por la forma de reservar memoria, "
                   "<strong>estáticas</strong> (tamaño fijo al crearse) y <strong>dinámicas</strong> (crecen y decrecen en ejecución)."),
        tabla(["Estructura", "Tipo", "Memoria", "Fuerte en…", "Débil en…"], [
            ["Arreglo", "Lineal", "Contigua", "Acceso por índice", "Insertar/borrar en el medio"],
            ["Lista enlazada", "Lineal", "Dispersa (nodos)", "Insertar/borrar con el nodo a mano", "Acceso por posición"],
            ["Pila / Cola", "Lineal", "Cualquiera", "Orden LIFO / FIFO en O(1)", "Buscar un elemento cualquiera"],
            ["Árbol de búsqueda", "No lineal", "Dispersa", "Búsqueda ordenada en O(log n)", "Se degrada si se desbalancea"],
            ["Tabla hash", "—", "Contigua + cadenas", "Búsqueda por clave en O(1) medio", "No guarda orden"],
            ["Grafo", "No lineal", "Matriz o listas", "Modelar redes y relaciones", "Algoritmos más costosos"],
        ]),
    )


def _sec_1_2():
    return seccion(
        "tda", "1.2 Tipos de Datos Abstractos (TDA)",
        definicion("TDA",
                   "Un <strong>Tipo de Dato Abstracto</strong> es un modelo matemático de datos junto con el conjunto de operaciones que se pueden "
                   "realizar sobre ellos, definido <em>sin</em> decir cómo se implementa."),
        p("Dos ideas lo sostienen:"),
        lista(
            "<strong>Separación entre interfaz e implementación.</strong> La interfaz dice <em>qué</em> hace cada operación y bajo qué condiciones "
            "(precondiciones y poscondiciones); la implementación decide <em>cómo</em>.",
            "<strong>Encapsulamiento.</strong> El estado interno queda oculto; el código cliente solo usa la interfaz. Así se puede cambiar la "
            "implementación (por ejemplo, de lista a deque) sin tocar a los clientes.",
        ),
        codigo("tda_cola", r'''
from abc import ABC, abstractmethod
from collections import deque

class ColaPrestamos(ABC):
    """Interfaz del TDA Cola: qué se puede hacer, no cómo."""
    @abstractmethod
    def encolar(self, socio): ...
    @abstractmethod
    def desencolar(self): ...
    @abstractmethod
    def esta_vacia(self): ...

class ColaConLista(ColaPrestamos):
    def __init__(self): self._datos = []
    def encolar(self, socio): self._datos.append(socio)
    def desencolar(self): return self._datos.pop(0)      # O(n): desplaza todo
    def esta_vacia(self): return not self._datos

class ColaConDeque(ColaPrestamos):
    def __init__(self): self._datos = deque()
    def encolar(self, socio): self._datos.append(socio)
    def desencolar(self): return self._datos.popleft()   # O(1)
    def esta_vacia(self): return not self._datos

def atender(cola):
    """Código cliente: no sabe (ni le importa) cómo está implementada la cola."""
    for socio in ("Ana", "Luis", "Marta"):
        cola.encolar(socio)
    orden = []
    while not cola.esta_vacia():
        orden.append(cola.desencolar())
    return orden

for implementacion in (ColaConLista(), ColaConDeque()):
    print(type(implementacion).__name__, "->", atender(implementacion))
''', ib=r'''
// Interfaz del TDA Cola (el "qué")
//   Q.enqueue(ITEM)   agrega al final
//   Q.dequeue()       quita y devuelve el primero
//   Q.isEmpty()       true si no hay elementos

Q = new Queue()
Q.enqueue("Ana")
Q.enqueue("Luis")
Q.enqueue("Marta")
loop while NOT Q.isEmpty()
   output Q.dequeue()
end loop
''', titulo="Un mismo cliente, dos implementaciones"),
        nota("Ambas clases cumplen la misma interfaz pero tienen costos distintos: <code>pop(0)</code> en una lista de Python es "
             f"{mat('O(n)')} y <code>popleft()</code> de un deque es {mat('O(1)')}. Por eso el TDA fija el <em>contrato</em> y la implementación "
             "fija el <em>rendimiento</em>."),
    )


def _sec_1_3():
    return seccion(
        "memoria", "1.3 Gestión de memoria: estática, dinámica, punteros y recolección",
        p("Un programa dispone de tres zonas principales: <strong>estática</strong> (variables globales, tamaño conocido al compilar), "
          "<strong>pila de ejecución</strong> (variables locales y llamadas, reservada y liberada automáticamente al entrar y salir de funciones) y "
          "<strong>heap o memoria dinámica</strong> (se reserva en ejecución y su tamaño puede crecer)."),
        definicion("Puntero / referencia",
                   "Un <strong>puntero</strong> guarda la dirección de otro dato. Un <strong>referencia</strong> es un puntero con garantías del lenguaje "
                   "(no se puede hacer aritmética con ella). En Python todas las variables son referencias a objetos del heap."),
        tabla(["", "Memoria estática", "Memoria dinámica"], [
            ["Tamaño", "Fijo, conocido antes de ejecutar", "Variable, se decide en ejecución"],
            ["Ejemplo", "<code>int a[100]</code> en C", "<code>malloc</code> en C, <code>new</code> en Java, listas de Python"],
            ["Ventaja", "Rápida, sin fragmentación", "Flexible: se usa lo que se necesita"],
            ["Riesgo", "Desperdicio o desborde", "Fugas, punteros colgantes, fragmentación"],
            ["Liberación", "Automática", "Manual (C/C++) o recolector de basura (Java, Python)"],
        ]),
        p("En lenguajes sin recolector, olvidar liberar memoria produce <strong>fugas</strong>; usar un puntero ya liberado produce "
          "<strong>punteros colgantes</strong>. Un <strong>recolector de basura</strong> (garbage collector) libera automáticamente los objetos "
          "que ya no son alcanzables. CPython usa principalmente <strong>conteo de referencias</strong> (un objeto se libera cuando su contador llega a cero) "
          "más un recolector de ciclos para estructuras que se referencian entre sí."),
        codigo("memoria_refs", r'''
import weakref

class Libro:
    def __init__(self, titulo):
        self.titulo = titulo

a = Libro("Estructuras de Datos")
ref = weakref.ref(a)      # referencia débil: no impide la liberación
b = a                     # segunda referencia al MISMO objeto
print("a is b:", a is b)
del a
print("tras del a, sigue vivo:", ref() is not None)   # b todavía lo referencia
del b
print("tras del b, liberado:  ", ref() is None)       # contador de referencias = 0
''', titulo="Referencias y liberación automática"),
        codigo("memoria_alias", r'''
estante1 = [1, 2, 3]
estante2 = estante1        # ALIAS: dos nombres, una sola lista
estante2.append(4)
print("estante1:", estante1)

copia = estante1.copy()    # copia superficial: lista nueva
copia.append(5)
print("estante1:", estante1, "| copia:", copia)
''', titulo="Alias frente a copia"),
        nota("El aliasing explica la mayoría de los errores al trabajar con listas enlazadas y árboles: asignar un nodo a otra variable "
             "<em>no</em> lo copia, solo agrega otra forma de llegar a él."),
    )


def _sec_1_4():
    return seccion(
        "complejidad", "1.4 Complejidad computacional y notación asintótica",
        p("Medir tiempos con un cronómetro depende de la máquina y del lenguaje. El análisis de algoritmos mide, en cambio, cuántas "
          "<strong>operaciones elementales</strong> se hacen en función del tamaño de la entrada <em>n</em>, y se interesa por cómo "
          "<em>crece</em> esa cantidad cuando <em>n</em> es grande."),
        definicion("Notación O (cota superior)",
                   f"{mat('f(n) = O(g(n))')} si existen constantes {mat('c > 0')} y {mat('n₀')} tales que {mat('f(n) ≤ c·g(n)')} para todo {mat('n ≥ n₀')}."),
        definicion("Notación Ω (cota inferior)",
                   f"{mat('f(n) = Ω(g(n))')} si existen {mat('c > 0')} y {mat('n₀')} tales que {mat('f(n) ≥ c·g(n)')} para todo {mat('n ≥ n₀')}."),
        definicion("Notación Θ (cota ajustada)",
                   f"{mat('f(n) = Θ(g(n))')} si {mat('f(n) = O(g(n))')} y {mat('f(n) = Ω(g(n))')}. El algoritmo crece exactamente al ritmo de {mat('g')}, salvo constantes."),
        p(f"<strong>Ejemplo.</strong> {mat('f(n) = 3n² + 5n + 2')} es {mat('O(n²)')}: para {mat('n ≥ 1')} vale {mat('5n ≤ 5n²')} y {mat('2 ≤ 2n²')}, "
          f"luego {mat('f(n) ≤ 3n² + 5n² + 2n² = 10n²')}; se toma {mat('c = 10')}, {mat('n₀ = 1')}. Los términos de menor orden y las constantes se descartan."),
        codigo("complejidad_cota", r'''
f = lambda n: 3 * n**2 + 5 * n + 2
c, n0 = 10, 1
print("f(n) <= 10 n^2 para todo n >= 1 (hasta 20000):",
      all(f(n) <= c * n**2 for n in range(n0, 20001)))
print("f(n) / n^2 cuando n crece:", [round(f(n) / n**2, 3) for n in (10, 100, 1000, 10000)])
''', titulo="Comprobación numérica de la cota (no es una demostración)"),
        p("<strong>Mejor, medio y peor caso.</strong> Un mismo algoritmo puede comportarse distinto según la entrada. La búsqueda lineal lo muestra:"),
        codigo("complejidad_casos", r'''
def busqueda_lineal(a, x):
    comparaciones = 0
    for i, v in enumerate(a):
        comparaciones += 1
        if v == x:
            return i, comparaciones
    return -1, comparaciones

datos = list(range(1, 101))
print("mejor caso   (x=1):   ", busqueda_lineal(datos, 1))
print("caso medio   (x=50):  ", busqueda_lineal(datos, 50))
print("peor caso    (x=100): ", busqueda_lineal(datos, 100))
print("no está      (x=0):   ", busqueda_lineal(datos, 0))
''', ib=r'''
// A es un arreglo de N elementos
found = -1
I = 0
loop while I < N AND found == -1
   if A[I] == X then
      found = I
   end if
   I = I + 1
end loop
output found
''', titulo="Búsqueda lineal: mejor, medio y peor caso"),
        p(f"Mejor caso {mat('Θ(1)')}; peor caso {mat('Θ(n)')}; caso medio (si <em>x</em> está y es equiprobable) ≈ {mat('(n+1)/2')} comparaciones, también {mat('Θ(n)')}. "
          "Al decir “el algoritmo es O(n)” sin más, se habla del peor caso."),
        p("<strong>Complejidad espacial.</strong> Se mide de forma análoga la memoria <em>extra</em> que usa el algoritmo (sin contar la entrada). "
          "Ordenar “in situ” usa " + mat("O(1)") + " de espacio extra; el merge sort usa " + mat("O(n)") + "."),
        p("<strong>Cómo contar.</strong> Un bucle simple de <em>n</em> vueltas aporta " + mat("n") + "; bucles anidados multiplican; secuencias suman y se queda "
          "el término dominante; un bucle que duplica la variable aporta " + mat("log₂ n") + "."),
        codigo("complejidad_conteo", r'''
def triangular(n):
    ops = 0
    for i in range(n):
        for j in range(i):      # el bucle interno depende de i
            ops += 1
    return ops

def logaritmico(n):
    ops, i = 0, 1
    while i < n:
        i *= 2                  # se duplica: log2(n) vueltas
        ops += 1
    return ops

print("n   triangular   n(n-1)/2")
for n in (10, 20, 40, 80):
    print(f"{n:<4}{triangular(n):<13}{n*(n-1)//2}")
print("n -> vueltas del bucle que duplica:", [(n, logaritmico(n)) for n in (16, 1000, 1_000_000)])
''', titulo="Contar operaciones: bucles anidados y bucles que duplican"),
        p("Al duplicar <em>n</em>, el triangular multiplica las operaciones por ≈ 4 (comportamiento cuadrático); el logarítmico solo suma 1 vuelta."),
        _tabla_crecimiento(),
        nota("Con " + mat("n = 10⁶") + ", un algoritmo " + mat("O(n²)") + " hace del orden de 10¹² operaciones; uno " + mat("O(n log n)") + ", unas 2·10⁷. "
             "Esa diferencia, y no la velocidad de la máquina, decide si un programa es utilizable."),
        profundizar("la jerarquía de clases y las propiedades útiles", p(
            "Orden creciente: " + mat("1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n!") + ". "
            "Propiedades: si " + mat("f = O(g)") + " y " + mat("g = O(h)") + " entonces " + mat("f = O(h)") + " (transitividad); "
            + mat("O(f) + O(g) = O(máx(f, g))") + " (secuencia); " + mat("O(f)·O(g) = O(f·g)") + " (anidamiento); "
            "las bases de los logaritmos no importan: " + mat("log_a n = Θ(log_b n)") + ".")),
    )


def _sec_1_5():
    return seccion(
        "recursividad", "1.5 Recursividad y la pila de llamadas",
        p("Un algoritmo es <strong>recursivo</strong> si se resuelve reduciendo el problema a instancias más chicas <em>del mismo problema</em>. "
          "Todo diseño recursivo correcto tiene tres piezas:"),
        lista(
            "<strong>Caso base</strong>: una instancia tan pequeña que se responde directamente.",
            "<strong>Paso recursivo</strong>: expresa la solución en función de la solución de instancias más chicas.",
            "<strong>Progreso</strong>: cada llamada se acerca al caso base; si no, la recursión nunca termina.",
        ),
        p("Cada llamada reserva un <strong>marco de activación</strong> (parámetros, variables locales, dirección de retorno) en la <strong>pila de llamadas</strong>. "
          "La profundidad máxima de recursión es memoria consumida; Python la limita (≈ 1000) y lanza <code>RecursionError</code> al excederla."),
        codigo("rec_factorial", r'''
def factorial(n, profundidad=0):
    sangria = "   " * profundidad
    print(f"{sangria}factorial({n})")
    if n <= 1:                                   # caso base
        print(f"{sangria}-> 1")
        return 1
    r = n * factorial(n - 1, profundidad + 1)    # paso recursivo
    print(f"{sangria}-> {n} * factorial({n-1}) = {r}")
    return r

factorial(4)
''', ib=r'''
function factorial(N)
   if N <= 1 then
      return 1
   else
      return N * factorial(N - 1)
   end if
end function
''', titulo="La pila de llamadas, a la vista"),
        hilo("Un catálogo organizado por categorías y subcategorías se recorre naturalmente de forma recursiva: "
             "contar los libros de una categoría = sus libros directos + los de cada subcategoría."),
        p("<strong>Recurrencias básicas.</strong> El tiempo de un algoritmo recursivo se escribe como una ecuación en términos de sí mismo:"),
        tabla(["Recurrencia", "Ejemplo", "Solución"], [
            [mat("T(n) = T(n−1) + O(1)"), "factorial, recorrer lista recursivamente", mat("O(n)")],
            [mat("T(n) = T(n/2) + O(1)"), "búsqueda binaria", mat("O(log n)")],
            [mat("T(n) = 2T(n/2) + O(n)"), "merge sort", mat("O(n log n)")],
            [mat("T(n) = T(n−1) + O(n)"), "quicksort con mala partición", mat("O(n²)")],
            [mat("T(n) = T(n−1) + T(n−2) + O(1)"), "Fibonacci ingenuo", mat("O(φⁿ) ≈ O(1,618ⁿ)")],
            [mat("T(n) = 2T(n−1) + O(1)"), "Torres de Hanoi", mat("O(2ⁿ)")],
        ]),
        profundizar("el teorema maestro", p(
            "Para " + mat("T(n) = a·T(n/b) + Θ(nᵈ)") + " con " + mat("a ≥ 1, b > 1") + ": "
            "si " + mat("a < bᵈ") + " entonces " + mat("T = Θ(nᵈ)") + "; si " + mat("a = bᵈ") + " entonces " + mat("T = Θ(nᵈ log n)") + "; "
            "si " + mat("a > bᵈ") + " entonces " + mat("T = Θ(n^(log_b a))") + ". Merge sort: " + mat("a=2, b=2, d=1") + " → " + mat("a = bᵈ") + " → " + mat("Θ(n log n)") + ".")),
        codigo("rec_fib", r'''
from functools import lru_cache

llamadas = 0
def fib_ingenua(n):
    global llamadas
    llamadas += 1
    return n if n < 2 else fib_ingenua(n - 1) + fib_ingenua(n - 2)

@lru_cache(maxsize=None)
def fib_memo(n):
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)

print("n    fib(n)     llamadas ingenuas")
for n in (10, 20, 25):
    llamadas = 0
    r = fib_ingenua(n)
    print(f"{n:<5}{r:<11}{llamadas}")
print("fib(90) con memoización:", fib_memo(90), "(sin memoización sería inviable)")
''', titulo="Costo exponencial y cómo evitarlo"),
        codigo("rec_hanoi", r'''
def hanoi(n, origen, destino, auxiliar, movimientos):
    if n == 0:
        return
    hanoi(n - 1, origen, auxiliar, destino, movimientos)
    movimientos.append((origen, destino))
    hanoi(n - 1, auxiliar, destino, origen, movimientos)

m = []
hanoi(3, "A", "C", "B", m)
print("3 discos:", m)
for n in (1, 2, 3, 10, 20):
    m = []
    hanoi(n, "A", "C", "B", m)
    assert len(m) == 2**n - 1
    print(f"{n:>2} discos -> {len(m):>7} movimientos = 2^{n} - 1")
''', ib=r'''
procedure hanoi(N, FROM, TO, VIA)
   if N > 0 then
      hanoi(N - 1, FROM, VIA, TO)
      output "mover disco de " + FROM + " a " + TO
      hanoi(N - 1, VIA, TO, FROM)
   end if
end procedure
''', titulo="Torres de Hanoi: el crecimiento 2ⁿ"),
        nota("Toda recursión puede convertirse en iteración usando una <strong>pila explícita</strong>; es exactamente lo que hace el sistema con la pila de llamadas. "
             "Lo verás en el recorrido de árboles y en DFS."),
    )


# ============================================================== BLOQUE 2
def _sec_2_1():
    return seccion(
        "arreglos", "2.1 Arreglos, matrices y arreglos dinámicos",
        definicion("Arreglo",
                   "Colección de elementos del mismo tipo en <strong>posiciones contiguas</strong> de memoria, accesibles por un índice."),
        p("Como los elementos ocupan posiciones consecutivas y tienen el mismo tamaño, la dirección del elemento <em>i</em> se calcula directamente: "
          + mat("dirección(i) = base + i · tamaño") + ". Por eso el acceso es " + mat("O(1)") + "."),
        figura(D.svg_arreglo([12, 7, 25, 3, 18], resaltar=(2,), titulo="Arreglo de 5 enteros"),
               "Arreglo de 5 elementos; el elemento de índice 2 se alcanza sin recorrer los anteriores."),
        tabla(["Operación", "Arreglo no ordenado", "Arreglo ordenado"], [
            ["Acceso por índice", mat("O(1)"), mat("O(1)")],
            ["Búsqueda de un valor", mat("O(n)"), mat("O(log n)") + " (búsqueda binaria)"],
            ["Insertar al final (hay espacio)", mat("O(1)"), mat("O(n)") + " si debe mantener el orden"],
            ["Insertar en una posición", mat("O(n)") + " (desplazar)", mat("O(n)")],
            ["Eliminar en una posición", mat("O(n)") + " (cerrar el hueco)", mat("O(n)")],
        ]),
        codigo("arr_insertar", r'''
def insertar_en(a, pos, x):
    """Inserta x en la posición pos desplazando a la derecha. Devuelve los desplazamientos."""
    a.append(None)                         # hace lugar
    desplazados = 0
    for k in range(len(a) - 1, pos, -1):
        a[k] = a[k - 1]
        desplazados += 1
    a[pos] = x
    return desplazados

libros = [10, 20, 30, 40, 50]
print("al principio:", insertar_en(libros, 0, 5), "desplazamientos ->", libros)
print("al final:    ", insertar_en(libros, len(libros), 99), "desplazamientos ->", libros)
''', ib=r'''
// A tiene N elementos y capacidad > N
loop K from N down to POS + 1
   A[K] = A[K - 1]
end loop
A[POS] = X
N = N + 1
''', titulo="Insertar en un arreglo: el costo está en desplazar"),
        p("<strong>Matrices.</strong> Un arreglo bidimensional se guarda linealizado. En <em>orden por filas</em> (row-major, como C y NumPy por defecto) la posición del "
          "elemento " + mat("M[i][j]") + " en una matriz de " + mat("c") + " columnas es " + mat("i · c + j") + "."),
        codigo("arr_matriz", r'''
filas, columnas = 3, 4
plano = list(range(filas * columnas))                       # almacenamiento lineal
M = [plano[i * columnas:(i + 1) * columnas] for i in range(filas)]
i, j = 2, 1
print("M =", M)
print("M[2][1] =", M[i][j], "| posición lineal =", i * columnas + j, "| plano[...] =", plano[i * columnas + j])
T = [[M[i][j] for i in range(filas)] for j in range(columnas)]
print("transpuesta =", T)
''', ib=r'''
loop I from 0 to ROWS - 1
   loop J from 0 to COLS - 1
      T[J][I] = M[I][J]
   end loop
end loop
''', titulo="Matriz como arreglo linealizado y transpuesta"),
        p("<strong>Arreglos dinámicos</strong> (<code>ArrayList</code> en Java, <code>Vector</code> en C++, <code>list</code> en Python). Siguen siendo un arreglo contiguo, "
          "pero cuando se llena reservan uno <em>el doble de grande</em> y copian los elementos. Una inserción aislada puede costar " + mat("O(n)") + ", "
          "pero el costo <strong>amortizado</strong> por inserción es " + mat("O(1)") + "."),
        profundizar("el análisis amortizado (método agregado)", p(
            "Al agregar <em>n</em> elementos partiendo de capacidad 1, las copias ocurren cuando el tamaño es 1, 2, 4, 8, …, y suman "
            + mat("1 + 2 + 4 + … + 2ᵏ = 2ᵏ⁺¹ − 1 < 2n") + ". El trabajo total es " + mat("n + 2n = 3n = O(n)") + ", es decir " + mat("O(1)") + " por inserción en promedio. "
            "Si en cambio la capacidad creciera de a una constante fija, las copias sumarían " + mat("O(n²)") + " y no habría amortizado constante.")),
        codigo("arr_dinamico", r'''
class ArregloDinamico:
    def __init__(self):
        self.capacidad, self.tam, self.copias = 1, 0, 0
        self.datos = [None] * self.capacidad

    def agregar(self, x):
        if self.tam == self.capacidad:                    # lleno: duplicar
            nuevo = [None] * (2 * self.capacidad)
            for i in range(self.tam):
                nuevo[i] = self.datos[i]
                self.copias += 1
            self.datos, self.capacidad = nuevo, 2 * self.capacidad
        self.datos[self.tam] = x
        self.tam += 1

a = ArregloDinamico()
print(" n   capacidad   copias acumuladas   copias/n")
for n in range(1, 1025):
    a.agregar(n)
    assert a.copias < 2 * n                               # cota del análisis agregado
    if n in (1, 2, 5, 16, 100, 513, 1024):
        print(f"{n:>4}{a.capacidad:>11}{a.copias:>19}{a.copias / n:>11.2f}")
''', titulo="Contar las copias: nunca superan 2n"),
    )


def _sec_2_2():
    ej = E.abb_construir  # (solo para mantener el import usado)
    return seccion(
        "listas", "2.2 Listas enlazadas: simples, dobles y circulares",
        definicion("Lista enlazada",
                   "Secuencia de <strong>nodos</strong> en memoria dispersa; cada nodo guarda un dato y una o más <strong>referencias</strong> a otros nodos. "
                   "No hay índices: para llegar al elemento <em>k</em> hay que seguir <em>k</em> enlaces."),
        figura(D.svg_lista(["Redes", "Datos", "Algoritmos"], titulo="Lista simplemente enlazada"),
               "Lista simple: cada nodo apunta al siguiente; el último apunta a nada (∅)."),
        figura(D.svg_lista(["Redes", "Datos", "Algoritmos"], doble=True, titulo="Lista doblemente enlazada"),
               "Lista doble: cada nodo también conoce a su anterior, lo que permite recorrer en ambos sentidos y borrar un nodo dado en O(1)."),
        figura(D.svg_lista(["P1", "P2", "P3", "P4"], circular=True, titulo="Lista circular"),
               "Lista circular: el último nodo apunta de nuevo al primero; útil para turnos rotativos (round-robin)."),
        codigo("lista_simple", r'''
class Nodo:
    __slots__ = ("dato", "sig")
    def __init__(self, dato, sig=None):
        self.dato, self.sig = dato, sig

class ListaEnlazada:
    def __init__(self):
        self.cabeza, self.n = None, 0

    def insertar_inicio(self, x):                  # O(1)
        self.cabeza = Nodo(x, self.cabeza)
        self.n += 1

    def insertar_final(self, x):                   # O(n): hay que llegar al último
        nuevo = Nodo(x)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            act = self.cabeza
            while act.sig is not None:
                act = act.sig
            act.sig = nuevo
        self.n += 1

    def buscar(self, x):                           # O(n)
        act = self.cabeza
        while act is not None and act.dato != x:
            act = act.sig
        return act

    def eliminar(self, x):                         # O(n) hallar + O(1) desenlazar
        ant, act = None, self.cabeza
        while act is not None and act.dato != x:
            ant, act = act, act.sig
        if act is None:
            return False
        if ant is None:
            self.cabeza = act.sig
        else:
            ant.sig = act.sig
        self.n -= 1
        return True

    def invertir(self):                            # O(n), un solo recorrido
        ant, act = None, self.cabeza
        while act is not None:
            act.sig, ant, act = ant, act, act.sig
        self.cabeza = ant

    def __str__(self):
        partes, act = [], self.cabeza
        while act is not None:
            partes.append(str(act.dato))
            act = act.sig
        return " -> ".join(partes + ["None"])

L = ListaEnlazada()
for titulo in ("Algoritmos", "Datos"):
    L.insertar_inicio(titulo)
L.insertar_final("Redes")
print(L, "| n =", L.n)
print("buscar 'Datos':", L.buscar("Datos") is not None, "| buscar 'Cálculo':", L.buscar("Cálculo") is not None)
L.eliminar("Datos")
print("tras eliminar 'Datos':", L)
L.invertir()
print("invertida:", L)
''', ib=r'''
// Insertar X al inicio de la lista (cabeza = HEAD)
NEW = new Node(X)
NEW.next = HEAD
HEAD = NEW

// Buscar X
CURR = HEAD
loop while CURR != null AND CURR.data != X
   CURR = CURR.next
end loop
output CURR != null
''', titulo="Lista simplemente enlazada completa"),
        p("<strong>Lista doble.</strong> Con el enlace al anterior, quitar un nodo <em>del que ya se tiene la referencia</em> es " + mat("O(1)") + ": "
          "se reconectan sus vecinos sin recorrer nada. Es la base de los historiales de navegación y de las estructuras LRU."),
        codigo("lista_doble", r'''
class NodoD:
    def __init__(self, dato):
        self.dato, self.ant, self.sig = dato, None, None

def quitar(nodo):
    """O(1): desengancha 'nodo' de su lista doble conociendo solo el nodo."""
    if nodo.ant: nodo.ant.sig = nodo.sig
    if nodo.sig: nodo.sig.ant = nodo.ant

a, b, c = NodoD("A"), NodoD("B"), NodoD("C")
a.sig, b.ant, b.sig, c.ant = b, a, c, b
quitar(b)
print("A.sig es C:", a.sig is c, "| C.ant es A:", c.ant is a)
''', titulo="Eliminar un nodo conocido en O(1)"),
        p("<strong>Lista circular.</strong> Sin extremo: se puede recorrer indefinidamente, ideal para repartir turnos."),
        codigo("lista_circular", r'''
class NodoC:
    def __init__(self, dato): self.dato, self.sig = dato, None

puestos = [NodoC(f"Puesto {i}") for i in range(1, 5)]
for i, nodo in enumerate(puestos):
    nodo.sig = puestos[(i + 1) % len(puestos)]       # el último apunta al primero

act, atendidos = puestos[0], []
for socio in ("s1", "s2", "s3", "s4", "s5", "s6"):
    atendidos.append(f"{socio}->{act.dato}")
    act = act.sig                                    # turnos rotativos
print(atendidos)
''', titulo="Turnos rotativos con una lista circular"),
        tabla(["Operación", "Arreglo", "Lista simple", "Lista doble"], [
            ["Acceso por posición", mat("O(1)"), mat("O(n)"), mat("O(n)")],
            ["Insertar al inicio", mat("O(n)"), mat("O(1)"), mat("O(1)")],
            ["Insertar al final", mat("O(1)") + " amortizado", mat("O(n)") + " (sin puntero al final)", mat("O(1)") + " (con puntero al final)"],
            ["Eliminar un nodo ya localizado", mat("O(n)"), mat("O(n)") + " (hace falta el anterior)", mat("O(1)")],
            ["Memoria extra por elemento", "ninguna", "1 referencia", "2 referencias"],
            ["Localidad de caché", "excelente", "mala", "mala"],
        ]),
        nota("En la práctica, por la localidad de caché, un arreglo suele ganarle a una lista enlazada incluso en operaciones donde la teoría empata. "
             "La lista enlazada se justifica cuando se insertan o borran muchos nodos ya localizados."),
    )


def _sec_2_3():
    return seccion(
        "pilas", "2.3 Pilas (LIFO)",
        definicion("Pila (stack)",
                   "Colección con acceso restringido a un solo extremo, la <strong>cima</strong>. Cumple <strong>LIFO</strong> (<em>Last-In, First-Out</em>): "
                   "el último en entrar es el primero en salir. Operaciones: <code>apilar</code> (push), <code>desapilar</code> (pop), "
                   "<code>cima</code> (peek) y <code>vacia</code>, todas en " + mat("O(1)") + "."),
        figura(D.svg_pila([3, 8, 5, 12], titulo="Pila con cuatro elementos"),
               "Pila: se apila y desapila siempre por la cima (el 12 fue el último en entrar)."),
        hilo("El carrito de devoluciones: los libros devueltos se apilan y el último en llegar es el primero en reubicarse."),
        codigo("pila_basica", r'''
class Pila:
    """Pila con arreglo dinámico: apilar/desapilar al final de la lista."""
    def __init__(self): self._d = []
    def apilar(self, x): self._d.append(x)
    def desapilar(self):
        if not self._d:
            raise IndexError("pila vacía")
        return self._d.pop()
    def cima(self): return self._d[-1]
    def vacia(self): return not self._d
    def __len__(self): return len(self._d)

class NodoP:
    def __init__(self, dato, abajo): self.dato, self.abajo = dato, abajo

class PilaEnlazada:
    """La misma interfaz con nodos: la cima es la cabeza de la lista."""
    def __init__(self): self.tope, self.n = None, 0
    def apilar(self, x): self.tope, self.n = NodoP(x, self.tope), self.n + 1
    def desapilar(self):
        if self.tope is None:
            raise IndexError("pila vacía")
        x, self.tope, self.n = self.tope.dato, self.tope.abajo, self.n - 1
        return x
    def vacia(self): return self.tope is None

for P in (Pila(), PilaEnlazada()):
    for x in (1, 2, 3):
        P.apilar(x)
    print(type(P).__name__, [P.desapilar() for _ in range(3)])
''', ib=r'''
S = new Stack()
S.push(1)
S.push(2)
S.push(3)
loop while NOT S.isEmpty()
   output S.pop()      // 3, 2, 1
end loop
''', titulo="Dos implementaciones de una pila"),
        p("<strong>Aplicaciones.</strong> Deshacer/rehacer y historial; la propia pila de llamadas; análisis sintáctico; "
          "<strong>verificar paréntesis balanceados</strong>; <strong>evaluar expresiones en notación posfija</strong> (sin paréntesis ni precedencias)."),
        codigo("pila_aplicaciones", r'''
def balanceada(texto):
    pares = {")": "(", "]": "[", "}": "{"}
    pila = []
    for ch in texto:
        if ch in "([{":
            pila.append(ch)
        elif ch in pares:
            if not pila or pila.pop() != pares[ch]:
                return False
    return not pila                       # no deben quedar aperturas sin cerrar

for t in ("(a+b)*[c-d]", "((a+b)", "{[(])}", "{[()]}"):
    print(f"{t:<14} balanceada: {balanceada(t)}")

def evaluar_posfija(expresion):
    pila = []
    for token in expresion.split():
        if token in "+-*/":
            b, a = pila.pop(), pila.pop()          # el segundo operando sale primero
            pila.append({"+": a + b, "-": a - b, "*": a * b, "/": a // b}[token])
        else:
            pila.append(int(token))
    return pila[0]

print("3 4 + 2 *     =", evaluar_posfija("3 4 + 2 *"))       # (3+4)*2
print("5 1 2 + 4 * + 3 - =", evaluar_posfija("5 1 2 + 4 * + 3 -"))   # 5+((1+2)*4)-3
''', ib=r'''
loop for each C in TEXT
   if C is an opening bracket then
      S.push(C)
   else if C is a closing bracket then
      if S.isEmpty() then output false  // y termina
      else if S.pop() does not match C then output false
      end if
   end if
end loop
output S.isEmpty()
''', titulo="Paréntesis balanceados y expresiones posfijas"),
    )


def _sec_2_4():
    return seccion(
        "colas", "2.4 Colas (FIFO), colas circulares, deques y colas de prioridad",
        definicion("Cola (queue)",
                   "Colección con inserción por un extremo (el <strong>final</strong>) y extracción por el otro (el <strong>frente</strong>). "
                   "Cumple <strong>FIFO</strong> (<em>First-In, First-Out</em>). Operaciones: <code>encolar</code> (enqueue), <code>desencolar</code> (dequeue), "
                   "<code>frente</code> y <code>vacia</code>."),
        figura(D.svg_cola([7, 2, 9, 4], titulo="Cola con cuatro elementos"),
               "Cola: los elementos entran por el final y salen por el frente; el 7 será atendido primero."),
        hilo("La fila de socios en el mostrador de préstamos es una cola: se atiende en orden de llegada."),
        p("<strong>Cola circular.</strong> Con un arreglo de capacidad fija, si el frente avanza al desencolar queda espacio libre al principio. "
          "En lugar de desplazar elementos, los índices “dan la vuelta” con aritmética módulo la capacidad: "
          "<code>posición = (frente + cantidad) % capacidad</code>."),
        codigo("cola_circular", r'''
class ColaCircular:
    def __init__(self, capacidad):
        self.datos = [None] * capacidad
        self.cap = capacidad
        self.frente = 0
        self.cant = 0

    def encolar(self, x):
        if self.cant == self.cap:
            raise OverflowError("cola llena")
        self.datos[(self.frente + self.cant) % self.cap] = x    # envuelve al llegar al final
        self.cant += 1

    def desencolar(self):
        if self.cant == 0:
            raise IndexError("cola vacía")
        x = self.datos[self.frente]
        self.datos[self.frente] = None
        self.frente = (self.frente + 1) % self.cap
        self.cant -= 1
        return x

c = ColaCircular(5)
for x in "ABC":
    c.encolar(x)
c.desencolar(); c.desencolar()
for x in "DEF":
    c.encolar(x)              # F ocupa el índice 0: dio la vuelta
print("arreglo interno:", c.datos, "| frente =", c.frente, "| cantidad =", c.cant)
''', ib=r'''
// Q: arreglo de tamaño SIZE; FRONT y COUNT son enteros
procedure enqueue(X)
   Q[(FRONT + COUNT) mod SIZE] = X
   COUNT = COUNT + 1
end procedure

function dequeue()
   X = Q[FRONT]
   FRONT = (FRONT + 1) mod SIZE
   COUNT = COUNT - 1
   return X
end function
''', titulo="Cola circular sobre un arreglo de capacidad 5"),
        p("<strong>Deque</strong> (<em>double-ended queue</em>): inserta y quita por ambos extremos en " + mat("O(1)") + ". Generaliza a la pila y a la cola. "
          "<strong>Cola de prioridad:</strong> cada elemento tiene una prioridad y siempre sale el de mayor prioridad (no el más antiguo); "
          "se implementa eficientemente con un <em>montículo</em> (Teoría 2), con " + mat("O(log n)") + " para insertar y extraer."),
        codigo("cola_deque_prioridad", r'''
from collections import deque
import heapq

# Deque: ¿es palíndromo? Se compara un extremo contra el otro.
def es_palindromo(texto):
    d = deque(c.lower() for c in texto if c.isalnum())
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True
print("anita lava la tina:", es_palindromo("Anita lava la tina"))
print("estructuras:       ", es_palindromo("estructuras"))

# Cola de prioridad: reservas de la biblioteca (menor número = más urgente)
reservas = []
orden_llegada = 0
for prioridad, socio in [(3, "Pablo"), (1, "Docente Ruiz"), (2, "Tesista Vega"), (1, "Docente Paz")]:
    heapq.heappush(reservas, (prioridad, orden_llegada, socio))   # desempata por llegada
    orden_llegada += 1
print("orden de atención:", [heapq.heappop(reservas)[2] for _ in range(len(reservas))])
''', ib=r'''
// Cola de prioridad (conceptual): el de menor número sale primero
PQ = new PriorityQueue()
PQ.enqueue("Pablo", 3)
PQ.enqueue("Docente Ruiz", 1)
PQ.enqueue("Tesista Vega", 2)
output PQ.dequeue()     // Docente Ruiz
''', titulo="Deque y cola de prioridad"),
        tabla(["Estructura", "Inserta", "Extrae", "Orden de salida", "Uso típico"], [
            ["Pila", "cima", "cima", "inverso al de entrada", "deshacer, llamadas, expresiones"],
            ["Cola", "final", "frente", "el mismo de entrada", "turnos, BFS, buffers"],
            ["Deque", "ambos extremos", "ambos extremos", "a elección", "ventanas deslizantes, palíndromos"],
            ["Cola de prioridad", mat("O(log n)"), mat("O(log n)"), "por prioridad", "planificación, Dijkstra, eventos"],
        ]),
        nota("Con <em>n</em> elementos, cuántos hay que desapilar para llegar al más profundo de una pila es <em>n</em>; para llegar al último de una cola, también <em>n</em>. "
             "Ninguna de las dos sirve para buscar un valor arbitrario: ese es el trabajo de los árboles y las tablas hash."),
    )


BLOQUES = [
    (1, "Fundamentos y análisis de algoritmos", [_sec_1_1(), _sec_1_2(), _sec_1_3(), _sec_1_4(), _sec_1_5()]),
    (2, "Estructuras lineales", [_sec_2_1(), _sec_2_2(), _sec_2_3(), _sec_2_4()]),
]
