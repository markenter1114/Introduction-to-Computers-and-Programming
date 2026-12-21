from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError
import json
import os

api_key = os.getenv("TMDB_API_KEY")


keyword = input("Search movie: ")
url = "https://api.themoviedb.org/3/search/movie"
params = {
    "api_key": api_key,
    "query": keyword
}
url = url + "?" + urlencode(params)

try:
    with urlopen(url) as response:
        data = json.load(response)

except HTTPError as e:
    if e.code == 401:
        print("Invalid API key")
    else:
        print(e)
    exit()


movies = []
for m in data["results"]:
    if m["vote_count"] >= 100 and m["release_date"]:
        movies.append(m)

movies = sorted(
    movies,
    key=lambda m: (m["vote_average"], m["vote_count"]),
    reverse=True
)
movies = movies[:5]


print("#  Title  Year  Rate  Votes")
for i, m in enumerate(movies, start=1):
    print(i, m["title"], m["release_date"][:4], m["vote_average"], m["vote_count"])


choice = int(input("Pick a movie (1-5): "))

selected = movies[choice - 1]
movie_id = selected["id"]

url = f"https://api.themoviedb.org/3/movie/{movie_id}"

params = {
    "api_key": api_key
}

url = url + "?" + urlencode(params)

with urlopen(url) as response:
    detail = json.load(response)

runtime = detail["runtime"]

genres = []

for g in detail["genres"]:
    genres.append(g["name"])

title = selected["title"]
year = selected["release_date"][:4]

print(f"Title:   {title} ({year})")
print(f"Runtime: {runtime} min")
print(f"Genres:  {', '.join(genres)}")


movie = {
    "id": movie_id,
    "title": title,
    "year": year,
    "rating": selected["vote_average"],
    "runtime": runtime,
    "genres": genres
}

movie = {
    "id": movie_id,
    "title": title,
    "year": year,
    "rating": selected["vote_average"],
    "runtime": runtime,
    "genres": genres
}

try:
    with open("watchlist.json", "r") as f:
        watchlist = json.load(f)

except FileNotFoundError:
    watchlist = []

duplicate = False

for m in watchlist:
    if m["id"] == movie_id:
        duplicate = True
        break

if duplicate:
    print("Already in watchlist.json - skipped")

else:
    watchlist.append(movie)

    with open("watchlist.json", "w") as f:
        text = json.dumps(watchlist, indent=2)
        f.write(text)
    