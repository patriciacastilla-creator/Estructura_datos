"""
Banco de preguntas FIJAS de la práctica dinámica (conceptuales).
Las preguntas con datos al azar están en docs/assets/quiz.js (plantillas).

Formatos:
  O(...)  opción múltiple: el alumno elige una; la primera opción de la lista es SIEMPRE la correcta
          (el navegador las baraja).
  T(...)  respuesta escrita corta; `acepta` lista las variantes válidas (se normaliza: minúsculas,
          sin tildes ni espacios).
"""

BLOQUES = [
    (1, "Fundamentos: memoria, TDA, complejidad y recursión"),
    (2, "Estructuras lineales: arreglos, listas, pilas y colas"),
    (3, "Árboles: binarios, ABB, AVL, rojo-negro, heaps, B y tries"),
    (4, "Tablas hash, conjuntos y diccionarios"),
    (5, "Grafos"),
    (6, "Búsqueda y ordenamiento"),
]

_BANCO = []


def _add(bloque, nivel, tema, texto, formato, expl, **kw):
    n = len([q for q in _BANCO if q["bloque"] == bloque]) + 1
    q = dict(id=f"b{bloque}-{n:02d}", bloque=bloque, nivel=nivel, tema=tema, texto=texto,
             formato=formato, explicacion=expl)
    q.update(kw)
    _BANCO.append(q)


def O(bloque, nivel, tema, texto, correcta, incorrectas, expl):
    _add(bloque, nivel, tema, texto, "opcion", expl, opciones=[correcta] + list(incorrectas))


def T(bloque, nivel, tema, texto, resp, acepta, expl, ayuda="Escribí tu respuesta"):
    _add(bloque, nivel, tema, texto, "texto", expl, respuesta=resp, acepta=list(acepta), ayuda=ayuda)


# ============================================================== BLOQUE 1
O(1, 1, "Estructuras lineales y no lineales", "¿Cuál de estas estructuras es <strong>no lineal</strong>?",
  "Árbol", ["Pila", "Cola", "Lista enlazada"],
  "En las estructuras lineales cada elemento tiene como mucho un siguiente. En un árbol un nodo puede tener varios hijos.")
O(1, 1, "TDA", "Un Tipo de Dato Abstracto (TDA) define…",
  "qué operaciones ofrece y cómo se comportan, sin decir cómo se implementan",
  ["cómo se guardan los bytes en la memoria", "el lenguaje de programación obligatorio", "solo el nombre de la variable"],
  "El TDA es el contrato (operaciones y comportamiento). La implementación puede cambiar sin que cambie quien lo usa.")
O(1, 1, "Acceso por índice", "¿Qué orden de complejidad tiene acceder al elemento de la posición <code>i</code> de un arreglo?",
  "O(1)", ["O(n)", "O(log n)", "O(n²)"],
  "La dirección se calcula como base + i · tamaño: una cuenta, sin recorrer nada. Es tiempo constante.")
T(1, 1, "Complejidad", "Un algoritmo recorre una vez una lista de n elementos. ¿Qué orden de complejidad tiene?",
  "O(n)", ["o(n)", "n", "lineal"], "Un recorrido hace una cantidad de pasos proporcional a n: complejidad lineal.", "Ej.: O(n²)")
O(1, 2, "Costo de insertar", "Insertar un elemento <strong>al inicio</strong> de un arreglo de n elementos (corriendo los demás) cuesta…",
  "O(n)", ["O(1)", "O(log n)", "O(n²)"],
  "Hay que desplazar un lugar a los n elementos existentes para hacer espacio.")
T(1, 2, "Complejidad", "Dos bucles anidados, cada uno de 1 a n, hacen una operación en el interior. ¿Cuál es el orden de complejidad?",
  "O(n²)", ["n^2", "n2", "cuadratico", "cuadratica", "n*n"], "El interior se ejecuta n · n = n² veces.", "Ej.: O(n)")
T(1, 2, "Complejidad", "La búsqueda binaria sobre n elementos ordenados tiene complejidad…",
  "O(log n)", ["log n", "logn", "log(n)", "logaritmico", "logaritmica"],
  "Cada comparación descarta la mitad de los candidatos: se necesitan unos log₂ n pasos.", "Ej.: O(n)")
