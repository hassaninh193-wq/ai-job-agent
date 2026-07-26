import requests
from bs4 import BeautifulSoup


class MapsService:

    def search_places(self, query, country):

        search_query = f"{query} in {country}"

        url = (
            "https://www.google.com/maps/search/"
            + search_query.replace(" ", "+")
        )

        results = []

        try:
            response = requests.get(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0"
                },
                timeout=15
            )

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            text = soup.get_text(
                separator="\n"
            )

            results.append({
                "query": search_query,
                "data": text[:3000],
                "maps_url": url
            })

        except Exception as e:
            results.append({
                "error": str(e),
                "maps_url": url
            })

        return results
