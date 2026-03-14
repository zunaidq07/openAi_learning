from fastapi import APIRouter
from app.services.ai_service import ask_ai, stream_ai_response
from fastapi.responses import StreamingResponse
router = APIRouter()

@router.get("/ask")
def ask(question: str):
    answer = ask_ai(question)
    return {"answer": answer}

@router.get("/chat-stream")
def chat_stream(question: str):
    return StreamingResponse(
        stream_ai_response(question),
        media_type="text/plain"
    )