O(1, 2, "Recursión", "Toda función recursiva correcta necesita…",
  "un caso base y llamadas que se acerquen al caso base",
  ["solo un bucle dentro", "una variable global", "que la entrada sea siempre un número par"],
  "Sin caso base la recursión no termina; si las llamadas no se acercan al caso base, tampoco.")
O(1, 3, "Recursión", "¿Qué ocurre si una función recursiva no tiene caso base?",
  "Se agota la pila de llamadas (desbordamiento de pila)", ["Devuelve 0", "Termina en tiempo constante", "El compilador la convierte en un bucle"],
  "Cada llamada apila un marco en la memoria; sin caso base se apilan indefinidamente hasta el error.")
T(1, 3, "Complejidad", "El Fibonacci recursivo ingenuo (<code>fib(n) = fib(n-1) + fib(n-2)</code>) tiene complejidad aproximada…",
  "O(2ⁿ)", ["2^n", "exponencial", "o(2^n)"], "El número de llamadas casi se duplica al aumentar n en 1: crecimiento exponencial.", "Ej.: O(n)")
O(1, 3, "Costo amortizado", "En un arreglo dinámico que duplica su capacidad al llenarse, el costo <strong>amortizado</strong> de agregar al final es…",
  "O(1)", ["O(n)", "O(log n)", "O(n²)"],
  "Las copias costosas son raras: n inserciones copian en total menos de 2n elementos, o sea O(1) por inserción en promedio.")

# ============================================================== BLOQUE 2
O(2, 1, "Pilas", "¿Qué política de acceso tiene una <strong>pila</strong>?",
  "LIFO: el último en entrar es el primero en salir", ["FIFO: el primero en entrar es el primero en salir", "Se accede por prioridad", "Se accede por índice"],
  "En una pila solo se opera sobre el tope: lo último apilado es lo primero que se desapila.")
O(2, 1, "Colas", "¿Qué política de acceso tiene una <strong>cola</strong>?",
  "FIFO: el primero en entrar es el primero en salir", ["LIFO: el último en entrar es el primero en salir", "Se accede por prioridad", "Se accede por clave"],
  "Se agrega por el final y se quita por el frente, como una fila de personas.")
T(2, 1, "Pilas", "¿Cómo se llama la operación que agrega un elemento al tope de una pila? (en inglés)",
  "push", ["push", "apilar"], "<code>push</code> apila; <code>pop</code> desapila.", "Una palabra")
T(2, 1, "Colas", "¿Cómo se llama la operación que quita el elemento del frente de una cola? (en inglés)",
  "dequeue", ["dequeue", "desencolar", "poll", "defilar"], "<code>enqueue</code> agrega al final; <code>dequeue</code> quita del frente.", "Una palabra")
O(2, 2, "Aplicaciones", "Para implementar la función «deshacer» (undo) de un editor conviene usar…",
  "una pila", ["una cola", "un árbol binario", "una tabla hash"], "Lo último que hiciste es lo primero que querés deshacer: LIFO.")
O(2, 2, "Listas enlazadas", "Insertar al <strong>inicio</strong> de una lista simplemente enlazada (con puntero a la cabeza) cuesta…",
  "O(1)", ["O(n)", "O(log n)", "O(n²)"], "Se crea un nodo, se enlaza con la cabeza actual y se actualiza la cabeza: pasos fijos.")
O(2, 2, "Listas enlazadas", "Eliminar el <strong>último</strong> nodo de una lista simplemente enlazada sin puntero a la cola cuesta…",
  "O(n)", ["O(1)", "O(log n)", "O(n²)"], "Hay que recorrer hasta el anteúltimo nodo para cambiar su enlace.")
O(2, 2, "Listas dobles", "¿Qué ventaja principal tiene una lista <strong>doblemente</strong> enlazada?",
  "Se puede recorrer en ambos sentidos y eliminar un nodo conocido en O(1)",
  ["Usa menos memoria que la simple", "Permite acceso por índice en O(1)", "Mantiene los elementos ordenados"],
  "Cada nodo conoce a su anterior; por eso no hace falta buscarlo. A cambio gasta un puntero extra por nodo.")
T(2, 3, "Cola circular", "En una cola circular de capacidad <code>m</code>, ¿qué fórmula da el índice siguiente a <code>i</code>?",
  "(i+1) mod m", ["(i+1)%m", "(i+1)modm", "(i+1) mod m", "i+1%m"],
  "Al llegar al final del arreglo se vuelve a 0: el resto de dividir por m logra el «dar la vuelta».", "Ej.: (i+2) mod m")
