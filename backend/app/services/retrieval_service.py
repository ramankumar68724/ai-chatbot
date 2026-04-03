from qdrant_client import QdrantClient
from app.services.embedding_service import get_embedding
from app.services.keyword_search import search

client = QdrantClient(url="http://localhost:6333")

COLLECTION = "documents"


def retrieve_chunks(query: str, limit: int = 3):

    query_vector = get_embedding(query)

    results = client.query_points(
        collection_name=COLLECTION,
        query=query_vector,
        limit=limit
    )

    # store full payload
    vector_chunks = [
        {
            "text": p.payload["text"],
            "source": p.payload.get("document_id", "unknown")
        }
        for p in results.points
    ]

    # keyword search works only on text
    keyword_chunks_text = search(query, [c["text"] for c in vector_chunks])

    keyword_chunks = [
        {
            "text": t,
            "source": "keyword_match"
        }
        for t in keyword_chunks_text
    ]

    # merge results
    merged = vector_chunks + keyword_chunks

    # remove duplicates
    unique = []
    seen = set()

    for chunk in merged:
        if chunk["text"] not in seen:
            unique.append(chunk)
            seen.add(chunk["text"])

    return unique[:limit]