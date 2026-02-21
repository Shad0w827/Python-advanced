# API(Application programming interface)
# -> connection between computer programs

import requests
api_key = "8b0db1df03913b8c95442f6e9c821333"
city = input("Enter the city name")
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
response = requests.get(url)
if response.status_code == 200: 
    data=response.json()
    print(f"The weather in {city} is {data['weather'] [0]['description']}")
    print(f"The temperature is {data['main']['temp']}C")
    print(f" the humidity is {data['main']['humidity']}%")
    print(f"The timezone is {data['timezone']}")
    print(f"Over in {city} it feels like {data['main']['feels_like']}")
    print(f"The clouds are {data['clouds']['all']}")
    print(f"The wind speed is {data['wind']['speed']}mph")
    print(f"The wind gust is {data['wind']['gust']}")
    print(f"The pressure is {data['main']['pressure']}")
else:
    print("Failed to fetch weather data. Please check the API key and city name.")