from app.ingestion.parser import parse_text_file, parse_pdf, parse_webpage
from app.ingestion.chunker import chunk_text
from app.services.vector_store import insert_chunk


def ingest_document(path: str, document_id: str):

    if path.startswith("http"):
        text = parse_webpage(path)
    elif path.endswith(".pdf"):
        text = parse_pdf(path)
    else:
        text = parse_text_file(path)

    chunks = chunk_text(text)

    for i, chunk in enumerate(chunks):

        insert_chunk(chunk, document_id, i)

    print("Document ingested successfully")