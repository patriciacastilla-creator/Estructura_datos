"""Generación de diagramas SVG (se estilizan con las variables CSS del sitio)."""
import math
from html import escape

R = 17          # radio de los nodos
DX = 44         # separación horizontal entre nodos (inorden)
DY = 58         # separación vertical entre niveles


def _envolver(ancho, alto, cuerpo, titulo):
    return (
        f'<svg class="dibujo" viewBox="0 0 {ancho} {alto}" role="img" '
        f'aria-label="{escape(titulo)}" xmlns="http://www.w3.org/2000/svg">'
        f"<title>{escape(titulo)}</title>{cuerpo}</svg>"
    )


# ---------------------------------------------------------------------- ÁRBOLES
def svg_arbol(raiz, titulo="Árbol binario", resaltar=(), colores=False, etiqueta_extra=None):
    """Dibuja un árbol binario. colores=True pinta nodos rojo-negro."""
    if raiz is None:
        return _envolver(120, 40, '<text class="txt" x="60" y="25" text-anchor="middle">(árbol vacío)</text>', titulo)
    pos, contador = {}, [0]

    def asignar(n, prof):
        if n is None:
            return
        asignar(n.izq, prof + 1)
        pos[id(n)] = (contador[0], prof)
        contador[0] += 1
        asignar(n.der, prof + 1)
    asignar(raiz, 0)
    maxprof = max(p for _, p in pos.values())
    ancho = max(contador[0] * DX + 20, 90) + (30 if etiqueta_extra is not None else 0)
    alto = (maxprof + 1) * DY + 20
    aristas, nodos = [], []

    def xy(n):
        i, p = pos[id(n)]
        return 10 + DX // 2 + i * DX, 18 + R + p * DY - 10

    def dibujar(n):
        if n is None:
            return
        x, y = xy(n)
        for h in (n.izq, n.der):
            if h is not None:
                x2, y2 = xy(h)
                aristas.append(f'<line class="arista" x1="{x}" y1="{y}" x2="{x2}" y2="{y2}"/>')
        clase = "nodo"
        if colores:
            clase += " rojo" if n.color == "R" else " negro"
        if n.v in resaltar:
            clase += " resaltado"
        nodos.append(
            f'<g class="{clase}"><circle cx="{x}" cy="{y}" r="{R}"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle">{escape(str(n.v))}</text></g>'
        )
        if etiqueta_extra is not None:
            e = etiqueta_extra(n)
            if e is not None:
                nodos.append(f'<text class="extra" x="{x + R + 2}" y="{y - R + 6}">{escape(str(e))}</text>')
        dibujar(n.izq)
        dibujar(n.der)
    dibujar(raiz)
    return _envolver(ancho, alto, "".join(aristas) + "".join(nodos), titulo)


