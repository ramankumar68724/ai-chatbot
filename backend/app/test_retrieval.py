from app.services.retrieval_service import retrieve_chunks

query = "What is RAG?"

results = retrieve_chunks(query)

print("Results:\n")

for r in results:
    print("-", r)