import yt_dlp
import os
import traceback
from utils.sanitizer import limpiar_nombre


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
    return os.path.join(base_dir, "ffmpeg", "bin")


def descargar(url, carpeta, opciones=None):
    try:
        ffmpeg_path = obtener_ffmpeg()

        base_dir = os.path.dirname(os.path.dirname(__file__))
        cookies_path = os.path.join(base_dir, "cookies", "cookies.txt")

        ydl_opts = {
            'ffmpeg_location': ffmpeg_path,
            'format': 'bv*+ba/best',
            'outtmpl': f'{carpeta}/%(title).100s.%(ext)s',
            'noplaylist': True,

            'cookiefile': cookies_path if os.path.exists(cookies_path) else None,

            'quiet': True,
            'no_warnings': True,

            'http_headers': {
                'User-Agent': 'Mozilla/5.0'
            },
        }

        if opciones:
            ydl_opts.update(opciones)

        # 📌 archivos antes de descargar
        antes = set(os.listdir(carpeta)) if os.path.exists(carpeta) else set()

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # 📌 archivos después
        despues = set(os.listdir(carpeta))

        nuevos = list(despues - antes)

        if not nuevos:
            raise Exception("No se encontró archivo descargado")

        archivo_final = os.path.join(carpeta, nuevos[0])

        # limpiar nombre
        base = os.path.basename(archivo_final)
        nuevo_nombre = limpiar_nombre(base)

        nuevo_path = os.path.join(carpeta, nuevo_nombre)
        nuevo_path = evitar_duplicado(nuevo_path)

        os.rename(archivo_final, nuevo_path)

        return nuevo_path

    except Exception as e:
        traceback.print_exc()
        raise e


def descargar_audio(url, carpeta, opciones=None):
    try:
        ffmpeg_path = obtener_ffmpeg()

        ydl_opts = {
            'ffmpeg_location': ffmpeg_path,
            'format': 'bestaudio/best',
            'outtmpl': f'{carpeta}/%(title).100s.%(ext)s',
            'noplaylist': True,
            'quiet': True,
            'no_warnings': True,

            # 🔥 ESTA LÍNEA ES LA CLAVE
            'keepvideo': False,

            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        if opciones:
            ydl_opts.update(opciones)

        antes = set(os.listdir(carpeta)) if os.path.exists(carpeta) else set()

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        despues = set(os.listdir(carpeta))
        nuevos = list(despues - antes)

        if not nuevos:
            raise Exception("No se encontró audio descargado")

        archivo_final = os.path.join(carpeta, nuevos[0])

        # limpiar nombre
        base = os.path.basename(archivo_final)
        nuevo_nombre = limpiar_nombre(base)

        nuevo_path = os.path.join(carpeta, nuevo_nombre)
        nuevo_path = evitar_duplicado(nuevo_path)

        os.rename(archivo_final, nuevo_path)

        return nuevo_path

    except Exception as e:
        traceback.print_exc()
        raise e