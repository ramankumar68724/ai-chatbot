from app.services.rag_service import rag_pipeline

query = "What is RAG?"

response = rag_pipeline(query)

print("\nAnswer:\n")
print(response)