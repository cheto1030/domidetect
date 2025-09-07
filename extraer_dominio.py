# extraer_dominio.py

def extraer_dominio_de_email(email):
    """
    Extrae el dominio de un email.
    Ejemplo: usuario@ejemplo.com -> ejemplo.com
    """
    try:
        return email.split('@')[1].lower()
    except IndexError:
        return None
