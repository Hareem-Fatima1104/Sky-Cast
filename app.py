"""Flask application entry point for SkyCast."""
import os
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv
from weather_api import WeatherAPIError, get_current_weather

load_dotenv()
app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/weather")
def weather():
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"success": False, "error": {
            "code": "missing_city", "message": "Please enter a city name."
        }}), 400
    try:
        return jsonify({"success": True, "data": get_current_weather(city)}), 200
    except WeatherAPIError as exc:
        return jsonify({"success": False, "error": {
            "code": exc.code, "message": exc.message
        }}), exc.status_code


@app.get("/health")
def health():
    return jsonify({"status": "ok", "application": "SkyCast"}), 200


if __name__ == "__main__":
    # Local development only. Production uses Gunicorn (Procfile).
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )
