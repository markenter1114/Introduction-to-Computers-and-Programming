import json
import train
import station
import route
import weather


def format_time(seconds):
    hours = int(seconds // 3600)
    minutes = int(seconds % 3600 // 60)

    return f"{hours:02d}:{minutes:02d}"


def format_duration(seconds):
    hours = int(seconds // 3600)
    minutes = int(seconds % 3600 // 60)

    return f"{hours} 小時 {minutes} 分鐘"

#在其他的function算的時候都是用秒 現在轉回比較好看的形式


station_data = station.load_stations()
cache = route.load_cache()

with open("attractions.json", "r", encoding="utf-8") as f:
    attractions = json.load(f)


# 輸入條件
date = input("旅行日期 (YYYYMMDD)（七天之內噢，過去的日期也不行）: ")
start_station = input("出發車站: ")
start_station_code = station.get_station_code(station_data, start_station)

start_time = input("最早出發時間 (HH:MM): ")
end_time = input("最晚返回時間 (HH:MM): ")

stay_time = int(input("景點最少停留時間 (分鐘): "))
transport = input("當地交通方式 (walk/bike): ")
max_travel_time = int(input("可接受的單程移動時間 (分鐘): "))

if stay_time < 0 or max_travel_time < 0:
    print("時間不可為負數")
    exit()


# 下載火車時刻表
filename = train.download_timetable(date)

if start_station_code is None:
    print("找不到出發車站")
    exit()

if filename is None:
    print("無法取得時刻表")
    exit()

# 搜尋可往返車站
stations = train.find_available_stations(
    filename,
    start_station_code,
    start_time,
    end_time,
    stay_time
)

if len(stations) == 0:
    print("沒有符合條件的車站")
    exit()

station_codes = list(stations.keys())

# 依照可用時間排序
station_codes.sort(
    key=lambda code: stations[code]["available_time"],
    reverse=True
)

weather_locations = None

while True:

    print("\n" + "=" * 50)
    print("符合條件的車站")
    print("=" * 50)

    for i in range(len(station_codes)):
        code = station_codes[i]
        name = station.get_station_name(station_data, code)
        available_time = stations[code]["available_time"]

        print(
            f"[{i + 1}] {name}",
            format_duration(available_time)
        )

    print("[0] 結束程式")

    choice = input("\n請選擇車站: ")
    
    if not choice.isdigit():
        print("無效的選項")
        continue

    choice = int(choice)

    if choice == 0:
        break

    if choice < 1 or choice > len(station_codes):
        print("無效的選項")
        continue

    code = station_codes[choice - 1]

    name = station.get_station_name(station_data, code)
    lat, lon = station.get_station_location(station_data, code)

    selected_station = stations[code]
    outbound = selected_station["outbound"]
    inbound = selected_station["inbound"]
    available_time = selected_station["available_time"]

    print("\n" + "=" * 50)
    print(name + "車站")
    print("=" * 50)

    # 火車資訊
    print("\n【去程】")
    print("車次:", outbound["train"])
    print("出發:", format_time(outbound["departure"]))
    print("抵達:", format_time(outbound["arrival"]))

    print("\n【回程】")
    print("車次:", inbound["train"])
    print("出發:", format_time(inbound["departure"]))
    print("抵達:", format_time(inbound["arrival"]))

    print("\n可用時間:", format_duration(available_time))

    # 天氣資訊
    if weather_locations is None:
        weather_locations = weather.load_weather()

    city = station.get_station_city(station_data, code)
    location = weather.find_location(city, weather_locations)

    print("\n【白天天氣預報 06:00 - 18:00】")

    if location is not None:
        forecast = weather.get_forecast(location, date)

        if forecast:
            print("預報地點:", location["LocationName"])
            print("天氣:", forecast.get("weather", "無資料"))
            print("平均溫度:", forecast.get("temperature", "--"), "°C")
            print("最高溫度:", forecast.get("max_temperature", "--"), "°C")
            print("最低溫度:", forecast.get("min_temperature", "--"), "°C")
            print("降雨機率:", forecast.get("rain_probability", "--"), "%")
        else:
            print("指定日期沒有預報資料")
    else:
        print("無法取得天氣資料")

    # 計算搜尋半徑
    max_distance = route.get_max_distance(
        transport,
        max_travel_time * 60,
        stay_time * 60,
        available_time
    )

    # 搜尋附近景點
    nearby = route.find_nearby_attractions(
        lat, lon, attractions, max_distance
    )

    print("\n正在查詢景點路線...（啦啦啦啦）")

    results = route.find_available_attractions(
        lat, lon, nearby, transport, cache,
        max_travel_time * 60,
        stay_time * 60,
        available_time
    )

    # 依照交通時間排序
    results.sort(
        key=lambda attraction: attraction["route"]["duration"]
    )

    print("\n【推薦景點】")

    if len(results) == 0:
        print("目前沒有取得符合條件的推薦景點，可自行探索")

    for i in range(len(results)):
        attraction = results[i]
        route_info = attraction["route"]

        print(f"\n[{i + 1}] {attraction['name']}")
        print("所在地:", attraction["city"])
        print("路線距離:", round(route_info["distance"]), "m")
        print("預估單程時間:", round(route_info["duration"] / 60, 1), "分鐘")
        print("預估可停留時間:",
              format_duration(attraction["remaining_time"]))
        print("景點資訊:", attraction["url"])

    input("\n按 Enter 返回車站列表...")
    #其實你輸入什麼都沒差 反正一定要回到車站列表
