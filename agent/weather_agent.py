import requests

API_KEY = "f3532c48dec7d2a6da55826f8c03f169"

def get_weather(city: str):
    try:
        city = city.title()

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)

        print("Status Code:", response.status_code)
        print("Raw Response:", response.text)

        if response.status_code != 200:
            return "Weather data not available. (API not ready yet)"

        data = response.json()

        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]

        return f"{city}: {temp}°C, {desc}"

    except Exception as e:
        return f"Error: {e}"


def agent(query: str):
    query = query.lower()

    if "weather in" in query:
        city = query.replace("weather in", "").strip()
        return get_weather(city)
    else:
        return "I can only provide weather information."


if __name__ == "__main__":
    print(agent("Weather in Hyderabad"))