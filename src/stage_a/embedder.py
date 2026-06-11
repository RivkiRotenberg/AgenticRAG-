from llama_index.embeddings.cohere import CohereEmbedding
from src.config import COHERE_API_KEY, EMBED_MODEL

def get_embed_model():
    """
    מחזירה את מודל ה-embedding של Cohere.
    משתמשים ב-embed-multilingual כי יש לנו עברית.
    """
    return CohereEmbedding(
        api_key=COHERE_API_KEY,
        model_name=EMBED_MODEL,
        input_type="search_document"
    )