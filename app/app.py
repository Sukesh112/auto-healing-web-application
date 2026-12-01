
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Auto-Healing Application is Running!"

@app.route("/health")
def health():

    if os.getenv("HEALTH_FAIL") == "true":
        return jsonify({
            "status": "unhealthy",
            "application": "Auto-Healing App"
        }), 503

    return jsonify({
        "status": "healthy",
        "application": "Auto-Healing App"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
