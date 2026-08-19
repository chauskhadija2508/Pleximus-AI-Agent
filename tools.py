def calculator(expression):
    try:
        result = eval(expression)
        return str(result)
    except Exception:
        return "Sorry, I could not calculate that."


import requests



def get_weather(city):
    try:
        # Step 1: Find the city's coordinates
        geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

        geocoding_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        location_response = requests.get(
            geocoding_url,
            params=geocoding_params,
            timeout=10
        )

        if location_response.status_code != 200:
            return "Sorry, I could not find that location."

        location_data = location_response.json()

        if "results" not in location_data or not location_data["results"]:
            return f"Sorry, I could not find the city '{city}'."

        location = location_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Step 2: Get current weather
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code"
        }

        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )

        if weather_response.status_code != 200:
            return "Sorry, I could not get the weather."

        weather_data = weather_response.json()

        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]

        return (
            f"Current weather in {city}: "
            f"{temperature}°C, "
            f"humidity {humidity}%."
        )

    except Exception:
        return "Sorry, there was a problem getting the weather."



def text_utility(text, operation):
    try:
        if operation == "uppercase":
            return text.upper()

        elif operation == "lowercase":
            return text.lower()

        elif operation == "count_words":
            return str(len(text.split()))

        elif operation == "reverse":
            return text[::-1]

        elif operation == "count_characters":
            return str(len(text))

        else:
            return "Sorry, I don't recognize that text operation."

    except Exception:
        return "Sorry, there was a problem processing the text."





def unit_converter(value, from_unit, to_unit):
    try:
        from_unit = from_unit.lower().strip()
        to_unit = to_unit.lower().strip()

        # Normalize unit names
        unit_aliases = {
            "kilometer": "km",
            "kilometers": "km",
            "kilometre": "km",
            "kilometres": "km",
            "km": "km",

            "mile": "miles",
            "miles": "miles",
            "mi": "miles",

            "meter": "meters",
            "meters": "meters",
            "metre": "meters",
            "metres": "meters",
            "m": "meters",

            "foot": "feet",
            "feet": "feet",
            "ft": "feet",

            "kilogram": "kg",
            "kilograms": "kg",
            "kg": "kg",

            "pound": "pounds",
            "pounds": "pounds",
            "lb": "pounds",
            "lbs": "pounds",

            "celsius": "celsius",
            "c": "celsius",

            "fahrenheit": "fahrenheit",
            "f": "fahrenheit",
        }

        from_unit = unit_aliases.get(from_unit, from_unit)
        to_unit = unit_aliases.get(to_unit, to_unit)

        # Length
        length_conversions = {
            ("km", "miles"): lambda x: x * 0.621371,
            ("miles", "km"): lambda x: x / 0.621371,
            ("meters", "feet"): lambda x: x * 3.28084,
            ("feet", "meters"): lambda x: x / 3.28084,
        }

        # Weight
        weight_conversions = {
            ("kg", "pounds"): lambda x: x * 2.20462,
            ("pounds", "kg"): lambda x: x / 2.20462,
        }

        conversion = (from_unit, to_unit)

        if conversion in length_conversions:
            result = length_conversions[conversion](value)

        elif conversion in weight_conversions:
            result = weight_conversions[conversion](value)

        elif from_unit == "celsius" and to_unit == "fahrenheit":
            result = (value * 9 / 5) + 32

        elif from_unit == "fahrenheit" and to_unit == "celsius":
            result = (value - 32) * 5 / 9

        else:
            return f"Sorry, I cannot convert {from_unit} to {to_unit}."

        return f"{value} {from_unit} = {result:.2f} {to_unit}"

    except Exception:
        return "Sorry, I could not perform that conversion."