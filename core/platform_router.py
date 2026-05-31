from downloaders import (
    youtube,
    tiktok,
    instagram,
    facebook
)


def obtener_modulo(plataforma):

    routers = {
        "youtube": youtube,
        "tiktok": tiktok,
        "instagram": instagram,
        "facebook": facebook,
    }

    return routers.get(plataforma)