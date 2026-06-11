from llama_index.core import Settings
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.retrievers import VectorIndexRetriever
from llama_index.core.response_synthesizers import get_response_synthesizer
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.cohere import CohereEmbedding
from src.config import OPENAI_API_KEY, COHERE_API_KEY, EMBED_MODEL, LLM_MODEL, TOP_K

def get_query_engine(index):
    """
    בונה את מנוע השאילתות:
    retriever → postprocessor → synthesizer
    """
    # חשוב: input_type="search_query" (שונה מהאינדוקס!)
    Settings.embed_model = CohereEmbedding(
        api_key=COHERE_API_KEY,
        model_name=EMBED_MODEL,
        input_type="search_query"
    )
    Settings.llm = OpenAI(api_key=OPENAI_API_KEY, model=LLM_MODEL)

    retriever = VectorIndexRetriever(index=index, similarity_top_k=TOP_K)

    synthesizer = get_response_synthesizer(
        response_mode="compact",
        text_qa_template=None   # נשתמש בברירת מחדל — אפשר לשנות
    )

    return RetrieverQueryEngine(
        retriever=retriever,
        response_synthesizer=synthesizer
    )


def answer_question(query_engine, question: str) -> str:
    """מקבלת שאלה ומחזירה תשובה כטקסט."""
    response = query_engine.query(question)
    return str(response)