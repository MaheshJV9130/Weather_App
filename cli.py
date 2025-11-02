import requests
api_key = ""
with open('api.key') as f:
    api_key = f.read()
user_query = input("Enter City : ")
def get_wether(city):
    request = requests.get(f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no")
    data = request.json()
    print(f"Location: {data['location']['name']}, {data['location']['region']}, {data['location']['country']}")
    print(f"Latitude: {data['location']['lat']}, Longitude: {data['location']['lon']}")
    print(f"Timezone: {data['location']['tz_id']}")
    print(f"Local Time: {data['location']['localtime']}")
    print()
    print(f"Temperature: {data['current']['temp_c']}°C")
    print(f"Condition: {data['current']['condition']['text']}")
    print(f"Wind Speed: {data['current']['wind_kph']} km/h")
    print(f"Precipitation: {data['current']['precip_mm']} mm")
    print(f"Humidity: {data['current']['humidity']}%")
    print(f"Cloud Cover: {data['current']['cloud']}%")
    print(f"Visibility: {data['current']['vis_km']} km")
    print(f"UV Index: {data['current']['uv']}")
    
get_wether(user_query)    