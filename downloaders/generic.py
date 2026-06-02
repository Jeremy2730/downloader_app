"""
=============================================================
  GENERIC DOWNLOADER - MOTOR BASE DE DESCARGAS
=============================================================

Este módulo implementa la lógica principal de descarga
utilizando yt-dlp como backend.

🔧 Funcionalidades:
- Descarga de video en la mejor calidad disponible
- Extracción de audio en formato MP3
- Integración con FFmpeg para procesamiento multimedia
- Soporte para cookies (contenido privado)
- Manejo automático de nombres de archivo
- Prevención de archivos duplicados

🧠 Características técnicas:
- Compatible con ejecución en script y en .exe (PyInstaller)
- Detección dinámica de rutas internas (FFmpeg, cookies)
- Sistema robusto de manejo de errores
- Limpieza de nombres de archivo para evitar conflictos

📁 Dependencias:
- yt-dlp
- FFmpeg (incluido en el proyecto)

⚠️ Notas:
- El uso de cookies permite descargar contenido restringido
- No compartir archivos de cookies por seguridad

Este módulo es utilizado por el orquestador principal para
realizar descargas desde distintas plataformas.

=============================================================
"""

import yt_dlp
import os
import sys
import traceback
from utils.sanitizer import limpiar_nombre
from utils.file_manager import evitar_duplicado
from utils.common import obtener_ffmpeg

def obtener_base_path():
    if getattr(sys, 'frozen', False):
        return sys._MEIPASS
    return os.path.dirname(os.path.dirname(__file__))


def obtener_cookies():
    base_path = obtener_base_path()
    cookies_path = os.path.join(base_path, "downloaders", "cookies", "cookies.txt")

    if os.path.exists(cookies_path):
        try:
            with open(cookies_path, 'r', encoding='utf-8', errors='ignore') as f:
                contenido = f.read()

            if "Netscape" in contenido:
                return cookies_path
            else:
                print("⚠️ Cookies inválidas (no formato Netscape), ignorando...")
        except:
            pass

    return None


def descargar(url, carpeta, opciones=None):
    try:
        ffmpeg_path = obtener_ffmpeg()
        cookies_path = obtener_cookies()

        ydl_opts = {
            'ffmpeg_location': ffmpeg_path,
            'format': 'bestvideo[ext=mp4][fps>30]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',

            'outtmpl': f'{carpeta}/%(title).100s.%(ext)s',
            'noplaylist': True,

            'buffer_size': 1024 * 16,   # 16KB (reduce uso de RAM)
            'concurrent_fragment_downloads': 1,  # Descarga secuencial (menos carga en CPU/RAM)

            'cachedir': False,  # No usar caché para evitar archivos temporales

            'quiet': True, 
            'no_warnings': True,

            'http_headers': {
                'User-Agent': 'Mozilla/5.0'
            },
        }

        # 🔥 Inteligencia real
        if cookies_path:
            print("🍪 Usando cookies.txt")
            ydl_opts['cookiefile'] = cookies_path

        if opciones:
            ydl_opts.update(opciones)

        antes = set(os.listdir(carpeta)) if os.path.exists(carpeta) else set()

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        despues = set(os.listdir(carpeta))
        nuevos = list(despues - antes)

        if not nuevos:
            raise Exception("No se encontró archivo descargado")

        # 🔥 seleccionar el archivo más reciente (modo PRO)
        nuevos.sort(
            key=lambda x: os.path.getmtime(os.path.join(carpeta, x)),
            reverse=True
        )

        archivo_final = os.path.join(carpeta, nuevos[0])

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
        cookies_path = obtener_cookies()

        ydl_opts = {
            'ffmpeg_location': ffmpeg_path,
            'format': 'bestaudio[ext=m4a]/bestaudio',

            'outtmpl': f'{carpeta}/%(title).100s.%(ext)s',
            'noplaylist': True,

            'quiet': True,
            'no_warnings': True,

            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],

            'keepvideo': False,
        }

        # 🔥 misma lógica inteligente
        if cookies_path:
            print("🍪 Usando cookies.txt")
            ydl_opts['cookiefile'] = cookies_path

        if opciones:
            ydl_opts.update(opciones)

        antes = set(os.listdir(carpeta)) if os.path.exists(carpeta) else set()

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        despues = set(os.listdir(carpeta))
        nuevos = list(despues - antes)

        if not nuevos:
            raise Exception("No se encontró archivo descargado")

        # 🔥 seleccionar el archivo más reciente (modo PRO)
        nuevos.sort(
            key=lambda x: os.path.getmtime(os.path.join(carpeta, x)),
            reverse=True
        )

        archivo_final = os.path.join(carpeta, nuevos[0])

        base = os.path.basename(archivo_final)
        nuevo_nombre = limpiar_nombre(base)

        nuevo_path = os.path.join(carpeta, nuevo_nombre)
        nuevo_path = evitar_duplicado(nuevo_path)

        os.rename(archivo_final, nuevo_path)

        return nuevo_path

    except Exception as e:
        traceback.print_exc()
        raise e


def descargar_video_sin_audio(url, carpeta, opciones=None):
    try:
        ffmpeg_path = obtener_ffmpeg()
        cookies_path = obtener_cookies()

        ydl_opts = {
            'ffmpeg_location': ffmpeg_path,

            # 🔥 SOLO VIDEO (sin audio)
            'format': 'bestvideo[ext=mp4][vcodec^=avc1]/bestvideo',

            'outtmpl': f'{carpeta}/%(title).100s.%(ext)s',
            'noplaylist': True,

            'buffer_size': 1024 * 16,
            'concurrent_fragment_downloads': 1,
            'cachedir': False,

            'quiet': True,
            'no_warnings': True,
        }

        if cookies_path:
            print("🍪 Usando cookies.txt")
            ydl_opts['cookiefile'] = cookies_path

        if opciones:
            ydl_opts.update(opciones)

        antes = set(os.listdir(carpeta)) if os.path.exists(carpeta) else set()

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        despues = set(os.listdir(carpeta))
        nuevos = list(despues - antes)

        if not nuevos:
            raise Exception("No se encontró video descargado")

        nuevos.sort(
            key=lambda x: os.path.getmtime(os.path.join(carpeta, x)),
            reverse=True
        )

        archivo_final = os.path.join(carpeta, nuevos[0])

        base = os.path.basename(archivo_final)
        nuevo_nombre = limpiar_nombre(base)

        nuevo_path = os.path.join(carpeta, nuevo_nombre)
        nuevo_path = evitar_duplicado(nuevo_path)

        os.rename(archivo_final, nuevo_path)

        return nuevo_path

    except Exception as e:
        traceback.print_exc()
        raise e