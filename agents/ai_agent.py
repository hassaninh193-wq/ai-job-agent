import requests
from config import GEMINI_API_KEY


class AIAgent:
    def __init__(self):
        self.url = (
            f"https://generativelanguage.googleapis.com/v1beta/"
            f"models/gemini-3.6-flash:generateContent?key={GEMINI_API_KEY}"
        )

    def ask(self, prompt):
        headers = {
            "Content-Type": "application/json"
        }

        data = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        }

        response = requests.post(self.url, headers=headers, json=data)

        if response.status_code != 200:
            return f"Error: {response.text}"

        result = response.json()

        return result["candidates"][0]["content"]["parts"][0]["text"]
