from app.llm import llm

response = llm.invoke(
    "What is FastAPI?"
)

print(response.content)