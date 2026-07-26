from agents.ai_agent import AIAgent
from services.cv_reader import CVReader


class ApplicationAgent:

    def __init__(self):
        self.ai = AIAgent()
        self.cv = CVReader()


    def create_message(self, company, job, cv_path="data/cv/HASSANIN. ALI_CV.pdf"):

        cv_text = self.cv.extract(cv_path)

        prompt = f"""
اكتب رسالة تقديم عمل احترافية باللغة الإنجليزية.

بيانات المتقدم من السيرة الذاتية:

{cv_text}

الشركة:
{company}

الوظيفة:
{job}

القواعد:
- استخدم فقط المعلومات الموجودة في السيرة الذاتية.
- لا تخترع خبرات.
- اجعل الرسالة قصيرة ومهنية.
- ركز على المهارات المناسبة للوظيفة.
- أخرج Subject و Body فقط.

"""

        return self.ai.ask(prompt)
