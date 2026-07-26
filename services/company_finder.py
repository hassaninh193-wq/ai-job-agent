import requests
from bs4 import BeautifulSoup

from services.crawler_service import CrawlerService
from services.email_finder import extract_emails_from_html


class CompanyFinder:

    def __init__(self):
        self.crawler = CrawlerService()

    def search(self, job, country):

        query = f"{job} company factory manufacturer in {country}"

        url = "https://html.duckduckgo.com/html/"

        results = []

        blocked_words = [
            "guide",
            "report",
            "market",
            "list of",
            "best bakeries",
            "data"
        ]

        try:
            response = requests.post(
                url,
                data={"q": query},
                headers={
                    "User-Agent": "Mozilla/5.0"
                },
                timeout=15
            )

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            for item in soup.select(".result")[:15]:

                title = item.select_one(".result__title")
                link = item.select_one(".result__a")

                if not title or not link:
                    continue

                name = title.get_text(
                    " ",
                    strip=True
                )

                url = link.get("href")

                low = name.lower()

                if any(word in low for word in blocked_words):
                    continue

                contact = self.crawler.fetch(url)

                emails = []

                if isinstance(contact, dict):
                    text = contact.get("text", "")
                    emails = extract_emails_from_html(text)

                results.append({
                    "name": name,
                    "url": url,
                    "emails": emails
                })

        except Exception as e:
            return [{"error": str(e)}]

        return results
