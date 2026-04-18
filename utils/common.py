import os

def evitar_duplicado(path):
    base, ext = os.path.splitext(path)
    contador = 1

    nuevo_path = path
    while os.path.exists(nuevo_path):
        nuevo_path = f"{base} ({contador}){ext}"
        contador += 1

    return nuevo_path


def obtener_ffmpeg():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_dir, "ffmpeg", "bin", "ffmpeg.exe")