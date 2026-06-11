import certifi
import os
os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

import gradio as gr
from src.stage_a.loader import load_md_files
from src.stage_a.indexer import build_index
from src.stage_a.retriever import get_query_engine, answer_question
from src.stage_c.router import route_question
from src.stage_c.extractor import extract_structured_items
from src.stage_c.structured_store import query_items, save_items

# --- אתחול ---
print("טוען קבצים ובונה אינדקס...")
docs = load_md_files("data/mock_md_files", tool_name="openai_tool")
index = build_index(docs)
query_engine = get_query_engine(index)
print("מוכן!")

# --- לוגיקת הצ'אט ---
def chat(question, history):
    if not question.strip():
        return "אנא הכנס שאלה."

    route = route_question(question)
    print(f">>> ניתוב: {route}")

    if route == "structured":
        question_lower = question.lower()

        if any(w in question_lower for w in ["אזהר", "warning", "רגיש", "לא לגעת", "סכנה"]):
            category = "warnings"
        elif any(w in question_lower for w in ["כלל", "rule", "הנחי", "חוק", "rtl"]):
            category = "rules"
        elif any(w in question_lower for w in ["החלט", "decision", "בחר", "בחיר", "ארכיטקט"]):
            category = "decisions"
        else:
            category = None

        if category:
            results = query_items(category, keyword=question)
            if results:
                formatted = "\n".join([str(r) for r in results[:5]])
                return f"📋 נמצא ב-{category}:\n{formatted}"
        else:
            all_results = []
            for cat in ["decisions", "rules", "warnings"]:
                results = query_items(cat, keyword=question)
                for r in results[:2]:
                    all_results.append(f"[{cat}] {r}")
            if all_results:
                return "📋 תוצאות:\n" + "\n".join(all_results)

    return answer_question(query_engine, question)

# --- ממשק Gradio ---
with gr.Blocks(title="RAG Agent - תיעוד כלי Agentic") as app:
    gr.Markdown("# 🤖 RAG Agent\nשאל שאלות על קבצי התיעוד של כלי הקידוד שלך")
    chatbot = gr.ChatInterface(
        fn=chat,
        examples=[
            "מה ה-DB שנבחר לפרויקט?",
            "תני לי רשימה של כל האזהרות",
            "מה הכללים לגבי RTL?",
            "אילו החלטות התקבלו?"
        ]
    )

app.launch()