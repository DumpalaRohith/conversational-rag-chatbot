# Conversational RAG Chatbot

A document-based question-answering chatbot built with Retrieval-Augmented Generation (RAG). Upload a PDF, and ask questions about its content. The chatbot retrieves the most relevant sections and generates grounded answers using an LLM, instead of relying on the model's own knowledge.

## How It Works

1. A PDF is loaded and its text extracted using PyPDFLoader
2. The text is split into overlapping chunks using RecursiveCharacterTextSplitter
3. Each chunk is converted into a 384-dimensional embedding using HuggingFace's all-MiniLM-L6-v2
4. Embeddings and chunk text are stored in PostgreSQL using the pgvector extension
5. When a user asks a question, it is embedded using the same model
6. PostgreSQL performs a cosine similarity search via pgvector to find the most relevant chunks
7. The retrieved chunks are inserted into a prompt template along with the question
8. The prompt is sent to Groq's Llama 3.3 70B Versatile model, which generates an answer grounded in the retrieved context

**Ingestion pipeline:**
PDF, extract text, chunk, embed, store in PostgreSQL with pgvector.

**Query pipeline:**
Question, embed, similarity search, relevant chunks, prompt, LLM, answer.

## Tech Stack

- API: FastAPI
- Orchestration: LangChain
- Embeddings: HuggingFace sentence-transformers/all-MiniLM-L6-v2
- Vector Database: PostgreSQL with pgvector
- ORM: SQLAlchemy 2.0
- LLM: Groq, Llama 3.3 70B Versatile
- PDF Parsing: PyPDFLoader
- Containerization: Docker

## Project Structure

simple_rag/
- app/
  - main.py — FastAPI app and routes
  - database.py — PostgreSQL connection and SQLAlchemy setup
  - models.py — Document and Chunk database models
  - ingest.py — PDF to text to chunks to embeddings to database
  - chat.py — question to retrieval to context to LLM to answer
  - llm.py — Groq and Llama model configuration
- documents/ — source PDFs
- .env.example
- .gitignore
- .dockerignore
- Dockerfile
- requirements.txt

## Setup

### 1. Clone and install dependencies

    git clone <repo-url>
    cd simple_rag
    pip install -r requirements.txt

### 2. Configure environment variables

Copy `.env.example` to `.env` and fill in your own values.

    DATABASE_URL=postgresql://user:password@localhost:5432/ragdb
    GROQ_API_KEY=your_groq_api_key_here

### 3. Set up PostgreSQL with pgvector

Make sure your PostgreSQL instance has the pgvector extension enabled.

    CREATE EXTENSION IF NOT EXISTS vector;

### 4. Run the application

    uvicorn app.main:app --reload

The API runs at `http://localhost:8000`, with interactive Swagger docs at `http://localhost:8000/docs`.

## Usage

Ask a question about the ingested document through the `/chat` endpoint.

Example request body sent to `POST /chat`:

    {
      "question": "What is this document about?"
    }

Example response:

    {
      "answer": "The document discusses ..."
    }

You can also test this directly through the Swagger UI at `/docs`.

## Running With Docker

    docker build -t rag-chatbot .
    docker run -p 8000:8000 --env-file .env rag-chatbot

## Design Notes

- Chunking with overlap: text is split with overlapping boundaries so important information is not cut off between chunks.
- Grounded answers only: the prompt instructs the LLM to answer using only the retrieved context, reducing hallucination.
- Ingestion and querying are separate: embeddings are generated once during ingestion and reused for every query, rather than being recomputed each time a question is asked.

## Future Improvements

- Dynamic PDF upload endpoint (currently the chatbot answers over a pre-ingested document)
- Support for multiple documents per session
- Conversation memory for multi-turn follow-up questions
