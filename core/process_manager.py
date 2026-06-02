from utils.file_manager import crear_carpeta
from utils.video_tools import procesar_desde_carpeta

import os


def procesar_automatico(base):

    carpeta_input = os.path.join(
        os.getcwd(),
        "procesar"
    )

    carpeta_output = os.path.join(
        base,
        "procesados"
    )

    crear_carpeta(carpeta_output)

    return procesar_desde_carpeta(
        carpeta_input,
        carpeta_output
    )