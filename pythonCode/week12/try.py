import requests

response = requests.get("https://example.com")

print(response.headers)
print(response.headers.get("Content-Type"))