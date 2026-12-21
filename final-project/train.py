import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def download_timetable(date):
    url = "https://ods.railway.gov.tw/tra-ods-web/ods/download/dataResource/railway_schedule/JSON/list"
    
    filename = date + ".json"

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    for link in soup.find_all("a"):
        if link.text.strip() == filename:
            download_url = urljoin(url, link["href"])
            response = requests.get(download_url)

            if response.status_code == 200:
                with open(filename, "wb") as f:
                    f.write(response.content)

                return filename

            return None

    return None

def time_to_seconds(time):
    parts = time.split(":")
    seconds = int(parts[0]) * 3600 + int(parts[1]) * 60

    if len(parts) == 3:
        seconds += int(parts[2])
    #這個東西是因為不只是用這個來轉換輸入的時間
    return seconds

def find_available_stations(filename, start_station_code,start_time, end_time, stay_time):

    with open(filename, "r", encoding="utf-8-sig") as f:
        data = json.load(f)

    trains = data["TrainInfos"]

    start = time_to_seconds(start_time)
    end = time_to_seconds(end_time)

    outbound = {}
    inbound = {}

    for train in trains:
        stops = train["TimeInfos"]

        for i in range(len(stops)):
            if stops[i]["Station"] != start_station_code:
                continue

            # 去程
            dep = time_to_seconds(stops[i]["DEPTime"])

            if dep >= start:
                for j in range(i + 1, len(stops)):
                    station = stops[j]["Station"]
                    arr = time_to_seconds(stops[j]["ARRTime"])

                    if dep <= arr <= end:
                        if station not in outbound or arr < outbound[station]["arrival"]:
                            outbound[station] = {
                                "train": train["Train"],
                                "departure": dep,
                                "arrival": arr
                            }

            # 回程
            arr = time_to_seconds(stops[i]["ARRTime"])

            if arr <= end:
                for j in range(i):
                    station = stops[j]["Station"]
                    dep = time_to_seconds(stops[j]["DEPTime"])

                    if start <= dep <= arr:
                        if station not in inbound or dep > inbound[station]["departure"]:
                            inbound[station] = {
                                "train": train["Train"],
                                "departure": dep,
                                "arrival": arr
                            }

    # 整合
    available_stations = {}

    for station in outbound:
        if station in inbound and station != start_station_code: #python也太酷了 中文的井字號也可以是註解符號
            available_time = (inbound[station]["departure"]- outbound[station]["arrival"])

            if available_time >= stay_time * 60:
                available_stations[station] = {
                    "outbound": outbound[station],
                    "inbound": inbound[station],
                    "available_time": available_time
                }

    return available_stations
