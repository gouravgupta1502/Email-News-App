import requests
from send_email import send_email

API_KEY = "ce25a746fad94c97ab4c05f356438f8d"

topic = "Samsung"

# Always use latest url from newsapi.org
url = "https://newsapi.org/v2/everything?" \
       f"q={topic}&" \
       "from=2026-06-14&" \
       "sortBy=publishedAt&" \
       "apiKey=ce25a746fad94c97ab4c05f356438f8d&" \
       "language=en"

request = requests.get(url)
content = request.json()

body = ""
for article in content["articles"][:20]:
       title = article.get("title") or "No title provided"
       description = article.get("description") or "No description provided"
       body = body + title + "\n" + description + "\n" + article["url"] + 2*"\n"

body = body.encode("utf-8")
send_email(body)