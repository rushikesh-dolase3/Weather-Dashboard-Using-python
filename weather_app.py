import requests


def get_weather(city_name, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"q": city_name, "appid": api_key, "units": "metric"}

    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            weather = data['weather'][0]['description']
            print(f"City: {city_name}")
            print(f"Temperature: {temp}°C")
            print(f"Weather: {weather}")
        else:
            # Shows detailed error
            print("City not found or API error!")
            print("Status Code:", response.status_code)
            print("Response:", response.text)

    except requests.exceptions.RequestException as e:
        print("Error connecting to the API:", e)

api_key = "3a62c26e00d86ae66af1767b40a8fc68"


city = input("Enter city name (e.g., Mumbai,IN): ")
get_weather(city, api_key)
