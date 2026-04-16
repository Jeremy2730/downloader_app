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
        if modo is None:
            modo = detectar_modo_inteligente(url)
            print(f"🧠 Modo inteligente: {modo}")
            
        # 🔥 VALIDACIÓN BÁSICA
        if not url or not url.startswith("http"):
            print("❌ URL inválida")
            return

        # 🔥 NORMALIZAR URL (Drive etc.)
        url = preparar_url(url)

        base = os.path.join(os.path.expanduser("~"), "Downloads")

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

        # 🎞️ CONVERTIR
        elif modo == "convertir":
            video = input("Ruta del video: ").strip()

            print("1) 1080p\n2) 720p\n3) 480p")
            op = input("Elige resolución: ")

            resoluciones = {
                "1": (1920, 1080),
                "2": (1280, 720),
                "3": (854, 480),
            }

            w, h = resoluciones.get(op, (1280, 720))

            salida = video.replace(".", "_convertido.")

            convertir_resolucion(video, salida, w, h)
            print("✅ Video convertido")
            return

        # 🔗 UNIR
        elif modo == "unir":
            video = input("Ruta del video: ").strip()
            audio = input("Ruta del audio: ").strip()

            salida = video.replace(".", "_final.")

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