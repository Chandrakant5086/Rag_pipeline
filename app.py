try:
    from fastapi import FastAPI, HTTPException
    from pydantic import BaseModel
    from rag_pipeline import get_answer

    app = FastAPI(title="gen_ai project")

    class Query(BaseModel):
        question: str


    @app.post("/ask")
    def ask_question(query: Query):
        try:
            answer = get_answer(query.question)
            return {"answer": answer}
        except ImportError as e:
            # Helpful message when underlying packages like faiss are missing
            raise HTTPException(status_code=500, detail=str(e))
        except Exception:
            raise HTTPException(status_code=500, detail="Internal server error")
except Exception as e:
    # If FastAPI or pydantic import fails (common when pydantic v2 is installed),
    # provide a minimal ASGI fallback that returns a helpful diagnostic message.
    import json

    async def app(scope, receive, send):
        assert scope["type"] == "http"
        body = json.dumps({
            "detail": (
                "Application failed to import FastAPI or its dependencies. "
                f"Import error: {e}. Try installing compatible versions: ``pip install fastapi pydantic==1.10.*``"
            )
        })
        headers = [(b"content-type", b"application/json")]
        await send({"type": "http.response.start", "status": 500, "headers": headers})
        await send({"type": "http.response.body", "body": body.encode()})

    # Fallback dummy Query model so imports elsewhere won't break at import time.
    class Query:
        question: str