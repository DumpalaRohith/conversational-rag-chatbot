from langchain_huggingface import HuggingFaceEmbeddings
from app.database import SessionLocal
from app.models import Chunk , ConversationHistory
from app.llm import llm
from app.prompt import prompt

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def chat(session_id:str,question: str):

    db = SessionLocal()
    history=(
        db.query(ConversationHistory)
        .filter(
            ConversationHistory.session_id=="session_id"
        )
        .order_by(
            ConversationHistory.created_at.desc()
        )
        .limit(5)
        .all()
        
    )
    chat_history=""
    for chat in reversed(history):
        chat_history +=(
            f"User: {chat.user_question}\n"
            f"Assistant: {chat.assistant_answer}\n\n"
        )

    query_embedding = embedding_model.embed_query(question)

    results = (
        db.query(Chunk)
        .order_by(
            Chunk.embedding.cosine_distance(query_embedding)
        )
        .limit(3)
        .all()
    )

    context = "\n\n".join(
        chunk.chunk_text for chunk in results
    )

    final_prompt = prompt.invoke(
        {
            "chat_history":chat_history,
            "context": context,
            "question": question
            
        }
    )

    response = llm.invoke(final_prompt)
    conversation = ConversationHistory(
        session_id="session_id",
        user_question=question,
        assistant_answer=response.content
    )
    db.add(conversation)
    db.commit()

    db.close()

    return response.content