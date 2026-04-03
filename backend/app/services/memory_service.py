from collections import defaultdict

# session_id -> chat history
memory_store = defaultdict(list)


def add_message(session_id: str, role: str, content: str):

    memory_store[session_id].append({
        "role": role,
        "content": content
    })


def get_history(session_id: str):

    return memory_store[session_id]


def clear_memory(session_id: str):

    memory_store[session_id] = []