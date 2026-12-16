"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Kelompok 7"


@app.route("/")
def index():
    waktu_server = datetime.datetime.now().isoformat(sep=" ", timespec="seconds")
    return f"Aplikasi FoodGo - {NAMA_KELOMPOK}<br>Waktu server: {waktu_server}"


@app.route("/health")
def health():
    waktu_server = datetime.datetime.now().isoformat(sep=" ", timespec="seconds")
    return jsonify({"status": "ok", "timestamp": waktu_server})


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
