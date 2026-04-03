from app.ingestion.pipeline import ingest_document

url = "https://fastapi.tiangolo.com"

ingest_document(url, "fastapi_docs")