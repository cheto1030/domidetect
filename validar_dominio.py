# validar_dominio.py

def validar_dominio_entrante(dominio_entrante, lista_dominios_legitimos):
    """
    Comprueba si el dominio entrante está en la lista de dominios legítimos.
    """
    return dominio_entrante.lower() in [d.lower() for d in lista_dominios_legitimos]
