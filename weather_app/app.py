from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "302f25823bf94d2c8e0133323260203"
BASE_URL = "http://api.weatherapi.com/v1/current.json"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error = None

    if request.method == "POST":
        location = request.form.get("location")

        params = {
            "key": API_KEY,
            "q": location,
            "aqi": "yes"
        }

        response = requests.get(BASE_URL, params=params)

        if response.status_code == 200:
            weather_data = response.json()
        else:
            error = "Location not found. Please try again."

    return render_template("index.html", weather=weather_data, error=error)

if __name__ == "__main__":
    app.run(debug=True)