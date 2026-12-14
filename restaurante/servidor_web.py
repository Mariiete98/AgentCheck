"""Servidor del chatbot del restaurante: recibe la pregunta de la web y responde con chatbot.py.

Uso (desde la raíz del proyecto):
    python restaurante/servidor_web.py

Solo escucha en 127.0.0.1: nadie de fuera de vuestro ordenador puede usarlo.
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

# Añadimos la raíz del proyecto al path para poder importar chatbot.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chatbot import responder  # noqa: E402

PUERTO = 8787   # si lo cambiáis, cambiadlo también en chatbot.js


class Chat(BaseHTTPRequestHandler):
    def cabeceras(self, codigo: int):
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")   # la web se abre desde otro puerto (Live Server)
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_OPTIONS(self):   # el navegador pregunta antes de mandar el JSON
        self.cabeceras(204)

    def do_POST(self):
        try:
            datos = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            pregunta = str(datos.get("pregunta", "")).strip()[:500]
            resultado = responder(pregunta)
            respuesta, codigo = {"texto": resultado, "citas": []}, 200
        except SystemExit as e:        # p. ej. falta la clave en .env
            respuesta, codigo = {"error": str(e)}, 500
        except Exception as e:
            respuesta, codigo = {"error": f"{type(e).__name__}: {e}"}, 500
        self.cabeceras(codigo)
        self.wfile.write(json.dumps(respuesta, ensure_ascii=False).encode())

    def log_message(self, format, *args):  # silencia los logs de cada petición en la terminal
        pass


if __name__ == "__main__":
    print(f"Chat escuchando en http://127.0.0.1:{PUERTO}  (Ctrl+C para parar)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PUERTO), Chat).serve_forever()
