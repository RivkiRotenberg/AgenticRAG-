from llama_index.core.workflow import Workflow, step, Event, StartEvent, StopEvent
from dataclasses import dataclass

# --- הגדרת Events ---

@dataclass
class QuestionReceivedEvent(Event):
    question: str

@dataclass
class RetrievalDoneEvent(Event):
    question: str
    chunks: list
    scores: list

@dataclass
class ValidationFailedEvent(Event):
    reason: str

# --- הגדרת ה-Workflow ---

class RAGWorkflow(Workflow):

    @step
    async def validate_input(self, event: StartEvent) -> QuestionReceivedEvent | StopEvent:
        """שלב 1: ולידציה — שאלה לא ריקה, לא קצרה מדי."""
        question = event.get("question", "").strip()

        if not question:
            return StopEvent(result="שגיאה: השאלה ריקה.")
        if len(question) < 3:
            return StopEvent(result="שגיאה: השאלה קצרה מדי.")

        return QuestionReceivedEvent(question=question)

    @step
    async def retrieve(self, event: QuestionReceivedEvent) -> RetrievalDoneEvent | StopEvent:
        """שלב 2: חיפוש סמנטי ב-Pinecone."""
        # retriever מוזרק מבחוץ דרך ctx או global
        from src.stage_a.retriever import get_query_engine
        # ... (הרחבה: להעביר index דרך context)

        nodes = []  # placeholder — יוחלף עם retriever אמיתי
        if not nodes:
            return StopEvent(result="לא נמצא מידע רלוונטי.")

        return RetrievalDoneEvent(
            question=event.question,
            chunks=[n.text for n in nodes],
            scores=[n.score for n in nodes]
        )

    @step
    async def generate_answer(self, event: RetrievalDoneEvent) -> StopEvent:
        """שלב 3: שליחה ל-LLM עם ה-chunks שנמצאו."""
        context = "\n---\n".join(event.chunks)
        # כאן תבוא קריאה ל-OpenAI עם הפרומפט
        answer = f"[LLM Answer based on {len(event.chunks)} chunks]"
        return StopEvent(result=answer)