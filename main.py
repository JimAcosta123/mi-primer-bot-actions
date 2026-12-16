import csv
import os
from datetime import datetime, timezone

import requests

CIUDAD = "Lima,PE"
ARCHIVO_HISTORIAL = "historial.csv"


def obtener_precio_btc():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
    respuesta = requests.get(url, timeout=10)
    respuesta.raise_for_status()
    datos = respuesta.json()
    return datos["bitcoin"]["usd"], datos["ethereum"]["usd"]


def obtener_clima():
    clave = os.environ.get("MI_CLAVE")
    if not clave:
        raise RuntimeError("Falta la variable de entorno MI_CLAVE (tu API Key).")
    url = "https://api.openweathermap.org/data/2.5/weather"
    parametros = {"q": CIUDAD, "appid": clave, "units": "metric", "lang": "es"}
    respuesta = requests.get(url, params=parametros, timeout=10)
    respuesta.raise_for_status()
    datos = respuesta.json()
    return datos["main"]["temp"], datos["weather"][0]["description"]


def guardar_historial(fecha, btc, eth, temp):
    existe = os.path.exists(ARCHIVO_HISTORIAL)
    with open(ARCHIVO_HISTORIAL, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        if not existe:
            escritor.writerow(["fecha", "btc_usd", "eth_usd", "temp_c"])
        escritor.writerow([fecha, btc, eth, temp])


def actualizar_readme():
    btc, eth = obtener_precio_btc()
    temp, descripcion = obtener_clima()
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    contenido = f"""# Monitor Automático de Criptomonedas y Clima

Este repositorio se actualiza **automáticamente** usando **GitHub Actions** y Python.

### Cotización Actual
* **Bitcoin (BTC):** `${btc:,.2f} USD`
* **Ethereum (ETH):** `${eth:,.2f} USD`

### Clima en {CIUDAD}
* **Temperatura:** `{temp:.1f} °C`
* **Estado:** {descripcion}

📈 Historial completo en [historial.csv](historial.csv)

---
*Última actualización automática: {ahora}*
"""
    with open("README.md", "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

    guardar_historial(ahora, btc, eth, temp)
    print("README.md e historial.csv actualizados correctamente.")


if __name__ == "__main__":
    actualizar_readme()
