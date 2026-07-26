import requests
from bs4 import BeautifulSoup


class SearchAgent:

    def search(self, query):

        url = "https://www.google.com/search"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        params = {
            "q": query
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=20
        )

        soup = BeautifulSoup(response.text, "html.parser")

        links = []

        for a in soup.find_all("a", href=True):

            href = a["href"]

            if href.startswith("/url?q="):

                real = href.split("/url?q=")[1].split("&")[0]

                if real not in links:
                    links.append(real)

        return links[:10]
