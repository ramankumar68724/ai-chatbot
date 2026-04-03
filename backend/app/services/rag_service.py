from app.services.retrieval_service import retrieve_chunks
from app.services.llm_service import generate_answer
from app.services.llm_router import generate_stream
from app.services.memory_service import add_message, get_history



def build_prompt(query, history, context):

    history_text = ""

    for msg in history:
        history_text += f"{msg['role']}: {msg['content']}\n"

#     prompt = f"""
# You are an AI assistant that answers questions ONLY using the provided context.

# Rules:
# - If the answer exists in the context → answer clearly.
# - If the answer is not in the context → say:
# "I don't know based on the provided documents."
# - Do NOT summarize the context.
# - Do NOT say "the context contains".
# - Answer the user's question directly.

# Context:
# {context}

# Question:
# {query}

# Answer:
# """
#     prompt = f"""
# You are a helpful AI assistant.

# Use the information below to answer the question.

# Guidelines:
# - Answer naturally.
# - When using information from the documents include the citation number.
# - Do NOT say "according to the provided documents". 
# - Just answer naturally.
# - Example: FastAPI is a Python web framework [1].
# - If the answer is not present say:
# "I don't know based on the provided documents."

# Documents:
# {context}

# Question:
# {query}

# Answer:
# """
    prompt = f"""
You are a helpful AI assistant.

Use the information below to answer the question.

Rules:
- Use citation numbers like [1], [2] when using information.
- ONLY use citation numbers that appear in the context.
- DO NOT invent new citations.
- DO NOT print the source list.
- The system will show sources separately.

Context:
{context}

Question:
{query}

Answer:
"""

    return prompt


def rag_pipeline(query: str):

    chunks = retrieve_chunks(query)

    context = "\n".join(chunks)

    prompt = f"""
You are an AI assistant.

Use the context below to answer the question.

Context:
{context}

Question:
{query}

If the answer is not in the context, say you don't know.
"""

    answer = generate_answer(prompt)

    return answer

# def rag_stream(query: str,session_id: str):
#     query_lower = query.lower()

#     if query_lower in ["hi","hello","hey"]:
#         yield "Hello! How can I help you today?"
#         return

#     history = get_history(session_id)
#     history = history[-6:]

#     chunks = retrieve_chunks(query)

#     print("Retrieved chunks:", chunks)

#     context = "\n\n---\n\n".join(chunks)

#     prompt = build_prompt(query, history, context)

#     add_message(session_id, "user", query)

#     answer_text = ""

#     for token in generate_stream(prompt):

#         answer_text += token
#         yield token

#     add_message(session_id, "assistant", answer_text)


def rag_stream(query: str, session_id: str):

    query_lower = query.lower()

    if query_lower in ["hi","hello","hey"]:
        yield "Hello! How can I help you today!"
        return

    history = get_history(session_id)[-6:]

    chunks = retrieve_chunks(query)

    print("Retrieved chunks:", chunks)

    context = ""
    sources = []

    for i, chunk in enumerate(chunks):

        context += f"[{i+1}] {chunk['text']}\n\n"

        sources.append(chunk["source"])

    prompt = build_prompt(query, history, context)

    add_message(session_id, "user", query)

    answer_text = ""

    for token in generate_stream(prompt):

        answer_text += token
        yield token

    add_message(session_id, "assistant", answer_text)

    # show only unique sources
    unique_sources = list(dict.fromkeys(sources))

    yield "\n\nSources:\n"

    for i, src in enumerate(unique_sources):
        yield f"[{i+1}] {src}\n"