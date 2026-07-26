from urllib.parse import urljoin
import requests

from services.email_finder import extract_emails_from_html


class EmailHunter:

    def find(self, url):

        pages = [
            url,
            urljoin(url, "/contact"),
            urljoin(url, "/about"),
            urljoin(url, "/career"),
            urljoin(url, "/jobs"),
            urljoin(url, "/employment")
        ]

        emails = set()

        for page in pages:
            try:
                response = requests.get(
                    page,
                    headers={
                        "User-Agent": "Mozilla/5.0"
                    },
                    timeout=10
                )

                for email in extract_emails_from_html(response.text):
                    emails.add(email)

            except Exception:
                pass

        return list(emails)
