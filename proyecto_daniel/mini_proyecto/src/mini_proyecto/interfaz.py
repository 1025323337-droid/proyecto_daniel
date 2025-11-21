# interfaz.py

from mini_proyecto.operaciones import convertir_moneda
from mini_proyecto.estrategias import obtener_tasa

def mostrar_menu():
    print("\n=== CONVERSOR DE MONEDAS ===")
    print("1. COP → USD")
    print("2. USD → COP")
    print("3. COP → EUR")
    print("4. EUR → COP")
    print("5. USD → EUR")
    print("6. EUR → USD")
    print("0. Salir")

def ejecutar_opcion(opcion):
    mapeo = {
        "1": ("COP", "USD"),
        "2": ("USD", "COP"),
        "3": ("COP", "EUR"),
        "4": ("EUR", "COP"),
        "5": ("USD", "EUR"),
        "6": ("EUR", "USD"),
    }

    if opcion not in mapeo:
        print("Opción inválida.")
        return

    origen, destino = mapeo[opcion]

    valor = float(input(f"Ingrese la cantidad en {origen}: "))

    tasa = obtener_tasa(origen, destino)

    resultado = convertir_moneda(valor, tasa)

    print(f"\n{valor} {origen} equivalen a {resultado} {destino}")
