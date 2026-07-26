import requests


class SearchAgent:

    def search(self, query):

        query = query.replace(" ", "+")

        sites = [
            f"https://www.indeed.com/jobs?q={query}&l=Romania",
            f"https://www.linkedin.com/jobs/search/?keywords={query}&location=Romania",
        ]

        results = []

        for url in sites:
            try:
                response = requests.get(
                    url,
                    headers={
                        "User-Agent": "Mozilla/5.0"
                    },
                    timeout=10
                )

                if response.status_code == 200:
                    results.append(url)

            except Exception:
                pass

        return results
