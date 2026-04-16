import re
import unicodedata

def limpiar_nombre(nombre):
    # eliminar emojis y caracteres raros
    nombre = unicodedata.normalize('NFKD', nombre)
    nombre = nombre.encode('ascii', 'ignore').decode('ascii')

    # quitar caracteres inválidos de Windows
    nombre = re.sub(r'[\\/*?:"<>|]', "", nombre)

    # opcional: limitar longitud
    return nombre[:100]