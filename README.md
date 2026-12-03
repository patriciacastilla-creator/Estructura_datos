# Estructuras de Datos — sitio de estudio

Sitio estático (HTML + CSS + JavaScript) con teoría, ejemplos en Python y pseudocódigo IB, y dos prácticas.

| Página | Archivo | Contenido |
|---|---|---|
| Teoría 1 | `docs/index.html` | Fundamentos, arreglos, listas, pilas y colas |
| Teoría 2 | `docs/teoria-2.html` | Árboles (ABB, AVL, rojo-negro, heaps, B/B+, tries) y tablas hash |
| Teoría 3 | `docs/teoria-3.html` | Grafos, búsqueda y ordenamiento |
| Práctica dinámica | `docs/practica-dinamica.html` | El alumno escribe; al corregir se ven errores y respuestas correctas; el reintento trae otras preguntas |
| Práctica estática | `docs/practica-estatica.html` | 46 ejercicios graduales; la solución está oculta tras «Mostrar solución» |

## Publicar en GitHub Pages
1. Subí todo el contenido de esta carpeta al repositorio (rama `main`).
2. En GitHub: **Settings → Pages → Build and deployment → Deploy from a branch → Branch: `main`, carpeta `/docs`** → Save.
3. En un minuto el sitio queda en `https://<usuario>.github.io/<repositorio>/`.

## Regenerar el sitio (opcional, requiere Python 3.10+)
```
python3 generador/build.py
```
Los ejemplos de código de la teoría se **ejecutan** al generar: la salida que se ve en la página es la salida real.
Las soluciones de la práctica estática se calculan con `generador/estructuras.py`.

## Verificaciones incluidas
```
python3 -I tests/test_estructuras.py   # pruebas de las implementaciones de referencia en Python
python3 -I tests/cruzar_js.py          # compara docs/assets/algos.js con Python (55.500 casos; requiere Node)
node tests/probar_quiz.js              # prueba todas las plantillas y configuraciones de la práctica dinámica
python3 tests/probar_navegador.py /tmp # prueba de humo en navegador (requiere playwright)
```

## Estructura
```
docs/                 sitio publicado (HTML, assets/style.css, algos.js, quiz.js, banco.js)
generador/            código Python que genera el sitio
  estructuras.py      implementaciones de referencia
  teoria_1/2/3.py     contenido de la teoría
  banco.py            preguntas fijas de la práctica dinámica
  ejercicios_estaticos.py
tests/
```
Para agregar preguntas fijas: editá `generador/banco.py` y regenerá. Para agregar plantillas con datos al azar: `docs/assets/quiz.js` (función `P(...)`).
