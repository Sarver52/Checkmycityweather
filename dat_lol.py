import requests as dat
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = "49d18671f97b1f157a1f498674aff9fe"
city = input('City: ')
url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
print(url)
try:
    data = dat.get(url).json()
    if str(data["cod"]) == "200":
        print(data)
        main = data['weather'][0]['main']
        description = data['weather'][0]['description']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']

        print(main)
        print(description)
        print(temp)
        print(humidity)
        print(wind_speed)
    else:
        print(data["message"])
except dat.exceptions.RequestException as e:
    print(str(e))
