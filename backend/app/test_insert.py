from app.services.vector_store import insert_chunk

insert_chunk(
    "RAG stands for Retrieval Augmented Generation",
    "doc1",
    1
)

insert_chunk(
    "FastAPI is a modern Python web framework",
    "doc1",
    2
)