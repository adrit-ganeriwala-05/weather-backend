from weather.api import get_weather
from weather.models import Weather

city = input("Enter a city name: ")
temperature = get_weather(city)

if temperature is None:
    print("Sorry, could not fetch weather data.")
    exit()
    
weather = Weather(city, temperature)
weather.show()