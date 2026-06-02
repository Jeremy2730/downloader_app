# utils/common.py

import os

def obtener_ffmpeg():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_dir, "ffmpeg", "bin", "ffmpeg.exe")


def obtener_ffprobe():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_dir, "ffmpeg", "bin", "ffprobe.exe")