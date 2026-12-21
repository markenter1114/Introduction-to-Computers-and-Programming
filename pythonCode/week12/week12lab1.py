from urllib.request import urlopen
from bs4 import BeautifulSoup

url = "https://docs.python.org/3.8/library/index.html"

with urlopen(url) as response:
    html = response.read()

soup = BeautifulSoup(html, "html.parser")

items = soup.find_all("li", class_ = "toctree-l2")

for item in items:
    print(item.get_text())