def svg_arbol_general(estructura, titulo="Árbol general"):
    """Árbol n-ario dado como (etiqueta, [hijos...]) anidados."""
    hojas = [0]
    pos = {}

    def asignar(t, prof, ruta):
        etiqueta, hijos = t
        if not hijos:
            x = hojas[0]
            hojas[0] += 1
        else:
            xs = [asignar(h, prof + 1, ruta + (i,)) for i, h in enumerate(hijos)]
            x = sum(xs) / len(xs)
        pos[ruta] = (x, prof, etiqueta)
        return x
    asignar(estructura, 0, ())
    maxprof = max(p for _, p, _ in pos.values())
    # las etiquetas largas (≈ 8,5 px por carácter) no deben quedar cortadas en los bordes
    medio = lambda et: max(R, 4.5 * len(str(et)) + 4)
    DX = max(globals()['DX'], int(2 * max(medio(et) for _, _, et in pos.values())) + 14)
    ox = max(0, max(medio(et) + 4 - (10 + DX // 2 + x * DX) for x, _, et in pos.values()))
    der = max(10 + DX // 2 + x * DX + medio(et) + 4 for x, _, et in pos.values())
    ancho = int(max(hojas[0] * DX + 20, 90, der + ox))
    alto = (maxprof + 1) * DY + 20
    aristas, nodos = [], []
    for ruta, (x, prof, et) in pos.items():
        px, py = ox + 10 + DX // 2 + x * DX, 18 + R + prof * DY - 10
        if ruta:
            qx, qy, _ = pos[ruta[:-1]]
            qx, qy = ox + 10 + DX // 2 + qx * DX, 18 + R + qy * DY - 10
            aristas.append(f'<line class="arista" x1="{qx}" y1="{qy}" x2="{px}" y2="{py}"/>')
        r = max(R, 4.5 * len(str(et)))
        forma = (f'<circle cx="{px}" cy="{py}" r="{R}"/>' if len(str(et)) <= 3 else
                 f'<rect x="{px - r - 4}" y="{py - R}" width="{2 * r + 8}" height="{2 * R}" rx="{R}"/>')
        nodos.append(f'<g class="nodo">{forma}<text x="{px}" y="{py + 5}" text-anchor="middle">{escape(str(et))}</text></g>')
    return _envolver(ancho, alto, "".join(aristas) + "".join(nodos), titulo)


def svg_btree(niveles, titulo="Árbol B"):
    """niveles: lista de niveles, cada uno lista de listas de claves."""
    celda, sep, alto_nodo = 30, 14, 30
    anchos = [[len(n) * celda for n in nivel] for nivel in niveles]
    total = max(sum(a) + sep * (len(a) - 1) for a in anchos)
    ancho = total + 20
    cuerpo = []
    for d, nivel in enumerate(niveles):
        suma = sum(anchos[d]) + sep * (len(nivel) - 1)
        x = 10 + (total - suma) / 2
        y = 10 + d * 62
        for k, nodo in enumerate(nivel):
            w = anchos[d][k]
            cuerpo.append(f'<rect class="caja" x="{x}" y="{y}" width="{w}" height="{alto_nodo}" rx="3"/>')
            for j, clave in enumerate(nodo):
                cx = x + j * celda + celda / 2
                if j:
                    cuerpo.append(f'<line class="arista" x1="{x + j * celda}" y1="{y}" x2="{x + j * celda}" y2="{y + alto_nodo}"/>')
                cuerpo.append(f'<text class="txt" x="{cx}" y="{y + 20}" text-anchor="middle">{escape(str(clave))}</text>')
            x += w + sep
    # conexiones padre -> hijos (reparto por orden)
    for d in range(len(niveles) - 1):
        hijo_i = 0
        for k, nodo in enumerate(niveles[d]):
            suma = sum(anchos[d]) + sep * (len(niveles[d]) - 1)
            x0 = 10 + (total - suma) / 2 + sum(anchos[d][:k]) + sep * k
            for j in range(len(nodo) + 1):
                if hijo_i >= len(niveles[d + 1]):
                    break
                sh = sum(anchos[d + 1]) + sep * (len(niveles[d + 1]) - 1)
                hx = 10 + (total - sh) / 2 + sum(anchos[d + 1][:hijo_i]) + sep * hijo_i + anchos[d + 1][hijo_i] / 2
                px = x0 + j * celda
                cuerpo.insert(0, f'<line class="arista" x1="{px}" y1="{10 + d * 62 + alto_nodo}" x2="{hx}" y2="{10 + (d + 1) * 62}"/>')
                hijo_i += 1
    alto = len(niveles) * 62 + 10
    return _envolver(ancho, alto, "".join(cuerpo), titulo)


# ------------------------------------------------------------------------ GRAFOS
def svg_grafo(nodos, aristas, dirigido=False, resaltar=(), posiciones=None, titulo="Grafo", radio=120):
    """aristas: (u, v) o (u, v, peso). posiciones: {nodo: (x, y)} opcional."""
    n = len(nodos)
    if posiciones is None:
        posiciones = {}
        c = radio + 30
        for i, u in enumerate(nodos):
            ang = -math.pi / 2 + 2 * math.pi * i / n
            posiciones[u] = (c + radio * math.cos(ang), c + radio * math.sin(ang))
        ancho = alto = 2 * c
    else:
        ancho = max(x for x, _ in posiciones.values()) + 40
        alto = max(y for _, y in posiciones.values()) + 40
    marc = (
        '<defs><marker id="flecha" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path class="punta" d="M1 1 L9 5 L1 9 z"/></marker></defs>'
        if dirigido else ""
    )
    cuerpo = [marc]
    res = {tuple(sorted(e[:2])) if not dirigido else tuple(e[:2]) for e in resaltar}
    for e in aristas:
        u, v = e[0], e[1]
        x1, y1 = posiciones[u]
        x2, y2 = posiciones[v]
        d = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        ini = (x1 + ux * R, y1 + uy * R)
        fin = (x2 - ux * (R + (3 if dirigido else 0)), y2 - uy * (R + (3 if dirigido else 0)))
        clave = tuple(sorted((u, v))) if not dirigido else (u, v)
        clase = "arista resaltada" if clave in res else "arista"
        mk = ' marker-end="url(#flecha)"' if dirigido else ""
        cuerpo.append(f'<line class="{clase}" x1="{ini[0]:.1f}" y1="{ini[1]:.1f}" x2="{fin[0]:.1f}" y2="{fin[1]:.1f}"{mk}/>')
        if len(e) > 2:
            mx, my = (x1 + x2) / 2 - uy * 11, (y1 + y2) / 2 + ux * 11
            cuerpo.append(f'<text class="peso" x="{mx:.1f}" y="{my + 4:.1f}" text-anchor="middle">{escape(str(e[2]))}</text>')
    for u in nodos:
        x, y = posiciones[u]
        cuerpo.append(
            f'<g class="nodo"><circle cx="{x:.1f}" cy="{y:.1f}" r="{R}"/>'
            f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle">{escape(str(u))}</text></g>'
        )
    return _envolver(int(ancho), int(alto), "".join(cuerpo), titulo)


# ---------------------------------------------------------------- ARREGLOS / LISTAS
def svg_arreglo(valores, resaltar=(), titulo="Arreglo", indices=True, vacios=0):
    w, h = 44, 34
    ancho = (len(valores) + vacios) * w + 20
    cuerpo = []
    for i, v in enumerate(list(valores) + [None] * vacios):
        x = 10 + i * w
        clase = "caja resaltado" if i in resaltar else "caja"
        cuerpo.append(f'<rect class="{clase}" x="{x}" y="10" width="{w}" height="{h}"/>')
        if v is not None:
            cuerpo.append(f'<text class="txt" x="{x + w / 2}" y="32" text-anchor="middle">{escape(str(v))}</text>')
        if indices:
            cuerpo.append(f'<text class="indice" x="{x + w / 2}" y="{h + 26}" text-anchor="middle">{i}</text>')
    return _envolver(ancho, h + 34, "".join(cuerpo), titulo)


def svg_lista(valores, doble=False, circular=False, titulo="Lista enlazada"):
    sep, h, puntero = 30, 34, 22
    # el ancho de cada caja se ajusta al texto (≈ 8,5 px por carácter) para que nada se salga
    ws = [max(66, int(8.5 * len(str(v))) + puntero + 16) for v in valores]
    xs, x = [], 20
    for w in ws:
        xs.append(x)
        x += w + sep
    ancho = x - sep + 20
    cuerpo = ['<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
              'orient="auto-start-reverse"><path class="punta" d="M1 1 L9 5 L1 9 z"/></marker></defs>']
    y = 36 if circular else 14
    for i, v in enumerate(valores):
        x, w = xs[i], ws[i]
        cuerpo.append(f'<rect class="caja" x="{x}" y="{y}" width="{w}" height="{h}"/>')
        cuerpo.append(f'<line class="arista" x1="{x + w - puntero}" y1="{y}" x2="{x + w - puntero}" y2="{y + h}"/>')
        cuerpo.append(f'<text class="txt" x="{x + (w - puntero) / 2}" y="{y + 22}" text-anchor="middle">{escape(str(v))}</text>')
        if i < len(valores) - 1:
            cuerpo.append(f'<line class="arista" x1="{x + w - puntero / 2}" y1="{y + h / 2}" x2="{xs[i + 1]}" y2="{y + h / 2}" marker-end="url(#fl)"/>')
            if doble:
                cuerpo.append(f'<line class="arista" x1="{xs[i + 1]}" y1="{y + h / 2 + 8}" x2="{x + w}" y2="{y + h / 2 + 8}" marker-end="url(#fl)"/>')
        elif not circular:
            cuerpo.append(f'<text class="txt" x="{x + w - puntero / 2}" y="{y + 22}" text-anchor="middle">∅</text>')
    if circular:
        x0 = xs[0] + puntero / 2
        xf = xs[-1] + ws[-1] - puntero / 2
        cuerpo.append(f'<path class="arista" fill="none" d="M{xf} {y + h} V{y + h + 16} H{x0} V{y + h}" marker-end="url(#fl)"/>')
    alto = y + h + (30 if circular else 16)
    return _envolver(int(ancho), alto, "".join(cuerpo), titulo)


def svg_pila(valores, titulo="Pila"):
    """valores de la base hacia la cima."""
    w, h = 90, 30
    n = len(valores)
    cuerpo = []
    for i, v in enumerate(valores):
        y = 10 + (n - 1 - i) * h
        cuerpo.append(f'<rect class="caja{" resaltado" if i == n - 1 else ""}" x="40" y="{y}" width="{w}" height="{h}"/>')
        cuerpo.append(f'<text class="txt" x="{40 + w / 2}" y="{y + 20}" text-anchor="middle">{escape(str(v))}</text>')
    cuerpo.append(f'<text class="indice" x="{40 + w + 10}" y="{10 + 18}">← cima</text>')
    return _envolver(40 + w + 90, n * h + 20, "".join(cuerpo), titulo)


def svg_cola(valores, titulo="Cola"):
    """valores del frente hacia el final."""
    w, h = 50, 34
    cuerpo = [f'<text class="indice" x="10" y="14">frente</text>',
              f'<text class="indice" x="{10 + len(valores) * w - 30}" y="14">final</text>']
    for i, v in enumerate(valores):
        x = 10 + i * w
        cuerpo.append(f'<rect class="caja" x="{x}" y="22" width="{w}" height="{h}"/>')
        cuerpo.append(f'<text class="txt" x="{x + w / 2}" y="44" text-anchor="middle">{escape(str(v))}</text>')
    return _envolver(len(valores) * w + 30, 70, "".join(cuerpo), titulo)


def svg_tabla_hash(tabla, titulo="Tabla hash"):
    """tabla: lista de None/valor (abierto) o lista de listas (encadenado)."""
    h, w = 30, 54
    cuerpo = []
    for i, c in enumerate(tabla):
        y = 10 + i * (h + 4)
        cuerpo.append(f'<text class="indice" x="22" y="{y + 20}" text-anchor="middle">{i}</text>')
        cuerpo.append(f'<rect class="caja" x="36" y="{y}" width="{w}" height="{h}"/>')
        if isinstance(c, list):
            cuerpo.append(f'<text class="txt" x="{36 + w + 10}" y="{y + 20}">{escape(" → ".join(str(x) for x in c)) if c else ""}</text>')
        elif c is not None:
            cuerpo.append(f'<text class="txt" x="{36 + w / 2}" y="{y + 20}" text-anchor="middle">{escape(str(c))}</text>')
    ancho = 36 + w + 200 if tabla and isinstance(tabla[0], list) else 36 + w + 20
    return _envolver(ancho, len(tabla) * (h + 4) + 16, "".join(cuerpo), titulo)
