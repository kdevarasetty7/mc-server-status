import os
import threading
import time

from flask import Flask, jsonify, send_file

from core import get_status

SERVER = os.getenv("MC_SERVER", "localhost")
app = Flask(__name__)
cache = {"time": 0.0, "data": None}
lock = threading.Lock()


@app.get("/")
def index():
    return send_file("index.html")


@app.get("/api/status")
def status():
    # The address comes from config, so visitors can't make this ping other hosts.
    # Reuse results for 10 seconds so many visitors don't hammer the server.
    with lock:
        if cache["data"] is None or time.monotonic() - cache["time"] > 10:
            cache["data"] = get_status(SERVER, with_tps=True)
            cache["time"] = time.monotonic()
        return jsonify(cache["data"])


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
