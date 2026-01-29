import requests

API_KEY = "131a37fc44c84180957183316262701"
BASE_URL = "http://api.weatherapi.com/v1/current.json"


def get_weather(city):
    params = {
        "key": API_KEY,
        "q": city,
        "aqi": "no"
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if "error" in data:
        print("Error fetching weather data:")
        print(data["error"]["message"])
        return

    print("\n=== Weather Report ===")
    print(f"City: {data['location']['name']}")
    print(f"Country: {data['location']['country']}")
    print(f"Temperature: {data['current']['temp_c']} °C")
    print(f"Humidity: {data['current']['humidity']}%")
    print(f"Wind Speed: {data['current']['wind_kph']} km/h")
    print(f"Condition: {data['current']['condition']['text']}")


def main():
    city = input("Enter city name: ").strip()
    get_weather(city)


if __name__ == "__main__":
    main()
