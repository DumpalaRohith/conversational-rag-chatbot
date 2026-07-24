from app.database import Base,engine
from app.models import Document,Chunk,ConversationHistory
Base.metadata.create_all(bind=engine)
print("Tabels created sucessfully!")
