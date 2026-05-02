memory_store = {}

def save_to_memory(key: str, value: str) -> str:
    memory_store[key] = value
    return f"Saved '{key}' to memory."

def retrieve_from_memory(key: str) -> str:
    return memory_store.get(key, f"No memory found for key '{key}'.")