O(2, 3, "Aplicaciones", "Para evaluar una expresión en notación <strong>posfija</strong> se usa…",
  "una pila de operandos", ["una cola de operadores", "un árbol AVL", "una tabla hash"],
  "Cada número se apila; cada operador desapila dos operandos y apila el resultado.")
O(2, 3, "Costo amortizado", "En una pila implementada con arreglo dinámico, <code>push</code> es…",
  "O(1) amortizado", ["O(n) siempre", "O(log n)", "O(n²)"], "A veces hay que redimensionar (costoso), pero en promedio cada push cuesta O(1).")

# ============================================================== BLOQUE 3
O(3, 1, "Altura", "En esta convención (altura en aristas), ¿cuál es la altura de un árbol con un solo nodo?",
  "0", ["1", "-1", "2"], "Un árbol de un solo nodo no tiene aristas hacia abajo: altura 0. (El árbol vacío vale -1.)")
O(3, 1, "ABB", "El recorrido <strong>inorden</strong> de un ABB visita los valores…",
  "de menor a mayor", ["de mayor a menor", "por niveles", "en el orden en que fueron insertados"],
  "Inorden = izquierda, nodo, derecha. En un ABB, izquierda < nodo < derecha: sale ordenado.")
T(3, 1, "Recorridos", "¿Qué recorrido en profundidad visita primero la raíz y después los subárboles?",
  "preorden", ["preorden", "pre-orden", "preorder"], "Preorden: Nodo, Izquierda, Derecha.", "Una palabra")
T(3, 1, "Terminología", "¿Cómo se llama un nodo que no tiene hijos?",
  "hoja", ["hoja", "leaf", "nodo hoja"], "Las hojas son los nodos terminales del árbol.", "Una palabra")
O(3, 2, "ABB degenerado", "Un ABB vacío al que se insertan <code>1, 2, 3, 4, 5</code> (en ese orden) tiene altura…",
  "4", ["2", "3", "1"], "Cada valor es mayor que el anterior y va a la derecha: queda una «lista» de 5 nodos, altura n−1 = 4.")
O(3, 2, "Eliminar en ABB", "Al eliminar un nodo con <strong>dos hijos</strong> en un ABB, se lo reemplaza por…",
  "su sucesor inorden (o su predecesor inorden)", ["su hijo izquierdo siempre", "la raíz del árbol", "un nodo nuevo con valor 0"],
  "Esos son los únicos valores que mantienen la propiedad del ABB; luego se elimina el nodo que quedó duplicado.")
O(3, 2, "AVL", "¿Qué valores puede tener el factor de equilibrio de cada nodo de un AVL?",
  "-1, 0 o 1", ["Solo 0", "Cualquier valor positivo", "0, 1 o 2"], "AVL permite como máximo 1 de diferencia entre las alturas de los subárboles de cada nodo.")
O(3, 2, "Heaps", "En un heap de <strong>mínimo</strong>, ¿dónde está el valor más chico?",
  "En la raíz", ["En la última hoja", "En el hijo derecho de la raíz", "En cualquier hoja"], "La propiedad del heap garantiza que cada padre es ≤ sus hijos; el mínimo global es la raíz.")
T(3, 2, "Heaps", "En un heap guardado en arreglo (índices desde 0), ¿en qué posición está el hijo izquierdo del nodo <code>i</code>?",
  "2i+1", ["2i+1", "2*i+1", "1+2i", "1+2*i"], "Hijo izquierdo: 2i+1; hijo derecho: 2i+2; padre: (i−1)//2.", "Una fórmula con i")
O(3, 2, "Tries", "¿Qué estructura de árbol es ideal para <strong>autocompletar</strong> palabras por prefijo?",
  "Trie", ["AVL", "Heap", "Árbol rojo-negro"], "En un trie cada camino desde la raíz deletrea un prefijo; encontrar el prefijo da todas las palabras que lo continúan.")
O(3, 3, "AVL", "Al insertar <code>10, 20, 30</code> en un AVL vacío, ¿qué rotación se produce?",
  "Rotación simple a la izquierda (caso RR)", ["Rotación simple a la derecha (caso LL)", "Rotación doble izquierda-derecha", "Ninguna"],
  "Quedaría una cadena hacia la derecha; una rotación simple a la izquierda deja 20 como raíz.")
