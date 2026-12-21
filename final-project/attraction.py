import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, parse_qs
import re
import json
import time

url = "https://www.taiwan.net.tw/m1.aspx?sNo=0001016"


def get_city_links():
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    cities = {}

    for link in soup.find_all("a", class_="dimCard is-center"):
        name = link.text.strip()
        cities[name] = urljoin(url, link["href"])

    return cities


def get_attraction_links(city_url):
    response = requests.get(city_url)
    soup = BeautifulSoup(response.text, "html.parser")

    area = soup.find("div", id="attractionList")
    attractions = set()

    for link in area.find_all("a", class_="card-link"):
        href = urljoin(city_url, link["href"])
        attractions.add(href)

    return list(attractions)

def get_attraction(url):
    response = requests.get(url)

    if response.status_code != 200:
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    name = soup.find("h2")
    area = soup.find("dl", class_="info-table")

    if name is None or area is None:
        return None

    name = name.text.strip()

    for item in area.find_all("dt"):
        if item.text.strip() == "經度/緯度：":

            coordinates = item.find_next_sibling("dd")

            if coordinates is None:
                return None

            longitude, latitude = coordinates.text.strip().split("/")

            return {
                "name": name,
                "longitude": float(longitude),
                "latitude": float(latitude),
                "url": url
            }

    return None


cities = get_city_links()

attractions = {}

for city in cities:
    attractions[city] = []

    links = get_attraction_links(cities[city])

    for link in links:
        attraction = get_attraction(link)

        if attraction is not None:
            attractions[city].append(attraction)
        else:
            print("擷取失敗:", link)

        time.sleep(1)

    with open("attractions.json", "w", encoding="utf-8") as f:
        json.dump(attractions, f, ensure_ascii=False, indent=4)

print("爬完了")


###啦啦啦 