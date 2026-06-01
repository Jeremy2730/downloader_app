"""
=============================================================
  DOWNLOADER PRO MULTIPLATAFORMA - JeremySoft™
=============================================================

Sistema avanzado de descarga y procesamiento multimedia.

FUNCIONALIDADES PRINCIPALES:

🌐 Descargas:
- Descarga videos desde múltiples plataformas:
  YouTube, TikTok, Instagram, Facebook, Google Drive
- Descarga solo audio (MP3) sin guardar el video

🧠 Modo inteligente:
- Detecta automáticamente si es URL o archivo local
- Decide si descargar audio o video según la plataforma
- Detecta archivos locales para procesamiento automático

🎧 Procesamiento multimedia:
- Separar audio y video de archivos locales
- Convertir resolución de video (1080p, 720p, 480p)
- Unir video + audio en un solo archivo

📁 Gestión de archivos:
- Guarda automáticamente en carpeta Descargas
- Organiza en:
    /videos
    /audios
    /procesados
- Evita nombres duplicados
- Limpia nombres de archivos

☁️ Compatibilidad:
- Soporte para Google Drive (links directos)
- Soporte para cookies (contenido privado/restringido)

🛠️ Tecnologías:
- yt-dlp (descargas)
- FFmpeg (procesamiento multimedia)

=============================================================
"""

import os
from core.platform_router import obtener_modulo
from utils.file_manager import crear_carpeta
from utils.video_tools import convertir_resolucion, unir_video_audio, procesar_desde_carpeta
from downloaders.drive import preparar_url_drive
from core.detector import (
    detectar_plataforma,
    detectar_modo_inteligente
)

def progreso(d):
    if d['status'] == 'downloading':
        print(f"⬇️ {d.get('_percent_str', '').strip()}", end='\r')
    elif d['status'] == 'finished':
        print("\n✅ Descarga completa")


def ejecutar_descarga(url, modo=None):
    try:
        base = os.path.join(os.path.expanduser("~"), "Downloads")

        # 🔥 LIMPIAR INPUT (OPCIÓN PRO)
        url = url.strip().strip('"')

        plataforma = detectar_plataforma(url)

        if plataforma:
            print(f"🌐 Plataforma detectada: {plataforma}")

        modulo = obtener_modulo(plataforma)
        

        # 🔥 1. DETECCIÓN INTELIGENTE
        if modo is None:
            if url and os.path.exists(url):
                print("🧠 Detectado archivo local")

                if url.lower().endswith(".mp4"):
                    modo = "convertir"   # video local → convertir
                else:
                    modo = "separar"     # otro formato → separar

            else:
                modo = detectar_modo_inteligente(url)
                print(f"🧠 Modo inteligente: {modo}")

        # 🔥 2. VALIDACIÓN SOLO PARA MODOS ONLINE
        if modo in ["video", "audio"]:
            if not url or not url.startswith("http"):
                print("❌ URL inválida")
                return

            if plataforma == "drive":
                url = preparar_url_drive(url)

        opciones = {
            'quiet': True,
            'no_warnings': True,
            'progress_hooks': [progreso],
        }

        # 🎧 AUDIO
        if modo == "audio":
            carpeta = os.path.join(base, "audios")
            crear_carpeta(carpeta)

            print("🎧 Descargando solo audio...")
            modulo.descargar_audio(
                url, 
                carpeta,
                opciones
            )

            print("✅ Audio listo")
            return

        # 🎥 VIDEO
        elif modo == "video":
            carpeta = os.path.join(base, "videos")
            crear_carpeta(carpeta)

            print("🎥 Descargando video...")
            modulo.descargar(
                url,
                carpeta,
                opciones
            )

            print("✅ Video listo")
            return
        
        # 🎥 + 🎧 DESCARGAR POR SEPARADO
        elif modo == "descargar_separado":

            carpeta_procesados = os.path.join(
                base,
                "procesados"
            )

            crear_carpeta(carpeta_procesados)

            nombre_carpeta = f"descarga_{os.getpid()}"

            carpeta_destino = os.path.join(
                carpeta_procesados,
                nombre_carpeta
            )

            crear_carpeta(carpeta_destino)

            print("🎥 Descargando video sin audio...")

            video_path = modulo.descargar_video_sin_audio(
                url,
                carpeta_destino,
                opciones
            )

            print("🎧 Descargando audio...")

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

                os.rename(
                    video_path,
                    nuevo_video
                )

            if audio_path:

                ext = os.path.splitext(audio_path)[1]

                nuevo_audio = os.path.join(
                    carpeta_destino,
                    f"audio{ext}"
                )

                os.rename(
                    audio_path,
                    nuevo_audio
                )

            print("✅ Descarga completada")
            print(f"📁 Guardado en: {carpeta_destino}")

            return

        # 🔧 SEPARAR
        elif modo == "separar":
            video = url if os.path.exists(url) else input("Ruta del video: ").strip()
            if modo in ["separar", "convertir", "unir"] and url.startswith("http"):
                print("⚠️ Esta opción requiere un archivo local, no un link")
                return

            if not os.path.exists(video):
                print("❌ Archivo no encontrado")
                return

            carpeta = os.path.join(base, "procesados")
            crear_carpeta(carpeta)

            from utils.audio_extractor import separar_audio_video

            print("🔧 Separando audio y video...")
            audio, video_sin_audio = separar_audio_video(video, carpeta)

            print("✅ Audio:", audio)
            print("✅ Video sin audio:", video_sin_audio)
            return

        # 🎞️ CONVERTIR
        elif modo == "convertir":
            video = url if os.path.exists(url) else input("Ruta del video: ").strip()

            if not os.path.exists(video):
                print("❌ Archivo no encontrado")
                return

            print("1) 1080p\n2) 720p\n3) 480p")
            op = input("Elige resolución: ")

            resoluciones = {
                "1": (1920, 1080),
                "2": (1280, 720),
                "3": (854, 480),
            }

            w, h = resoluciones.get(op, (1280, 720))

            nombre, ext = os.path.splitext(video)
            salida = f"{nombre}_convertido{ext}"

            convertir_resolucion(video, salida, w, h)
            print("✅ Video convertido")
            return

        # 🔗 UNIR
        elif modo == "unir":
            video = input("Ruta del video: ").strip()
            audio = input("Ruta del audio: ").strip()

            nombre, ext = os.path.splitext(video)
            salida = f"{nombre}_final{ext}"

            unir_video_audio(video, audio, salida)
            print("✅ Video unido")
            return

        # 🤖 PROCESO AUTOMÁTICO
        elif modo == "procesar":
            carpeta_input = os.path.join(os.getcwd(), "procesar")
            carpeta_output = os.path.join(base, "procesados")

            crear_carpeta(carpeta_output)

            tipo, salida = procesar_desde_carpeta(carpeta_input, carpeta_output)

            print(f"✅ Proceso {tipo} completado")
            print(f"📁 Guardado en: {salida}")
            return

        else:
            print("❌ Modo no válido")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
