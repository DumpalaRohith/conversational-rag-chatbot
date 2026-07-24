from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    """
You are a helpful AI assistant.

Previous Conversation:
----------------------
{chat_history}

Relevant Document Context:
--------------------------
{context}

Current Question:
-----------------
{question}

Instructions:
- First, use the previous conversation to understand what the user is referring to.
- Then, use the document context to answer accurately.
- If the previous conversation already contains the answer, use it.
- If the answer is available in the document context, use it.
- If the answer is not found in either, politely say you don't know.
- Keep the answer clear and concise.
"""
)