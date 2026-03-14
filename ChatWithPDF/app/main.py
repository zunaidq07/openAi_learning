from fastapi import FastAPI
from app.api.routes import router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Chat with PDF API is running"}

app.include_router(router)