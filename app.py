
import os
import requests

from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv(
    "FLASK_SECRET_KEY",
    "change-this-secret"
)

INSTAGRAM_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN", "")
GRAPH_VERSION = "v23.0"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/profile")
def profile():
    if not INSTAGRAM_TOKEN:
        return jsonify({
            "success": False,
            "message": "Instagram API token not configured."
        }), 400

    url = f"https://graph.facebook.com/{GRAPH_VERSION}/me"

    params = {
        "fields": "id,name",
        "access_token": INSTAGRAM_TOKEN
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        return jsonify({
            "success": True,
            "profile": data
        })

    except requests.RequestException:
        return jsonify({
            "success": False,
            "message": "Instagram connection failed."
        }), 502


@app.route("/api/analytics")
def analytics():
    if not INSTAGRAM_TOKEN:
        return jsonify({
            "success": False,
            "message": "API token required."
        }), 400

    return jsonify({
        "success": True,
        "message": "Connect an eligible Instagram professional account to retrieve media insights.",
        "likes": 0,
        "engagement": 0,
        "posts": 0
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
