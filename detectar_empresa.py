# detectar_empresa.py

import re

def extraer_empresa_del_dominio(dominio):
    """
    Detecta un nombre de empresa o palabra clave relevante a partir de un dominio de email.
    Ejemplo:
    - alerta-bbva.com -> bbva
    - secure-cliente-banco-santander-alerta.com -> santander
    """

    # Lista base de palabras comunes que pueden aparecer en phishing
    palabras_omitibles = [
        "www", "mail", "secure", "info", "login", "cliente", "clientes",
        "web", "app", "email", "alerta", "soporte", "acceso", "online", "account", "accounts"
    ]

    # Reemplazar guiones y puntos por espacios
    dominio_limpio = dominio.replace("-", " ").replace(".", " ")
    palabras = dominio_limpio.split()

    # Quitar palabras comunes y cortas
    palabras_clave = [p for p in palabras if p.lower() not in palabras_omitibles and len(p) > 3]

    if palabras_clave:
        # Devolver la palabra clave más central (la más probable de ser la empresa)
        return palabras_clave[-1].lower()
    else:
        # Si no se encuentra nada, usar el dominio base
        partes = dominio.split(".")
        if len(partes) >= 2:
            return partes[-2].lower()
        return dominio.lower()
