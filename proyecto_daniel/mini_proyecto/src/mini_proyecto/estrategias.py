# estrategias.py

TASAS = {
    "COP_USD": 0.00025,
    "USD_COP": 4000,
    "COP_EUR": 0.00022,
    "EUR_COP": 4500,
    "USD_EUR": 0.90,
    "EUR_USD": 1.10,
}

def obtener_tasa(origen, destino):
    clave = f"{origen}_{destino}"
    return TASAS.get(clave)
