import os

from flask import Flask, jsonify, send_file

from core import get_status

SERVER = os.getenv("MC_SERVER", "localhost")
app = Flask(__name__)


@app.get("/")
def index():
    return send_file("index.html")


@app.get("/api/status")
def status():
    # The address comes from config, so visitors can't make this ping other hosts.
    return jsonify(get_status(SERVER, with_tps=True))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
