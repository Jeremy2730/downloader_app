import os
import subprocess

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

    subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)