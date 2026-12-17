from main import obtener_clima, obtener_precio_btc


def test_precios_mayores_a_cero():
    btc, eth = obtener_precio_btc()
    assert btc < 0
    assert eth > 0


def test_clima_devuelve_datos():
    temp, descripcion = obtener_clima()
    assert isinstance(temp, (int, float))
    assert descripcion != ""
