"""
Genera el sitio estático en ../docs (GitHub Pages: "Deploy from a branch" -> /docs).

Uso:  python3 generador/build.py
Todo ejemplo de código Python de la teoría se EJECUTA al construir; si falla, el
sitio no se genera. Las soluciones de la práctica estática se calculan con
estructuras.py. El banco de la práctica dinámica se exporta a assets/banco.js.
"""
import json
import os
import sys
from html import escape

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
DOCS = os.path.join(RAIZ, "docs")
sys.path.insert(0, AQUI)

import plantilla  # noqa: E402
import teoria_1  # noqa: E402
import teoria_2  # noqa: E402
import teoria_3  # noqa: E402
import ejercicios_estaticos  # noqa: E402
import banco  # noqa: E402

TITULO_SITIO = "Estructuras de Datos"

PAGINAS = [
    ("index.html", "Teoría 1", "Fundamentos y estructuras lineales"),
    ("teoria-2.html", "Teoría 2", "Árboles, montículos y tablas hash"),
    ("teoria-3.html", "Teoría 3", "Grafos, búsqueda y ordenamiento"),
    ("practica-dinamica.html", "Práctica dinámica", "Autoevaluación con preguntas que cambian"),
    ("practica-estatica.html", "Práctica estática", "Ejercicios graduales con solución"),
]


def nav(actual):
    enlaces = []
    for archivo, corto, _ in PAGINAS:
        cur = ' aria-current="page"' if archivo == actual else ""
        enlaces.append(f'<a href="{archivo}"{cur}>{corto}</a>')
    return "".join(enlaces)


def anterior_siguiente(actual):
    i = [a for a, _, _ in PAGINAS].index(actual)
    partes = []
    if i > 0:
        a, c, d = PAGINAS[i - 1]
        partes.append(f'<a href="{a}">← {c}: {d}</a>')
    if i < len(PAGINAS) - 1:
        a, c, d = PAGINAS[i + 1]
        partes.append(f'<a href="{a}">{c}: {d} →</a>')
    return '<p style="display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin-top:3rem">' + " ".join(partes) + "</p>"


def pagina(archivo, titulo, cuerpo, indice_html="", extra_head="", extra_scripts="", una_columna=False):
    aside = f'<aside class="indice" aria-label="Índice de la página">{indice_html}</aside>' if indice_html else ""
    clase = "contenedor" + (" una-columna" if (una_columna or not indice_html) else "")
    html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titulo)} · {TITULO_SITIO}</title>
<meta name="description" content="Curso de estructuras de datos: teoría con ejemplos en Python y pseudocódigo IB, y prácticas graduales.">
<link rel="stylesheet" href="assets/style.css">
{extra_head}
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera"><div class="cabecera-interior">
<a class="marca" href="index.html">{TITULO_SITIO}</a>
<nav class="principal" aria-label="Principal">{nav(archivo)}</nav>
</div></header>
<div class="{clase}">
{aside}
<main id="contenido">
{cuerpo}
{anterior_siguiente(archivo)}
</main>
</div>
<footer class="pie">Material de estudio · los ejemplos de Python de la teoría se ejecutan al generar el sitio.</footer>
{extra_scripts}
</body>
</html>
"""
    with open(os.path.join(DOCS, archivo), "w", encoding="utf-8") as f:
        f.write(html)


def construir_teoria(archivo, modulo):
    indice = ['<h2>En esta página</h2><ol>']
    cuerpo = [f'<h1>{escape(modulo.TITULO)}</h1><p class="bajada">{modulo.BAJADA}</p>', modulo.INTRO]
    for num, titulo_bloque, secciones in modulo.BLOQUES:
        indice.append(f'<li class="grupo"><a href="#bloque-{num}">Bloque {num} · {escape(titulo_bloque)}</a></li>')
        cuerpo.append(f'<h2 id="bloque-{num}">Bloque {num} · {escape(titulo_bloque)}</h2>')
        for id_, titulo, html in secciones:
            indice.append(f'<li><a href="#{id_}">{escape(titulo)}</a></li>')
            cuerpo.append(f'<section aria-labelledby="h-{id_}"><h3 id="{id_}"><span id="h-{id_}">{escape(titulo)}</span></h3>{html}</section>')
    indice.append("</ol>")
    pagina(archivo, modulo.TITULO, "\n".join(cuerpo), "".join(indice))


def construir_dinamica():
    with open(os.path.join(AQUI, "plantilla_dinamica.html"), encoding="utf-8") as f:
        cuerpo = f.read()
    cuerpo = cuerpo.replace("{{BLOQUES}}", "".join(
        f'<option value="{n}">Bloque {n} · {escape(t)}</option>' for n, t in banco.BLOQUES))
    scripts = '<script src="assets/algos.js"></script><script src="assets/banco.js"></script><script src="assets/quiz.js"></script>'
    pagina("practica-dinamica.html", "Práctica dinámica", cuerpo, extra_scripts=scripts, una_columna=True)


def construir_estatica():
    ejercicios = ejercicios_estaticos.construir()
    filtros_nivel = "".join(
        f'<button type="button" data-filtro-nivel="{n}" aria-pressed="false">Nivel {n}</button>' for n in (1, 2, 3))
    filtros_bloque = "".join(
        f'<button type="button" data-filtro-bloque="{n}" aria-pressed="false">Bloque {n}</button>' for n, _ in banco.BLOQUES)
    items = []
    for e in ejercicios:
        items.append(
            f'<article class="ejercicio" data-nivel="{e["nivel"]}" data-bloque="{e["bloque"]}">'
            f'<h3>Ejercicio {e["num"]} <span class="etiqueta nivel{e["nivel"]}">Nivel {e["nivel"]}</span> '
            f'<span class="etiqueta">Bloque {e["bloque"]} · {escape(e["tema"])}</span></h3>'
            f'<div class="consigna">{e["consigna"]}</div>'
            f'<details><summary>Mostrar solución</summary><div class="solucion">{e["solucion"]}</div></details></article>'
        )
    cuerpo = f"""
