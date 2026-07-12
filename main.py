import requests

API_KEY = "ce25a746fad94c97ab4c05f356438f8d"
url = ("https://newsapi.org/v2/everything?q=tesla&from=2026-06-12&sortBy=publishedAt&"
       "apiKey=ce25a746fad94c97ab4c05f356438f8d")

request = requests.get(url)
content = request.json()
for article in content["articles"]:
       print(article["title"])
       print(article["description"])