"""
Lógica específica de Instagram.
"""

from downloaders import generic


def descargar(url, carpeta, opciones):
    return generic.descargar(
        url,
        carpeta,
        opciones
    )


def descargar_audio(url, carpeta, opciones):
    return generic.descargar_audio(
        url,
        carpeta,
        opciones
    )