O(3, 3, "Rojo-negro", "¿Cuál de estas afirmaciones <strong>NO</strong> es una propiedad de los árboles rojo-negro?",
  "La raíz es roja", ["La raíz es negra", "Un nodo rojo no tiene hijos rojos", "Todos los caminos de un nodo a sus hojas tienen la misma cantidad de nodos negros"],
  "La raíz debe ser negra. Las otras dos afirmaciones sí son propiedades.")
O(3, 3, "Heaps", "Construir un heap a partir de n elementos con el método de Floyd (<em>heapify</em> de abajo hacia arriba) cuesta…",
  "O(n)", ["O(n log n)", "O(log n)", "O(n²)"], "Aunque cada «bajar» puede costar log n, la mayoría de los nodos están cerca de las hojas y bajan poco: el total es lineal.")
O(3, 3, "Árboles B", "En un árbol B de grado mínimo <code>t</code>, cada nodo (salvo la raíz) tiene al menos…",
  "t − 1 claves", ["t claves", "2t claves", "1 clave"], "Y como máximo 2t − 1 claves. Esto mantiene los nodos al menos medio llenos.")
O(3, 3, "Árboles B+", "En un árbol B+, ¿dónde se guardan los datos (todas las claves)?",
  "En las hojas, que están enlazadas entre sí", ["En la raíz", "Solo en los nodos internos", "En una tabla hash aparte"],
  "Los nodos internos solo guían la búsqueda; las hojas enlazadas permiten recorrer rangos de forma eficiente.")
O(3, 3, "Altura", "La altura de un árbol AVL con n nodos es…",
  "O(log n)", ["O(n)", "O(1)", "O(n log n)"], "El balanceo garantiza una altura de como máximo ≈ 1,44 · log₂ n.")

# ============================================================== BLOQUE 4
O(4, 1, "Colisiones", "En una tabla hash, una <strong>colisión</strong> ocurre cuando…",
  "dos claves distintas dan la misma posición", ["la tabla está vacía", "se repite el mismo valor dos veces en una lista", "falta memoria"],
  "La función hash comprime muchas claves posibles en pocas posiciones; es inevitable que algunas coincidan.")
O(4, 1, "Costo", "Con una buena función hash y poca carga, buscar una clave cuesta en promedio…",
  "O(1)", ["O(n)", "O(log n)", "O(n log n)"], "Se calcula la posición y se va directo a ella.")
T(4, 1, "Función hash", "Con <code>h(k) = k mod 7</code>, ¿en qué posición cae la clave 23?",
  "2", ["2"], "23 = 3·7 + 2, el resto es 2.", "Un número")
O(4, 1, "Diccionarios", "Un diccionario (mapa) asocia…",
  "claves con valores", ["índices con posiciones", "nodos con aristas", "padres con hijos"], "Cada clave única se asocia a un valor; es la estructura que «se implementa» con hash.")
O(4, 2, "Factor de carga", "El factor de carga α de una tabla hash con n claves y m posiciones es…",
  "n / m", ["m / n", "n · m", "n − m"], "Mide qué tan llena está la tabla; con encadenamiento puede superar 1.")
O(4, 2, "Sondeo lineal", "El sondeo lineal tiende a producir…",
  "agrupamiento primario (bloques largos de posiciones ocupadas)", ["balanceo automático", "menos colisiones que el doble hash", "claves ordenadas"],
  "Una clave que colisiona ocupa la posición siguiente, haciendo crecer el bloque y aumentando las colisiones futuras.")
O(4, 2, "Encadenamiento", "Con encadenamiento (listas en cada posición), ¿puede el factor de carga ser mayor que 1?",
  "Sí, porque cada posición puede guardar varias claves", ["No, nunca", "Solo si la tabla es dinámica", "Solo con sondeo cuadrático"],
  "Cada cubo es una lista: puede crecer sin límite (aunque se degrada el rendimiento).")
O(4, 2, "Sets", "Un <code>set</code> de Python se implementa internamente con…",
  "una tabla hash", ["un árbol AVL", "una lista enlazada", "un arreglo ordenado"], "Por eso <code>x in conjunto</code> cuesta O(1) en promedio.")
