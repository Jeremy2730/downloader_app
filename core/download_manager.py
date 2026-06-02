import os
from datetime import datetime

from utils.file_manager import crear_carpeta


def descargar_video(modulo, url, opciones, base):

    carpeta = os.path.join(base, "videos")

    crear_carpeta(carpeta)

    return modulo.descargar(
        url,
        carpeta,
        opciones
    )


def descargar_audio(modulo, url, opciones, base):

    carpeta = os.path.join(base, "audios")

    crear_carpeta(carpeta)

    return modulo.descargar_audio(
        url,
        carpeta,
        opciones
    )


def descargar_separado(modulo, url, opciones, base):

    carpeta_procesados = os.path.join(
        base,
        "procesados"
    )

    crear_carpeta(carpeta_procesados)


    nombre_carpeta = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    carpeta_destino = os.path.join(
        carpeta_procesados,
        nombre_carpeta
    )

    crear_carpeta(carpeta_destino)

    video_path = modulo.descargar_video_sin_audio(
        url,
        carpeta_destino,
        opciones
    )

    audio_path = modulo.descargar_audio(
        url,
        carpeta_destino,
        opciones
    )

    if video_path:

        ext = os.path.splitext(video_path)[1]

        nuevo_video = os.path.join(
            carpeta_destino,
            f"video{ext}"
        )

        os.rename(video_path, nuevo_video)

    if audio_path:

        ext = os.path.splitext(audio_path)[1]

        nuevo_audio = os.path.join(
            carpeta_destino,
            f"audio{ext}"
        )

        os.rename(audio_path, nuevo_audio)

    return carpeta_destino