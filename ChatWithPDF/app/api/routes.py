from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.rag_service import ask_rag
from app.services.ingest_service import ingest_pdf

router = APIRouter()


@router.get("/chat-pdf")
def chat_pdf(question: str):

    return StreamingResponse(
        ask_rag(question),
        media_type="text/plain"
    )


@router.post("/ingest")
def ingest():

    result = ingest_pdf("data/sample.pdf")

    return result