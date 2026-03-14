from langchain_community.vectorstores import Chroma
from app.services.embedding_service import get_embeddings

def create_vectorstore(documents):

    embeddings = get_embeddings()

    db = Chroma.from_documents(
        documents,
        embeddings,
        persist_directory="./chroma_db"
    )

    return db