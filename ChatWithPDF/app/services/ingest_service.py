from app.loaders.pdf_loader import load_pdf
from app.services.document_service import split_documents
from app.vectorstore.chroma_db import create_vectorstore


def ingest_pdf(path: str):

    # 1. load PDF
    documents = load_pdf(path)

    # 2. split into chunks
    chunks = split_documents(documents)

    # 3. store in vector DB
    create_vectorstore(chunks)

    return {"status": "PDF ingested successfully"}