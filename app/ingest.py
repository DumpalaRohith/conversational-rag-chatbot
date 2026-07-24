

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings 
from app.database import SessionLocal
db=SessionLocal()
from app.models import Document
loader = PyPDFLoader("documents/sample.pdf")

documents = loader.load()
document=Document(
    filename="sample.pdf"
)
db.add(document)
db.commit()
db.refresh(document)

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks=text_splitter.split_documents(documents)

print("Total Pages:", len(documents))
print("Total Chunks:",len(chunks))
print("=" * 60)
print(chunks[0].page_content)
print("=" * 60)
print(chunks[0].metadata)
embedding_model=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

from app.models import Chunk
for index,chunk in enumerate(chunks):
    embedding = embedding_model.embed_query(
        chunk.page_content
    )
    chunk_obj = Chunk(
        document_id=document.id,
        chunk_number=index,
        chunk_text=chunk.page_content,
        embedding=embedding
    )
    db.add(chunk_obj)
db.commit()
db.close()
print("All chunks are saved sucessfully")

