from fastapi import FastAPI

from app.routes import router

app = FastAPI(
    title="Simple RAG Chatbot"
)

app.include_router(router)