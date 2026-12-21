import math
import requests
import time
import json
import os




def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371000

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2)**2 + \
        math.cos(lat1) * math.cos(lat2) * \
        math.sin(dlon / 2)**2

    return 2 * R * math.asin(math.sqrt(a))
# 反正就一個可以算經緯度直線距離的公式



def find_nearby_attractions(lat, lon, attractions, max_distance):
    result = []

    for city in attractions:
        for attraction in attractions[city]:

            distance = calculate_distance(
                lat,
                lon,
                attraction["latitude"],
                attraction["longitude"]
            )

            if distance <= max_distance:
                result.append({
                    **attraction,
                    "city": city,
                    "distance": distance
                })

    return result


def load_cache():
    if os.path.exists("route_cache.json"):
        with open("route_cache.json", "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cache(cache):
    with open("route_cache.json", "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=4)


def get_routes(lat, lon, attractions, transport, cache):
    if transport == "walk":
        mode = "foot"
    elif transport == "bike":
        mode = "bike"
    else:
        return []

    results = []
    pending = []

    # 先檢查 Cache
    for attraction in attractions:
        lat2 = attraction["latitude"]
        lon2 = attraction["longitude"]

        key = f"{transport}:{lat},{lon}:{lat2},{lon2}"

        if key in cache:
            results.append({
                **attraction,
                "route": cache[key]
            })
        else:
            pending.append(attraction)

    # 全部都有 Cache，不需要呼叫 API
    if len(pending) == 0:
        return results

    # 建立座標字串 要寫成osrm需要的格式
    # https://project-osrm.org/docs/v26.6.1/http.html?utm_source=chatgpt.com#table-service spec在這 可看
    coordinates = [f"{lon},{lat}"] 

    for attraction in pending:
        lat2 = attraction["latitude"]
        lon2 = attraction["longitude"]

        coordinates.append(f"{lon2},{lat2}")

    coordinate_string = ";".join(coordinates)

    destinations = []

    for i in range(1, len(coordinates)):
        destinations.append(str(i))

    url = (
        f"https://routing.openstreetmap.de/routed-{mode}"
        f"/table/v1/driving/{coordinate_string}"
    )

    response = requests.get(
        url,
        params={
            "sources": "0",
            "destinations": ";".join(destinations),
            "annotations": "duration,distance"
        },
        headers={"User-Agent": "DestinationExplorer/1.0"},
        timeout=20
    )

    time.sleep(1)

    if response.status_code != 200:
        return results
    
    with open("route_response.json", "wb") as f:
        f.write(response.content)

    data = response.json()

    if data["code"] != "Ok":
        return results

    durations = data["durations"][0]
    distances = data["distances"][0]

    # 儲存查詢結果
    for i in range(len(pending)):
        attraction = pending[i]

        if durations[i] is None or distances[i] is None:
            continue

        lat2 = attraction["latitude"]
        lon2 = attraction["longitude"]

        key = f"{transport}:{lat},{lon}:{lat2},{lon2}"

        route = {
            "distance": distances[i],
            "duration": durations[i]
        }

        cache[key] = route

        results.append({
            **attraction,
            "route": route
        })

    save_cache(cache)

    return results


def find_available_attractions(
    lat, lon, nearby, transport, cache,
    max_travel_time, stay_time, available_time
):
    results = []

    routes = get_routes(
        lat, lon, nearby, transport, cache
    )

    for attraction in routes:
        duration = attraction["route"]["duration"]

        if duration > max_travel_time:
            continue

        remaining_time = available_time - 2 * duration

        if remaining_time < stay_time:
            continue

        results.append({
            **attraction,
            "remaining_time": remaining_time
        })

    return results



def get_max_distance(transport, max_travel_time,stay_time, available_time):

    travel_time = min(
        max_travel_time,
        (available_time - stay_time) / 2
    )

    if travel_time <= 0:
        return 0

    if transport == "walk":
        speed = 6
    elif transport == "bike":
        speed = 25
    else:
        return 0

    # 這個自己設的

    return speed * 1000 / 3600 * travel_time