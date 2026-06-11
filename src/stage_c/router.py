from openai import OpenAI
from src.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

ROUTING_PROMPT = """
קבל שאלה והחלט איזה סוג חיפוש מתאים לה.

אפשרויות:
- "semantic" — שאלה פתוחה על תוכן, הסבר, או "איך"
- "structured" — שאלה על רשימה, החלטה ספציפית, כלל, אזהרה, או תנאי זמן

ענה במילה אחת בלבד: semantic או structured.

שאלה: {question}
"""

def route_question(question: str) -> str:
    """מחזירה 'semantic' או 'structured'."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": ROUTING_PROMPT.format(question=question)}],
        temperature=0
    )
    answer = response.choices[0].message.content.strip().lower()
    return answer if answer in ["semantic", "structured"] else "semantic"