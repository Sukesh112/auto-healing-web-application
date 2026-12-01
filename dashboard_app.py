
import os
import subprocess
import urllib.request
from datetime import datetime
from flask import Flask, jsonify, render_template

app = Flask(__name__, template_folder="app/templates")

CONTAINER_NAME = "auto-healing-container"
HEALTH_URL = "http://localhost:5000/health"


def get_container_status():
    result = subprocess.run(
        [
            "docker", "inspect", "-f",
            "{{.State.Status}}", CONTAINER_NAME
        ],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return "not_found"

    return result.stdout.strip()


def get_health_status():
    try:
        with urllib.request.urlopen(
            HEALTH_URL, timeout=3
        ) as response:
            return "HEALTHY" if response.status == 200 else "UNHEALTHY"

    except Exception:
        return "UNHEALTHY"


def get_monitoring_status():
    result = subprocess.run(
        ["pgrep", "-f", "[m]onitoring/auto_healer.py"],
        capture_output=True,
        text=True
    )

    return "RUNNING" if result.returncode == 0 else "STOPPED"


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/status")
def api_status():
    container = get_container_status()

    if container == "running":
        health = get_health_status()
    else:
        health = "UNHEALTHY"

    monitoring = get_monitoring_status()

    return jsonify({
        "container": container.upper(),
        "health": health,
        "monitoring": monitoring,
        "updated": datetime.now().isoformat(timespec="seconds")
    })


@app.route("/api/logs")
def api_logs():
    log_file = os.path.join("logs", "recovery.log")

    if not os.path.exists(log_file):
        return jsonify({"logs": []})

    with open(log_file, "r") as file:
        lines = file.readlines()

    return jsonify({
        "logs": lines[-20:][::-1]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001) 

