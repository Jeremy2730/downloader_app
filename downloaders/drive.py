"""
Funciones específicas de Google Drive.
"""

from utils.drive_utils import (
    extraer_drive_id,
    construir_link_directo
)


def preparar_url_drive(url):
    """
    Convierte links compartidos de Drive
    en links de descarga directa.
    """

    file_id = extraer_drive_id(url)

    if not file_id:
        print("⚠️ No se pudo extraer ID de Drive")
        return url

    print("☁️ Detectado Google Drive")

    return construir_link_directo(file_id)