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
from core.process_manager import procesar_automatico
from downloaders.drive import preparar_url_drive
from core.detector import detectar_plataforma, detectar_modo_inteligente
from core.download_manager import descargar_video, descargar_audio, descargar_separado
from core.media_manager import separar, convertir, unir_desde_carpeta
from utils.file_manager import crear_carpeta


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
        if modo in ["video", "audio", "descargar_separado"]:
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

            print("🎧 Descargando solo audio...")

            descargar_audio(
                modulo,
                url,
                opciones,
                base
            )

            print("✅ Audio listo")

            return

        # 🎥 VIDEO
        elif modo == "video":

            print("🎥 Descargando video...")

            descargar_video(
                modulo,
                url,
                opciones,
                base
            )

            print("✅ Video listo")

            return
        
        # 🎥 + 🎧 DESCARGAR POR SEPARADO
        elif modo == "descargar_separado":

            print("🎥 + 🎧 Descargando por separado...")

            carpeta = descargar_separado(
                modulo,
                url,
                opciones,
                base
            )

            print("✅ Descarga completada")
            print(f"📁 Guardado en: {carpeta}")

            return

        # 🔧 SEPARAR
        elif modo == "separar":

            video = input(
                "Ruta del video: "
            ).strip()

            if not os.path.exists(video):
                print("❌ Archivo no encontrado")
                return

            audio, video_sin_audio = separar(
                video,
                base
            )

            print("✅ Audio:", audio)
            print("✅ Video:", video_sin_audio)

            return

        # 🎞️ CONVERTIR
        elif modo == "convertir":

            video = input(
                "Ruta del video: "
            ).strip()

            if not os.path.exists(video):
                print("❌ Archivo no encontrado")
                return

            convertir(video)

            print("✅ Video convertido")

            return

        # 🔗 UNIR
        elif modo == "unir":

            carpeta = input(
                "Ruta de la carpeta: "
            ).strip()

            unir_desde_carpeta(
                carpeta
            )

            print("✅ Video unido")

            return

        # 🤖 PROCESO AUTOMÁTICO
        elif modo == "procesar":

            tipo, salida = procesar_automatico(
                base
            )

            print(f"✅ Proceso {tipo} completado")
            print(f"📁 Guardado en: {salida}")

            return

        else:
            print("❌ Modo no válido")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
