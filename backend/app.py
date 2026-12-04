"""
Portal WiFi trampa (demo de concienciacion) - 2o ASIR
------------------------------------------------------
Sirve un portal cautivo FICTICIO en HTTP o HTTPS (segun --mode)
y un panel que muestra en vivo lo que se va "capturando".

IMPORTANTE (ver normas eticas del reto):
- Este portal NO imita ninguna web ni marca real.
- Los datos se guardan SOLO en local (capturas.json) y deben
  borrarse al terminar la actividad (ver endpoint /reset).
- Solo para uso en el entorno controlado y supervisado de la yincana.
"""

import argparse
import json
import os
import ssl
from datetime import datetime
from threading import Lock

from flask import Flask, request, jsonify, render_template, redirect, url_for

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), "capturas.json")
_lock = Lock()


def _leer_capturas():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def _guardar_captura(entrada):
    with _lock:
        capturas = _leer_capturas()
        capturas.append(entrada)
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(capturas, f, ensure_ascii=False, indent=2)


@app.route("/")
def portal():
    """Pagina de 'acceso a la WiFi gratuita' (el gancho)."""
    return render_template("portal.html", canal="HTTPS" if request.is_secure else "HTTP")


@app.route("/capturar", methods=["POST"])
def capturar():
    """Recibe el formulario y lo guarda. Esto es lo que se proyecta en el panel."""
    entrada = {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "usuario": request.form.get("usuario", ""),
        "password": request.form.get("password", ""),
        "canal": "HTTPS" if request.is_secure else "HTTP",
        "ip": request.remote_addr,
    }
    _guardar_captura(entrada)
    return redirect(url_for("gracias"))


@app.route("/gracias")
def gracias():
    """Pagina final: aqui es donde se revela el mensaje de concienciacion."""
    return render_template("gracias.html")


@app.route("/panel")
def panel():
    """Panel para proyectar: se actualiza solo via JS (ver /api/capturas)."""
    return render_template("panel.html")


@app.route("/api/capturas")
def api_capturas():
    return jsonify(_leer_capturas())


@app.route("/reset", methods=["POST"])
def reset():
    """Borra todas las capturas. Usar al terminar la actividad (norma etica)."""
    with _lock:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
    return jsonify({"ok": True})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["http", "https"], default="http")
    parser.add_argument("--port", type=int, default=None)
    args = parser.parse_args()

    if args.mode == "https":
        port = args.port or 443
        cert = os.path.join(os.path.dirname(__file__), "certs", "cert.pem")
        key = os.path.join(os.path.dirname(__file__), "certs", "key.pem")
        if not (os.path.exists(cert) and os.path.exists(key)):
            raise SystemExit(
                "No se encuentra certs/cert.pem o certs/key.pem.\n"
                "Genera el certificado autofirmado con ./generate_cert.sh antes de arrancar en modo https."
            )
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(certfile=cert, keyfile=key)
        app.run(host="0.0.0.0", port=port, ssl_context=context)
    else:
        port = args.port or 80
        app.run(host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
