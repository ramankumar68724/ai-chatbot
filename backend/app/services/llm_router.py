from app.services.llm_service import generate_stream_gemini
from app.services.local_llm_service import generate_stream_local

def generate_stream(prompt):

    try:
        # Try Gemini first
        for token in generate_stream_gemini(prompt):
            yield token

    except Exception as e:

        print("Gemini failed, switching to local model:", e)

        # fallback to local llama3
        for token in generate_stream_local(prompt):
            yield token