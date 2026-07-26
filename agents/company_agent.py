import json

from services.company_finder import CompanyFinder
from services.email_hunter import EmailHunter
from agents.ai_agent import AIAgent


class CompanyAgent:

    def __init__(self):
        self.finder = CompanyFinder()
        self.email_hunter = EmailHunter()
        self.ai = AIAgent()


    def search(self, job, country):

        results = self.finder.search(job, country)

        if not results:
            return []


        prompt = f"""
أنت وكيل توظيف.

اختر فقط الشركات الحقيقية التي يمكن أن توظف عمالاً.

استبعد:
- المقالات
- الأخبار
- الأدلة العامة
- قواعد البيانات

أعد JSON فقط:

[
 {{
 "name":"company name",
 "url":"website"
 }}
]

النتائج:
{results}
"""

        filtered = self.ai.ask(prompt)

        try:
            clean = filtered.replace("```json", "").replace("```", "").strip()
            companies = json.loads(clean)

        except Exception as e:
            print("JSON ERROR:", e)
            print(filtered)
            return []


        final = []

        for company in companies:

            emails = self.email_hunter.find(company["url"])

            final.append({
                "name": company["name"],
                "url": company["url"],
                "emails": emails
            })


        return final