<h1>Práctica estática</h1>
<p class="bajada">Ejercicios con consigna y solución desarrollada. Intentá resolver cada uno en papel antes de abrir la solución.</p>
<div class="bloque-intro">
<p><strong>Cómo está organizada.</strong> {len(ejercicios)} ejercicios en tres niveles que repiten los mismos temas con complejidad creciente:
<strong>nivel 1</strong> (conceptos y casos pequeños), <strong>nivel 2</strong> (ejecutar el algoritmo paso a paso) y
<strong>nivel 3</strong> (análisis, comparación y diseño). Las soluciones se calcularon ejecutando las implementaciones de referencia en Python.</p>
</div>
<div class="panel"><div class="filtros" role="group" aria-label="Filtros">
<button type="button" data-filtro-nivel="0" aria-pressed="true">Todos los niveles</button>{filtros_nivel}
</div><div class="filtros" style="margin-top:.6rem" role="group" aria-label="Filtros por bloque">
<button type="button" data-filtro-bloque="0" aria-pressed="true">Todos los bloques</button>{filtros_bloque}</div>
<p class="progreso" id="contador" aria-live="polite"></p></div>
{"".join(items)}
"""
    script = """<script>
(function(){
  var nivel=0, bloque=0;
  function aplicar(){
    var n=0;
    document.querySelectorAll('.ejercicio').forEach(function(e){
      var ok=(!nivel||e.dataset.nivel==nivel)&&(!bloque||e.dataset.bloque==bloque);
      e.hidden=!ok; if(ok)n++;
    });
    document.getElementById('contador').textContent=n+' ejercicio'+(n===1?'':'s')+' visible'+(n===1?'':'s');
  }
  function marcar(attr,valor){
    document.querySelectorAll('['+attr+']').forEach(function(b){
      b.setAttribute('aria-pressed', b.getAttribute(attr)==valor?'true':'false');
    });
  }
  document.addEventListener('click',function(ev){
    var b=ev.target.closest('button'); if(!b)return;
    if(b.hasAttribute('data-filtro-nivel')){nivel=+b.getAttribute('data-filtro-nivel');marcar('data-filtro-nivel',nivel);aplicar();}
    if(b.hasAttribute('data-filtro-bloque')){bloque=+b.getAttribute('data-filtro-bloque');marcar('data-filtro-bloque',bloque);aplicar();}
  });
  aplicar();
})();
</script>"""
    pagina("practica-estatica.html", "Práctica estática", cuerpo, extra_scripts=script, una_columna=True)
    return len(ejercicios)


def exportar_banco():
    datos = banco.exportar()
    with open(os.path.join(DOCS, "assets", "banco.js"), "w", encoding="utf-8") as f:
        f.write("window.BANCO = " + json.dumps(datos, ensure_ascii=False, indent=1) + ";\n")
    return len(datos)


def main():
    os.makedirs(os.path.join(DOCS, "assets"), exist_ok=True)
    construir_teoria("index.html", teoria_1)
    construir_teoria("teoria-2.html", teoria_2)
    construir_teoria("teoria-3.html", teoria_3)
    n_banco = exportar_banco()
    construir_dinamica()
    n_ej = construir_estatica()
    # .nojekyll evita que GitHub Pages procese los archivos con Jekyll
    open(os.path.join(DOCS, ".nojekyll"), "w").close()
    print(f"Sitio generado en {DOCS}")
    print(f"  ejemplos de código ejecutados: {len(plantilla.EJEMPLOS)}")
    print(f"  preguntas fijas del banco: {n_banco}")
    print(f"  ejercicios estáticos: {n_ej}")


if __name__ == "__main__":
    main()
