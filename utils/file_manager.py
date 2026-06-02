import os

def crear_carpeta(nombre):
    if not os.path.exists(nombre):
        os.makedirs(nombre)


def evitar_duplicado(path):
    base, ext = os.path.splitext(path)

    contador = 1
    nuevo_path = path

    while os.path.exists(nuevo_path):
        nuevo_path = f"{base} ({contador}){ext}"
        contador += 1

    return nuevo_path