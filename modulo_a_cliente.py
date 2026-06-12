import urllib.request
import json


payload = {
    "id_estacao": "EST-003",
    "temperatura": "",
    "status": "carregando"
}

url = "http://localhost:8001/alerta"

dados = json.dumps(payload).encode("utf-8")

requisicao = urllib.request.Request(
    url,
    data=dados,
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(requisicao) as resposta:
        print("Código HTTP:", resposta.status)
        print("Resposta:", resposta.read().decode("utf-8"))

except urllib.error.HTTPError as erro:
    print("Código HTTP:", erro.code)
    print("Resposta:", erro.read().decode("utf-8"))