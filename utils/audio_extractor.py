"""
=============================================================
  AUDIO / VIDEO PROCESSOR - UTILIDADES MULTIMEDIA
=============================================================

Este módulo se encarga del procesamiento de archivos de video
utilizando FFmpeg como motor principal.

🔧 Funcionalidades:
- Extracción de audio desde video (MP3)
- Separación completa de audio y video
- Generación de video sin pista de audio
- Integración directa con FFmpeg

🧠 Características técnicas:
- Uso de subprocess para ejecución de comandos FFmpeg
- Detección automática de la ruta de FFmpeg
- Compatible con ejecución en entorno normal y .exe
- Prevención de sobrescritura de archivos (evitar duplicados)

📁 Dependencias:
- FFmpeg (incluido en el proyecto)

⚠️ Notas:
- El video generado en separación no contiene audio
- El audio se exporta en formato MP3 optimizado
- Los nombres de salida se ajustan automáticamente

Este módulo es utilizado por el orquestador para procesar
archivos locales dentro del sistema.

=============================================================
"""

import os
import subprocess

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
    ffmpeg_path = os.path.join(base_dir, "ffmpeg", "bin", "ffmpeg.exe")

    if not os.path.exists(ffmpeg_path):
        return None

    return ffmpeg_path


def extraer_audio(video_path, output_audio):
    ffmpeg_path = obtener_ffmpeg()

    if not ffmpeg_path:
        raise Exception("No se encontró ffmpeg")

    comando = [
        ffmpeg_path,
        "-i", video_path,
        "-vn",
        "-acodec", "libmp3lame",
        "-q:a", "2",
        output_audio
    ]

    subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def separar_audio_video(input_path, output_dir):
    ffmpeg_path = obtener_ffmpeg()

    if not ffmpeg_path:
        raise Exception("No se encontró ffmpeg")

    nombre, _ = os.path.splitext(os.path.basename(input_path))

    audio_path = os.path.join(output_dir, f"{nombre}_audio.mp3")
    video_path = os.path.join(output_dir, f"{nombre}_sin_audio.mp4")

    # 🔥 evitar sobrescribir archivos existentes
    audio_path = evitar_duplicado(audio_path)
    video_path = evitar_duplicado(video_path)

    # 🎧 Extraer audio
    extraer_audio(input_path, audio_path)

    # 🎥 Generar video sin audio
    comando = [
        ffmpeg_path,
        "-i", input_path,
        "-c:v", "copy",
        "-an",
        video_path
    ]

    subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    return audio_path, video_path