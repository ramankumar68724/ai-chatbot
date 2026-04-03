from qdrant_client import QdrantClient
from app.services.embedding_service import get_embedding
import uuid

client = QdrantClient(url="http://localhost:6333")

COLLECTION = "documents"

def insert_chunk(text, document_id, chunk_id):

    vector = get_embedding(text)

    client.upsert(
        collection_name=COLLECTION,
        points=[
            {
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": {
                    "text": text,
                    "document_id": document_id,
                    "chunk_id": chunk_id
                }
            }
        ]
    )