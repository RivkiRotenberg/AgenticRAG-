import os
from dotenv import load_dotenv

load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME","rag_agent")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

EMBED_MODEL = "embed-multilingual-v3.0"
LLM_MODEL="gpt-4o"
TOP_K=5
CHUNK_SIZE= 512
CHUNK_OVERLAP = 50