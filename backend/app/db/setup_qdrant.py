from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

client = QdrantClient(url="http://localhost:6333")

collection_name = "documents"

# /Users/ramankumar/Documents/Learning-Projects/ai/ai-chatbot/backend/app/db/setup_qdrant.py:8: DeprecationWarning: `
#recreate_collection` method is deprecated and will be removed in the future. Use `collection_exists` to check collection existence and 
#`create_collection` instead.

client.recreate_collection(
    collection_name=collection_name,
    vectors_config=VectorParams(
        size=384,   # embedding dimension for MiniLM model
        distance=Distance.COSINE
    )
)

print("Collection created successfully")