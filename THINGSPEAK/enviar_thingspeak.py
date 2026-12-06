
import serial
import requests
import re
import time
import getpass

PUERTO = "COM5"
BAUDIOS = 115200
CANAL = "3610976"
UMBRAL = 10.0

API_KEY = getpass.getpass("Introduce la nueva Write API Key: ")

URL = "https://api.thingspeak.com/update"

patron_m = re.compile(r"Got distance:\s*([\d.]+)\s*m")
patron_cm = re.compile(r">>\s*([\d.]+)\s*cm")

print("Conectando con ESP32...")

try:
    esp32 = serial.Serial(PUERTO, BAUDIOS, timeout=1)
    time.sleep(2)

    print("ESP32 conectada por", PUERTO)
    print("Monitoreando distancia y proximidad...")
    print("Umbral de proximidad:", UMBRAL, "cm")

    ultima_medicion = 0

    while True:
        linea = esp32.readline().decode(
            "utf-8", errors="ignore"
        ).strip()

        if not linea:
            continue

        distancia = None

        resultado_m = patron_m.search(linea)
        resultado_cm = patron_cm.search(linea)

        if resultado_m:
            distancia = float(resultado_m.group(1)) * 100
        elif resultado_cm:
            distancia = float(resultado_cm.group(1))

        if distancia is not None:
            proximidad = 1 if distancia <= UMBRAL else 0

            estado = (
                "OBJETO CERCANO"
                if proximidad == 1
                else "OBJETO LEJANO"
            )

            print(f"Distancia: {distancia:.2f} cm")
            print(f"Estado: {estado}")

            if time.time() - ultima_medicion >= 15:
                datos = {
                    "api_key": API_KEY,
                    "field1": round(distancia, 2),
                    "field2": proximidad
                }

                try:
                    respuesta = requests.get(
                        URL, params=datos, timeout=10
                    )

                    if respuesta.text.strip() != "0":
                        print("ENVIADO A THINGSPEAK")
                        print("Registro:", respuesta.text)
                        ultima_medicion = time.time()
                    else:
                        print("ThingSpeak no acepto el registro")

                except requests.RequestException as error:
                    print("Error de Internet:", error)

except serial.SerialException as error:
    print("Error en puerto USB:", error)

except KeyboardInterrupt:
    print("\nTransmision detenida.")

finally:
    if 'esp32' in locals() and esp32.is_open:
        esp32.close()
        print("Puerto COM5 liberado.")
