import re
from bs4 import BeautifulSoup


JUNK_PATTERNS = [
    'example@',
    '@example.',
    'noreply',
    'no-reply',
    'sentry',
    'wixpress',
    '@test.',
    'username@',
    'user@',
    'sample@',
]


def deobfuscate_text(text):
    text = re.sub(
        r'\s*[\[\(\{]\s*at\s*[\]\)\}]\s*',
        '@',
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(
        r'\s*[\[\(\{]\s*dot\s*[\]\)\}]\s*',
        '.',
        text,
        flags=re.IGNORECASE
    )

    return text


def extract_emails_from_html(html):
    emails = set()

    if not html:
        return []


    text = deobfuscate_text(html)

    pattern = r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'


    for email in re.findall(pattern, text):
        email = email.lower()

        if any(x in email for x in JUNK_PATTERNS):
            continue

        emails.add(email)


    soup = BeautifulSoup(html, "html.parser")

    for a in soup.find_all("a", href=True):
        href = a["href"].lower()

        if href.startswith("mailto:"):
            email = href.replace("mailto:", "").split("?")[0]

            if "@" in email:
                emails.add(email)


    return list(emails)
