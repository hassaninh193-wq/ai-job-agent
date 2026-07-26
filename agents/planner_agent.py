import json

from agents.ai_agent import AIAgent


class PlannerAgent:

    def __init__(self):
        self.ai = AIAgent()

    def plan(self, user_request):

        prompt = f"""
أنت Planner Agent.

حلل طلب المستخدم.

أعد JSON فقط.

الشكل المطلوب:

{{
    "type":"search",
    "job":"",
    "country":"",
    "city":null,
    "priority":1
}}

الطلب:

{user_request}
"""

        answer = self.ai.ask(prompt)

        answer = (
            answer
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(answer)