O(4, 3, "Eliminación", "En direccionamiento abierto, para <strong>eliminar</strong> una clave sin romper las búsquedas se usa…",
  "una marca de «borrado» (lápida)", ["vaciar la posición sin marca", "reconstruir siempre la tabla", "mover la clave al final"],
  "Si se vaciara la posición, las búsquedas de claves que colisionaron antes se cortarían allí y darían «no encontrado».")
O(4, 3, "Doble hash", "En doble hashing, la segunda función <code>h2(k)</code> debe cumplir…",
  "ser distinta de 0 (y conviene coprima con m)", ["valer siempre 1", "ser igual a h1(k)", "devolver números negativos"],
  "Si h2(k) = 0 nunca avanzaría; si es coprima con m, el sondeo recorre toda la tabla.")
O(4, 3, "Peor caso", "En una tabla con encadenamiento, el <strong>peor caso</strong> de búsqueda es…",
  "O(n)", ["O(1)", "O(log n)", "O(n²)"], "Si todas las claves caen en el mismo cubo, hay que recorrer una lista de n elementos.")

# ============================================================== BLOQUE 5
O(5, 1, "Definiciones", "En un grafo <strong>dirigido</strong>, las aristas…",
  "tienen un sentido (van de un vértice a otro)", ["no tienen peso", "forman siempre un árbol", "unen tres vértices"], "Una arista u→v no implica v→u.")
T(5, 1, "Árboles", "Un grafo no dirigido, conexo y sin ciclos tiene 5 vértices. ¿Cuántas aristas tiene?",
  "4", ["4"], "Es un árbol: V − 1 aristas.", "Un número")
O(5, 1, "Recorridos", "El recorrido en anchura (BFS) usa como estructura auxiliar…",
  "una cola", ["una pila", "un heap", "una tabla hash"], "La cola procesa primero los vértices más cercanos al origen (por niveles).")
O(5, 1, "Recorridos", "El recorrido en profundidad (DFS) usa…",
  "una pila (o la recursión)", ["una cola", "un heap", "un arreglo ordenado"], "Se avanza lo más profundo posible antes de volver atrás.")
O(5, 2, "Representación", "Una lista de adyacencia ocupa memoria…",
  "O(V + E)", ["O(V²)", "O(E²)", "O(V · E)"], "Un lugar por vértice más un elemento por arista.")
O(5, 2, "Representación", "Una matriz de adyacencia ocupa memoria…",
  "O(V²)", ["O(V + E)", "O(E)", "O(V)"], "Una celda por cada par de vértices, haya arista o no.")
O(5, 2, "BFS", "BFS encuentra el camino con <strong>menos aristas</strong> desde el origen en…",
  "grafos no ponderados", ["grafos con pesos negativos", "solo grafos dirigidos", "solo árboles"], "Recorre por niveles: primero todos los vértices a 1 arista, luego a 2, etc.")
O(5, 2, "Dijkstra", "El algoritmo de Dijkstra <strong>no</strong> funciona correctamente si hay…",
  "aristas con peso negativo", ["aristas con peso 0", "vértices aislados", "grafos no dirigidos"], "Supone que un vértice cerrado ya tiene su distancia final; un peso negativo puede romperlo.")
O(5, 3, "Bellman-Ford", "Bellman-Ford sirve, a diferencia de Dijkstra, para…",
  "grafos con pesos negativos (y detecta ciclos negativos)", ["grafos más rápidos", "árboles de expansión", "orden topológico"], "Relaja todas las aristas V − 1 veces; una pasada más que mejore revela un ciclo negativo.")
O(5, 3, "MST", "Un árbol de expansión mínima de un grafo conexo con V vértices tiene…",
  "V − 1 aristas", ["V aristas", "V + 1 aristas", "E aristas"], "Es un árbol que conecta todos los vértices con el menor peso total.")
O(5, 3, "Topológico", "Un orden topológico existe si y solo si el grafo dirigido…",
  "no tiene ciclos (es un DAG)", ["es conexo", "tiene pesos positivos", "es un árbol"], "Con un ciclo, ningún vértice del ciclo puede ir antes que los demás.")
T(5, 3, "Conteo", "¿Cuántas aristas como máximo tiene un grafo simple no dirigido de 6 vértices?",
  "15", ["15"], "V(V−1)/2 = 6·5/2 = 15.", "Un número")
O(5, 3, "Floyd-Warshall", "La complejidad de Floyd-Warshall (todos los pares) es…",
  "O(V³)", ["O(V²)", "O(V + E)", "O(E log V)"], "Tres bucles anidados sobre los vértices.")
O(5, 3, "Kruskal", "Para detectar rápido si una arista forma ciclo, Kruskal usa…",
  "Union-Find (conjuntos disjuntos)", ["una cola de prioridad", "un trie", "una pila"], "Si los dos extremos ya están en el mismo conjunto, la arista cerraría un ciclo.")

# ============================================================== BLOQUE 6
O(6, 1, "Búsqueda binaria", "La búsqueda binaria requiere que el arreglo esté…",
  "ordenado", ["vacío", "lleno de números pares", "formado por una lista enlazada"], "Solo así comparar con el medio permite descartar una mitad.")
O(6, 1, "Búsqueda lineal", "El peor caso de la búsqueda lineal en n elementos es…",
  "O(n)", ["O(1)", "O(log n)", "O(n²)"], "El elemento está al final o no está: se recorre todo.")
O(6, 1, "Burbuja", "El peor caso de ordenar con burbuja (bubble sort) es…",
  "O(n²)", ["O(n)", "O(n log n)", "O(log n)"], "Dos bucles anidados que comparan pares adyacentes.")
T(6, 2, "Búsqueda binaria", "Aproximadamente, ¿cuántas comparaciones como máximo necesita la búsqueda binaria en un arreglo ordenado de 1000 elementos?",
  "10", ["10"], "log₂ 1000 ≈ 9,97 → 10 pasos como máximo.", "Un número")
O(6, 2, "Insertion sort", "El <strong>mejor</strong> caso de ordenar por inserción es…",
  "O(n), cuando el arreglo ya está ordenado", ["O(n²) siempre", "O(log n)", "O(n log n)"], "Cada elemento se compara una sola vez con su anterior y no se mueve.")
O(6, 2, "Selección", "El ordenamiento por selección realiza como máximo…",
  "n − 1 intercambios", ["n² intercambios", "n log n intercambios", "1 intercambio"], "Un intercambio por pasada: coloca el mínimo restante en su lugar.")
O(6, 2, "Merge sort", "La complejidad del merge sort es…",
  "O(n log n) en todos los casos", ["O(n²) en el peor caso", "O(n) en el mejor caso", "O(log n)"], "Divide en mitades (log n niveles) y mezcla en O(n) por nivel.")
O(6, 2, "Estabilidad", "Un ordenamiento es <strong>estable</strong> cuando…",
  "los elementos iguales conservan su orden relativo original", ["siempre tarda lo mismo", "no usa memoria extra", "ordena de mayor a menor"], "Importa al ordenar por varios criterios sucesivos.")
O(6, 3, "Quicksort", "El peor caso de quicksort (O(n²)) ocurre típicamente cuando…",
  "el pivote es siempre el mínimo o el máximo (p. ej. arreglo ya ordenado con pivote en el extremo)", ["el arreglo tiene elementos repetidos", "el arreglo es muy chico", "se usa recursión"],
  "Las particiones quedan totalmente desbalanceadas (0 y n−1 elementos).")
O(6, 3, "Merge sort", "¿Cuánta memoria <strong>extra</strong> necesita el merge sort sobre arreglos?",
  "O(n)", ["O(1)", "O(log n)", "O(n²)"], "Necesita arreglos auxiliares para mezclar las mitades.")
O(6, 3, "Cota inferior", "Cualquier algoritmo de ordenamiento <strong>por comparaciones</strong> necesita, en el peor caso, al menos…",
  "Ω(n log n) comparaciones", ["Ω(n) comparaciones", "Ω(log n) comparaciones", "Ω(n²) comparaciones"],
  "Hay n! órdenes posibles y cada comparación da 1 bit: log₂(n!) ≈ n log n.")
O(6, 3, "Heap sort", "Heap sort, aplicado sobre el propio arreglo, usa memoria extra…",
  "O(1)", ["O(n)", "O(n log n)", "O(log n)"], "El heap vive dentro del arreglo y el ordenamiento se hace «en el lugar».")


def exportar():
    return list(_BANCO)
