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

from datetime import datetime
import os
from utils.file_manager import crear_carpeta
from downloaders import generic
from utils.video_tools import convertir_resolucion, unir_video_audio, procesar_desde_carpeta
from utils.drive_utils import extraer_drive_id, construir_link_directo


def progreso(d):
    if d['status'] == 'downloading':
        print(f"⬇️ {d.get('_percent_str', '').strip()}", end='\r')
    elif d['status'] == 'finished':
        print("\n✅ Descarga completa")


def preparar_url(url):
    """Normaliza links especiales (Drive, etc.)"""
    if "drive.google.com" in url:
        file_id = extraer_drive_id(url)

        if file_id:
            print("☁️ Detectado Google Drive")
            return construir_link_directo(file_id)
        else:
            print("⚠️ No se pudo extraer ID de Drive, usando link original")
            return url

    return url


def ejecutar_descarga(url, modo=None):
    try:
        base = os.path.join(os.path.expanduser("~"), "Downloads")

        # 🔥 LIMPIAR INPUT (OPCIÓN PRO)
        url = url.strip().strip('"')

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

            url = preparar_url(url)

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
            generic.descargar_audio(url, carpeta, opciones)

            print("✅ Audio listo")
            return

        # 🎥 VIDEO
        elif modo == "video":
            carpeta = os.path.join(base, "videos")
            crear_carpeta(carpeta)

            print("🎥 Descargando video...")
            generic.descargar(url, carpeta, opciones)

            print("✅ Video listo")
            return

        # DESCARGAR SEPARADO
        elif modo == "descargar_separado":

            if not url or not url.startswith("http"):
                print("❌ URL inválida")
                return

            url = preparar_url(url)

            nombre_carpeta = datetime.now().strftime("separado_%Y%m%d_%H%M%S")
            carpeta_destino = os.path.join(base, "procesados", nombre_carpeta)

            crear_carpeta(carpeta_destino)

            print("🎥 Descargando video SIN audio...")
            ruta_video = generic.descargar_video_sin_audio(url, carpeta_destino, opciones)

            print("🎧 Descargando audio...")
            ruta_audio = generic.descargar_audio(url, carpeta_destino, opciones)

            print("✅ Descarga completa")
            print("🎥 Video:", ruta_video)
            print("🎧 Audio:", ruta_audio)
            return


        # 🔧 SEPARAR
        elif modo == "separar":
            ruta = url if os.path.exists(url) else input("Ruta del video o carpeta: ").strip().strip('"')

            # 🧠 SI ES CARPETA → BUSCAR VIDEO
            if os.path.isdir(ruta):
                print("🧠 Detectada carpeta, buscando video...")

                archivos = os.listdir(ruta)
                video = next(
                    (os.path.join(ruta, f) for f in archivos if f.lower().endswith((".mp4", ".mkv", ".webm"))),
                    None
                )

                if not video:
                    print("❌ No se encontró ningún video en la carpeta")
                    return

                print(f"🎥 Video detectado: {video}")

            # 🧠 SI ES ARCHIVO
            elif os.path.isfile(ruta):
                video = ruta

            else:
                print("❌ Ruta inválida")
                return
            

            if ruta.startswith("http"):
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


        # 🔗 UNIR (VERSIÓN INTELIGENTE PRO)
        elif modo == "unir":
            print("🚀 Entrando en modo UNIR")
            ruta = input("Ruta (archivo o carpeta): ").strip().strip('"')

            if not ruta:
                print("⚠️ No ingresaste ruta")
                return
            print(f"📥 Ruta recibida: {ruta}")


            # 🧠 CASO 1: ES CARPETA → BUSCAR AUTOMÁTICO
            if os.path.isdir(ruta):
                print("🧠 Detectada carpeta, buscando archivos...")

                try:
                    archivos = os.listdir(ruta)
                    # 🔥 BONUS PRO: usar next() en vez de for
                    video = next(
                        (os.path.join(ruta, f) for f in archivos if f.lower().endswith(".mp4")),
                        None
                    )

                    audio = next(
                        (os.path.join(ruta, f) for f in archivos if f.lower().endswith(".mp3")),
                        None
                    )
                except Exception as e:
                    print(f"❌ Error leyendo carpeta: {e}")
                    return
                            

                if not video or not audio:
                    print("❌ No se encontraron archivos válidos (.mp4 y .mp3)")
                    return

                print(f"🎥 Video detectado: {video}")
                print(f"🎧 Audio detectado: {audio}")

            # 🧠 CASO 2: ES ARCHIVO → DEDUCIR AUDIO
            elif os.path.isfile(ruta):
                if ruta.lower().endswith(".mp4"):
                    video = ruta

                    carpeta = os.path.dirname(ruta)
                    archivos = os.listdir(carpeta)

                    # Buscar audio en la misma carpeta
                    audio = next(
                        (os.path.join(carpeta, f) for f in archivos if f.lower().endswith(".mp3")),
                        None
                    )

                    if not audio:
                        audio = input("🎧 No se encontró audio automáticamente, ingresa ruta: ").strip()

                elif ruta.lower().endswith(".mp3"):
                    audio = ruta

                    carpeta = os.path.dirname(ruta)
                    archivos = os.listdir(carpeta)

                    video = next(
                        (os.path.join(carpeta, f) for f in archivos if f.lower().endswith(".mp4")),
                        None
                    )

                    if not video:
                        video = input("🎥 No se encontró video automáticamente, ingresa ruta: ").strip()

                else:
                    print("❌ Formato no válido. Usa .mp4 o .mp3")
                    return

            else:
                print("❌ Ruta inválida")
                return

            # 🔥 VALIDACIÓN FINAL
            if not os.path.exists(video) or not os.path.exists(audio):
                print("❌ Archivo no encontrado")
                return

            # 📁 CREAR PROCESADOS SOLO SI NO EXISTE
            carpeta_salida = os.path.join(base, "unidos")
            if not os.path.exists(carpeta_salida):
                print("📁 Carpeta 'unidos' no existe, creando...")
                os.makedirs(carpeta_salida)

            # 📦 SALIDA
            nombre = os.path.splitext(os.path.basename(video))[0]
            salida = os.path.join(carpeta_salida, f"{nombre}_final.mp4")

            print("🔗 Uniendo audio y video...")
            unir_video_audio(video, audio, salida)

            print("✅ Video unido correctamente")
            print("📁 Guardado en:", salida)
            return
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")


def detectar_modo_inteligente(url):
    url = url.lower()

    if "youtube.com" in url or "youtu.be" in url:
        return "audio"  # típico uso: música

    if "tiktok.com" in url:
        return "video"

    if "instagram.com" in url:
        return "video"

    if "facebook.com" in url:
        return "video"

    if "drive.google.com" in url:
        return "video"

    return "video"