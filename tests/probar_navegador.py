"""Prueba de humo en un navegador real: recorre la práctica dinámica y revisa las 5 páginas (sin errores de consola)."""
import os, sys
from playwright.sync_api import sync_playwright
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(RAIZ, "docs")
SALIDA = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
errores = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for esquema in ("light", "dark"):
        ctx = b.new_context(viewport={"width": 1100, "height": 800}, color_scheme=esquema)
        pg = ctx.new_page()
        pg.on("console", lambda m: errores.append(("console", m.text)) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errores.append(("pageerror", str(e))))
        for f in ["index.html", "teoria-2.html", "teoria-3.html", "practica-estatica.html", "practica-dinamica.html"]:
            pg.goto("file://" + os.path.join(DOCS, f))
            ancho = pg.evaluate("document.documentElement.scrollWidth")
            if ancho > 1110: errores.append(("desborde horizontal", f, ancho))
            if esquema == "light" and f in ("index.html", "teoria-2.html", "practica-estatica.html"):
                pg.screenshot(path=f"{SALIDA}/{f[:-5]}_{esquema}.png", full_page=False)
        # flujo dinámico
        pg.goto("file://" + os.path.join(DOCS, "practica-dinamica.html"))
        pg.select_option("#sel-cant", "10")
        pg.click("#btn-empezar")
        n = pg.locator(".pregunta").count()
        if n != 10: errores.append(("preguntas", n))
        # responder: texto aleatorio, y primera opción en radios
        for i in range(n):
            ra = pg.locator(f'#q{i} input[type=radio]')
            if ra.count(): ra.first.check()
            else: pg.fill(f'#q{i} input[type=text]', "1, 2, 3")
        enunciados1 = pg.locator(".enunciado").all_inner_texts()
        pg.once("dialog", lambda d: d.accept())
        pg.click("#btn-corregir")
        if esquema == "light": pg.screenshot(path=f"{SALIDA}/resultados_{esquema}.png", full_page=False)
        if pg.locator(".resultado-item").count() != 10: errores.append(("resultados", pg.locator(".resultado-item").count()))
        if not pg.inner_text("#puntaje").strip(): errores.append("sin puntaje")
        if pg.locator(".resp-correcta").count() != 10: errores.append("faltan respuestas correctas")
        pg.click("#btn-reintentar")
        enunciados2 = pg.locator(".enunciado").all_inner_texts()
        iguales = sum(1 for a, c in zip(enunciados1, enunciados2) if a == c)
        print(esquema, "preguntas iguales en el reintento:", iguales, "de", len(enunciados2))
        if iguales > 2: errores.append(("reintento muy repetido", iguales))
        # autoevaluación: marcar una incorrecta como equivalente
        ctx.close()
    # móvil
    ctx = b.new_context(viewport={"width": 390, "height": 800}, device_scale_factor=2)
    pg = ctx.new_page()
    for f in ["index.html", "teoria-2.html", "practica-dinamica.html", "practica-estatica.html"]:
        pg.goto("file://" + os.path.join(DOCS, f))
        w = pg.evaluate("document.documentElement.scrollWidth")
        if w > 395: errores.append(("móvil desborde", f, w))
    pg.goto("file://" + os.path.join(DOCS, "practica-estatica.html"))
    pg.screenshot(path=f"{SALIDA}/movil_estatica.png")
    # filtros y solución
    pg.goto("file://" + os.path.join(DOCS, "practica-estatica.html"))
    pg.click('[data-filtro-nivel="3"]')
    vis = pg.locator(".ejercicio:visible").count()
    print("ejercicios visibles nivel 3:", vis)
    pg.locator(".ejercicio:visible summary").first.click()
    if not pg.locator(".ejercicio:visible .solucion:visible").count(): errores.append("la solución no se muestra")
    b.close()
print("ERRORES:", errores if errores else "ninguno")
sys.exit(1 if errores else 0)
