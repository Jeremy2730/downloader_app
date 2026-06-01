"""
Detector central de plataformas.
"""

def detectar_plataforma(url):

    if not url:
        return None

    url = url.lower().strip()

    if not url.startswith("http"):
        return None

    if "instagram.com" in url:
        return "instagram"

    if "tiktok.com" in url:
        return "tiktok"

    if "facebook.com" in url or "fb.watch" in url:
        return "facebook"

    if "youtube.com" in url or "youtu.be" in url:
        return "youtube"

    if "drive.google.com" in url:
        return "drive"

    return "otros"

def detectar_modo_inteligente(url):

    url = url.lower()

    if "youtube.com" in url or "youtu.be" in url:
        return "audio"

    return "video"