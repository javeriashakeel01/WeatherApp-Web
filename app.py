from flask import Flask, render_template, request
import weather

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    weather_data = None
    error = None

    if request.method == "POST":

        city = request.form.get("city", "").strip()

        if city:
            weather_data = weather.get_weather(city)

            if weather_data is None:
                error = "Unable to retrieve weather information."
        else:
            error = "Please enter a city name."

    return render_template(
        "index.html",
        weather=weather_data,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
