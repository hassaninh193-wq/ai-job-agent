import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from services.email_finder import extract_emails_from_html


class CrawlerService:

    def fetch(self, url):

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

            emails = extract_emails_from_html(
                response.text
            )

            text = soup.get_text(
                separator="\n"
            )

            contact_links = []

            for a in soup.find_all("a"):
                href = a.get("href")

                if href:
                    full = urljoin(url, href)

                    if any(x in full.lower() for x in [
                        "contact",
                        "about",
                        "career"
                    ]):
                        contact_links.append(full)

            return {
                "text": text[:3000],
                "emails": list(set(emails)),
                "links": list(set(contact_links))[:5]
            }

        except Exception as e:
            return {
                "error": str(e),
                "emails": []
            }
