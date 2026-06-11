# 🤖 AgenticRAG

מערכת RAG לתשאול קבצי תיעוד של כלי Agentic Coding.

## מה המערכת עושה?
סורקת קבצי md של כלי קידוד (Cursor, Claude Code, Kiro וכו'),
מאנדקסת אותם, ומאפשרת לשאול שאלות בשפה טבעית.

## התקנה

pip install -r requirements.txt

צרי קובץ .env עם:

COHERE_API_KEY=...
PINECONE_API_KEY=...
PINECONE_INDEX_NAME=rag-agent
OPENAI_API_KEY=...

## הרצה

python app.py

ואז פתחי דפדפן על http://127.0.0.1:7860

## דוגמאות לשאלות

- "מה ה-DB שנבחר לפרויקט?"
- "תני לי רשימה של כל האזהרות"
- "מה הכללים לגבי RTL?"
- "אילו החלטות טכניות התקבלו?"
- "האם יש הגבלות על שינוי קוד האימות?"

## ארכיטקטורה

- **Cohere** — יצירת embeddings
- **Pinecone** — מסד נתונים וקטורי
- **LlamaIndex** — pipeline של RAG
- **OpenAI GPT-4o** — ניתוב וחילוץ מידע ומענה
- **Gradio** — ממשק משתמש