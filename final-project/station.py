import json


def load_stations():
    with open("stationInfo.json", "r", encoding="utf-8-sig") as f:
        data = json.load(f)

    stations = {}

    for station in data:
        stations[station["stationCode"]] = station

    return stations


def get_station_code(stations, station_name):
    for code in stations:
        if stations[code]["stationName"] == station_name:
            return code

    return None


def get_station_location(stations, station_code):
    lat, lon = stations[station_code]["gps"].split()

    return float(lat), float(lon)


def get_station_name(stations, station_code):
    return stations[station_code]["stationName"]

def get_station_city(stations, station_code):
    address = stations[station_code]["stationAddrTw"]
    return address[:3].replace("台", "臺")