from urllib.request import urlopen
from bs4 import BeautifulSoup
import re

url = "https://docs.python.org/3.8/library/index.html"

with urlopen(url) as response:
    html = response.read()

soup = BeautifulSoup(html, "html.parser")

items = soup.find_all("li", class_ = "toctree-l2")


results = []

for item in items:
    raw = re.findall(r"<code.*?<\/code>", str(item))

    for code in raw:
        clean = re.sub(r"<.*?>", "", code)
        results.append(clean.strip())

result = sorted(set(results))

print(result)