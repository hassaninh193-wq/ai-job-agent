from agents.company_agent import CompanyAgent
from agents.application_agent import ApplicationAgent


class ApplyAgent:

    def __init__(self):
        self.company = CompanyAgent()
        self.application = ApplicationAgent()


    def run(self, job, country):

        companies = self.company.search(job, country)

        results = []

        for company in companies:

            if not company.get("emails"):
                continue

            message = self.application.create_message(
                company["name"],
                job
            )

            results.append({
                "company": company["name"],
                "email": company["emails"],
                "message": message
            })

        return results
