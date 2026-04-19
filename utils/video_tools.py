import subprocess
import os
from utils.common import obtener_ffmpeg


# 🎞️ CONVERTIR RESOLUCIÓN
def convertir_resolucion(video_path, output_path, width, height):
    ffmpeg = obtener_ffmpeg()

    comando = [
        ffmpeg,
        "-i", video_path,
        "-vf", f"scale={width}:{height}",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-c:a", "copy",
        "-threads", "2",
        "-y",
        output_path
    ]

    subprocess.run(comando, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_path


# 🔗 UNIR VIDEO + AUDIO
def unir_video_audio(video_path, audio_path, output_path):
    ffmpeg = obtener_ffmpeg()

    video_ok = video_path
    audio_ok = audio_path

    # 🔥 NORMALIZAR VIDEO
    if not es_compatible(video_path):
        print("⚙️ Normalizando video...")
        base, _ = os.path.splitext(video_path)
        video_ok = base + "_fix.mp4"
        normalizar_video(video_path, video_ok)

    # 🔥 NORMALIZAR AUDIO
    if not audio_path.endswith((".m4a", ".aac")):
        print("⚙️ Normalizando audio...")
        base, _ = os.path.splitext(audio_path)
        audio_ok = base + "_fix.m4a"

        subprocess.run([
            ffmpeg,
            "-i", audio_path,
            "-c:a", "aac",
            "-b:a", "192k",
            "-y",
            audio_ok
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # 🔥 VALIDACIÓN FINAL
    if not os.path.exists(video_ok) or not os.path.exists(audio_ok):
        raise Exception("❌ Error en normalización de archivos")

    # 🔗 UNIÓN FINAL
    comando = [
        ffmpeg,
        "-i", video_ok,
        "-i", audio_ok,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-y",
        output_path
    ]

    subprocess.run(comando, check=True)
    return output_path


# 🔍 BUSCAR ARCHIVO RECIENTE
def buscar_archivo_reciente(carpeta, extensiones):
    archivos = [
        os.path.join(carpeta, f)
        for f in os.listdir(carpeta)
        if f.lower().endswith(extensiones)
    ]

    if not archivos:
        return None

    return max(archivos, key=os.path.getctime)


# 🧠 PROCESAR AUTOMÁTICO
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
        raise Exception("❌ No hay archivos para procesar")


# 🧪 VERIFICAR COMPATIBILIDAD
def es_compatible(video):
    ffmpeg = obtener_ffmpeg()
    ffprobe = ffmpeg.replace("ffmpeg", "ffprobe")

    try:
        # 🎥 VIDEO
        cmd_v = [
            ffprobe,
            "-v", "error",
            "-select_streams", "v:0",
            "-show_entries", "stream=codec_name",
            "-of", "default=noprint_wrappers=1:nokey=1",
            video
        ]
        vcodec = subprocess.check_output(cmd_v).decode().strip()

        # 🎧 AUDIO
        cmd_a = [
            ffprobe,
            "-v", "error",
            "-select_streams", "a:0",
            "-show_entries", "stream=codec_name",
            "-of", "default=noprint_wrappers=1:nokey=1",
            video
        ]
        acodec = subprocess.check_output(cmd_a).decode().strip()

        return vcodec == "h264" and acodec == "aac"

    except Exception as e:
        print("⚠️ ffprobe no disponible o error:", e)
        return False


# 🔧 NORMALIZAR VIDEO
def normalizar_video(input_path, output_path):
    ffmpeg = obtener_ffmpeg()

    cmd = [
        ffmpeg,
        "-i", input_path,
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        "-y",
        output_path
    ]

    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_path