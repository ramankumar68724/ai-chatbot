from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-2.0-flash"

#MODEL = "gemini-2.5-flash"


def generate_answer(prompt: str):

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text

def generate_stream_gemini(prompt: str):

    response = client.models.generate_content_stream(
        model=MODEL,
        contents=prompt
    )

    for chunk in response:
        if chunk.text:
            yield chunk.text