import requests
from config import API_KEY



def load_weather():
    url = (
        "https://opendata.cwa.gov.tw"
        "/api/v1/rest/datastore/F-D0047-091"
    )

    response = requests.get(
        url,
        params={
            "Authorization": API_KEY,
            "format": "JSON"
        },
        timeout=30
    )

    if response.status_code != 200:
        return []

    # 將 JSON 儲存到本地端
    with open("weather.json", "wb") as f:
        f.write(response.content)

    data = response.json()

    locations = []

    for group in data["records"]["Locations"]:
        for location in group["Location"]:
            locations.append(location)

    return locations


def find_location(city, locations):
    for location in locations:
        name = location["LocationName"].replace("台", "臺")

        if name == city:
            return location

    return None


def get_forecast(location, date):
    results = {}

    date = f"{date[:4]}-{date[4:6]}-{date[6:8]}"

    wanted = {
        "Temperature": "temperature",
        "MaxTemperature": "max_temperature",
        "MinTemperature": "min_temperature",
        "ProbabilityOfPrecipitation": "rain_probability",
        "Weather": "weather"
    }

    for element in location["WeatherElement"]:
        for period in element["Time"]:

            if period["StartTime"] != date + "T06:00:00+08:00":
                continue

            value = period["ElementValue"][0]

            for field in value:
                if field in wanted:
                    results[wanted[field]] = value[field]

    return results