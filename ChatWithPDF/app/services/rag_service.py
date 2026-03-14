from langchain_community.vectorstores import Chroma
from app.services.embedding_service import get_embeddings
from app.services.ai_service import stream_response


def ask_rag(question: str):

    db = Chroma(
        persist_directory="./chroma_db",
        embedding_function=get_embeddings()
    )

    docs = db.similarity_search(question, k=3)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer using the context below.

    Context:
    {context}

    Question:
    {question}
    """

    return stream_response(prompt)