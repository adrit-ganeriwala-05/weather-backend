import requests
import logging
logging.basicConfig(level=logging.INFO)

API_KEY = "ca721f776478fe77f5530659fc804e1f"
def get_coordinates(city):
    geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
    try:
        response = requests.get(geo_url)
        data = response.json()
    except Exception as e:
        logging.error(f"Network error in geocoding: {e}")
        return None

    # API key errors
    if isinstance(data, dict) and data.get("cod") == 401:
        logging.error("Invalid API key.")
        return None
    if isinstance(data, dict) and data.get("cod") == 429:
        logging.error("Rate limit exceeded.")
        return None

    # City not found
    if not data or not isinstance(data, list):
        logging.error("City not found or bad format.")
        return None

    return data[0]["lat"], data[0]["lon"]

def get_temperature(lat, lon):
    weather_url = (
        f"https://api.openweathermap.org/data/3.0/onecall?"
        f"lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(weather_url)
        data = response.json()
    except Exception as e:
        logging.error(f"Network error in weather service: {e}")
        return None

    # missing or unexpected structure
    if "current" not in data or "temp" not in data["current"]:
        logging.error("Temperature data missing from weather API response.")
        return None

    return data["current"]["temp"]

def get_weather(city):
    coords = get_coordinates(city)
    if coords is None:
        return None

    lat, lon = coords
    temperature = get_temperature(lat, lon)
    return temperature
