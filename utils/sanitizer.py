import os
import re
import unicodedata


def limpiar_nombre(nombre):

    base, ext = os.path.splitext(nombre)

    # eliminar emojis y caracteres raros
    base = unicodedata.normalize('NFKD', base)
    base = base.encode('ascii', 'ignore').decode('ascii')

    # quitar caracteres inválidos de Windows
    base = re.sub(r'[\\/*?:"<>|]', "", base)

    # limitar solo el nombre
    base = base[:80]

    return f"{base}{ext}"