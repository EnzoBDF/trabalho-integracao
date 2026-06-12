from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class CentralAlertas(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/alerta":
            self.send_response(404)
            self.end_headers()
            return

        try:
            tamanho = int(self.headers.get("Content-Length", 0))
            dados = self.rfile.read(tamanho)
            payload = json.loads(dados.decode("utf-8"))

            if (
                "id_estacao" not in payload or
                "temperatura" not in payload or
                "status" not in payload or
                payload["temperatura"] == ""
            ):
                raise ValueError("Campos obrigatórios inválidos")

            temperatura = float(payload["temperatura"])
            status = payload["status"]

            bloquear = temperatura > 70 or status == "manutencao"

            resposta = {"bloquear": bloquear}
            self.send_response(200)

        except Exception as erro:
            resposta = {"erro": "JSON inválido ou campos obrigatórios ausentes"}
            self.send_response(400)

        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(resposta).encode("utf-8"))


servidor = HTTPServer(("localhost", 8001), CentralAlertas)
print("Módulo B rodando em http://localhost:8001/alerta")
servidor.serve_forever()