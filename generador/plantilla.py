"""Utilidades para escribir el contenido: bloques HTML y ejemplos de código ejecutados."""
import contextlib
import io
import textwrap
from html import escape

EJEMPLOS = []       # (id, código Python, salida real) — se ejecutan al construir
_NAMESPACES = {}


def _ejecutar(id_, py, usa):
    ns = {"__name__": "__ejemplo__"}
    for previo in usa:
        ns.update(_NAMESPACES[previo])
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida):
        exec(compile(py, f"<ejemplo {id_}>", "exec"), ns)
    _NAMESPACES[id_] = {k: v for k, v in ns.items() if not k.startswith("__")}
    return salida.getvalue().rstrip("\n")


def codigo(id_, py, ib=None, usa=(), mostrar_salida=True, titulo=None):
    """Ejemplo con Python (ejecutado de verdad) y, opcionalmente, pseudocódigo IB."""
    py = textwrap.dedent(py).strip("\n")
    salida = _ejecutar(id_, py, usa)
    EJEMPLOS.append((id_, py, salida))
    partes = [f'<div class="par-codigo"><div><div class="etq">Python</div><pre><code>{escape(py)}</code></pre></div>']
    if ib:
        ib = textwrap.dedent(ib).strip("\n")
        partes.append(f'<div><div class="etq etq-ib">Pseudocódigo (estilo IB)</div><pre><code>{escape(ib)}</code></pre></div>')
    partes.append("</div>")
    if mostrar_salida and salida:
        partes.append(f'<div class="salida"><div class="etq">Salida al ejecutarlo</div><pre><code>{escape(salida)}</code></pre></div>')
    cab = f'<p class="titulo-ej"><strong>{titulo}</strong></p>' if titulo else ""
    return cab + "".join(partes)


def solo_ib(ib, titulo=None):
    ib = textwrap.dedent(ib).strip("\n")
    cab = f'<p class="titulo-ej"><strong>{titulo}</strong></p>' if titulo else ""
    return cab + f'<div class="etq etq-ib">Pseudocódigo (estilo IB)</div><pre><code>{escape(ib)}</code></pre>'


def p(texto):
    return f"<p>{texto}</p>"


def lista(*items, ordenada=False):
    tag = "ol" if ordenada else "ul"
    return f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>"


def definicion(termino, texto):
    return f'<div class="definicion"><strong>{termino}.</strong> {texto}</div>'


def nota(texto, titulo="Observación"):
    return f'<div class="nota"><strong>{titulo}.</strong> {texto}</div>'


def hilo(texto):
    """Recuadro del hilo conductor (la biblioteca universitaria)."""
    return f'<div class="hilo"><span class="etq-hilo">Hilo conductor: la biblioteca</span>{texto}</div>'


def profundizar(titulo, contenido):
    return f'<details class="profundizar"><summary>Para profundizar: {titulo}</summary>{contenido}</details>'


def figura(svg, leyenda):
    return f'<figure>{svg}<figcaption>{leyenda}</figcaption></figure>'


def tabla(encabezados, filas, clase=""):
    h = "".join(f"<th>{c}</th>" for c in encabezados)
    cuerpo = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in fila) + "</tr>" for fila in filas)
    return f'<div class="tabla-wrap"><table class="{clase}"><thead><tr>{h}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


def seccion(id_, titulo, *partes):
    return (id_, titulo, "".join(partes))


def mat(expr):
    """Notación matemática inline sencilla (sin dependencias externas)."""
    return f'<span class="mat">{expr}</span>'
