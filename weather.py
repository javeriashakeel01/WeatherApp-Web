import requests
from config import API_KEY, BASE_URL


def get_weather(city):

    # API request parameters
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        # Send GET request to the Weather API
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10
        )

        # Check for HTTP errors
        response.raise_for_status()

        # Convert JSON response into a Python dictionary
        data = response.json()

        # Extract required weather information
        weather = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": round(data["main"]["temp"]),
            "humidity": data["main"]["humidity"],
            "wind": data["wind"]["speed"],
            "description": data["weather"][0]["description"]
        }

        return weather

    # Handle HTTP errors
    except requests.exceptions.HTTPError:

        if response.status_code == 404:
            print("Error: City not found.")

        elif response.status_code == 401:
            print("Error: Invalid API key.")

        else:
            print("Error: Unable to retrieve weather data.")

    # Handle connection and timeout errors
    except requests.exceptions.RequestException:
        print("Error: Please check your internet connection.")

    # Handle JSON and missing data errors
    except (KeyError, ValueError):
        print("Error: Invalid weather data received.")

    return None
