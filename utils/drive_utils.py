# utils/drive_utils.py

def extraer_drive_id(url):
    if "/file/d/" in url:
        return url.split("/file/d/")[1].split("/")[0]
    elif "id=" in url:
        return url.split("id=")[1].split("&")[0]
    return None


def construir_link_directo(file_id):
    return f"https://drive.google.com/uc?id={file_id}&export=download"