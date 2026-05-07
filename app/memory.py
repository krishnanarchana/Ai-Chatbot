memory_store = {}

MAX_MEMORY = 10


def get_memory(session_id):

    if session_id not in memory_store:
        return []

    return memory_store[session_id]


def save_memory(session_id, user_message, bot_response):

    if session_id not in memory_store:
        memory_store[session_id] = []

    memory_store[session_id].append({
        "user": user_message,
        "assistant": bot_response
    })

    
    memory_store[session_id] = memory_store[session_id][-MAX_MEMORY:]