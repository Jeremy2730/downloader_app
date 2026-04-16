import os

def crear_carpeta(nombre):
    if not os.path.exists(nombre):
        os.makedirs(nombre)