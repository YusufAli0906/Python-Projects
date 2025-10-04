import requests
import json

API_KEY = '330c1efeeb7490bf9928256d97bba52f'

city_name = 'Brampton'
state_code = 'Ontario'
country_code = 'CA'

# First get the cordinates of the city
res = requests.get(f'http://api.openweathermap.org/geo/1.0/direct?q={city_name},{state_code},{country_code}&limit=5&appid={API_KEY}')
res.raise_for_status()


# Return a location Python data structure of lists and dictionaries containing JSON data
location_data = json.loads(res.text)

# Get the latitude and longitude
lat = location_data[0]['lat']
lon = location_data[0]['lon']

print(f'Lat: {lat}\nLon: {lon}')

# Get the current weather for a location based on the cordinates
res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&appid={API_KEY}')
res.raise_for_status()

# Return a weather Python data structure of lists and dictionaries containing JSON data
weather_data = json.loads(res.text)

# Find the main values, access nested dictionary values
temp = round(weather_data['main']['temp'], 1)
feels_like = round(weather_data['main']['feels_like'], 1)
humidity = weather_data['main']['humidity']
temp_min = round(weather_data['main']['temp_min'], 1)
temp_max = round(weather_data['main']['temp_max'], 1)

visibility = weather_data['visibility']

wind_speed = round(weather_data['wind']['speed'], 1)

cloudiness = weather_data['clouds']['all']

weather_main = weather_data['weather'][0]['main'] # Ex. 'rain'
weather_description = weather_data['weather'][0]['description']

timezone = weather_data['timezone']

print(f'''
=====Weather Data for {city_name},{state_code},{country_code}=====
Current temp: {temp}
Feels like: {feels_like}
Humidity: {humidity}%
Min temp: {temp_min}
Max temp: {temp_max}

Visibility: {visibility}
Wind speed: {wind_speed}
Cloudiness: {cloudiness}%

Weather: {weather_main}
Weather description: {weather_description}

Timezone: {timezone}''')
