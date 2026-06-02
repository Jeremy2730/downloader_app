import os

from utils.file_manager import crear_carpeta
from utils.audio_extractor import separar_audio_video
from utils.video_tools import (
    convertir_resolucion,
    unir_video_audio
)


def separar(video, base):

    carpeta = os.path.join(
        base,
        "procesados"
    )

    crear_carpeta(carpeta)

    return separar_audio_video(
        video,
        carpeta
    )


def convertir(video):

    print("1) 1080p")
    print("2) 720p")
    print("3) 480p")

    op = input("Elige resolución: ")

    resoluciones = {
        "1": (1920, 1080),
        "2": (1280, 720),
        "3": (854, 480),
    }

    w, h = resoluciones.get(
        op,
        (1280, 720)
    )

    nombre, ext = os.path.splitext(video)

    salida = f"{nombre}_convertido{ext}"

    convertir_resolucion(
        video,
        salida,
        w,
        h
    )

    return salida


def unir(video, audio):

    nombre, ext = os.path.splitext(video)

    salida = f"{nombre}_final{ext}"

    unir_video_audio(
        video,
        audio,
        salida
    )

    return salida


def unir_desde_carpeta(carpeta):

    video = None
    audio = None

    for archivo in os.listdir(carpeta):

        ruta = os.path.join(carpeta, archivo)

        if archivo.startswith("video"):
            video = ruta

        elif archivo.startswith("audio"):
            audio = ruta

    print("VIDEO:", video)
    print("AUDIO:", audio)

    if not video:
        raise Exception("No se encontró video")

    if not audio:
        raise Exception("No se encontró audio")

    return unir(video, audio)