from extraer_dominio import extraer_dominio_de_email
from detectar_empresa import extraer_empresa_del_dominio
from buscar_dominios import buscar_dominios_empresa
from validar_dominio import validar_dominio_entrante

def main():
    email_entrante = input("Introduce el email entrante para validar (ejemplo: usuario@alerta-bbva.com): ").strip().lower()

    # 1. Extraer el dominio del email
    dominio_entrante = extraer_dominio_de_email(email_entrante)
    if not dominio_entrante:
        print("❌ Email inválido. Intenta de nuevo.")
        return

    print(f"📩 Dominio extraído del email: {dominio_entrante}")

    # 2. Detectar la empresa (nombre base del dominio)
    empresa_objetivo = extraer_empresa_del_dominio(dominio_entrante)
    print(f"🏢 Empresa o dominio principal detectado: {empresa_objetivo}")

    # 3. Buscar dominios legítimos
    dominios_legitimos = buscar_dominios_empresa(empresa_objetivo)

    # 4. Mostrar todos los dominios legítimos encontrados
    print(f"\n🔎 Dominios legítimos encontrados para '{empresa_objetivo}':")
    if dominios_legitimos:
        for d in dominios_legitimos:
            print("  ✅", d)
    else:
        print("  ⚠️ No se encontraron dominios válidos para esta empresa.")

    # 5. Verificar si el dominio entrante está en la lista
    if validar_dominio_entrante(dominio_entrante, dominios_legitimos):
        print(f"\n✅ El dominio del email **'{dominio_entrante}'** es LEGÍTIMO.")
    else:
        print(f"\n⚠️ El dominio del email **'{dominio_entrante}'** NO aparece en la lista de dominios legítimos.")
        print("   🚨 Posible intento de phishing o email sospechoso.")

if __name__ == "__main__":
    main()

