import requests
import time

URL = "http://127.0.0.1:8000/health"

start = time.time()

try:
    response = requests.get(
        URL,
        timeout=3
    )

    elapsed = time.time() - start

    print(f"Status HTTP: {response.status_code}")
    print(f"Tempo: {elapsed:.3f}s")

    if response.status_code == 200:
        print("STATUS: OK")
    else:
        print("STATUS: ALERTA")

except requests.exceptions.Timeout:
    print("STATUS: CRITICO")
    print("ERRO: Timeout")

except requests.exceptions.ConnectionError:
    print("STATUS: CRITICO")
    print("ERRO: Falha de conexão")

except requests.exceptions.RequestException as error:
    print("STATUS: CRITICO")
    print(f"ERRO: {error}")









