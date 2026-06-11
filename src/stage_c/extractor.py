from openai import OpenAI
from src.config import OPENAI_API_KEY
import json

client = OpenAI(api_key=OPENAI_API_KEY)

EXTRACTION_PROMPT = """אתה מחלץ מידע מובנה ממסמכי תיעוד טכני.
מהטקסט הבא, זהה ורשום פריטים לפי הקטגוריות הבאות:

1. decisions — כל בחירה טכנית: כלי, שפה, DB, ספרייה, ארכיטקטורה
   דוגמאות: "נבחר PostgreSQL", "משתמשים ב-JWT", "expiry set to 24 hours"

2. rules — כל כלל, הנחיה, דרישה, או תקן
   דוגמאות: "כל מסך בעברית חייב RTL", "יש להשתמש ב-Alembic"

3. warnings — כל אזהרה, הגבלה, או "לא לגעת ב..."
   דוגמאות: "Do not modify", "לא לשנות", "רגיש", "without testing"

חשוב: גם משפט קצר אחד יכול להיות פריט. אל תדלג על כלום.

החזר JSON בלבד, ללא הסברים, ללא ```json, בפורמט:
{
  "decisions": [{"title": "...", "summary": "..."}],
  "rules": [{"rule": "...", "scope": "..."}],
  "warnings": [{"area": "...", "message": "...", "severity": "high/medium/low"}]
}

אם אין פריטים מסוג מסוים — החזר רשימה ריקה [].

טקסט:
"""

def extract_structured_items(text: str, source_meta: dict) -> dict:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": EXTRACTION_PROMPT + text}],
        temperature=0
    )

    raw = response.choices[0].message.content.strip()
    
    # ניקוי אם יש ```json
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print("שגיאת JSON:", raw[:200])
        data = {"decisions": [], "rules": [], "warnings": []}

    for category in data:
        for item in data[category]:
            item["source"] = source_meta

    return data