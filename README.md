# SkyCast – Weather Forecast Website

SkyCast is a responsive current-weather website built with HTML5, CSS3, JavaScript, Python, Flask, Requests and the OpenWeatherMap Current Weather API.

## Features

- Search current weather by city name.
- Temperature in Celsius, weather description and weather icon.
- Humidity, wind speed and feels-like temperature.
- Loading indicator while the request is running.
- Helpful messages for empty searches, unknown cities, API-key problems, rate limits and connection failures.
- Responsive layout for desktop, tablet and mobile.
- API key read from a local `.env` file, not stored in public source code.

## Requirements

- Python 3.10 or newer recommended.
- Internet connection.
- OpenWeatherMap API key with access to the Current Weather endpoint.
- Visual Studio Code (or another editor).

## Setup in Visual Studio Code (Windows)

1. Extract the `SkyCast` folder.
2. Open VS Code, choose **File → Open Folder**, and select `SkyCast`.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt terminal instead:

   ```bat
   .venv\Scripts\activate.bat
   ```

6. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Copy `.env.example` to a new file named `.env`.
8. Open `.env` and replace `your_api_key_goes_here` with your own key:

   ```env
   OPENWEATHERMAP_API_KEY=your_real_key_here
   FLASK_DEBUG=true
   PORT=5000
   ```

9. Start the website:

   ```powershell
   python app.py
   ```

10. Open this address in your browser: `http://127.0.0.1:5000`

Keep the terminal running while using the website. Press `Ctrl+C` in the terminal to stop Flask.

## Obtaining an OpenWeatherMap API key

1. Visit https://openweathermap.org/ and create or sign in to an account.
2. Open your account's **API keys** section.
3. Generate or copy an API key.
4. Add it to your local `.env` file as `OPENWEATHERMAP_API_KEY`.
5. Save the file and restart Flask.

New keys may take some time to become active. API plan access and request limits are controlled by OpenWeatherMap. Do not share your `.env` file or commit it to a public repository.

## API contract

Frontend request:

`GET /api/weather?city=Islamabad`

Successful response (example shape; actual values come from the live API):

```json
{
  "success": true,
  "data": {
    "city": "Islamabad",
    "country": "PK",
    "temperature": 24,
    "feels_like": 24,
    "description": "Clear sky",
    "condition": "Clear",
    "humidity": 35,
    "wind_speed": 2.1,
    "wind_unit": "m/s",
    "icon": "01d",
    "icon_url": "https://openweathermap.org/img/wn/01d@2x.png"
  }
}
```

Error response:

```json
{
  "success": false,
  "error": {
    "code": "city_not_found",
    "message": "A helpful error message."
  }
}
```

The numerical values above are illustrative only, not a weather report or a test result.

## Routes

| Route | Purpose |
|---|---|
| `GET /` | Serves the homepage |
| `GET /api/weather?city=<city>` | Returns normalized current weather JSON |
| `GET /health` | Confirms that the Flask process is running |

## Testing

Use the cases in `docs/TEST_CASES.md`. Test with a valid city, an intentionally misspelled city, an empty input, and a temporarily unavailable network. Actual API tests require a valid, active key and internet access.

A basic server check is available at `http://127.0.0.1:5000/health`.

## Project responsibilities

- Hareem: HTML page structure and JavaScript search/frontend integration.
- Hiba: CSS styling and responsive layout.
- Adeena: Flask routes and JSON responses.
- Sana: OpenWeatherMap Requests integration and weather response processing.
- Aimen: Test execution, recording actual outcomes, report and presentation.

See `docs/VIVA_AND_TEAM_GUIDE.md` for the team learning guide.
