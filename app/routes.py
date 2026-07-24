from fastapi import APIRouter

from app.schemas import ChatRequest, ChatResponse
from app.chat import chat

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def ask_question(request: ChatRequest):

    answer = chat(
        session_id=request.session_id,
        question=request.question
    )

    return ChatResponse(
        answer=answer
    )