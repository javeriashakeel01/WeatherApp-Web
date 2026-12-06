import weather

print("===== WEATHER APPLICATION =====")

city = input("Enter city name: ")

weather_data = weather.get_weather(city)

if weather_data:
    print("\n===== CURRENT WEATHER =====")
    print("City:", weather_data["city"])
    print("Country:", weather_data["country"])
    print("Temperature:", weather_data["temperature"], "°C")
    print("Weather:", weather_data["description"])
    print("Humidity:", weather_data["humidity"], "%")
    print("Wind Speed:", weather_data["wind"], "m/s")

else:
    print("Unable to display weather information.")
