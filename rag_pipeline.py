from  langchain_ollama import OllamaEmbeddings
from langchain_groq import ChatGroq

DB_PATH = 'vectorstore'

embeddings = OllamaEmbeddings(model='nomic-embed-text:latest')

# Lazy-loaded FAISS-backed vector DB to avoid import-time failure when faiss
# is not installed in environments that don't need it immediately.
_vector_db = None

def get_vector_db():
    """Return a cached FAISS vectorstore; raise a clear error if faiss is missing."""
    global _vector_db
    if _vector_db is None:
        try:
            from langchain_community.vectorstores import FAISS
        except Exception as e:
            raise ImportError(
                "The 'faiss' package is required to load the vectorstore. "
                "Install it with 'pip install faiss-cpu' (or 'faiss-gpu' if using CUDA)."
            ) from e
        try:
            _vector_db = FAISS.load_local(
                DB_PATH,
                embeddings,
                allow_dangerous_deserialization=True,
            )
        except Exception as e:
            # The FAISS loader will raise an ImportError when the underlying
            # 'faiss' package isn't available; expose a clear actionable message.
            if "Could not import faiss" in str(e) or isinstance(e, ImportError):
                raise ImportError(
                    "The 'faiss' python package is required to load the vectorstore. "
                    "Install it with 'pip install faiss-cpu' (or 'faiss-gpu' if using CUDA)."
                ) from e
            raise
    return _vector_db


llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)


def get_answer(query: str) -> str:
    """Return an answer for `query` using the FAISS vector DB and `llm`.

    This defers loading FAISS until the first query and returns a helpful
    error if FAISS isn't available.
    """
    vector_db = get_vector_db()
    docs = vector_db.similarity_search(query, k=3)
    context = "\n".join([d.page_content for d in docs])
    prompt = f"""answer using the context below
context: {context}
question: {query}"""
    response = llm.invoke(prompt)

    # Be tolerant to different response shapes from the LLM wrapper.
    if hasattr(response, "content"):
        return response.content
    if isinstance(response, str):
        return response
    try:
        # Some chat wrappers return a list/dict-like structure
        return str(response[0].text)
    except Exception:
        return str(response)

