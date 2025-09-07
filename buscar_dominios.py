# buscar_dominios.py

import requests

def buscar_dominios_empresa(nombre_empresa):
    """
    Busca en crt.sh los dominios legítimos asociados a un nombre de empresa.
    """
    url = f"https://crt.sh/?q=%25{nombre_empresa}%25&output=json"
    print(f"\nBuscando dominios legítimos para: '{nombre_empresa}' ...")
    response = requests.get(url)

    if response.status_code == 200:
        certificados = response.json()
        dominios = set()
        for cert in certificados:
            nombres = cert['name_value'].split('\n')
            for nombre in nombres:
                dominios.add(nombre.strip())
        return list(dominios)
    else:
        print("Error: no se pudo conectar con crt.sh")
        return []
