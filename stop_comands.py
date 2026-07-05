# -----------------------------------------------------------------------------
#
#  XDEI – Application Upgraded (Flask + FIWARE NGSI‑v2)
#
#  Hugo Silvosa - Sergio Castiñeiras
#
#  Last modified: 06 / 05 / 2025
#
# -----------------------------------------------------------------------------
import requests

BASE_URL = "http://localhost:3001/iot"

def send_ul_command(device_type: str, device_id: str, command: str):
    """
    Envía un comando UltraLight POST a /iot/{device_type}{device_id}
    con body 'urn:ngsi-ld:{DeviceType}:{device_id}@{command}'.
    """
    endpoint = f"{BASE_URL}/{device_type}{device_id}"
    ul_payload = f"urn:ngsi-ld:{device_type.capitalize()}:{device_id}@{command}"
    try:
        r = requests.post(endpoint, data=ul_payload, timeout=5)
        r.raise_for_status()
        print(f"{device_type.capitalize()} {device_id} → {command} OK: {r.text}")
    except Exception as e:
        print(f"Error en {device_type}{device_id} @{command}: {e}")

def main():
    ids = ["001", "002", "003", "004"]

    #  Lock en todas las puertas
    for did in ids:
        send_ul_command("door", did, "lock")

    #  Off en todas las lámparas
    for lid in ids:
        send_ul_command("lamp", lid, "off")

if __name__ == "__main__":
    main()
