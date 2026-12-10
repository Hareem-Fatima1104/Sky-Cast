"""Flask application entry point for SkyCast."""
import os
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv
from weather_api import (
    WeatherAPIError,
    get_current_weather,
)

load_dotenv()

app = Flask(__name__)


@app.get("/")
def home():
    """Render the SkyCast homepage."""
    return render_template("index.html")


@app.get("/api/weather")
def weather():
    """Return normalized weather data as JSON for the requested city."""
    city = request.args.get("city", "").strip()

    if not city:
        return jsonify({
            "success": False,
            "error": {
                "code": "missing_city",
                "message": "Please enter a city name."
            }
        }), 400

    try:
        weather_data = get_current_weather(city)
        return jsonify({
            "success": True,
            "data": weather_data
        }), 200

    except WeatherAPIError as exc:
        status_code = exc.status_code
        return jsonify({
            "success": False,
            "error": {
                "code": exc.code,
                "message": exc.message
            }
        }), status_code


@app.get("/health")
def health():
    """Simple local check that the Flask server is running."""
    return jsonify({"status": "ok", "application": "SkyCast"}), 200


if __name__ == "__main__":
    # Debug mode is convenient for local development. Do not use it in production.
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "true").lower() == "true"
    )
