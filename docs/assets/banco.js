window.BANCO = [
 {
  "id": "b1-01",
  "bloque": 1,
  "nivel": 1,
  "tema": "Estructuras lineales y no lineales",
  "texto": "¿Cuál de estas estructuras es <strong>no lineal</strong>?",
  "formato": "opcion",
  "explicacion": "En las estructuras lineales cada elemento tiene como mucho un siguiente. En un árbol un nodo puede tener varios hijos.",
  "opciones": [
   "Árbol",
   "Pila",
   "Cola",
   "Lista enlazada"
  ]
 },
 {
  "id": "b1-02",
  "bloque": 1,
  "nivel": 1,
  "tema": "TDA",
  "texto": "Un Tipo de Dato Abstracto (TDA) define…",
  "formato": "opcion",
  "explicacion": "El TDA es el contrato (operaciones y comportamiento). La implementación puede cambiar sin que cambie quien lo usa.",
  "opciones": [
   "qué operaciones ofrece y cómo se comportan, sin decir cómo se implementan",
   "cómo se guardan los bytes en la memoria",
   "el lenguaje de programación obligatorio",
   "solo el nombre de la variable"
  ]
 },
 {
  "id": "b1-03",
  "bloque": 1,
  "nivel": 1,
  "tema": "Acceso por índice",
  "texto": "¿Qué orden de complejidad tiene acceder al elemento de la posición <code>i</code> de un arreglo?",
  "formato": "opcion",
  "explicacion": "La dirección se calcula como base + i · tamaño: una cuenta, sin recorrer nada. Es tiempo constante.",
  "opciones": [
   "O(1)",
   "O(n)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b1-04",
  "bloque": 1,
  "nivel": 1,
  "tema": "Complejidad",
  "texto": "Un algoritmo recorre una vez una lista de n elementos. ¿Qué orden de complejidad tiene?",
  "formato": "texto",
  "explicacion": "Un recorrido hace una cantidad de pasos proporcional a n: complejidad lineal.",
  "respuesta": "O(n)",
  "acepta": [
   "o(n)",
   "n",
   "lineal"
  ],
  "ayuda": "Ej.: O(n²)"
 },
 {
  "id": "b1-05",
  "bloque": 1,
  "nivel": 2,
  "tema": "Costo de insertar",
  "texto": "Insertar un elemento <strong>al inicio</strong> de un arreglo de n elementos (corriendo los demás) cuesta…",
  "formato": "opcion",
  "explicacion": "Hay que desplazar un lugar a los n elementos existentes para hacer espacio.",
  "opciones": [
   "O(n)",
   "O(1)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b1-06",
  "bloque": 1,
  "nivel": 2,
  "tema": "Complejidad",
  "texto": "Dos bucles anidados, cada uno de 1 a n, hacen una operación en el interior. ¿Cuál es el orden de complejidad?",
  "formato": "texto",
  "explicacion": "El interior se ejecuta n · n = n² veces.",
  "respuesta": "O(n²)",
  "acepta": [
   "n^2",
   "n2",
   "cuadratico",
   "cuadratica",
   "n*n"
  ],
  "ayuda": "Ej.: O(n)"
 },
 {
  "id": "b1-07",
  "bloque": 1,
  "nivel": 2,
  "tema": "Complejidad",
  "texto": "La búsqueda binaria sobre n elementos ordenados tiene complejidad…",
  "formato": "texto",
  "explicacion": "Cada comparación descarta la mitad de los candidatos: se necesitan unos log₂ n pasos.",
  "respuesta": "O(log n)",
  "acepta": [
   "log n",
   "logn",
   "log(n)",
   "logaritmico",
   "logaritmica"
  ],
  "ayuda": "Ej.: O(n)"
 },
 {
  "id": "b1-08",
  "bloque": 1,
  "nivel": 2,
  "tema": "Recursión",
  "texto": "Toda función recursiva correcta necesita…",
  "formato": "opcion",
  "explicacion": "Sin caso base la recursión no termina; si las llamadas no se acercan al caso base, tampoco.",
  "opciones": [
   "un caso base y llamadas que se acerquen al caso base",
   "solo un bucle dentro",
   "una variable global",
   "que la entrada sea siempre un número par"
  ]
 },
 {
  "id": "b1-09",
  "bloque": 1,
  "nivel": 3,
  "tema": "Recursión",
  "texto": "¿Qué ocurre si una función recursiva no tiene caso base?",
  "formato": "opcion",
  "explicacion": "Cada llamada apila un marco en la memoria; sin caso base se apilan indefinidamente hasta el error.",
  "opciones": [
   "Se agota la pila de llamadas (desbordamiento de pila)",
   "Devuelve 0",
   "Termina en tiempo constante",
   "El compilador la convierte en un bucle"
  ]
 },
 {
  "id": "b1-10",
  "bloque": 1,
  "nivel": 3,
  "tema": "Complejidad",
  "texto": "El Fibonacci recursivo ingenuo (<code>fib(n) = fib(n-1) + fib(n-2)</code>) tiene complejidad aproximada…",
  "formato": "texto",
  "explicacion": "El número de llamadas casi se duplica al aumentar n en 1: crecimiento exponencial.",
  "respuesta": "O(2ⁿ)",
  "acepta": [
   "2^n",
   "exponencial",
   "o(2^n)"
  ],
  "ayuda": "Ej.: O(n)"
 },
 {
  "id": "b1-11",
  "bloque": 1,
  "nivel": 3,
  "tema": "Costo amortizado",
  "texto": "En un arreglo dinámico que duplica su capacidad al llenarse, el costo <strong>amortizado</strong> de agregar al final es…",
  "formato": "opcion",
  "explicacion": "Las copias costosas son raras: n inserciones copian en total menos de 2n elementos, o sea O(1) por inserción en promedio.",
  "opciones": [
   "O(1)",
   "O(n)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b2-01",
  "bloque": 2,
  "nivel": 1,
  "tema": "Pilas",
  "texto": "¿Qué política de acceso tiene una <strong>pila</strong>?",
  "formato": "opcion",
  "explicacion": "En una pila solo se opera sobre el tope: lo último apilado es lo primero que se desapila.",
  "opciones": [
   "LIFO: el último en entrar es el primero en salir",
   "FIFO: el primero en entrar es el primero en salir",
   "Se accede por prioridad",
   "Se accede por índice"
  ]
 },
 {
  "id": "b2-02",
  "bloque": 2,
  "nivel": 1,
  "tema": "Colas",
  "texto": "¿Qué política de acceso tiene una <strong>cola</strong>?",
  "formato": "opcion",
  "explicacion": "Se agrega por el final y se quita por el frente, como una fila de personas.",
  "opciones": [
   "FIFO: el primero en entrar es el primero en salir",
   "LIFO: el último en entrar es el primero en salir",
   "Se accede por prioridad",
   "Se accede por clave"
  ]
 },
 {
  "id": "b2-03",
  "bloque": 2,
  "nivel": 1,
  "tema": "Pilas",
  "texto": "¿Cómo se llama la operación que agrega un elemento al tope de una pila? (en inglés)",
  "formato": "texto",
  "explicacion": "<code>push</code> apila; <code>pop</code> desapila.",
  "respuesta": "push",
  "acepta": [
   "push",
   "apilar"
  ],
  "ayuda": "Una palabra"
 },
 {
  "id": "b2-04",
  "bloque": 2,
  "nivel": 1,
  "tema": "Colas",
  "texto": "¿Cómo se llama la operación que quita el elemento del frente de una cola? (en inglés)",
  "formato": "texto",
  "explicacion": "<code>enqueue</code> agrega al final; <code>dequeue</code> quita del frente.",
  "respuesta": "dequeue",
  "acepta": [
   "dequeue",
   "desencolar",
   "poll",
   "defilar"
  ],
  "ayuda": "Una palabra"
 },
 {
  "id": "b2-05",
  "bloque": 2,
  "nivel": 2,
  "tema": "Aplicaciones",
  "texto": "Para implementar la función «deshacer» (undo) de un editor conviene usar…",
  "formato": "opcion",
  "explicacion": "Lo último que hiciste es lo primero que querés deshacer: LIFO.",
  "opciones": [
   "una pila",
   "una cola",
   "un árbol binario",
   "una tabla hash"
  ]
 },
 {
  "id": "b2-06",
  "bloque": 2,
  "nivel": 2,
  "tema": "Listas enlazadas",
  "texto": "Insertar al <strong>inicio</strong> de una lista simplemente enlazada (con puntero a la cabeza) cuesta…",
  "formato": "opcion",
  "explicacion": "Se crea un nodo, se enlaza con la cabeza actual y se actualiza la cabeza: pasos fijos.",
  "opciones": [
   "O(1)",
   "O(n)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b2-07",
  "bloque": 2,
  "nivel": 2,
  "tema": "Listas enlazadas",
  "texto": "Eliminar el <strong>último</strong> nodo de una lista simplemente enlazada sin puntero a la cola cuesta…",
  "formato": "opcion",
  "explicacion": "Hay que recorrer hasta el anteúltimo nodo para cambiar su enlace.",
  "opciones": [
   "O(n)",
   "O(1)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b2-08",
  "bloque": 2,
  "nivel": 2,
  "tema": "Listas dobles",
  "texto": "¿Qué ventaja principal tiene una lista <strong>doblemente</strong> enlazada?",
  "formato": "opcion",
  "explicacion": "Cada nodo conoce a su anterior; por eso no hace falta buscarlo. A cambio gasta un puntero extra por nodo.",
  "opciones": [
   "Se puede recorrer en ambos sentidos y eliminar un nodo conocido en O(1)",
   "Usa menos memoria que la simple",
   "Permite acceso por índice en O(1)",
   "Mantiene los elementos ordenados"
  ]
 },
 {
  "id": "b2-09",
  "bloque": 2,
  "nivel": 3,
  "tema": "Cola circular",
  "texto": "En una cola circular de capacidad <code>m</code>, ¿qué fórmula da el índice siguiente a <code>i</code>?",
  "formato": "texto",
  "explicacion": "Al llegar al final del arreglo se vuelve a 0: el resto de dividir por m logra el «dar la vuelta».",
  "respuesta": "(i+1) mod m",
  "acepta": [
   "(i+1)%m",
   "(i+1)modm",
   "(i+1) mod m",
   "i+1%m"
  ],
  "ayuda": "Ej.: (i+2) mod m"
 },
 {
  "id": "b2-10",
  "bloque": 2,
  "nivel": 3,
  "tema": "Aplicaciones",
  "texto": "Para evaluar una expresión en notación <strong>posfija</strong> se usa…",
  "formato": "opcion",
  "explicacion": "Cada número se apila; cada operador desapila dos operandos y apila el resultado.",
  "opciones": [
   "una pila de operandos",
   "una cola de operadores",
   "un árbol AVL",
   "una tabla hash"
  ]
 },
 {
  "id": "b2-11",
  "bloque": 2,
  "nivel": 3,
  "tema": "Costo amortizado",
  "texto": "En una pila implementada con arreglo dinámico, <code>push</code> es…",
  "formato": "opcion",
  "explicacion": "A veces hay que redimensionar (costoso), pero en promedio cada push cuesta O(1).",
  "opciones": [
   "O(1) amortizado",
   "O(n) siempre",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b3-01",
  "bloque": 3,
  "nivel": 1,
  "tema": "Altura",
  "texto": "En esta convención (altura en aristas), ¿cuál es la altura de un árbol con un solo nodo?",
  "formato": "opcion",
  "explicacion": "Un árbol de un solo nodo no tiene aristas hacia abajo: altura 0. (El árbol vacío vale -1.)",
  "opciones": [
   "0",
   "1",
   "-1",
   "2"
  ]
 },
 {
  "id": "b3-02",
  "bloque": 3,
  "nivel": 1,
  "tema": "ABB",
  "texto": "El recorrido <strong>inorden</strong> de un ABB visita los valores…",
  "formato": "opcion",
  "explicacion": "Inorden = izquierda, nodo, derecha. En un ABB, izquierda < nodo < derecha: sale ordenado.",
  "opciones": [
   "de menor a mayor",
   "de mayor a menor",
   "por niveles",
   "en el orden en que fueron insertados"
  ]
 },
 {
  "id": "b3-03",
  "bloque": 3,
  "nivel": 1,
  "tema": "Recorridos",
  "texto": "¿Qué recorrido en profundidad visita primero la raíz y después los subárboles?",
  "formato": "texto",
  "explicacion": "Preorden: Nodo, Izquierda, Derecha.",
  "respuesta": "preorden",
  "acepta": [
   "preorden",
   "pre-orden",
   "preorder"
  ],
  "ayuda": "Una palabra"
 },
 {
  "id": "b3-04",
  "bloque": 3,
  "nivel": 1,
  "tema": "Terminología",
  "texto": "¿Cómo se llama un nodo que no tiene hijos?",
  "formato": "texto",
  "explicacion": "Las hojas son los nodos terminales del árbol.",
  "respuesta": "hoja",
  "acepta": [
   "hoja",
   "leaf",
   "nodo hoja"
  ],
  "ayuda": "Una palabra"
 },
 {
  "id": "b3-05",
  "bloque": 3,
  "nivel": 2,
  "tema": "ABB degenerado",
  "texto": "Un ABB vacío al que se insertan <code>1, 2, 3, 4, 5</code> (en ese orden) tiene altura…",
  "formato": "opcion",
  "explicacion": "Cada valor es mayor que el anterior y va a la derecha: queda una «lista» de 5 nodos, altura n−1 = 4.",
  "opciones": [
   "4",
   "2",
   "3",
   "1"
  ]
 },
 {
  "id": "b3-06",
  "bloque": 3,
  "nivel": 2,
  "tema": "Eliminar en ABB",
  "texto": "Al eliminar un nodo con <strong>dos hijos</strong> en un ABB, se lo reemplaza por…",
  "formato": "opcion",
  "explicacion": "Esos son los únicos valores que mantienen la propiedad del ABB; luego se elimina el nodo que quedó duplicado.",
  "opciones": [
   "su sucesor inorden (o su predecesor inorden)",
   "su hijo izquierdo siempre",
   "la raíz del árbol",
   "un nodo nuevo con valor 0"
  ]
 },
 {
  "id": "b3-07",
  "bloque": 3,
  "nivel": 2,
  "tema": "AVL",
  "texto": "¿Qué valores puede tener el factor de equilibrio de cada nodo de un AVL?",
  "formato": "opcion",
  "explicacion": "AVL permite como máximo 1 de diferencia entre las alturas de los subárboles de cada nodo.",
  "opciones": [
   "-1, 0 o 1",
   "Solo 0",
   "Cualquier valor positivo",
   "0, 1 o 2"
  ]
 },
 {
  "id": "b3-08",
  "bloque": 3,
  "nivel": 2,
  "tema": "Heaps",
  "texto": "En un heap de <strong>mínimo</strong>, ¿dónde está el valor más chico?",
  "formato": "opcion",
  "explicacion": "La propiedad del heap garantiza que cada padre es ≤ sus hijos; el mínimo global es la raíz.",
  "opciones": [
   "En la raíz",
   "En la última hoja",
   "En el hijo derecho de la raíz",
   "En cualquier hoja"
  ]
 },
 {
  "id": "b3-09",
  "bloque": 3,
  "nivel": 2,
  "tema": "Heaps",
  "texto": "En un heap guardado en arreglo (índices desde 0), ¿en qué posición está el hijo izquierdo del nodo <code>i</code>?",
  "formato": "texto",
  "explicacion": "Hijo izquierdo: 2i+1; hijo derecho: 2i+2; padre: (i−1)//2.",
  "respuesta": "2i+1",
  "acepta": [
   "2i+1",
   "2*i+1",
   "1+2i",
   "1+2*i"
  ],
  "ayuda": "Una fórmula con i"
 },
 {
  "id": "b3-10",
  "bloque": 3,
  "nivel": 2,
  "tema": "Tries",
  "texto": "¿Qué estructura de árbol es ideal para <strong>autocompletar</strong> palabras por prefijo?",
  "formato": "opcion",
  "explicacion": "En un trie cada camino desde la raíz deletrea un prefijo; encontrar el prefijo da todas las palabras que lo continúan.",
  "opciones": [
   "Trie",
   "AVL",
   "Heap",
   "Árbol rojo-negro"
  ]
 },
 {
  "id": "b3-11",
  "bloque": 3,
  "nivel": 3,
  "tema": "AVL",
  "texto": "Al insertar <code>10, 20, 30</code> en un AVL vacío, ¿qué rotación se produce?",
  "formato": "opcion",
  "explicacion": "Quedaría una cadena hacia la derecha; una rotación simple a la izquierda deja 20 como raíz.",
  "opciones": [
   "Rotación simple a la izquierda (caso RR)",
   "Rotación simple a la derecha (caso LL)",
   "Rotación doble izquierda-derecha",
   "Ninguna"
  ]
 },
 {
  "id": "b3-12",
  "bloque": 3,
  "nivel": 3,
  "tema": "Rojo-negro",
  "texto": "¿Cuál de estas afirmaciones <strong>NO</strong> es una propiedad de los árboles rojo-negro?",
  "formato": "opcion",
  "explicacion": "La raíz debe ser negra. Las otras dos afirmaciones sí son propiedades.",
  "opciones": [
   "La raíz es roja",
   "La raíz es negra",
   "Un nodo rojo no tiene hijos rojos",
   "Todos los caminos de un nodo a sus hojas tienen la misma cantidad de nodos negros"
  ]
 },
 {
  "id": "b3-13",
  "bloque": 3,
  "nivel": 3,
  "tema": "Heaps",
  "texto": "Construir un heap a partir de n elementos con el método de Floyd (<em>heapify</em> de abajo hacia arriba) cuesta…",
  "formato": "opcion",
  "explicacion": "Aunque cada «bajar» puede costar log n, la mayoría de los nodos están cerca de las hojas y bajan poco: el total es lineal.",
  "opciones": [
   "O(n)",
   "O(n log n)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b3-14",
  "bloque": 3,
  "nivel": 3,
  "tema": "Árboles B",
  "texto": "En un árbol B de grado mínimo <code>t</code>, cada nodo (salvo la raíz) tiene al menos…",
  "formato": "opcion",
  "explicacion": "Y como máximo 2t − 1 claves. Esto mantiene los nodos al menos medio llenos.",
  "opciones": [
   "t − 1 claves",
   "t claves",
   "2t claves",
   "1 clave"
  ]
 },
 {
  "id": "b3-15",
  "bloque": 3,
  "nivel": 3,
  "tema": "Árboles B+",
  "texto": "En un árbol B+, ¿dónde se guardan los datos (todas las claves)?",
  "formato": "opcion",
  "explicacion": "Los nodos internos solo guían la búsqueda; las hojas enlazadas permiten recorrer rangos de forma eficiente.",
  "opciones": [
   "En las hojas, que están enlazadas entre sí",
   "En la raíz",
   "Solo en los nodos internos",
   "En una tabla hash aparte"
  ]
 },
 {
  "id": "b3-16",
  "bloque": 3,
  "nivel": 3,
  "tema": "Altura",
  "texto": "La altura de un árbol AVL con n nodos es…",
  "formato": "opcion",
  "explicacion": "El balanceo garantiza una altura de como máximo ≈ 1,44 · log₂ n.",
  "opciones": [
   "O(log n)",
   "O(n)",
   "O(1)",
   "O(n log n)"
  ]
 },
 {
  "id": "b4-01",
  "bloque": 4,
  "nivel": 1,
  "tema": "Colisiones",
  "texto": "En una tabla hash, una <strong>colisión</strong> ocurre cuando…",
  "formato": "opcion",
  "explicacion": "La función hash comprime muchas claves posibles en pocas posiciones; es inevitable que algunas coincidan.",
  "opciones": [
   "dos claves distintas dan la misma posición",
   "la tabla está vacía",
   "se repite el mismo valor dos veces en una lista",
   "falta memoria"
  ]
 },
 {
  "id": "b4-02",
  "bloque": 4,
  "nivel": 1,
  "tema": "Costo",
  "texto": "Con una buena función hash y poca carga, buscar una clave cuesta en promedio…",
  "formato": "opcion",
  "explicacion": "Se calcula la posición y se va directo a ella.",
  "opciones": [
   "O(1)",
   "O(n)",
   "O(log n)",
   "O(n log n)"
  ]
 },
 {
  "id": "b4-03",
  "bloque": 4,
  "nivel": 1,
  "tema": "Función hash",
  "texto": "Con <code>h(k) = k mod 7</code>, ¿en qué posición cae la clave 23?",
  "formato": "texto",
  "explicacion": "23 = 3·7 + 2, el resto es 2.",
  "respuesta": "2",
  "acepta": [
   "2"
  ],
  "ayuda": "Un número"
 },
 {
  "id": "b4-04",
  "bloque": 4,
  "nivel": 1,
  "tema": "Diccionarios",
  "texto": "Un diccionario (mapa) asocia…",
  "formato": "opcion",
  "explicacion": "Cada clave única se asocia a un valor; es la estructura que «se implementa» con hash.",
  "opciones": [
   "claves con valores",
   "índices con posiciones",
   "nodos con aristas",
   "padres con hijos"
  ]
 },
 {
  "id": "b4-05",
  "bloque": 4,
  "nivel": 2,
  "tema": "Factor de carga",
  "texto": "El factor de carga α de una tabla hash con n claves y m posiciones es…",
  "formato": "opcion",
  "explicacion": "Mide qué tan llena está la tabla; con encadenamiento puede superar 1.",
  "opciones": [
   "n / m",
   "m / n",
   "n · m",
   "n − m"
  ]
 },
 {
  "id": "b4-06",
  "bloque": 4,
  "nivel": 2,
  "tema": "Sondeo lineal",
  "texto": "El sondeo lineal tiende a producir…",
  "formato": "opcion",
  "explicacion": "Una clave que colisiona ocupa la posición siguiente, haciendo crecer el bloque y aumentando las colisiones futuras.",
  "opciones": [
   "agrupamiento primario (bloques largos de posiciones ocupadas)",
   "balanceo automático",
   "menos colisiones que el doble hash",
   "claves ordenadas"
  ]
 },
 {
  "id": "b4-07",
  "bloque": 4,
  "nivel": 2,
  "tema": "Encadenamiento",
  "texto": "Con encadenamiento (listas en cada posición), ¿puede el factor de carga ser mayor que 1?",
  "formato": "opcion",
  "explicacion": "Cada cubo es una lista: puede crecer sin límite (aunque se degrada el rendimiento).",
  "opciones": [
   "Sí, porque cada posición puede guardar varias claves",
   "No, nunca",
   "Solo si la tabla es dinámica",
   "Solo con sondeo cuadrático"
  ]
 },
 {
  "id": "b4-08",
  "bloque": 4,
  "nivel": 2,
  "tema": "Sets",
  "texto": "Un <code>set</code> de Python se implementa internamente con…",
  "formato": "opcion",
  "explicacion": "Por eso <code>x in conjunto</code> cuesta O(1) en promedio.",
  "opciones": [
   "una tabla hash",
   "un árbol AVL",
   "una lista enlazada",
   "un arreglo ordenado"
  ]
 },
 {
  "id": "b4-09",
  "bloque": 4,
  "nivel": 3,
  "tema": "Eliminación",
  "texto": "En direccionamiento abierto, para <strong>eliminar</strong> una clave sin romper las búsquedas se usa…",
  "formato": "opcion",
  "explicacion": "Si se vaciara la posición, las búsquedas de claves que colisionaron antes se cortarían allí y darían «no encontrado».",
  "opciones": [
   "una marca de «borrado» (lápida)",
   "vaciar la posición sin marca",
   "reconstruir siempre la tabla",
   "mover la clave al final"
  ]
 },
 {
  "id": "b4-10",
  "bloque": 4,
  "nivel": 3,
  "tema": "Doble hash",
  "texto": "En doble hashing, la segunda función <code>h2(k)</code> debe cumplir…",
  "formato": "opcion",
  "explicacion": "Si h2(k) = 0 nunca avanzaría; si es coprima con m, el sondeo recorre toda la tabla.",
  "opciones": [
   "ser distinta de 0 (y conviene coprima con m)",
   "valer siempre 1",
   "ser igual a h1(k)",
   "devolver números negativos"
  ]
 },
 {
  "id": "b4-11",
  "bloque": 4,
  "nivel": 3,
  "tema": "Peor caso",
  "texto": "En una tabla con encadenamiento, el <strong>peor caso</strong> de búsqueda es…",
  "formato": "opcion",
  "explicacion": "Si todas las claves caen en el mismo cubo, hay que recorrer una lista de n elementos.",
  "opciones": [
   "O(n)",
   "O(1)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b5-01",
  "bloque": 5,
  "nivel": 1,
  "tema": "Definiciones",
  "texto": "En un grafo <strong>dirigido</strong>, las aristas…",
  "formato": "opcion",
  "explicacion": "Una arista u→v no implica v→u.",
  "opciones": [
   "tienen un sentido (van de un vértice a otro)",
   "no tienen peso",
   "forman siempre un árbol",
   "unen tres vértices"
  ]
 },
 {
  "id": "b5-02",
  "bloque": 5,
  "nivel": 1,
  "tema": "Árboles",
  "texto": "Un grafo no dirigido, conexo y sin ciclos tiene 5 vértices. ¿Cuántas aristas tiene?",
  "formato": "texto",
  "explicacion": "Es un árbol: V − 1 aristas.",
  "respuesta": "4",
  "acepta": [
   "4"
  ],
  "ayuda": "Un número"
 },
 {
  "id": "b5-03",
  "bloque": 5,
  "nivel": 1,
  "tema": "Recorridos",
  "texto": "El recorrido en anchura (BFS) usa como estructura auxiliar…",
  "formato": "opcion",
  "explicacion": "La cola procesa primero los vértices más cercanos al origen (por niveles).",
  "opciones": [
   "una cola",
   "una pila",
   "un heap",
   "una tabla hash"
  ]
 },
 {
  "id": "b5-04",
  "bloque": 5,
  "nivel": 1,
  "tema": "Recorridos",
  "texto": "El recorrido en profundidad (DFS) usa…",
  "formato": "opcion",
  "explicacion": "Se avanza lo más profundo posible antes de volver atrás.",
  "opciones": [
   "una pila (o la recursión)",
   "una cola",
   "un heap",
   "un arreglo ordenado"
  ]
 },
 {
  "id": "b5-05",
  "bloque": 5,
  "nivel": 2,
  "tema": "Representación",
  "texto": "Una lista de adyacencia ocupa memoria…",
  "formato": "opcion",
  "explicacion": "Un lugar por vértice más un elemento por arista.",
  "opciones": [
   "O(V + E)",
   "O(V²)",
   "O(E²)",
   "O(V · E)"
  ]
 },
 {
  "id": "b5-06",
  "bloque": 5,
  "nivel": 2,
  "tema": "Representación",
  "texto": "Una matriz de adyacencia ocupa memoria…",
  "formato": "opcion",
  "explicacion": "Una celda por cada par de vértices, haya arista o no.",
  "opciones": [
   "O(V²)",
   "O(V + E)",
   "O(E)",
   "O(V)"
  ]
 },
 {
  "id": "b5-07",
  "bloque": 5,
  "nivel": 2,
  "tema": "BFS",
  "texto": "BFS encuentra el camino con <strong>menos aristas</strong> desde el origen en…",
  "formato": "opcion",
  "explicacion": "Recorre por niveles: primero todos los vértices a 1 arista, luego a 2, etc.",
  "opciones": [
   "grafos no ponderados",
   "grafos con pesos negativos",
   "solo grafos dirigidos",
   "solo árboles"
  ]
 },
 {
  "id": "b5-08",
  "bloque": 5,
  "nivel": 2,
  "tema": "Dijkstra",
  "texto": "El algoritmo de Dijkstra <strong>no</strong> funciona correctamente si hay…",
  "formato": "opcion",
  "explicacion": "Supone que un vértice cerrado ya tiene su distancia final; un peso negativo puede romperlo.",
  "opciones": [
   "aristas con peso negativo",
   "aristas con peso 0",
   "vértices aislados",
   "grafos no dirigidos"
  ]
 },
 {
  "id": "b5-09",
  "bloque": 5,
  "nivel": 3,
  "tema": "Bellman-Ford",
  "texto": "Bellman-Ford sirve, a diferencia de Dijkstra, para…",
  "formato": "opcion",
  "explicacion": "Relaja todas las aristas V − 1 veces; una pasada más que mejore revela un ciclo negativo.",
  "opciones": [
   "grafos con pesos negativos (y detecta ciclos negativos)",
   "grafos más rápidos",
   "árboles de expansión",
   "orden topológico"
  ]
 },
 {
  "id": "b5-10",
  "bloque": 5,
  "nivel": 3,
  "tema": "MST",
  "texto": "Un árbol de expansión mínima de un grafo conexo con V vértices tiene…",
  "formato": "opcion",
  "explicacion": "Es un árbol que conecta todos los vértices con el menor peso total.",
  "opciones": [
   "V − 1 aristas",
   "V aristas",
   "V + 1 aristas",
   "E aristas"
  ]
 },
 {
  "id": "b5-11",
  "bloque": 5,
  "nivel": 3,
  "tema": "Topológico",
  "texto": "Un orden topológico existe si y solo si el grafo dirigido…",
  "formato": "opcion",
  "explicacion": "Con un ciclo, ningún vértice del ciclo puede ir antes que los demás.",
  "opciones": [
   "no tiene ciclos (es un DAG)",
   "es conexo",
   "tiene pesos positivos",
   "es un árbol"
  ]
 },
 {
  "id": "b5-12",
  "bloque": 5,
  "nivel": 3,
  "tema": "Conteo",
  "texto": "¿Cuántas aristas como máximo tiene un grafo simple no dirigido de 6 vértices?",
  "formato": "texto",
  "explicacion": "V(V−1)/2 = 6·5/2 = 15.",
  "respuesta": "15",
  "acepta": [
   "15"
  ],
  "ayuda": "Un número"
 },
 {
  "id": "b5-13",
  "bloque": 5,
  "nivel": 3,
  "tema": "Floyd-Warshall",
  "texto": "La complejidad de Floyd-Warshall (todos los pares) es…",
  "formato": "opcion",
  "explicacion": "Tres bucles anidados sobre los vértices.",
  "opciones": [
   "O(V³)",
   "O(V²)",
   "O(V + E)",
   "O(E log V)"
  ]
 },
 {
  "id": "b5-14",
  "bloque": 5,
  "nivel": 3,
  "tema": "Kruskal",
  "texto": "Para detectar rápido si una arista forma ciclo, Kruskal usa…",
  "formato": "opcion",
  "explicacion": "Si los dos extremos ya están en el mismo conjunto, la arista cerraría un ciclo.",
  "opciones": [
   "Union-Find (conjuntos disjuntos)",
   "una cola de prioridad",
   "un trie",
   "una pila"
  ]
 },
 {
  "id": "b6-01",
  "bloque": 6,
  "nivel": 1,
  "tema": "Búsqueda binaria",
  "texto": "La búsqueda binaria requiere que el arreglo esté…",
  "formato": "opcion",
  "explicacion": "Solo así comparar con el medio permite descartar una mitad.",
  "opciones": [
   "ordenado",
   "vacío",
   "lleno de números pares",
   "formado por una lista enlazada"
  ]
 },
 {
  "id": "b6-02",
  "bloque": 6,
  "nivel": 1,
  "tema": "Búsqueda lineal",
  "texto": "El peor caso de la búsqueda lineal en n elementos es…",
  "formato": "opcion",
  "explicacion": "El elemento está al final o no está: se recorre todo.",
  "opciones": [
   "O(n)",
   "O(1)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b6-03",
  "bloque": 6,
  "nivel": 1,
  "tema": "Burbuja",
  "texto": "El peor caso de ordenar con burbuja (bubble sort) es…",
  "formato": "opcion",
  "explicacion": "Dos bucles anidados que comparan pares adyacentes.",
  "opciones": [
   "O(n²)",
   "O(n)",
   "O(n log n)",
   "O(log n)"
  ]
 },
 {
  "id": "b6-04",
  "bloque": 6,
  "nivel": 2,
  "tema": "Búsqueda binaria",
  "texto": "Aproximadamente, ¿cuántas comparaciones como máximo necesita la búsqueda binaria en un arreglo ordenado de 1000 elementos?",
  "formato": "texto",
  "explicacion": "log₂ 1000 ≈ 9,97 → 10 pasos como máximo.",
  "respuesta": "10",
  "acepta": [
   "10"
  ],
  "ayuda": "Un número"
 },
 {
  "id": "b6-05",
  "bloque": 6,
  "nivel": 2,
  "tema": "Insertion sort",
  "texto": "El <strong>mejor</strong> caso de ordenar por inserción es…",
  "formato": "opcion",
  "explicacion": "Cada elemento se compara una sola vez con su anterior y no se mueve.",
  "opciones": [
   "O(n), cuando el arreglo ya está ordenado",
   "O(n²) siempre",
   "O(log n)",
   "O(n log n)"
  ]
 },
 {
  "id": "b6-06",
  "bloque": 6,
  "nivel": 2,
  "tema": "Selección",
  "texto": "El ordenamiento por selección realiza como máximo…",
  "formato": "opcion",
  "explicacion": "Un intercambio por pasada: coloca el mínimo restante en su lugar.",
  "opciones": [
   "n − 1 intercambios",
   "n² intercambios",
   "n log n intercambios",
   "1 intercambio"
  ]
 },
 {
  "id": "b6-07",
  "bloque": 6,
  "nivel": 2,
  "tema": "Merge sort",
  "texto": "La complejidad del merge sort es…",
  "formato": "opcion",
  "explicacion": "Divide en mitades (log n niveles) y mezcla en O(n) por nivel.",
  "opciones": [
   "O(n log n) en todos los casos",
   "O(n²) en el peor caso",
   "O(n) en el mejor caso",
   "O(log n)"
  ]
 },
 {
  "id": "b6-08",
  "bloque": 6,
  "nivel": 2,
  "tema": "Estabilidad",
  "texto": "Un ordenamiento es <strong>estable</strong> cuando…",
  "formato": "opcion",
  "explicacion": "Importa al ordenar por varios criterios sucesivos.",
  "opciones": [
   "los elementos iguales conservan su orden relativo original",
   "siempre tarda lo mismo",
   "no usa memoria extra",
   "ordena de mayor a menor"
  ]
 },
 {
  "id": "b6-09",
  "bloque": 6,
  "nivel": 3,
  "tema": "Quicksort",
  "texto": "El peor caso de quicksort (O(n²)) ocurre típicamente cuando…",
  "formato": "opcion",
  "explicacion": "Las particiones quedan totalmente desbalanceadas (0 y n−1 elementos).",
  "opciones": [
   "el pivote es siempre el mínimo o el máximo (p. ej. arreglo ya ordenado con pivote en el extremo)",
   "el arreglo tiene elementos repetidos",
   "el arreglo es muy chico",
   "se usa recursión"
  ]
 },
 {
  "id": "b6-10",
  "bloque": 6,
  "nivel": 3,
  "tema": "Merge sort",
  "texto": "¿Cuánta memoria <strong>extra</strong> necesita el merge sort sobre arreglos?",
  "formato": "opcion",
  "explicacion": "Necesita arreglos auxiliares para mezclar las mitades.",
  "opciones": [
   "O(n)",
   "O(1)",
   "O(log n)",
   "O(n²)"
  ]
 },
 {
  "id": "b6-11",
  "bloque": 6,
  "nivel": 3,
  "tema": "Cota inferior",
  "texto": "Cualquier algoritmo de ordenamiento <strong>por comparaciones</strong> necesita, en el peor caso, al menos…",
  "formato": "opcion",
  "explicacion": "Hay n! órdenes posibles y cada comparación da 1 bit: log₂(n!) ≈ n log n.",
  "opciones": [
   "Ω(n log n) comparaciones",
   "Ω(n) comparaciones",
   "Ω(log n) comparaciones",
   "Ω(n²) comparaciones"
  ]
 },
 {
  "id": "b6-12",
  "bloque": 6,
  "nivel": 3,
  "tema": "Heap sort",
  "texto": "Heap sort, aplicado sobre el propio arreglo, usa memoria extra…",
  "formato": "opcion",
  "explicacion": "El heap vive dentro del arreglo y el ordenamiento se hace «en el lugar».",
  "opciones": [
   "O(1)",
   "O(n)",
   "O(n log n)",
   "O(log n)"
  ]
 }
];
