import subprocess
import os


def obtener_ffmpeg():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_dir, "ffmpeg", "bin", "ffmpeg.exe")


# 🎞️ CONVERTIR RESOLUCIÓN
def convertir_resolucion(video_path, output_path, width, height):
    ffmpeg = obtener_ffmpeg()

    comando = [
        ffmpeg,
        "-i", video_path,
        "-vf", f"scale={width}:{height}",
        "-c:v", "libx264",
        "-preset", "fast",
        "-c:a", "copy",
        output_path
    ]

    subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return output_path


# 🔗 UNIR VIDEO + AUDIO
def unir_video_audio(video_path, audio_path, output_path):
    ffmpeg = obtener_ffmpeg()

    comando = [
        ffmpeg,
        "-i", video_path,
        "-i", audio_path,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        output_path
    ]

    subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return output_path


def buscar_archivo_reciente(carpeta, extensiones):
    archivos = [
        os.path.join(carpeta, f)
        for f in os.listdir(carpeta)
        if f.lower().endswith(extensiones)
    ]

    if not archivos:
        return None

    return max(archivos, key=os.path.getctime)


def procesar_desde_carpeta(carpeta_entrada, carpeta_salida):
    video = buscar_archivo_reciente(carpeta_entrada, (".mp4", ".mkv", ".webm"))
    audio = buscar_archivo_reciente(carpeta_entrada, (".mp3", ".m4a", ".aac"))

    if video and audio:
        salida = os.path.join(carpeta_salida, "video_final.mp4")
        unir_video_audio(video, audio, salida)
        return "unido", salida

    elif video:
        salida = os.path.join(carpeta_salida, "video_convertido.mp4")
        convertir_resolucion(video, salida, 1280, 720)
        return "convertido", salida

    else:
        raise Exception("No hay archivos para procesar")