"""
Práctica estática: consignas con solución desarrollada.
TODAS las soluciones numéricas / de estructuras se calculan con estructuras.py (no se escriben a mano).
Tres niveles que repiten los seis bloques: 1 = conceptos y casos chicos, 2 = ejecutar el algoritmo,
3 = análisis, comparación y diseño.
"""
import math
from html import escape

import dibujos as D
import estructuras as E

_EJ = []


def ej(bloque, nivel, tema, consigna, solucion):
    _EJ.append(dict(bloque=bloque, nivel=nivel, tema=tema, consigna=consigna, solucion=solucion))


def cod(txt):
    return f"<pre><code>{escape(txt.strip(chr(10)))}</code></pre>"


def fig(svg):
    return f'<figure class="ej-fig">{svg}</figure>'


def lista(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def j(a, sep=", "):
    return sep.join(str(x) for x in a)


def tabla(enc, filas):
    h = "".join(f"<th>{c}</th>" for c in enc)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
    return f'<div class="tabla-wrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


BASE = [50, 30, 70, 20, 40, 60, 80, 10, 25, 45]
RAIZ = E.abb_construir(BASE)

# ===================================================================== BLOQUE 1
ej(1, 1, "TDA e implementación",
   "<p>Explicá con tus palabras la diferencia entre un <strong>TDA</strong> y su <strong>implementación</strong>. "
   "Usá como ejemplo el TDA <em>Pila</em> y mencioná dos implementaciones posibles.</p>",
   "<p>El <strong>TDA</strong> es el contrato: qué operaciones existen (<code>apilar</code>, <code>desapilar</code>, <code>tope</code>, "
   "<code>esta_vacia</code>) y cómo se comportan (el último en entrar es el primero en salir). No dice cómo se guardan los datos.</p>"
   "<p>La <strong>implementación</strong> es el «cómo»: por ejemplo un <em>arreglo</em> (con un índice que marca el tope) "
   "o una <em>lista enlazada</em> (el tope es la cabeza). Quien usa la pila no necesita saber cuál se eligió, y se puede cambiar una por otra sin tocar el resto del programa.</p>")

ej(1, 1, "Complejidad: leer código",
   "<p>Indicá el orden de complejidad de cada fragmento (n = tamaño de la entrada):</p>"
   + cod("""
A)  x = a[0] + a[n-1]

B)  para i desde 0 hasta n-1:
        s = s + a[i]

C)  para i desde 0 hasta n-1:
        para j desde 0 hasta n-1:
            s = s + a[i] * a[j]
"""),
   "<ul><li><strong>A) O(1)</strong>: dos accesos por índice y una suma; no depende de n.</li>"
   "<li><strong>B) O(n)</strong>: un bucle que se ejecuta n veces.</li>"
   "<li><strong>C) O(n²)</strong>: el bucle interno hace n vueltas por cada una de las n vueltas del externo (n · n).</li></ul>")

ej(1, 1, "Memoria: matrices",
   "<p>Una matriz de <strong>4 filas × 5 columnas</strong> se guarda por filas (row-major), con posiciones desde 0. "
   "(a) ¿En qué posición está <code>M[2][3]</code>? (b) ¿Qué elemento <code>M[i][j]</code> está en la posición 17?</p>",
   f"<p>(a) posición = fila · columnas + columna = 2 · 5 + 3 = <strong>{2 * 5 + 3}</strong>.</p>"
   f"<p>(b) fila = 17 // 5 = <strong>{17 // 5}</strong>, columna = 17 mod 5 = <strong>{17 % 5}</strong>: es <code>M[{17 // 5}][{17 % 5}]</code>.</p>")

n_t = 8
ej(1, 2, "Complejidad: contar operaciones",
   f"<p>(a) ¿Cuántas veces se ejecuta <code>contar += 1</code> con <code>n = {n_t}</code>? (b) ¿Y cuántas veces se ejecuta el cuerpo del segundo bucle con <code>n = 100</code>? Indicá el orden de complejidad de cada uno.</p>"
   + cod("""
(a) para i desde 0 hasta n-1:
        para j desde 0 hasta i-1:
            contar += 1

(b) i = 1
    mientras i < n:
        i = i * 2
"""),
   f"<p>(a) El bucle interno hace 0, 1, 2, …, {n_t - 1} vueltas: 0+1+…+{n_t - 1} = n(n−1)/2 = <strong>{E.iteraciones_anidado_triangular(n_t)}</strong>. Es O(n²).</p>"
   f"<p>(b) i vale 1, 2, 4, 8, 16, 32, 64, 128: se detiene al llegar a 128 ≥ 100, tras <strong>{E.iteraciones_logaritmico(100)}</strong> vueltas. Es O(log n): i se duplica en cada vuelta.</p>")

n_c = 17
cp = E.copias_arreglo_dinamico(n_c)
ev, cap, tam = [], 1, 0
for _ in range(n_c):
    if tam == cap:
        ev.append(tam)
        cap *= 2
    tam += 1
ej(1, 2, "Arreglo dinámico",
   f"<p>Un arreglo dinámico empieza con capacidad 1 y <strong>duplica</strong> su capacidad cuando se llena (copiando todos sus elementos). "
   f"Se agregan {n_c} elementos de a uno. (a) ¿Cuántos elementos se copian en total? (b) ¿Cuántas copias hay por elemento agregado, en promedio?</p>",
   f"<p>(a) Se redimensiona cuando el arreglo tiene {j(ev)} elementos: {j(ev, ' + ')} = <strong>{cp}</strong> copias.</p>"
   f"<p>(b) {cp} / {n_c} ≈ <strong>{str(round(cp / n_c, 2)).replace('.', ',')}</strong> copias por elemento, siempre menor que 2: "
   "por eso agregar al final es <strong>O(1) amortizado</strong>.</p>")

ej(1, 3, "Recursión: árbol de llamadas",
   "<p>Dada <code>fib(0)=0, fib(1)=1, fib(n)=fib(n-1)+fib(n-2)</code> implementada con recursión directa: (a) ¿cuántas llamadas se hacen para <code>fib(6)</code>? "
   "(b) ¿Cuántas para fib(10) y fib(20)? (c) ¿Cómo se reduce el costo y a qué orden de complejidad?</p>",
   f"<p>(a) Llamadas(n) = 1 + Llamadas(n−1) + Llamadas(n−2): para n = 6 son <strong>{E.llamadas_fib(6)}</strong>.</p>"
   f"<p>(b) fib(10): <strong>{E.llamadas_fib(10)}</strong> llamadas; fib(20): <strong>{E.llamadas_fib(20):,}</strong>.".replace(",", ".") +
   " El crecimiento es exponencial.</p>"
   "<p>(c) Se recalculan una y otra vez los mismos subproblemas. Con <em>memoización</em> (guardar resultados en un diccionario) o con un bucle iterativo, "
   f"cada valor se calcula una sola vez: <strong>O(n)</strong> (fib(20) = {E.fib(20)}).</p>")


def potencia_llamadas(e):
    if e == 0:
        return 1
    return 1 + potencia_llamadas(e // 2)


ej(1, 3, "Recursión: dividir para reinar",
   "<p>Escribí una función recursiva <code>potencia(b, e)</code> que calcule bᵉ en <strong>O(log e)</strong> multiplicaciones "
   "(pista: bᵉ = (b^(e/2))² si e es par). ¿Cuántas llamadas hace <code>potencia(2, 13)</code>?</p>",
   "<p>Idea: partir el exponente a la mitad en cada llamada.</p>"
   + cod("""
def potencia(b, e):
    if e == 0:                 # caso base
        return 1
    mitad = potencia(b, e // 2)
    if e % 2 == 0:
        return mitad * mitad
    return mitad * mitad * b
""")
   + cod("""
POTENCIA(b, e)                 // pseudocódigo IB
  if e = 0 then
     return 1
  end if
  mitad ← POTENCIA(b, e DIV 2)
  if e MOD 2 = 0 then
     return mitad * mitad
  else
     return mitad * mitad * b
  end if
""")
   + f"<p>Exponentes sucesivos: 13 → 6 → 3 → 1 → 0: <strong>{potencia_llamadas(13)}</strong> llamadas (≈ log₂ e + 1). Resultado: 2¹³ = {2 ** 13}. "
     "Compará con el enfoque ingenuo (e multiplicaciones): O(log e) contra O(e).</p>")

ej(1, 3, "Comparar órdenes de crecimiento",
   "<p>Ordená de menor a mayor crecimiento: <code>n²</code>, <code>log n</code>, <code>2ⁿ</code>, <code>n</code>, <code>n log n</code>, <code>1</code>. "
   "Completá la tabla para n = 16 y n = 1024 y decidí cuál de dos algoritmos conviene: uno de <code>100·n</code> pasos y otro de <code>n²</code> pasos.</p>",
   "<p>Orden: <strong>1 &lt; log n &lt; n &lt; n log n &lt; n² &lt; 2ⁿ</strong>.</p>"
   + tabla(["n", "log₂ n", "n", "n log₂ n", "n²"],
           [[n, int(math.log2(n)), n, int(n * math.log2(n)), n * n] for n in (16, 1024)])
   + f"<p>100·n contra n²: se igualan en n = 100. Para n &lt; 100 gana n² (por ejemplo n = 16: {16 * 16} contra {100 * 16}); para n &gt; 100 gana 100·n "
     f"(n = 1024: {100 * 1024} contra {1024 * 1024}). La complejidad asintótica importa para entradas grandes; las constantes importan para entradas chicas.</p>")

# ===================================================================== BLOQUE 2
ops_a = [("i", 4), ("i", 7), ("i", 1), ("s",), ("i", 9), ("s",), ("s",)]
sp, rp = E.simular_pila_cola(ops_a, "pila")
sc, rc = E.simular_pila_cola(ops_a, "cola")
txt_ops = "apilar(4), apilar(7), apilar(1), desapilar, apilar(9), desapilar, desapilar"
ej(2, 1, "Pilas y colas: simulación",
   f"<p>Se ejecutan estas operaciones sobre una estructura vacía: <code>{txt_ops}</code>. "
   "(a) Si es una <strong>pila</strong>, ¿qué valores salen y qué queda? (b) Si es una <strong>cola</strong> (apilar = encolar, desapilar = desencolar), ¿qué sale y qué queda?</p>",
   f"<p>(a) Pila (LIFO): salen <strong>{j(sp)}</strong>; queda <strong>{j(rp) if rp else 'vacía'}</strong> (tope a la derecha).</p>"
   f"<p>(b) Cola (FIFO): salen <strong>{j(sc)}</strong>; queda <strong>{j(rc) if rc else 'vacía'}</strong> (frente a la izquierda).</p>"
   "<p>Misma secuencia de operaciones, resultados distintos: la política de acceso define la estructura.</p>")

ej(2, 1, "Listas enlazadas: costos",
   "<p>Completá la tabla de costos (peor caso) para una lista simplemente enlazada con puntero a la cabeza solamente, "
   "y compará con un arreglo: acceder al elemento i, insertar al inicio, insertar al final, eliminar el primero.</p>",
   tabla(["Operación", "Arreglo", "Lista simple (solo cabeza)"],
         [["Acceder al elemento i", "O(1)", "O(n): hay que recorrer"],
          ["Insertar al inicio", "O(n): se desplazan todos", "O(1)"],
          ["Insertar al final", "O(1) amortizado (si hay lugar)", "O(n): recorrer hasta el último"],
          ["Eliminar el primero", "O(n): se desplazan todos", "O(1)"]])
   + "<p>Con un puntero extra a la <em>cola</em>, insertar al final de la lista pasa a O(1).</p>")

ej(2, 1, "Aplicaciones de pilas y colas",
   "<p>Elegí <em>pila</em> o <em>cola</em> para cada situación y justificá: (a) deshacer en un editor; (b) turnos de impresión; "
   "(c) historial «atrás» del navegador; (d) evaluar una expresión posfija; (e) recorrido en anchura de un grafo.</p>",
   lista(["<strong>(a) Pila</strong>: lo último que hiciste se deshace primero.",
          "<strong>(b) Cola</strong>: se imprime en orden de llegada (FIFO).",
          "<strong>(c) Pila</strong>: «atrás» vuelve a la última página visitada.",
          "<strong>(d) Pila</strong>: los operandos se apilan y cada operador usa los dos últimos.",
          "<strong>(e) Cola</strong>: BFS visita los vértices por niveles, en orden de descubrimiento."]))


def balanceado(s):
    pila, par = [], {")": "(", "]": "[", "}": "{"}
    traza = []
    for ch in s:
        if ch in "([{":
            pila.append(ch)
        elif ch in ")]}":
            if not pila or pila.pop() != par[ch]:
                traza.append((ch, "".join(pila), "no coincide"))
                return False, traza
        traza.append((ch, "".join(pila), ""))
    return not pila, traza


def tabla_balance(s):
    ok, tr = balanceado(s)
    return tabla(["Símbolo", "Pila después", "Nota"], [[f"<code>{escape(a)}</code>", f"<code>{b}</code>", c] for a, b, c in tr]) + f"<p><strong>{s}</strong> → {'balanceada ✓' if ok else 'NO balanceada ✗'}</p>"


ej(2, 2, "Pilas: paréntesis balanceados",
   "<p>Diseñá un algoritmo con una pila que decida si una cadena de <code>()[]{}</code> está balanceada y probalo con <code>{[()]}</code> y <code>([)]</code>.</p>",
   "<p>Algoritmo: apilar cada símbolo de apertura; al leer uno de cierre, desapilar y verificar que sea su pareja. Al final la pila debe estar vacía.</p>"
   + cod("""
def balanceada(s):
    pila, pares = [], {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            pila.append(ch)
        elif ch in ')]}':
            if not pila or pila.pop() != pares[ch]:
                return False
    return not pila
""")
   + tabla_balance("{[()]}") + tabla_balance("([)]"))

pf = ["3", "4", "+", "2", "*", "5", "-"]
def _estados(tokens):
    pila, out = [], []
    for t in tokens:
        if t in "+-*/":
            b, a = pila.pop(), pila.pop()
            pila.append({"+": a + b, "-": a - b, "*": a * b, "/": a // b}[t])
        else:
            pila.append(int(t))
        out.append((t, list(pila)))
    return out


ej(2, 2, "Pilas: notación posfija",
   "<p>Evaluá con una pila la expresión posfija <code>3 4 + 2 * 5 -</code>, mostrando el estado de la pila después de cada símbolo. "
   "¿A qué expresión infija corresponde?</p>",
   tabla(["Símbolo", "Pila (tope a la derecha)"], [[t, j(est)] for t, est in _estados(pf)])
   + f"<p>Resultado: <strong>{E.posfija_evaluar(pf)}</strong>. Equivale a <code>(3 + 4) * 2 − 5</code>.</p>")

ops_cc = "eeedeedee"
cap_cc = 5
fr, sig, cn = E.cola_circular_indices(cap_cc, ops_cc)


def traza_circular(cap, ops):
    frente, cant, filas = 0, 0, []
    for op in ops:
        nota = ""
        if op == "e":
            if cant < cap:
                cant += 1
            else:
                nota = "llena: se ignora"
        else:
            if cant > 0:
                frente = (frente + 1) % cap
                cant -= 1
            else:
                nota = "vacía: se ignora"
        filas.append([op, frente, cant, (frente + cant) % cap, nota])
    return filas


ej(2, 3, "Cola circular",
   f"<p>Cola circular de capacidad <strong>{cap_cc}</strong>, vacía, con frente = 0. Operaciones (e = encolar, d = desencolar): <code>{' '.join(ops_cc)}</code>. "
   "Un encolar con la cola llena o un desencolar con la cola vacía se ignora. Armá la tabla de estados y escribí frente, próxima posición libre y cantidad finales.</p>",
   tabla(["Op.", "frente", "cantidad", "próxima libre", "nota"], traza_circular(cap_cc, ops_cc))
   + f"<p>Final: frente = <strong>{fr}</strong>, próxima libre = <strong>{sig}</strong> (= (frente + cantidad) mod {cap_cc}), cantidad = <strong>{cn}</strong>.</p>")


class _ColaDosPilas:
    def __init__(self):
        self.ent, self.sal = [], []

    def encolar(self, x):
        self.ent.append(x)

    def desencolar(self):
        if not self.sal:
            while self.ent:
                self.sal.append(self.ent.pop())
        return self.sal.pop()


_cd = _ColaDosPilas()
filas_cd = []
for op in [("e", 1), ("e", 2), ("e", 3), ("d",), ("e", 4), ("d",), ("d",)]:
    if op[0] == "e":
        _cd.encolar(op[1])
        r = "—"
    else:
        r = _cd.desencolar()
    filas_cd.append([f"encolar({op[1]})" if op[0] == "e" else "desencolar()", r, j(_cd.ent) or "∅", j(_cd.sal) or "∅"])

ej(2, 3, "Diseño: cola con dos pilas",
   "<p>Implementá una <strong>cola</strong> usando solamente <strong>dos pilas</strong>. Probala con: <code>encolar(1), encolar(2), encolar(3), desencolar(), encolar(4), desencolar(), desencolar()</code> "
   "y analizá el costo amortizado de <code>desencolar</code>.</p>",
   cod("""
class Cola:
    def __init__(self):
        self.entrada, self.salida = [], []      # dos pilas

    def encolar(self, x):
        self.entrada.append(x)                  # O(1)

    def desencolar(self):
        if not self.salida:                     # solo se «da vuelta» cuando hace falta
            while self.entrada:
                self.salida.append(self.entrada.pop())
        return self.salida.pop()
""")
   + tabla(["Operación", "Devuelve", "Pila entrada", "Pila salida"], filas_cd)
   + "<p><strong>Análisis:</strong> pasar un elemento de una pila a la otra invierte el orden, y eso convierte LIFO en FIFO. "
     "Cada elemento se mueve de <em>entrada</em> a <em>salida</em> a lo sumo una vez, así que n operaciones cuestan O(n) en total: "
     "<code>desencolar</code> es <strong>O(1) amortizado</strong>, aunque una llamada aislada puede costar O(n).</p>")

# ===================================================================== BLOQUE 3
def rec_txt(r):
    return (f"<ul><li>Preorden: <strong>{j(E.preorden(r))}</strong></li><li>Inorden: <strong>{j(E.inorden(r))}</strong></li>"
            f"<li>Postorden: <strong>{j(E.postorden(r))}</strong></li><li>Por niveles: <strong>{j(E.niveles(r))}</strong></li></ul>")


ej(3, 1, "Árboles: recorridos y medidas",
   "<p>Para el árbol de la figura escribí los recorridos preorden, inorden, postorden y por niveles; además la altura (en aristas) y las hojas.</p>"
   + fig(D.svg_arbol(RAIZ, titulo="ABB de práctica")),
   rec_txt(RAIZ) + f"<p>Altura: <strong>{E.altura(RAIZ)}</strong>. Hojas: <strong>{j(E.hojas(RAIZ))}</strong> ({len(E.hojas(RAIZ))} hojas, {E.contar(RAIZ)} nodos). "
   "Observá que el inorden sale ordenado: es la señal de un ABB.</p>")

ordenes = [([20, 10, 30, 5, 15, 25, 35], "A"), ([5, 10, 15, 20, 25, 30, 35], "B"), ([20, 30, 10, 35, 5, 15, 25], "C")]
ej(3, 1, "ABB: el orden de inserción importa",
   "<p>Se insertan los mismos 7 valores en un ABB vacío con tres órdenes distintos:<br>"
   + "<br>".join(f"<strong>{n})</strong> <code>{j(o)}</code>" for o, n in ordenes)
   + "<br>¿Cuál altura da cada uno? ¿Cuál es el mejor y cuál el peor?</p>",
   tabla(["Orden", "Altura", "Raíz"], [[n, E.altura(E.abb_construir(o)), o[0]] for o, n in ordenes])
   + f"<p>El orden <strong>B</strong> (creciente) degenera en una lista: altura {E.altura(E.abb_construir(ordenes[1][0]))} = n−1, y buscar cuesta O(n). "
     f"Los órdenes A y C dan altura {E.altura(E.abb_construir(ordenes[0][0]))}: árbol balanceado. Por eso existen los árboles autobalanceados (AVL, rojo-negro).</p>"
   + fig(D.svg_arbol(E.abb_construir(ordenes[1][0]), titulo="Orden B: degenerado")))

t_ins = E.abb_construir(BASE + [65, 5])
ej(3, 2, "ABB: búsqueda e inserción",
   "<p>En el ABB de práctica (ejercicio de recorridos): (a) escribí el camino que recorre la búsqueda del <strong>45</strong> y del <strong>65</strong>; "
   "(b) insertá el <strong>65</strong> y el <strong>5</strong> y decí dónde quedan; (c) ¿cuántas comparaciones cuesta como máximo una búsqueda en el árbol resultante?</p>"
   + fig(D.svg_arbol(RAIZ, titulo="ABB de práctica")),
   "<p>(a) 45: 50 → 30 → 40 → 45 (lo encuentra). 65: 50 → 70 → 60 → <em>hueco a la derecha de 60</em> (no está).</p>"
   "<p>(b) El 65 queda como hijo derecho del 60; el 5 como hijo izquierdo del 10.</p>"
   + fig(D.svg_arbol(t_ins, titulo="Después de insertar 65 y 5", resaltar=(65, 5)))
   + f"<p>(c) Como máximo altura + 1 = {E.altura(t_ins) + 1} comparaciones (altura {E.altura(t_ins)}).</p>")

t_suc = E.abb_eliminar(E.abb_construir(BASE), 30, "sucesor")
t_pre = E.abb_eliminar(E.abb_construir(BASE), 30, "predecesor")
t_raiz = E.abb_eliminar(E.abb_construir(BASE), 50, "sucesor")
ej(3, 2, "ABB: eliminación",
   "<p>En el ABB de práctica eliminá: (a) el <strong>30</strong> (tiene dos hijos) usando el <em>sucesor inorden</em>; (b) el mismo 30 usando el <em>predecesor inorden</em>; "
   "(c) la raíz <strong>50</strong> con el sucesor. En cada caso escribí el preorden resultante.</p>"
   + fig(D.svg_arbol(RAIZ, titulo="ABB de práctica")),
   f"<p>(a) El sucesor de 30 es el menor del subárbol derecho: <strong>40</strong>. Toma el lugar del 30, y como 40 tenía un hijo derecho (45), este sube a ocupar el lugar que dejó. Preorden: <strong>{j(E.preorden(t_suc))}</strong>.</p>"
   + fig(D.svg_arbol(t_suc, titulo="(a) sucesor"))
   + f"<p>(b) El predecesor es el mayor del subárbol izquierdo: <strong>25</strong>. Preorden: <strong>{j(E.preorden(t_pre))}</strong>.</p>"
   + fig(D.svg_arbol(t_pre, titulo="(b) predecesor"))
   + f"<p>(c) El sucesor de 50 es <strong>60</strong> (menor del subárbol derecho). Preorden: <strong>{j(E.preorden(t_raiz))}</strong>.</p>"
   + fig(D.svg_arbol(t_raiz, titulo="(c) raíz eliminada")))

vals_avl = [40, 20, 10, 25, 30, 22, 50]
log_avl = []
r_avl = E.avl_construir(vals_avl, log_avl)
nombres = {"LL": "simple a la derecha (LL)", "RR": "simple a la izquierda (RR)", "LR": "doble izquierda-derecha (LR)", "RL": "doble derecha-izquierda (RL)"}
ej(3, 2, "AVL: inserciones y rotaciones",
   f"<p>Insertá en un AVL vacío, en este orden: <code>{j(vals_avl)}</code>. Indicá qué rotaciones se necesitan, en qué nodo, y dibujá el árbol final.</p>",
   "<p>Rotaciones que se producen, en orden:</p>"
   + (ol([f"nodo <strong>{n}</strong>: rotación {nombres[c]}" for c, n in log_avl]) if log_avl else "<p>Ninguna.</p>")
   + fig(D.svg_arbol(r_avl, titulo="AVL final", etiqueta_extra=lambda n: f"fb={E.factor(n)}"))
   + f"<p>Altura final: {E.altura(r_avl)} (el ABB sin balancear daría {E.altura(E.abb_construir(vals_avl))}). Preorden: {j(E.preorden(r_avl))}.</p>")

vh = [15, 10, 20, 8, 12, 30, 5]
h = []
pasos_h = []
for x in vh:
    h = E.heap_insertar(h, x, True)
    pasos_h.append([x, j(h)])
h2, _ = None, None
ext = E.heap_extraer(list(h), True)
ej(3, 2, "Heaps: inserción y extracción",
   f"<p>Insertá uno por uno en un <strong>heap de mínimo</strong> vacío: <code>{j(vh)}</code>, mostrando el arreglo después de cada inserción. "
   "Luego extraé el mínimo y mostrá el arreglo resultante.</p>",
   tabla(["Se inserta", "Arreglo del heap"], pasos_h)
   + f"<p>Extracción: sale <strong>{ext[0]}</strong>; el último elemento pasa a la raíz y baja. Queda: <strong>{j(ext[1])}</strong>.</p>"
   + "<p>Recordá: hijos de i → 2i+1 y 2i+2; padre → (i−1)//2.</p>")

pal = ["casa", "caso", "cama", "mesa", "mes"]
tr = E.trie_construir(pal)
ej(3, 2, "Tries",
   f"<p>Construí un trie con las palabras <code>{j(pal)}</code>. (a) ¿Cuántos nodos tiene (sin contar la raíz)? (b) ¿Qué palabras devuelve el prefijo <code>ca</code>? "
   "(c) ¿Cuántos nodos tendría si las guardáramos todas como cadenas separadas (una letra por nodo)?</p>",
   f"<p>(a) Los prefijos distintos son {j(sorted({p[:i] for p in pal for i in range(1, len(p) + 1)}))}: <strong>{E.trie_nodos(tr)}</strong> nodos.</p>"
   f"<p>(b) <strong>{j(E.trie_prefijo(pal, 'ca'))}</strong>.</p>"
   f"<p>(c) Sin compartir prefijos: {sum(len(p) for p in pal)} letras = {sum(len(p) for p in pal)} nodos. El trie ahorra {sum(len(p) for p in pal) - E.trie_nodos(tr)} al compartir prefijos.</p>")

vf = [9, 4, 7, 1, 8, 2, 6, 3, 5]
fl = E.heap_construir(list(vf), False)
ins = []
for x in vf:
    ins = E.heap_insertar(ins, x, False)
ej(3, 3, "Heaps: Floyd contra inserciones",
   f"<p>Con el arreglo <code>{j(vf)}</code> construí un <strong>heap de máximo</strong> de dos formas: (a) insertando uno por uno; (b) con el método de Floyd (bajar cada nodo interno de abajo hacia arriba). "
   "¿Dan el mismo arreglo? ¿Cuál es más barato y por qué?</p>",
   f"<p>(a) Por inserciones: <strong>{j(ins)}</strong>.</p><p>(b) Floyd: <strong>{j(fl)}</strong>.</p>"
   f"<p>{'Coinciden' if ins == fl else 'Son distintos'} en este caso{'' if ins == fl else ' (ambos son heaps válidos: la forma no es única)'}. "
   "Floyd cuesta <strong>O(n)</strong>: la mitad de los nodos son hojas y no se tocan, y los que sí bajan lo hacen poco. "
   "Las n inserciones cuestan <strong>O(n log n)</strong> en el peor caso.</p>"
   + f"<p>Comprobación: ambos son heaps válidos → {E.es_heap(ins, False)} y {E.es_heap(fl, False)}.</p>")

vrn = [10, 20, 30, 15, 25, 5, 1]
trn = E.rn_construir(vrn)
ej(3, 3, "Rojo-negro: inserciones",
   f"<p>Insertá en un árbol rojo-negro: <code>{j(vrn)}</code>. Indicá qué operaciones (recoloreo / rotaciones) se necesitan y dibujá el árbol final con sus colores. Verificá las propiedades.</p>",
   "<p>Operaciones registradas:</p>" + ol([f"{c} (nodo {n})" for c, n in trn.casos])
   + fig(D.svg_arbol(trn.raiz, titulo="Árbol rojo-negro final", colores=True))
   + f"<p>Raíz: <strong>{trn.raiz.v}</strong> (negra). Altura negra: <strong>{E.rn_valido(trn.raiz)}</strong>. "
     "Propiedades: raíz negra, sin dos rojos seguidos, igual cantidad de negros en cada camino a una hoja.</p>")


def altura_max_b(t, n):
    h = 0
    while 2 * t ** (h + 1) - 1 <= n:
        h += 1
    return h


ej(3, 3, "Árboles B: altura",
   "<p>Un árbol B de grado mínimo <code>t = 3</code> guarda 1000 claves. (a) ¿Cuántas claves tiene como máximo cada nodo? (b) ¿Cuál es la altura máxima posible (raíz = 0)? "
   "(c) ¿Por qué se usan árboles B en bases de datos y discos?</p>",
   f"<p>(a) 2t − 1 = <strong>{2 * 3 - 1}</strong> claves por nodo (y entre t = 3 y 2t = 6 hijos).</p>"
   f"<p>(b) Con altura h hay como mínimo 2·t^h − 1 claves. Para h = {altura_max_b(3, 1000)}: {2 * 3 ** altura_max_b(3, 1000) - 1} ≤ 1000, "
   f"y para h = {altura_max_b(3, 1000) + 1}: {2 * 3 ** (altura_max_b(3, 1000) + 1) - 1} &gt; 1000. Altura máxima: <strong>{altura_max_b(3, 1000)}</strong>.</p>"
   "<p>(c) Cada nodo ocupa una página de disco y tiene muchísimas claves, entonces el árbol es muy bajo: se necesitan pocos accesos al disco (lentos) para encontrar una clave.</p>")

# ===================================================================== BLOQUE 4
ej(4, 1, "Hash: función y colisiones",
   "<p>Con <code>h(k) = k mod 7</code>: (a) ¿en qué posición cae cada clave de <code>15, 22, 8, 29, 11</code>? (b) ¿Hay colisiones? ¿Entre qué claves?</p>",
   tabla(["Clave", "k mod 7"], [[k, k % 7] for k in (15, 22, 8, 29, 11)])
   + "<p>Hay colisiones: las claves <strong>15, 22, 8 y 29</strong> dan resto 1, o sea que las cuatro compiten por la posición 1. La 11 cae sola en la posición 4.</p>")

ej(4, 1, "Hash: conceptos",
   "<p>Respondé: (a) ¿Qué es el factor de carga? (b) ¿Por qué buscar en una tabla hash es O(1) en promedio? (c) ¿Qué diferencia hay entre un <code>set</code> y un <code>dict</code> de Python?</p>",
   lista(["<strong>(a)</strong> α = n/m: claves guardadas sobre posiciones de la tabla. Mide qué tan llena está.",
          "<strong>(b)</strong> Se calcula la posición con la función hash y se va directo; si la carga es baja hay pocas colisiones y se examinan pocos elementos.",
          "<strong>(c)</strong> Ambos usan tablas hash. El <code>set</code> guarda solo claves (pertenencia); el <code>dict</code> asocia cada clave con un valor."]))

kh = [12, 25, 18, 31, 44, 7]
tc = E.hash_encadenado(5, kh)
ej(4, 2, "Hash: encadenamiento",
   f"<p>Tabla con encadenamiento, m = 5, <code>h(k) = k mod 5</code>. Insertá en orden <code>{j(kh)}</code>. Dibujá la tabla, calculá α y la longitud del cubo más largo.</p>",
   tabla(["Cubo", "Contenido"], [[i, j(c, " → ") or "vacío"] for i, c in enumerate(tc)])
   + f"<p>α = {len(kh)}/5 = <strong>{str(len(kh) / 5).replace('.', ',')}</strong> (mayor que 1: posible solo con encadenamiento). Cubo más largo: <strong>{max(len(c) for c in tc)}</strong> claves.</p>")

kl = [15, 22, 8, 29, 11]
tl, pl = E.hash_abierto(7, kl, "lineal")
ej(4, 2, "Hash: sondeo lineal",
   f"<p>Tabla de tamaño 7 con sondeo lineal, <code>pos = (k mod 7 + i) mod 7</code>. Insertá en orden <code>{j(kl)}</code>. Escribí la tabla final y cuántos intentos necesitó cada clave.</p>",
   tabla(["Clave", "k mod 7", "Intentos"], [[k, k % 7, p] for k, p in zip(kl, pl)])
   + tabla(["pos"] + list(range(7)), [["valor"] + [("—" if v is None else v) for v in tl]])
   + f"<p>Total de intentos: <strong>{sum(pl)}</strong>. Fijate cómo las claves que colisionan forman un bloque contiguo (agrupamiento primario).</p>")

kq = [15, 22, 8, 29, 11]
tq, pq = E.hash_abierto(7, kq, "cuadratico")
td, pd = E.hash_abierto(11, [12, 23, 34, 45, 56], "doble")
ej(4, 3, "Hash: lineal, cuadrático y doble",
   f"<p>Insertá <code>{j(kq)}</code> en una tabla de tamaño 7 con sondeo <strong>cuadrático</strong> (<code>(h + i²) mod 7</code>) y comparalo con el lineal del ejercicio anterior. "
   "Después insertá <code>12, 23, 34, 45, 56</code> en una tabla de tamaño 11 con <strong>doble hashing</strong> (<code>h2(k) = 1 + k mod 10</code>).</p>",
   "<p><strong>Cuadrático (m = 7):</strong></p>"
   + tabla(["Clave", "Intentos"], [[k, p] for k, p in zip(kq, pq)])
   + tabla(["pos"] + list(range(7)), [["valor"] + [("—" if v is None else v) for v in tq]])
   + f"<p>Total intentos: {sum(pq)} (el lineal necesitó {sum(E.hash_abierto(7, kq, 'lineal')[1])}).</p>"
   "<p><strong>Doble hashing (m = 11):</strong></p>"
   + tabla(["Clave", "h1", "h2", "Intentos"], [[k, k % 11, 1 + k % 10, p] for k, p in zip([12, 23, 34, 45, 56], pd)])
   + tabla(["pos"] + list(range(11)), [["valor"] + [("—" if v is None else v) for v in td]])
   + "<p>El doble hash usa un salto distinto para cada clave: reduce los agrupamientos.</p>")

ej(4, 3, "Hash: eliminación y redimensionado",
   "<p>(a) En una tabla con direccionamiento abierto, ¿por qué no alcanza con vaciar la posición al eliminar una clave? ¿Cómo se soluciona? "
   "(b) ¿Cuándo conviene redimensionar (rehash) la tabla y por qué hay que recalcular todas las posiciones?</p>",
   "<p><strong>(a)</strong> Si se deja la posición vacía, una búsqueda de otra clave que había colisionado y pasó por esa posición se detendría ahí y diría «no está». "
   "Se resuelve marcando la posición como <em>borrada</em> (lápida): las búsquedas siguen de largo y las inserciones pueden reutilizarla.</p>"
   "<p><strong>(b)</strong> Cuando el factor de carga supera un umbral (≈ 0,7 en abierto), las colisiones se disparan. Al cambiar m cambia <code>k mod m</code>, "
   "por eso hay que recalcular la posición de cada clave en la tabla nueva. Se duplica el tamaño: costo O(n) ocasional, O(1) amortizado por inserción.</p>")

ej(4, 3, "Hash: elegir la estructura",
   "<p>Para cada problema elegí la estructura más adecuada (arreglo, lista, ABB/AVL, heap o tabla hash) y justificá: "
   "(a) contar la frecuencia de cada palabra de un texto; (b) obtener siempre el pedido más urgente; (c) listar socios ordenados por apellido con altas y bajas frecuentes; (d) saber si un DNI ya está registrado.</p>",
   lista(["<strong>(a) Tabla hash (dict)</strong>: acceso y actualización O(1) promedio por palabra.",
          "<strong>(b) Heap</strong>: el máximo/mínimo está en la raíz; extraer cuesta O(log n).",
          "<strong>(c) ABB balanceado (AVL / rojo-negro)</strong>: mantiene el orden con inserciones y bajas en O(log n); el inorden da la lista ordenada. La hash no conserva orden.",
          "<strong>(d) Tabla hash (set)</strong>: pregunta de pertenencia en O(1) promedio."]))

# ===================================================================== BLOQUE 5
NODOS = ["A", "B", "C", "D", "E", "F", "G"]
RECORRIDO = [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), ("C", "F"), ("E", "F"), ("F", "G")]
g_r = E.lista_ady(RECORRIDO)
pos_g = {"A": (160, 40), "B": (80, 120), "C": (240, 120), "D": (30, 210), "E": (130, 210), "F": (240, 210), "G": (240, 290)}
ej(5, 1, "Grafos: definiciones",
   "<p>Para el grafo de la figura indicá: (a) cantidad de vértices y de aristas; (b) el grado de cada vértice; (c) si tiene ciclos y cuál; (d) si es conexo.</p>"
   + fig(D.svg_grafo(NODOS, RECORRIDO, posiciones=pos_g, titulo="Grafo no dirigido")),
   f"<p>(a) {len(NODOS)} vértices, {len(RECORRIDO)} aristas.</p>"
   + tabla(["Vértice"] + NODOS, [["Grado"] + [len(g_r[u]) for u in NODOS]])
   + f"<p>(b) La suma de los grados es {sum(len(g_r[u]) for u in NODOS)} = 2 · {len(RECORRIDO)} (cada arista cuenta dos veces).</p>"
   "<p>(c) Sí: <strong>A–B–E–F–C–A</strong> es un ciclo. (d) Sí es conexo: hay camino entre cualquier par.</p>")

ej(5, 1, "Grafos: representación",
   "<p>Escribí la <strong>lista de adyacencia</strong> y la <strong>matriz de adyacencia</strong> del grafo del ejercicio anterior. ¿Cuál ocupa menos memoria aquí?</p>",
   "<p>Lista de adyacencia:</p>" + cod("\n".join(f"{u}: {j([v for v, _ in g_r[u]])}" for u in NODOS))
   + "<p>Matriz de adyacencia:</p>"
   + tabla([""] + NODOS, [[u] + [1 if any(v == w for v, _ in g_r[u]) else 0 for w in NODOS] for u in NODOS])
   + f"<p>Lista: {len(NODOS)} + 2·{len(RECORRIDO)} = {len(NODOS) + 2 * len(RECORRIDO)} elementos → O(V+E). Matriz: {len(NODOS) ** 2} celdas → O(V²). "
     "En grafos ralos (pocas aristas) la lista es mucho mejor.</p>")

def _dist_bfs(g, s):
    from collections import deque
    d, c = {s: 0}, deque([s])
    while c:
        u = c.popleft()
        for v, _ in g[u]:
            if v not in d:
                d[v] = d[u] + 1
                c.append(v)
    return d


_dd = _dist_bfs(g_r, "A")
ej(5, 2, "Grafos: BFS y DFS",
   "<p>Recorré el grafo anterior desde <strong>A</strong> con BFS y con DFS, visitando los vecinos en orden alfabético. Escribí el orden de visita y, para BFS, la distancia (en aristas) a cada vértice.</p>"
   + fig(D.svg_grafo(NODOS, RECORRIDO, posiciones=pos_g, titulo="Grafo no dirigido")),
   f"<p>BFS (cola): <strong>{j(E.bfs(g_r, 'A'))}</strong>. Distancias desde A: {j([f'{u}={_dd[u]}' for u in NODOS])}.</p>"
   f"<p>DFS (pila / recursión): <strong>{j(E.dfs(g_r, 'A'))}</strong>.</p>"
   "<p>BFS explora por niveles (todos los vecinos antes de bajar); DFS se mete lo más profundo posible antes de retroceder.</p>")

RED = [("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5), ("C", "D", 8), ("C", "E", 10), ("D", "E", 2), ("D", "F", 6), ("E", "F", 3)]
NR = ["A", "B", "C", "D", "E", "F"]
g_red = E.lista_ady(RED)
dist = E.dijkstra(g_red, "A")
pos_r = {"A": (30, 130), "B": (130, 40), "C": (130, 220), "D": (250, 40), "E": (250, 220), "F": (350, 130)}
def _camino(s, t, g, dist):
    camino, u = [t], t
    while u != s:
        for v, w in g[u]:
            if dist[v] + w == dist[u]:
                u = v
                camino.append(v)
                break
    return " → ".join(reversed(camino))


ej(5, 2, "Dijkstra: camino mínimo",
   "<p>Con Dijkstra calculá la distancia mínima desde <strong>A</strong> a todos los vértices y el camino hasta F.</p>"
   + fig(D.svg_grafo(NR, RED, posiciones=pos_r, titulo="Red con pesos")),
   tabla(["Vértice"] + NR, [["Distancia desde A"] + [dist[u] for u in NR]])
   + f"<p>Camino mínimo a F: <strong>{_camino('A', 'F', g_red, dist)}</strong> con costo <strong>{dist['F']}</strong>. "
     "En cada paso se cierra el vértice abierto con menor distancia y se relajan sus vecinos.</p>")

tk, ek = E.kruskal(NR, RED)
tp, ep = E.prim(g_red, "A")
ej(5, 3, "Árbol de expansión mínima",
   "<p>En la red anterior calculá un árbol de expansión mínima con <strong>Kruskal</strong> (ordenando aristas) y con <strong>Prim</strong> desde A. ¿Coinciden en el peso total? ¿Cuántas aristas tiene?</p>",
   "<p>Kruskal (aristas ordenadas por peso; se descartan las que forman ciclo):</p>"
   + tabla(["Arista", "Peso"], [[f"{u}–{v}", w] for u, v, w in ek])
   + f"<p>Peso total: <strong>{tk}</strong>. Prim desde A agrega: {j([f'{u}–{v}({w})' for u, v, w in ep])}; total <strong>{tp}</strong>.</p>"
   + f"<p>{'Coinciden' if tk == tp else 'Difieren'}. Un árbol de expansión de V = {len(NR)} vértices tiene V − 1 = <strong>{len(NR) - 1}</strong> aristas.</p>"
   + fig(D.svg_grafo(NR, RED, posiciones=pos_r, resaltar=[(u, v) for u, v, _ in ek], titulo="Árbol de expansión mínima (resaltado)")))

PLAN = ["Mat1", "Prog", "Mat2", "Estr", "Algo", "BD"]
AR_PLAN = [("Mat1", "Mat2"), ("Prog", "Estr"), ("Mat2", "Algo"), ("Estr", "Algo"), ("Estr", "BD")]
ord_t = E.topologico(AR_PLAN, sorted(PLAN))
pos_p = {"Mat1": (40, 60), "Prog": (40, 180), "Mat2": (180, 60), "Estr": (180, 180), "Algo": (330, 100), "BD": (330, 220)}
ej(5, 3, "Orden topológico",
   "<p>Plan de estudios con correlatividades (A → B significa «A es requisito de B»). Obtené un orden válido para cursar todo con el algoritmo de Kahn (ante empate, orden alfabético). "
   "¿Qué pasaría si se agregara el requisito <code>Algo → Prog</code>?</p>"
   + fig(D.svg_grafo(PLAN, AR_PLAN, dirigido=True, posiciones=pos_p, titulo="Correlatividades")),
   f"<p>Orden válido: <strong>{j(ord_t, ' → ')}</strong>. Se elige siempre una materia sin requisitos pendientes.</p>"
   f"<p>Con <code>Algo → Prog</code> se forma el ciclo Prog → Estr → Algo → Prog: ningún vértice del ciclo puede ir primero y el algoritmo no logra ordenar todo "
   f"(no existe un orden válido: quedan vértices sin ordenar). Un orden topológico existe solo en grafos dirigidos <em>acíclicos</em>.</p>")

ej(5, 3, "Elegir el algoritmo de grafos",
   "<p>¿Qué algoritmo usarías en cada caso? (a) Menor cantidad de transbordos en una red de subte. (b) Ruta más corta por distancia en kilómetros. "
   "(c) Cablear varias oficinas con el menor costo total. (d) Decidir el orden de compilación de módulos que dependen unos de otros. (e) Distancias con pesos que pueden ser negativos.</p>",
   lista(["<strong>(a) BFS</strong>: menor cantidad de aristas en un grafo sin pesos.",
          "<strong>(b) Dijkstra</strong>: pesos no negativos.",
          "<strong>(c) Kruskal o Prim</strong>: árbol de expansión mínima.",
          "<strong>(d) Orden topológico</strong> (y detectar ciclos de dependencia).",
          "<strong>(e) Bellman-Ford</strong>: admite pesos negativos y detecta ciclos negativos."]))

# ===================================================================== BLOQUE 6
ej(6, 1, "Búsqueda: lineal y binaria",
   "<p>(a) ¿Qué condición exige la búsqueda binaria? (b) ¿Cuántas comparaciones, como máximo, necesita cada una en un arreglo de 1000 elementos? "
   "(c) ¿Y con 1.000.000?</p>",
   f"<p>(a) El arreglo debe estar <strong>ordenado</strong>.</p>"
   f"<p>(b) Lineal: hasta <strong>1000</strong>. Binaria: <strong>{math.ceil(math.log2(1001))}</strong> (cada paso descarta la mitad).</p>"
   f"<p>(c) Lineal: hasta 1.000.000; binaria: apenas <strong>{math.ceil(math.log2(1_000_001))}</strong>.</p>")

ar_b = [64, 25, 12, 22, 11]
ej(6, 1, "Ordenamiento: burbuja",
   f"<p>Aplicá el ordenamiento burbuja a <code>{j(ar_b)}</code>. Escribí el arreglo después de cada pasada.</p>",
   tabla(["Pasada", "Arreglo"], [[k, j(E.burbuja_pasadas(ar_b, k))] for k in range(1, len(ar_b))])
   + "<p>En cada pasada el mayor de los elementos restantes «sube» hasta su lugar final. Complejidad O(n²).</p>")

ar_s = [29, 10, 14, 37, 13, 5]
ej(6, 2, "Ordenamiento: selección e inserción",
   f"<p>Ordená <code>{j(ar_s)}</code> con (a) selección y (b) inserción, escribiendo el arreglo tras cada pasada. "
   "¿Cuántas inversiones tiene el arreglo y cuántas comparaciones hace la inserción?</p>",
   "<p>(a) Selección (mínimo del resto al frente):</p>"
   + tabla(["Pasada", "Arreglo"], [[k, j(E.seleccion_pasadas(ar_s, k))] for k in range(1, len(ar_s))])
   + "<p>(b) Inserción (se inserta cada elemento en la parte ordenada):</p>"
   + tabla(["Elementos ordenados", "Arreglo"], [[k + 1, j(E.insercion_pasadas(ar_s, k))] for k in range(1, len(ar_s))])
   + f"<p>Inversiones: <strong>{E.inversiones(ar_s)}</strong>. Comparaciones de la inserción: <strong>{E.comparaciones_insercion(ar_s)}</strong>. "
     "La inserción hace tantos desplazamientos como inversiones: es muy rápida en arreglos casi ordenados.</p>")

ar_bs = [3, 8, 12, 15, 21, 27, 33, 40, 52, 61, 70]
ex1, p1 = E.busqueda_binaria(ar_bs, 52)
ex2, p2 = E.busqueda_binaria(ar_bs, 25)
ej(6, 2, "Búsqueda binaria: traza",
   f"<p>En el arreglo ordenado <code>{j(ar_bs)}</code> (posiciones desde 0) buscá el <strong>52</strong> y el <strong>25</strong> con búsqueda binaria "
   "(<code>mid = (lo + hi) // 2</code>). Escribí las posiciones que se examinan en cada caso.</p>",
   f"<p>52: posiciones <strong>{j(p1)}</strong> → lo encuentra en la posición {ex1} ({len(p1)} comparaciones).</p>"
   f"<p>25: posiciones <strong>{j(p2)}</strong> → no está (resultado {ex2}; {len(p2)} comparaciones).</p>")

ar_q = [34, 12, 45, 7, 29, 18, 23]
arq, pq_ = E.particion_lomuto(ar_q)
ej(6, 3, "Quicksort: partición",
   f"<p>Aplicá la partición de Lomuto (pivote = último elemento) a <code>{j(ar_q)}</code>. Indicá la posición final del pivote y explicá qué pasa en el peor caso de quicksort.</p>",
   f"<p>Pivote = {ar_q[-1]}. Resultado: <strong>{j(arq)}</strong>; el pivote queda en la posición <strong>{pq_}</strong>: a su izquierda están los menores o iguales y a su derecha los mayores. "
   "Luego se ordenan recursivamente ambos lados.</p>"
   "<p><strong>Peor caso (O(n²)):</strong> el pivote siempre es el mínimo o el máximo (p. ej. arreglo ya ordenado con pivote al extremo): las particiones son de 0 y n−1 elementos y la recursión tiene profundidad n. "
   "Se evita eligiendo el pivote al azar o con la mediana de tres.</p>")

ar_m = [38, 27, 43, 3, 9, 82, 10]
sm, cm = E.merge_sort_trazas(ar_m)
ej(6, 3, "Merge sort",
   f"<p>Ordená <code>{j(ar_m)}</code> con merge sort. Contá las comparaciones y explicá por qué es O(n log n) pero necesita memoria extra.</p>",
   f"<p>Resultado: <strong>{j(sm)}</strong> con <strong>{cm}</strong> comparaciones al mezclar.</p>"
   "<p>Se divide por la mitad hasta llegar a subarreglos de 1 elemento (log₂ n niveles) y en cada nivel la mezcla cuesta O(n): total O(n log n), "
   "<em>en todos los casos</em>. Necesita un arreglo auxiliar de tamaño n para mezclar: O(n) de memoria extra. Es <strong>estable</strong>.</p>")

ar_h = [4, 10, 3, 5, 1]
ej(6, 3, "Comparar algoritmos de ordenamiento",
   "<p>Completá la tabla y elegí el algoritmo para: (a) 20 elementos casi ordenados; (b) 10 millones de registros con memoria justa; (c) ordenar por dos criterios sucesivos (apellido y luego ciudad) sin perder el orden previo.</p>",
   tabla(["Algoritmo", "Mejor", "Promedio", "Peor", "Memoria extra", "Estable"],
         [["Burbuja", "O(n)*", "O(n²)", "O(n²)", "O(1)", "Sí"],
          ["Selección", "O(n²)", "O(n²)", "O(n²)", "O(1)", "No"],
          ["Inserción", "O(n)", "O(n²)", "O(n²)", "O(1)", "Sí"],
          ["Merge sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "Sí"],
          ["Quicksort", "O(n log n)", "O(n log n)", "O(n²)", "O(log n)", "No"],
          ["Heap sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(1)", "No"]])
   + "<p>*Con la versión que corta si no hubo intercambios.</p>"
   + lista(["<strong>(a) Inserción</strong>: casi O(n) si está casi ordenado.",
            "<strong>(b) Heap sort o quicksort</strong>: O(n log n) con poca memoria extra (merge sort necesitaría O(n)).",
            "<strong>(c) Un ordenamiento estable</strong> (merge sort o inserción): conserva el orden previo de los iguales."]))


def construir():
    out = []
    for i, e in enumerate(sorted(_EJ, key=lambda x: (x["nivel"], x["bloque"])), 1):
        d = dict(e)
        d["num"] = i
        out.append(d)
    return out
