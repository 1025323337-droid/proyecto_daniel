from mini_proyecto.operaciones import convertir_moneda

def test_conversion_basica():
    assert convertir_moneda(1000, 0.00025) == 0.25
